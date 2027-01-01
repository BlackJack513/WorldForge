const css=`
aside{display:none}
#remote,#playroom,#hint{position:fixed;color:#fff6e5;font:13px system-ui,'Microsoft YaHei',sans-serif;user-select:none}
#remote{right:2.4vw;top:3.7vh;width:603px;max-width:96vw}
#remote .row,#playroom{display:flex;align-items:center;gap:5px}
#remote .row>*{flex:1;min-width:0}
#remote [hidden],#playroom[hidden],.clean #remote,.clean #hint,.arcade :is(#remote,footer,header,#hint){display:none}
#remote button,#playroom button{font:inherit;background:#ffffff12;border-radius:10px;height:33px;min-width:0;white-space:nowrap;padding:0 7px}
#remote button:hover,#remote button:focus-visible,#playroom button:hover{background:#fff3}
#remote button[aria-pressed=true],#remote button[aria-expanded=true],#playroom button:active{color:#193c39;background:#ffdda1}
#remote #dock,#drawer,#playroom,#hint{background:#132c2ef2;box-shadow:0 7px 27px #08191638;border:1px solid #fff2;backdrop-filter:blur(16px);border-radius:17px;padding:8px}
#remote #dock{padding:6px;gap:1px}
#remote #dock button{background-color:transparent;padding:0 2px}
#remote #dock button[aria-pressed=true],#remote #dock button[aria-expanded=true]{background:#ffdda1}
#remote #dock :is(#brunch,#suite,#bath,#library,#den,#garden,#laundry,#zhiqiu,#entry){color:#ffe2ac;border:1px solid #fbd29380;font-weight:bold}
#remote #runMeal,#remote #deliver{background:#ffda9d;color:#152e32;font-weight:600;flex:1.6}
#remote progress{width:100%;height:6px;accent-color:#ffcf84;display:block;margin:5px 0 12px}
#remote button:disabled{opacity:.45;cursor:default}
#remote #dock #clock{flex:1.25;font-variant-numeric:tabular-nums;color:#ffd998}
#remote #dock #toggle{flex:1.32;background:#ecf3db;color:#213a33;font-weight:600}
#remote #cartQuick{display:block;margin:7px 0 0 auto;padding:0 16px;background:#ffdda1;color:#193c39;box-shadow:0 3px 13px #1824183d}
#remote #cartQuick[hidden]{display:none}
#remote #drawer{padding:13px;margin-top:7px;max-height:calc(92dvh - 131px);overflow:auto;scrollbar-width:thin}
#remote #drawer>.row>button{padding:0 2px}
#remote :is(#page5,#page6) button{padding:0 4px}
#remote #page5 h3:first-child{margin-top:12px}
#remote #page5 .row{margin-bottom:5px}
#remote h3{font-size:13px;margin:14px 2px 7px;font-weight:500;color:#ffddaa}
#remote h3 span{float:right;color:#d1e9e2;font-size:12px;font-variant-numeric:tabular-nums}
#remote p{line-height:1.65;font-size:12px;color:#c9d9d8;margin:10px 2px 4px}
#remote .row+.row{margin-top:6px}
#remote .window{display:grid;grid-template-columns:72px 1fr 39px;align-items:center;height:34px;gap:5px;font-size:12px}
#remote input{accent-color:#ffd596;width:100%;min-width:0;cursor:pointer}
#remote output{text-align:right}
#remote #household{display:grid;grid-template-columns:1fr 1fr;gap:5px;position:static;transform:none}
#remote #launch{background:#fbd293;color:#193b36;font-weight:bold}
#hint{bottom:calc(4vh + 65px);left:50%;transform:translateX(-50%);padding:9px 18px;pointer-events:none;white-space:nowrap}
#playroom{bottom:2vh;left:50%;transform:translateX(-50%);touch-action:none;max-width:99vw}
#playroom button{min-width:43px;height:40px;touch-action:none}
#playroom button[data-key]{width:clamp(43px,10vw,98px);font-weight:bold;background:#275a67}
#playroom button[data-key^=Arrow]{background:#854168}
@media(max-width:660px){#remote{top:10px;right:2vw}header{top:68px!important;left:4vw!important}header small{display:none}#remote #drawer{max-height:calc(100dvh - 138px)}}
#remote #soak4{background:#ffdda1;color:#193c39;font-weight:600}
#remote #page6 button{font-size:12px}
#remote #page6 .row{margin:6px 0}
#remote #page6 h3{border-top:1px solid #ffffff24;padding-top:9px}
#remote #page6 h3:first-child{border:0;padding-top:0}
@media(max-width:418px){#remote button{font-size:12px}#remote #drawer{padding:9px}#remote #dock button{padding:0}#remote .row{gap:3px}}
#remote #page8 button{padding:0 3px}
#remote #page8 .row{margin:5px 0}
#page8 h3{border-top:1px solid #ffffff26;padding-top:9px}
#remote #page8 #denMark{background:#ffda95;color:#183e39;font-weight:bold;flex:1.48}
#remote #page8 #denStamp{color:#ffd39b}
#remote #page9 .row{margin:5px 0}
#remote #page9 button{padding:0 3px}#remote #page9 button:hover{background:#40625b}
#page9 .strip button{border-bottom:2px solid #e2a366}
#page9 .strip{margin-top:12px!important}
#page12 .row{margin:6px 0}
#remote #page12 button{padding:0 3px}
#remote #page12 .accent{background:#b9dfc6;color:#123a30;font-weight:bold}
#remote #page12 .aid{background:#ffe0c4;color:#753121;font-weight:bold}
#remote #page12 p{border-left:2px solid #edbe76;padding:4px 9px;background:#061f2085;border-radius:0 8px 8px 0}
#remote:has(#page12:not([hidden])) #drawer{max-height:calc(95dvh - 140px)}
@media(max-width:899px){#remote:has(#page12:not([hidden])) #drawer{max-height:42dvh!important}}
#page11 .row{margin-bottom:6px}
#remote #page11 button{padding:0 3px}
#remote #page11 .leaf{color:#163e37;background:#b8e1c9;font-weight:bold}
#page11 #zboard{border-left:2px solid #e1b56d;background:#06201f85;border-radius:2px 10px 10px 2px;padding:8px 11px;line-height:1.75;margin-bottom:8px;white-space:pre-line}
#remote #page11 h3{margin:10px 1px 6px}
#remote:has(#page11:not([hidden])) #drawer{max-height:calc(95dvh - 140px)}
@media(max-width:899px){#remote:has(#page11:not([hidden])) #drawer{max-height:42dvh!important}}
#remote #yStar{background:#ffdd9c;color:#133936;font-weight:650}
#remote #page9 p{min-height:20px}
#hint{max-width:95vw;white-space:normal}
@media(max-width:628px){#remote #dock{display:grid;grid-template-columns:repeat(8,1fr)}#remote #dock button{height:27px}#remote #drawer{max-height:calc(100dvh - 182px)!important}#remote #drawer>.row:first-child{display:grid;grid-template-columns:repeat(7,1fr)}#remote #drawer>.row:first-child button{height:28px}#remote #drawer>.row:first-child button{padding:0 1px}header{top:83px!important}}
@media(max-width:370px){#remote{font-size:12px}#remote button{padding:0 3px}#playroom{gap:2px;padding:3px}#playroom button{min-width:38px;padding:3px}}
`
export const curtains={GAME:'电竞南窗',HIGH:'电竞高窗',LOUNGE:'客厅',READ:'书房',BED:'卧室南窗',BED2:'卧室侧窗',BATH:'浴室',FOYER:'玄关'}
export const modes=['日常','开黑','影院','晚安']
export const el=id=>document.getElementById(id)
export function controls(){
  const style=document.createElement('style');style.textContent=css;document.head.append(style)
  const nav=document.createElement('nav');nav.id='remote';nav.setAttribute('aria-label','全屋控制')
  const b=(id,title)=>'<button id="'+id+'">'+title+'</button>'
  const row=(...items)=>'<div class="row">'+items.join('')+'</div>'
  const range=(id,title,max=100)=>'<label class="window">'+title+'<input type="range" id="'+id+'" min="0" max="'+max+'" value="0"><output id="'+id+'Out"></output></label>'
  const both=fn=>['L','R'].map((s,i)=>fn(s,i?'右':'左')).join('')
  nav.innerHTML='<div id="dock" class="row">'+b('clock','14:00')+b('entry','玄关')+b('brunch','厨房')+b('suite','主卧')+b('bath','汤浴')+b('library','书房')+b('den','客厅')+b('garden','庭院')+b('laundry','家务')+b('north','北翼')+b('zhiqiu','知秋')+modes.map((m,i)=>b('mode'+i,m)).join('')+b('toggle','控制台')+'</div>'+
    '<div id="drawer" hidden>'+row(...['双桌','娱乐','窗帘','全屋','厨房','主卧','汤浴','书房','客厅','庭院','家务','知秋','玄关','北翼'].map((v,i)=>b('tab'+i,v)))+
    '<section id="page0"><h3>双人机位</h3>'+row(b('desks','看双桌'),b('cool','看水冷'),b('light','桌面灯'))+
    both((s,label)=>'<h3>'+label+'手位<span id="status'+s+'"></span></h3>'+row(b('pc'+s,'主机'),b('rgb'+s,'换灯色'),b('lift'+s,'升降'))+
      range('height'+s,'桌面高度',38)+row(b('save'+s,'记住高度'),b('recall'+s,'一键恢复'),b('cola'+s,'冰可乐'))) +
    '<p>可直接点主机、键盘和桌沿。记忆键保存当前设置，两个座位互相独立。</p></section>'+
    '<section id="page1"><h3>零食站</h3>'+row(b('bar','看零食站'),b('ice','开冰箱'),b('pair','两罐可乐'))+
    '<h3>双人躺椅</h3>'+row(b('sofa','看沙发'),b('tv','巨幕'),b('both','一起躺平'))+
    both((s,l)=>row(b('back'+s,l+'座'),b('cup'+s,l+'杯座'))) +
    row(b('watch','沙发视角 · 看《落日航行》'))+
    '<h3>双星同行　·　30 秒合作</h3>'+row(b('launch','拿起手柄，开始游戏'))+'<p>左手用 A / D，右手用 ← / →，也可按住屏幕按钮。一起接金星，躲开红刺球。</p></section>'+
    '<section id="page2"><h3>电动窗帘<span>0% 全开　100% 合拢</span></h3>'+row(b('openAll','全部打开'),b('half','半遮光'),b('shut','全部合拢'))+
    Object.entries(curtains).map(([k,v])=>range(k,v)).join('')+'<p>调节时保持当前视角。也可以直接点击布帘或卷帘。</p></section>'+
    '<section id="page3"><h3>一天的光线</h3>'+range('time','家中时间',1439)+row(b('dawn','清晨'),b('sunset','落日'),b('night','深夜'))+
    row(b('auto','时间流动'),b('now','对时'))+'<h3>屋内日常</h3><div id="daily"></div><p>拖动环顾，滚轮缩放。室内用方向键移动。按 H 隐藏界面，轻点画面恢复。时间流动时，12 分钟过完一天。</p></section><section id="page4" hidden></section><section id="page5" hidden></section><section id="page6" hidden></section><section id="page7" hidden></section><section id="page8" hidden></section><section id="page9" hidden></section><section id="page10" hidden></section><section id="page11" hidden></section><section id="page12" hidden></section><section id="page13" hidden></section></div>'
  document.body.append(nav)
  el('daily').append(el('household'))
  const hint=document.createElement('div');hint.id='hint';hint.hidden=true;hint.role='status';document.body.append(hint)
  let timer
  const say=msg=>{
    hint.hidden=false;hint.textContent=msg;clearTimeout(timer)
    timer=setTimeout(()=>hint.hidden=true,2300)
  }
  let tab=0
  const show=(n=tab,open=true)=>{
    tab=n;el('drawer').hidden=!open
    el('toggle').textContent=open?'收起':'控制台'
    el('toggle').setAttribute('aria-expanded',String(open))
    for(let i=0;i<14;i++){
      el('page'+i).hidden=i!==n
      el('tab'+i).setAttribute('aria-pressed',String(i===n))
    }
    el('drawer').scrollTop=0
  }
  for(let i=0;i<14;i++)el('tab'+i).onclick=()=>show(i)
  el('toggle').onclick=()=>show(tab,el('drawer').hidden)
  el('clock').onclick=()=>show(3)
  el('clock').title='调节时间与全屋设备'
  show(0,false)
  return {show,say}
}
