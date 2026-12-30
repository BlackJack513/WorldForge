import {select,browserOptions} from './work.mjs'
import {chromium} from 'playwright-core'
import {readFile,rename,mkdir,writeFile,open} from 'node:fs/promises'
import assert from 'node:assert/strict'

const {file,slug,meta}=select()
const orbit=process.argv.includes('--orbit')
const {width,height,frames,fps}=orbit?{width:1920,height:1080,frames:30*meta.view.seconds,fps:30}:
  JSON.parse(await readFile(file('renders/film.json'),'utf8'))
const temp=file('showcase.pending.mp4')
// Both encoders write a single, non-fragmented video track.
const src=await open(temp,'r')
try{
  async function box(name,begin=0,end=Infinity){
    const header=Buffer.alloc(16)
    for(let p=begin;p<end;){
      const {bytesRead}=await src.read(header,0,16,p)
      if(bytesRead<8)break
      const large=header.readUInt32BE()===1
      const length=large?Number(header.readBigUInt64BE(8)):header.readUInt32BE()
      if(length<8)break
      if(header.toString('ascii',4,8)===name)return [p+(large?16:8),p+length]
      p+=length
    }
    throw Error('MP4 缺少 '+name)
  }
  let range=[]
  for(const name of ['moov','trak','mdia','minf','stbl'])range=await box(name,...range)
  const data=Buffer.alloc(24)
  await src.read(data,0,24,(await box('stsz',...range))[0])
  assert.equal(data.readUInt32BE(8),frames,'帧数不符')
  await src.read(data,0,24,(await box('stsd',...range))[0])
  assert.equal(data.toString('ascii',12,16),'avc1','编码不是 H.264')
}finally{await src.close()}

const browser=await chromium.launch(browserOptions)
try{
  const page=await browser.newPage()
  await page.setContent('<input type=file>')
  await page.locator('input').setInputFiles(temp)
  const info=await page.evaluate(async orbit=>{
    const v=document.createElement('video')
    v.muted=true
    function event(type){
      return new Promise((resolve,reject)=>{
        const timer=setTimeout(()=>reject(Error(type+' timeout')),15000)
        v.addEventListener(type,()=>{clearTimeout(timer);resolve()},{once:true})
        v.onerror=()=>reject(Error(v.error.message))
      })
    }
    const ready=event('loadeddata')
    v.src=URL.createObjectURL(document.querySelector('input').files[0])
    await ready
    const c=document.createElement('canvas')
    c.width=1440;c.height=540
    const ctx=c.getContext('2d',{willReadFrequently:true})
    let first
    const differences=[]
    for(const [i,fraction] of [0,.125,.25,.5,.75,.999].entries()){
      const seek=event('seeked')
      v.currentTime=v.duration*fraction
      await seek
      const x=(i%3)*480,y=Math.floor(i/3)*270
      ctx.drawImage(v,x,y,480,270)
      const pixels=ctx.getImageData(x,y,480,270).data
      if(!first)first=pixels
      const diff=pixels.reduce((s,p,j)=>s+Math.abs(p-first[j]),0)/pixels.length
      differences.push(diff.toFixed(2))
      if(orbit&&fraction>.99&&diff>5)throw Error('首尾画面不连续')
    }
    if(orbit&&Math.max(...differences)<1)throw Error('画面缺少变化')
    URL.revokeObjectURL(v.src)
    return {w:v.videoWidth,h:v.videoHeight,duration:v.duration,differences,strip:c.toDataURL().split(',')[1]}
  },orbit)
  assert(info.w===width&&info.h===height&&Math.abs(info.duration-frames/fps)<.02,'视频参数与工程不符')
  const out='.checks/'+slug
  await mkdir(out,{recursive:true})
  await writeFile(out+'/video.png',Buffer.from(info.strip,'base64'))
  console.log('MP4 playback OK. H.264',width,height,info.duration,frames,fps,info.differences)
}finally{await browser.close()}
await rename(temp,file('showcase.mp4'))
