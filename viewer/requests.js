import {el} from './console.js'

// A finite set of local requests. No chat history, device permissions or remote calls.
export function requests({helper,go,show,selectPerson}){
  const style=document.createElement('style')
  style.textContent=`
  #zrequest{padding:8px 0 4px}
  #remote #zrequest button{padding:0 6px;flex:0 0 auto}
  #remote #zrequest input{min-width:0;color:#fff9ed;background:#031a1d7d;border:1px solid #b6d4c152;padding:8px;border-radius:8px;font:inherit}
  #remote #zrequest input::placeholder{color:#bacdca}
  #remote #zrequest label{display:block;color:#ffddaa;margin:3px 0 7px}
  #zreply{display:block;font-size:12px;color:#d7eadc;line-height:1.55;padding:5px 0}
  #zrequest details{font-size:12px;color:#d1c1ee;line-height:1.8;cursor:pointer}
  #remote #zlist{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin-top:4px}
  #remote #zlist button{padding:0}
  `
  document.head.append(style)
  const box=document.createElement('div')
  box.id='zrequest'
  box.innerHTML='<label for="zphrase">给知秋一句话　·　离线短句</label>'+
    '<div class="row"><button id="zself0">甲</button><button id="zself1">乙</button><input id="zphrase" type="text" maxlength="48" autocomplete="off" placeholder="例如，我困了"><button class="leaf" id="zsend">交给她</button></div>'+
    '<output id="zreply" aria-live="polite">想独处时，告诉我就好。我不会去敲门。</output>'+
    '<details><summary>可以这样说</summary><div id="zlist"></div></details>'
  el('ncard').after(box)
  const input=el('zphrase'),reply=el('zreply')
  const click=(...keys)=>keys.forEach(k=>el(k).click())
  const who=()=>window.readZhiqiu().who==='乙'?1:0
  let owner=who()
  function sync(){
    if(owner!==who()){
      owner=who()
      input.value=''
      box.querySelector('details').open=false
      reply.textContent='想独处时，告诉我就好。我不会去敲门。'
    }
    for(let i=0;i<2;i++)el('zself'+i).setAttribute('aria-pressed',String(i===who()))
  }
  for(let i=0;i<2;i++){
    el('zself'+i).onclick=()=>{click('zwho'+i);reply.textContent='只使用你自己的选择。'}
    for(const key of ['zwho','zask'])el(key+i).addEventListener('click',()=>{selectPerson(i);sync()})
  }
  el('zhiqiu').addEventListener('click',sync)
  el('ztab0').addEventListener('click',sync)
  sync()
  const rules=[
    ['我困了',/^(我有点困了?|累了|我累了|晚安|我想睡了?|我想睡觉了?)$/,i=>{
      if(!helper.quietFor(i)&&window.readZhiqiu().preference!=='独处')click('zmood1')
      return '晚安。我会安静下来，不动屋里的灯。想喝水的话，叫我就好。'
    },'self'],
    ['我想独处',/^(我想一个人[坐待静呆](一会儿?)?|我想静一静|别打扰我|让我安静一会儿?)$/,i=>{
      helper.privacy(i,true)
      return '好。我会退开，窗帘照旧。'
    },'self'],
    ['结束独处',/^(我回来了|可以说话了|恢复我的日常)$/,i=>{
      helper.privacy(i,false);click('znormal');return '在呢。'
    },'self'],
    ['客厅送茶',/^(我想喝茶|送两?杯茶|想喝茶|来杯茶|送茶到客厅|给我一杯茶)$/,()=>click('ztab1','zdest0','ztea')],
    ['客厅取水',/^(我渴了|我想喝水|送水到客厅|送杯水|我想在客厅取水)$/,i=>helper.pickup(i,0)?'请到客厅接杯。':'这次暂缓。','pickup'],
    ['南门内取水',/^(南门取水|送水到南门内?)$/,i=>helper.pickup(i,1)?'放在南门内。':'这次暂缓。','pickup'],
    ['撤回邀请',/^撤销邀请$/,()=>click('zrevoke'),'self'],
    ['取消派单',/^(停下|取消|取消全部|算了|不需要了)$/,()=>click('zcancel'),'self'],
    ['暂停服务',/^(你休息吧|回窝|回窝休息)$/,()=>click('zrest'),'self'],
    ['恢复接单',/^继续接单$/,()=>click('zdaily'),'self'],
    ['拿急救包',/^(急救包|找急救包|取急救包)$/,()=>{click('entry','etab2');go('直取急救包')},'manual'],
    ['雨天回家',/^(下雨了|淋雨了)$/,()=>click('entry','emode1','erain','etowel')],
    ['夜里回家',/^(我到家了|夜归|开脚灯)$/,()=>click('entry','emode2')],
    ['暖一下浴袍',/^(我冷了|我有点冷|暖衣|预热浴袍)$/,()=>click('ntired')],
    ['帮我收浴巾',/^(收浴巾|浴巾归柜)$/,()=>click('zcarry')],
    ['照看花盆',/^(照看分株|浇水|帮我浇花)$/,()=>{click('ntab1');if(!window.readNorth().trust)click('ntrust')}],
    ['打开气窗',/^温室通风$/,()=>{click('ntab1');if(el('nwindow').getAttribute('aria-pressed')!=='true')click('nwindow')}],
    ['一起看电影',/^看电影$/,()=>click('den','denMode2')],
    ['雨天书房',/^听雨$/,()=>click('library','libMode2')],
    ['双人共读',/^一起读书$/,()=>click('library','libMode1')],
    ['拉开窗帘',/^打开窗帘$/,()=>{show(2);go('客厅');click('openAll')}],
    ['合上窗帘',/^关上窗帘$/,()=>{show(2);go('客厅');click('shut')}],
    ['双人电竞',/^(开黑|一起打游戏)$/,()=>click('mode1')],
    ['庭院看星星',/^(看星星|去看星星)$/,()=>click('garden','yStar')]
  ]
  function respond(text){
    const s=text.trim().replace(/[，。！、？!,.?\s]/g,'').replace(/^(知秋|小知秋)/,'').replace(/^请/,'')
    if(!s)return '我在。'
    if(/(在哪|位置|在干嘛|在做什么|告诉我[甲乙]|谁在)/.test(s))return '我不报告另一个人的位置和活动。'
    const rule=rules.find(([name,re])=>s===name||re.test(s))
    if(!rule)return '没听明白。可以点下面的短句，家里的设置没有变化。'
    const [, ,run,kind]=rule,i=who()
    if(kind==='manual')return run(i)
    if(kind!=='self'&&!helper.ready())return '派单暂停中。你可以直接手动操作。'
    if(!kind&&(helper.quietFor(i)||window.readZhiqiu().preference==='独处'))return '独处中。只接受公共交接，其他操作可以手动完成。'
    if(!kind&&helper.isPrivate()&&!['客厅送茶','帮我收浴巾','照看花盆','打开气窗'].includes(rule[0]))return '已保留安静设置。你仍可手动操作。'
    if(kind==='pickup'&&helper.quietFor(i)===false&&window.readZhiqiu().preference==='独处')return '请在两人约定中结束独处，或手动取水。'
    const answer=run(i)
    return typeof answer==='string'?answer:'已交给相应控制器。请查看当前状态。'
  }
  function send(text){
    input.value='';box.querySelector('details').open=false
    selectPerson(who())
    reply.textContent=respond(text)||'急救包可直接手取。'
    sync()
  }
  for(const [name] of rules){
    const b=document.createElement('button');b.textContent=name
    b.onclick=()=>send(name);el('zlist').append(b)
  }
  input.addEventListener('keydown',event=>{
    event.stopPropagation()
    if(event.key==='Enter'&&!event.isComposing){event.preventDefault();send(input.value)}
  })
  el('zsend').onclick=()=>send(input.value)
}


