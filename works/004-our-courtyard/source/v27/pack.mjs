import {build} from 'esbuild'
import {readFile,writeFile} from 'node:fs/promises'
const out='../../character/'
const js=(await build({entryPoints:['preview.js'],bundle:true,write:false,minify:true,format:'iife'})).outputFiles[0].text
const license=await readFile(import.meta.resolve ? new URL('../LICENSE',import.meta.resolve('three')) : '../../../../node_modules/three/LICENSE','utf8')
const glb=await readFile(out+'model.glb')
const data=await readFile('cameras.json','utf8')
const html=`<!DOCTYPE html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>知秋 · 流霜</title>
<style>
body{margin:0;overflow:hidden;background:#1d3939;color:#fcf3de;font:15px "Microsoft YaHei",sans-serif}
canvas{display:block;touch-action:none}#loading{margin:35vh auto;text-align:center}
header{position:fixed;left:4vw;top:4vh;color:white;text-shadow:0 1px 11px #3b281d;font-size:13px;letter-spacing:.19em;pointer-events:none}
h1{font:30px "SimSun",serif;letter-spacing:.15em;margin:5px 0}
footer{position:fixed;bottom:3vh;left:50%;transform:translateX(-50%);width:min(92vw,720px);background:#142f30de;padding:12px 15px;box-sizing:border-box;border-radius:16px;backdrop-filter:blur(14px);box-shadow:0 6px 40px #1e211e44}
.row{display:flex;align-items:center;gap:6px;justify-content:center}
#slider{width:100%;accent-color:#f0c888;margin:0 0 10px;cursor:ew-resize}
button{border:0;border-radius:9px;padding:7px 12px;background:#ffffff11;color:inherit;font:inherit;white-space:nowrap;cursor:pointer}
button:hover,button:focus-visible{background:#ffffff33}
#toggle{background:#f0c888;color:#163833}#time{margin-left:auto;font:13px monospace;color:#f7dca8}
.clean header,.clean footer{display:none}
@media(max-width:735px){.row{flex-wrap:wrap;font-size:13px;gap:4px}button{padding:6px 8px}#time{font-size:12px}}

.studio{background:radial-gradient(ellipse at 50% 33%,#e7e5f0 0,#d8d5e7 44%,#aca6c2 100%)}
.studio header{color:#493d59;text-shadow:none}
header small{font-size:12px}
.studio footer{background:#2f263fe8;color:#f9f7ff;box-shadow:0 7px 28px #34234c32}
.views{margin-bottom:7px}
.views button{font-size:13px;background:transparent;color:#e7dbc9}
button.on,.views button:hover{background:#ffffff21}
@media(max-width:650px){header{top:2.7vh;font-size:10px}header small{display:none}h1{font-size:23px}.views button{padding:3px 4px;font-size:12px}footer{bottom:2vh;padding:9px}}
@media(max-height:520px){footer{bottom:1vh;padding:5px 9px}.row button{padding:3px 6px;font-size:12px}#slider{margin-bottom:3px}}
</style>
<div id=loading>知秋</div>
<header>004　/　两个人的家<h1>知秋</h1><small>白龙　·　流霜</small></header>
<footer><input id="slider" aria-label="时间线" type="range" min="0" max="449" step="1" value="0">
<div class="row views"><button data-j=450>站姿</button><button data-angle="0">正面</button><button data-angle="1.5707963267948966">侧面</button><button data-angle="3.141592653589793">背面</button><button data-angle="9">面容</button><button data-j=540>引路</button><button id=full>全屏</button></div>
<div class=row><button id=toggle>播放</button><button data-j=36>休息角</button><button data-j=90>起身</button><button data-j=158>走路</button><button data-j=277>弯腰</button><button data-j=330>抱浴巾</button><button data-j=428>近照</button><button id=mode>自由观察</button><span id=time></span></div></footer>
<script type="application/json" id="path">${data}</script><script type="application/octet-stream" id="model">${glb.toString('base64')}</script>
<script>/*${license}*/${js.replaceAll('</script','<\\/script')}</script></html>`
await writeFile(out+'index.html',html)
console.log('Packed',html.length)
