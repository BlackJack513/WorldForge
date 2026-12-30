import {readdirSync, readFileSync, existsSync} from 'node:fs'
import {resolve,join} from 'node:path'
import {fileURLToPath} from 'node:url'

export const root=fileURLToPath(new URL('../',import.meta.url))
export const works=join(root,'works')
export function list(){
  const ids=new Set()
  return readdirSync(works,{withFileTypes:true}).filter(d=>d.isDirectory()&&!d.name.startsWith('.')).map(d=>{
    const slug=d.name, id=slug.split('-')[0]
    if(!/^\d{3,}-[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug)||ids.has(Number(id)))throw Error('作品编号重复或目录名错误 '+slug)
    ids.add(Number(id))
    const dir=join(works,slug), meta=JSON.parse(readFileSync(join(dir,'work.json'),'utf8').replace(/^\uFEFF/,''))
    for(const k of ['title','subtitle','description','created','status']){
      if(!meta[k]?.trim())throw Error(slug+' 缺少 '+k)
    }
    if(!Number.isInteger(meta.view?.seconds)||meta.view.seconds<1)throw Error(slug+' 环绕时长须为正整数秒')
    return {id,slug,dir,meta,file:name=>join(dir,name)}
  }).sort((a,b)=>Number(a.id)-Number(b.id))
}
export function select(arg=process.argv[2]){
  const all=list()
  const w=all.find(w=>arg===w.id||arg===w.slug)||(!arg&&all.length===1?all[0]:null)
  if(!w)throw Error('请指定作品编号，可选 '+all.map(w=>w.slug).join(', '))
  return w
}
export const chrome=[process.env.CHROME,'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(p=>p&&existsSync(p))
export const browserOptions={executablePath:chrome,headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']}
export const blender=process.env.BLENDER||[resolve(root,'.tools/blender-4.5.10-windows-x64/blender.exe')].find(existsSync)||'blender'
