// Save the viewer code once. Each preview reuses the same downloadable GLB.
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import {gzipSync} from 'node:zlib'
import {list} from './work.mjs'
mkdirSync('online',{recursive:true})
for (const w of [...list(),{id:'zq',file:name=>'works/004-our-courtyard/character/'+name}]){
 const model=readFileSync(w.file('model.glb')).toString('base64')
 const original=readFileSync(w.file('index.html'),'utf8')
 if(!original.includes(model))throw Error(w.id+' needs npm run preview first')
 let code=original.replace(model,'__WF_GLB__')
 if(w.id==='004'){
  const records=JSON.parse(readFileSync(w.file('source/assets/records.js'),'utf8').trim().replace(/^export default /,'').replace(/;$/,''))
  for(const [k,v] of Object.entries(records)){
   if(!code.includes(v))throw Error(k)
   code=code.replaceAll(v,'__WF_'+k+'__')
  }
 }
 if(code.length>4500000)throw Error('Unexpected embedded assets')
 writeFileSync('online/'+w.id+'.html.gz',gzipSync(code,{level:9}))
 console.log(w.id,code.length)
}
