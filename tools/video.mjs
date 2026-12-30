import {chromium} from 'playwright-core'
import {readFile,writeFile} from 'node:fs/promises'
import {pathToFileURL} from 'node:url'
import {select,browserOptions} from './work.mjs'

const {file,meta}=select()
const url=pathToFileURL(file('index.html'))
const width=1920,height=1080,fps=30,seconds=meta.view.seconds

const temp=file('showcase.pending.mp4')
const browser=await chromium.launch(browserOptions)
try{
  const page=await browser.newPage({viewport:{width,height}})
  page.on('console',msg=>{if(['log','error'].includes(msg.type()))console.log(msg.text())})
  page.on('pageerror',err=>console.error(err))
  await page.goto(url.href+'?film')
  await page.waitForFunction(()=>window.renderFrame!==undefined,null,{timeout:60000})
  await page.addScriptTag({content:await readFile('node_modules/mp4-muxer/build/mp4-muxer.js','utf8')})
  let parts=[]
  await page.exposeFunction('savePart',base64=>{parts.push(Buffer.from(base64,'base64'))})
  await page.evaluate(async ({width,height,fps,seconds})=>{
    const count=fps*seconds
    const config={codec:'avc1.640028',width,height,bitrate:12000000,framerate:fps,
      hardwareAcceleration:'prefer-software',avc:{format:'avc'}}
    if(!(await VideoEncoder.isConfigSupported(config)).supported) throw Error('此浏览器缺少 H.264 编码器')
    const target=new Mp4Muxer.ArrayBufferTarget()
    const mux=new Mp4Muxer.Muxer({target,video:{codec:'avc',width,height,frameRate:fps},fastStart:'in-memory'})
    let failure,written=0
    const encoder=new VideoEncoder({
      output:(chunk,info)=>{mux.addVideoChunk(chunk,info);written++},
      error:e=>failure=e
    })
    encoder.configure(config)
    const ts=i=>Math.round(i*1e6/fps)
    for(let i=0;i<count;i++){
      if(failure)throw failure
      const canvas=window.renderFrame(i/count)
      if(canvas.width!==width||canvas.height!==height||canvas.getContext('webgl2').isContextLost())throw Error('画布状态异常')
      const frame=new VideoFrame(canvas,{timestamp:ts(i),duration:ts(i+1)-ts(i),alpha:'discard'})
      encoder.encode(frame,{keyFrame:i%(2*fps)===0})
      frame.close()
      if(encoder.encodeQueueSize>5)await new Promise(resolve=>encoder.addEventListener('dequeue',resolve,{once:true}))
      if((i+1)%30===0)console.log('已绘制 '+(i+1)+' / '+count)
    }
    await encoder.flush()
    encoder.close()
    if(failure||written!==count)throw failure||Error('编码帧数异常 '+written)
    mux.finalize()
    const data=new Uint8Array(target.buffer)
    for(let i=0;i<data.length;i+=49152)await window.savePart(btoa(String.fromCharCode(...data.subarray(i,i+49152))))
  },{width,height,fps,seconds})
  await writeFile(temp,Buffer.concat(parts))
}finally{await browser.close()}
