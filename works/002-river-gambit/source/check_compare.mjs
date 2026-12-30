// Run from the project root using node works/002-river-gambit/source/check_compare.mjs.
import {chromium} from 'playwright-core'
import assert from 'node:assert/strict'
import {browserOptions} from '../../../tools/work.mjs'
import {mkdirSync} from 'node:fs'

const out = '.checks/002-river-gambit/'
mkdirSync(out,{recursive:true})
const browser = await chromium.launch(browserOptions)
try{
  const page=await browser.newPage({viewport:{width:1100,height:760}})
  const errors=[]
  page.on('pageerror',err=>errors.push(err.message))
  await page.route('**/*',route=>route.request().url().startsWith('file:')?route.continue():route.abort())
  const cannons=process.argv.includes('--cannons')
  const wheels=process.argv.includes('--wheels')
  const landscape=process.argv.includes('--landscape')
  const guards=process.argv.includes('--guards')
  const infantry=process.argv.includes('--infantry')
  const labels=infantry?['兵卒','战盔','渡河','甲士','列阵','侧面']:guards?['双子','朱仕','墨士','侧面','俯看']:landscape?['双子','朱相','墨象','侧面','俯看']:wheels?['双车','朱车','侧面']:cannons?['双炮','朱炮','侧面']:['龙首','帅将','红帅','墨将','祥云']
  const prefix=infantry?'compare-infantry':guards?'compare-guards':landscape?'compare-landscape':wheels?'compare-wheels':cannons?'compare-cannons':'compare'
  await page.goto(new URL('../'+prefix+'.html',import.meta.url).href)
  for(const label of labels){
    const button=page.getByRole('button',{name:label})
    await button.click()
    assert.equal(await button.getAttribute('aria-pressed'),'true')
    const sizes=await page.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(async im=>{
      await im.decode()
      return [im.naturalWidth,im.naturalHeight]
    })))
    assert.deepEqual(sizes[0],sizes[1])
    assert(sizes[0][0]>1000)
    const slider=page.getByRole('slider')
    await slider.press('Home')
    assert(await page.locator('#before').isHidden())
    await slider.press('End')
    assert(await page.locator('#after').isHidden())
    await button.click()
    assert.equal(await slider.inputValue(),'50')
    console.log(label,sizes[0])
  }
  await page.getByRole('button',{name:labels[0]}).click()
  await page.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(im=>im.decode())))
  await page.screenshot({path:out+prefix+'.png'})
  const box=await page.locator('figure').boundingBox()
  await page.mouse.move(box.x+box.width/2,box.y+box.height/2)
  await page.mouse.down()
  await page.mouse.move(box.x+box.width*.8,box.y+box.height/2,{steps:4})
  await page.mouse.up()
  assert(Number(await page.getByRole('slider').inputValue())>70)
  await page.setViewportSize({width:375,height:780})
  await page.getByRole('button',{name:labels[0]}).click()
  await page.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(im=>im.decode())))
  await page.screenshot({path:out+prefix+'-phone.png'})
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errors,[])
}finally{
  await browser.close()
}
