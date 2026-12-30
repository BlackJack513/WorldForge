import {spawnSync} from 'node:child_process'
import {copyFileSync,existsSync,mkdirSync} from 'node:fs'
import {blender,root,select} from './work.mjs'

const [task,arg]=process.argv.slice(2)
const {file,slug}=select(arg)
const scene=file('scene.blend')
function run(exe,...args){
  const r=spawnSync(exe,args,{stdio:'inherit',cwd:root})
  if(r.error)throw r.error
  if(r.status!==0)throw Error('任务失败 '+args.join(' '))
}
const node=name=>run(process.execPath,'tools/'+name+'.mjs',slug)
const bpy=(script,load=true)=>run(blender,'-b','--factory-startup','--python-exit-code','1',...(load?[scene]:[]),'-P',script)
function backup(name){
  if(!existsSync(file(name)))return
  mkdirSync(file('backups'),{recursive:true})
  copyFileSync(file(name),file('backups/'+new Date().toISOString().replaceAll(':','-')+'-'+name))
}
function refresh(){
  bpy('tools/export.py')
  node('pack')
}
switch(task){
  case 'model':
  case 'build':
  case 'rebuild':
    if(existsSync(scene)&&task!=='rebuild')throw Error('已有工程。同步手改请用 npm run refresh -- '+slug)
    if(task==='rebuild')backup('scene.blend')
    bpy(file('source/model.py'),false)
    if(!existsSync(scene))throw Error('建模脚本未保存 scene.blend')
    if(task!=='model')refresh()
    break
  case 'refresh': refresh();break
  case 'preview': node('pack');break
  case 'check':
    if(existsSync(file('source/check_camera.py')))bpy(file('source/check_camera.py'))
    node('check')
    break
  case 'video':
    refresh()
    backup('showcase.mp4')
    node('video')
    run(process.execPath,'tools/verify-film.mjs',slug,'--orbit')
    break
  case 'film':
    backup('showcase.mp4')
    if(existsSync(file('source/film.py')))
      bpy(file('source/film.py'),false)
    else bpy('tools/film.py')
    node('verify-film')
    break
  default: throw Error('未知任务 '+task)
}
node('catalog')
