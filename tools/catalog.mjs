import {existsSync,statSync,writeFileSync} from 'node:fs'
import {list,root} from './work.mjs'
import {join} from 'node:path'
const works=list()
const has=(w,name)=>existsSync(w.file(name))&&statSync(w.file(name)).size>0
const count=name=>works.filter(w=>has(w,name)).length
const escape=s=>s.replaceAll('|','\\|').replace(/[\r\n]+/g,' ')
function row(w){
  const {id,slug,meta}=w
  const link=(name,label)=>has(w,name)?'['+label+'](works/'+slug+'/'+name+')':'—'
  const work='['+escape(meta.title)+'](works/'+slug+'/)'
  const assets=[link('scene.blend','Blender'),link('model.glb','GLB'),link('source/model.py','脚本')]
  const video=link('showcase.mp4','MP4')
  return '| '+[id,work,meta.created,escape(meta.status),escape(meta.description),link('cover.png','封面'),link('index.html','打开'),assets.join(' · '),video].join(' | ')+' |'
}
const text=[
  '# 作品目录','',
  '**共 '+works.length+' 件作品**　·　'+count('index.html')+' 个交互预览　·　'+count('showcase.mp4')+' 支 MP4','',
  '点击「打开」查看交互场景，点击作品名进入文件夹。破折号表示该文件尚未生成。视频列记录本地成片，投稿状态另行记录。','',
  '| 编号 | 作品 | 创建日期 | 状态 | 内容 | 图片 | 预览 | 源文件 | 视频 |',
  '| --- | --- | --- | --- | --- | --- | --- | --- | --- |',
  ...works.map(row),'',
  '[创作规范](创作规范.md) · [使用说明](README.md)','',
  '<!-- 由 npm run catalog 从 works/*/work.json 和实际文件生成。请修改作品元数据，勿直接编辑本表。 -->',''
].join('\n')
writeFileSync(join(root,'作品目录.md'),text)
console.log(text.split('\n')[2])
