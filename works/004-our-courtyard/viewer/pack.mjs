import {readFile,writeFile} from 'node:fs/promises'
import {build} from 'esbuild'
import {fileURLToPath} from 'node:url'
const path=n=>new URL(n,import.meta.url)
const meta=JSON.parse(await readFile(path('../work.json'),'utf8'))
const id='004'
const file=n=>path('../'+n)

const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const [template, glb, js, license] = await Promise.all([
  readFile(path('index.html'),'utf8'), readFile(file('model.glb')),
  build({entryPoints:[fileURLToPath(path('villa.js'))],bundle:true,minify:true,write:false,format:'iife'}),
  readFile(new URL('../LICENSE',import.meta.resolve('three')),'utf8')
])
if (glb.toString('ascii',0,4) !== 'glTF') throw Error('Expected a binary glTF file')
const fields={title:meta.title,id,subtitle:meta.subtitle.toUpperCase(),seconds:String(meta.view.seconds),detail:meta.view.detail?.label||'特写'}
await writeFile(file('index.html'), template.replace(/{{(\w+)}}/g,(_,name)=>escape(fields[name]))
  .replace('/*VIEW*/',()=>JSON.stringify(meta.view).replaceAll('<','\\u003c'))
  .replace('/*MODEL*/',()=>glb.toString('base64'))
  .replace('/*VIEWER*/',()=> '/*'+license+'*/\n'+js.outputFiles[0].text.replaceAll('</script','<\\/script')))
