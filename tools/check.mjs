import {chromium} from 'playwright-core'
import {mkdirSync} from 'node:fs'
import {select,browserOptions} from './work.mjs'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'

const {file,slug,meta}=select()
const out='.checks/'+slug+'/'
mkdirSync(out,{recursive:true})
const options=['003','004'].includes(meta.archive?.split('/').pop()?.slice(0,3)) ?
 {...browserOptions,args:browserOptions.args.filter(x=>!x.startsWith('--use-angle='))} : browserOptions
const browser=await chromium.launch(options)
try{
  const page=await browser.newPage({viewport:{width:1200,height:750},reducedMotion:'reduce'})
  const errors=[]
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  page.on('pageerror',e=>errors.push(e.message))
  await page.route('**/*',route=>route.request().url().startsWith('file:')?route.continue():route.abort())
  await page.goto(pathToFileURL(file('index.html')).href)
  assert.equal(await page.locator('h1').innerText(),meta.title)
  await page.waitForSelector('#err',{state:'detached',timeout:90000}).catch(()=>{throw Error(errors.join('\n')||'Loading timeout')})
  const shot=name=>page.screenshot({path:out+name+'.png'})
  await shot('front')
  await page.keyboard.press('Space')
  assert.equal(await page.getAttribute('#play','aria-pressed'),'true')
  await page.waitForTimeout(850)
  const a=await shot('play')
  await page.waitForTimeout(800)
  const b=await shot('play2')
  assert(!a.equals(b),'Orbit did not advance')
  await page.mouse.move(500,350)
  await page.mouse.down()
  await page.mouse.move(880,340,{steps:4})
  await page.mouse.up()
  assert.equal(await page.getAttribute('#play','aria-pressed'),'false')
  await shot('rear')
  await page.locator('#detail').click()
  await shot('close')
  if(meta.view.overview){
    await page.getByRole('button',{name:meta.view.overview.label}).click()
    await shot('overview')
  }
  await page.locator('#home').click()
  await page.keyboard.press('h')
  await page.waitForTimeout(450)
  assert.equal(await page.locator('footer').evaluate(e=>getComputedStyle(e).opacity),'0')
  await page.setViewportSize({width:1280,height:720})
  await page.waitForTimeout(350)
  await shot('clean')
  await page.mouse.click(200,200)
  assert.equal(await page.locator('body').getAttribute('class'),'')
  await page.setViewportSize({width:390,height:844})
  await page.waitForTimeout(400)
  await shot('mobile')
  assert.deepEqual(errors,[])
  console.log('Passed offline load, rotation, drag, detail, reset, hide and mobile checks')
} finally {
  await browser.close()
}
