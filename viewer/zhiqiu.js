import * as T from 'three'
import {el} from './console.js'
import tracks from '../works/004-our-courtyard/source/v21/tracks.json'

const people=['甲','乙'],zones=['客厅','南门内','主卧','汤浴'],moods=['正常','安静','独处']
const btn=(k,v,cls='')=>'<button class="'+cls+'" id="z'+k+'">'+v+'</button>'
const row=(...buttons)=>'<div class="row">'+buttons.join('')+'</div>'
const choices=(key,names)=>row(...names.map((s,i)=>btn(key+i,s)))
const at=k=>el('z'+k)
const mark=(k,v)=>at(k).setAttribute('aria-pressed',String(!!v))
const put=(k,v)=>{if(at(k).textContent!==v)at(k).textContent=v}
const shots=[[0,'走向折衣台'],[5.3,'抱起浴巾'],[9.8,'转身归柜'],[11.5,'放上搁板'],[13.7,'转身归柜'],[15,'走向折衣台'],[19.47,'白龙知秋'],[20.35,'认识知秋']]
const phase=t=>shots.findLast(([s])=>s<=t)[1]
export function zhiqiu({get,show,go,current,lounge,utility,outside,system}){
  const page=el('page11')
  page.innerHTML=choices('tab',['认识知秋','请喝茶','两人约定','任务簿'])+
    '<div id="zview0"><h3>一叶知秋<span id="zface"></span></h3>'+
    row(btn('hi','打招呼'),btn('carry','抱浴巾归柜','leaf'),btn('pin','看胸花'))+
    '<progress id="zprogress" max="21"></progress>'+
    row(btn('follow','跟看'),btn('close','近看双手'),btn('again','重摆浴巾'))+
    '<p id="zline"></p></div>'+
    '<div id="zview1"><h3>谁想喝一杯<span>每次送两杯</span></h3>'+choices('ask',people)+
    '<h3>送到哪里<span id="zpermit"></span></h3>'+choices('dest',zones)+
    row(btn('tea','想喝茶','leaf'),btn('water','两杯水'),btn('allow','仅邀这次'))+
    row(btn('aisle','看过道'),btn('see','看交接'),btn('take','接杯回柜'))+
    '<p>托盘到达后有 8 秒取杯。无人接杯就原路返回。主卧和汤浴只到受邀的干区。</p></div>'+
    '<div id="zview2"><h3>设置自己的偏好<span>仅本页有效</span></h3>'+choices('who',people)+
    '<h3>我的区域<span>手动指定，不定位</span></h3>'+choices('room',zones)+choices('mood',moods)+
    row(btn('revoke','撤回邀请'),btn('normal','恢复我的日常'))+
    '<p>同一区域取更安静的设置。安静时只点头，独处时停止靠近。私人区域限本人邀请，仅此一单。以后新增的房间默认不通行。</p></div>'+
    '<div id="zview3"><h3>公共区协作<span>原有设备可独立操作</span></h3>'+
    row(btn('clean','扫地机清扫'),btn('aisle2','看让行'),btn('collect','收杯回柜'))+
    row(btn('safe','确认池内无人'),btn('pool','清池机出发'),btn('back','回收清池机'))+
    '<p id="zpoolState"></p><div id="zpast"></div></div>'+
    '<h3>本地任务<span id="zcount"></span></h3><div id="zboard"></div>'+
    row(btn('pause','暂停'),btn('no','谢绝'),btn('cancel','取消全部'),btn('recall','召回'))+
    row(btn('rest','暂停服务'),btn('daily','恢复日常'),btn('log','查看任务簿'))+
    '<p>预设路线与规则模拟。无需联网、录音或摄像头。不会代购或开火。</p>'
  const profiles=[{zone:0,mood:0},{zone:2,mood:0}]
  const parts=Object.fromEntries(Object.keys(tracks.carry).map(k=>[k,get('Z21'+k).o]))
  const q=new T.Quaternion(),v=new T.Vector3()
  // A contact shadow stays on the tiled floor as the heel lifts.
  const tile=document.createElement('canvas')
  tile.width=tile.height=96
  const ctx=tile.getContext('2d')
  const shade=ctx.createRadialGradient(48,48,0,48,48,48)
  for(const [r,alpha] of [[0,.8],[.41,.61],[.7,.2],[1,0]])shade.addColorStop(r,'rgba(53,24,16,'+alpha+')')
  ctx.fillStyle=shade;ctx.fillRect(0,0,96,96)
  const map=new T.CanvasTexture(tile)
  const contact=[parts.shoeL,parts.shoeR].map(foot=>{
    const o=new T.Mesh(new T.PlaneGeometry(.225,.41),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false}))
    o.rotation.order='YXZ';o.rotation.x=-Math.PI/2
    foot.parent.add(o)
    return ()=>{
      v.set(0,0,1).applyQuaternion(foot.quaternion)
      o.rotation.y=Math.atan2(v.x,v.z)
      o.position.set(foot.position.x+.052*v.x,.0025,foot.position.z+.052*v.z)
      const d=Math.max(0,foot.position.y-.081)
      o.material.opacity=.73/(1+19*d)
      o.scale.setScalar(1+1.4*d)
    }
  })
  function sample(clip,t,skipLinen=false){
    const tick=t*15,i=Math.floor(tick),a=tick-i
    for(const [k,frames] of Object.entries(clip)){
      if(skipLinen&&k==='linen')continue
      const o=parts[k],p=frames[i],n=frames[i+1]||p
      o.position.fromArray(p).lerp(v.fromArray(n),a)
      o.quaternion.fromArray(p,3).normalize().slerp(q.fromArray(n,3).normalize(),a)
      o.scale.fromArray(p,7).lerp(v.fromArray(n,7),a)
    }
  }
  let who=0,zone=0,tab=0,invitation=null,resting=false,paused=false,declined=false
  let active=null,carry=null,done=false,hi=0,nod=0,follow=false,note='',message='',dirty=true
  const queue=[],history=[]
  let sweep=null,poolJob=null
  function stopSweep(){
    if(sweep){sweep.cancel=true;system.stopSweep=true}
  }
  function stopPool(){
    if(poolJob){poolJob.cancel=true;el('yRecall').click()}
  }
  const muted=()=>alone.some(Boolean)||profiles.some(p=>p.mood>0)
  const alone=[false,false]
  const blocked=z=>profiles.some((p,i)=>!alone[i]&&p.zone===z&&p.mood===2)
  system.blockDelivery=blocked
  const permitted=j=>!resting&&!blocked(j.zone)&&(!alone[j.by]||j.pickup&&j.zone<2)&&profiles[j.by].mood!==2&&
    (j.zone<2||j.invited&&profiles[j.by].zone===j.zone&&!profiles.some((p,i)=>i!==j.by&&!alone[i]&&p.zone===j.zone))
  const label=j=>people[j.by]+' · '+(j.zone<2?zones[j.zone]:'受邀交接')+' · 茶车送'+j.kind
  function log(text){history.unshift(text);history.length=Math.min(8,history.length);dirty=true}
  function choose(n){
    tab=n
    for(let i=0;i<4;i++){at('view'+i).hidden=i!==n;mark('tab'+i,n===i)}
    el('drawer').scrollTop=0
  }
  function focus(name){follow=false;go(name)}
  function camera(){
    const z=active?.zone??zone
    focus(['客厅交接','南门内侧','主卧交接','汤浴交接'][z])
  }
  function bind(k,fn){at(k).onclick=()=>{dirty=true;note='';fn();refresh()}}
  const feedback=text=>{note=text;dirty=true}
  function end(reason){
    if(!active||active.result)return
    active.result=reason;active.paused=false;active.invited=false
    lounge.recall()
    if(!lounge.travel().robot)finish()
  }
  function finish(){
    log(label(active)+' · '+active.result)
    lounge.release();active=null
  }
  function invalidate(by,all=false){
    if(all||invitation?.by===by)invitation=null
    for(const j of [active,...queue])if(j&&j.zone>=2&&(all||j.by===by))j.invited=false
    reconcile()
  }
  function reconcile(){
    if(invitation&&blocked(invitation.zone))invitation=null
    if(active&&!active.result&&!permitted(active))end('已取消 · 不打扰')
    for(let i=queue.length-1;i>=0;i--)if(!permitted(queue[i]))log(label(queue.splice(i,1)[0])+' · 已取消')
    if(!active&&queue.length&&!paused&&lounge.dispatch(queue[0])){active=queue.shift();active.paused=false}
  }
  function request(kind,pickup=false){
    const j={by:who,kind,zone,pickup,invited:invitation?.zone===zone&&invitation.by===who,left:8,paused:false}
    if(resting)return feedback('知秋正在休息')
    if(!permitted(j))return feedback(zone>=2&&!j.invited?'请先由本人单次邀请':'这里暂不接单')
    if([active,...queue].some(a=>a&&a.by===who))return feedback('已有这一位的任务')
    invitation=null;queue.push(j);reconcile()
    if(!muted()&&!declined)message='好的。'
  }
  function cancel(reason='已取消'){
    invitation=null;paused=false;hi=nod=0;system.cancelEntry?.();stopSweep();stopPool()
    while(queue.length)log(label(queue.shift())+' · '+reason)
    end(reason)
    if(carry){carry.abort=true;carry.returning=carry.t<12.27;follow=false}
    note=reason;dirty=true
  }
  function rest(){resting=true;cancel('已召回');message=''}
  function setMood(value){
    if(alone[who])return feedback('请先结束自己的独处')
    profiles[who].mood=value
    if(value){message='';hi=0;nod=.001}
    if(value===2){
      invalidate(who)
      if(blocked(0)||sweep?.by===who)stopSweep()
      if(poolJob?.by===who)stopPool()
      if(carry?.by===who){carry.abort=true;carry.returning=carry.t<12.27}
    }
  }
  // No automatic prompts or cross-room lighting.
  el('zhiqiu').onclick=el('tab11').onclick=()=>{show(11);choose(0);focus('白龙知秋');refresh()}
  for(let i=0;i<4;i++){
    bind('tab'+i,()=>choose(i))
    bind('dest'+i,()=>{if(zone!==i)invitation=null;zone=i})
    bind('room'+i,()=>{if(profiles[who].zone!==i){profiles[who].zone=i;invalidate(who)}})
    if(i<3)bind('mood'+i,()=>setMood(i))
    if(i<2)for(const key of ['who','ask'])bind(key+i,()=>{who=i})
  }
  bind('normal',()=>setMood(0))
  bind('allow',()=>{
    if(invitation?.by===who&&invitation.zone===zone||active?.by===who&&active.invited)return invalidate(who)
    if(alone[who]||zone<2||profiles[who].zone!==zone||profiles.some((p,i)=>i!==who&&!alone[i]&&p.zone===zone)||blocked(zone)||resting)return feedback('仅可邀请到自己指定的私人区域')
    invitation={zone,by:who}
  })
  bind('revoke',()=>invalidate(who))
  bind('tea',()=>request('茶'));bind('water',()=>request('水'))
  bind('hi',()=>{
    focus('招招手')
    if(resting||carry)return
    if(muted())nod=.001
    else{nod=0;hi=.001;if(!declined)message='我在。'}
  })
  bind('pin',()=>focus('六瓣胸花'))
  bind('carry',()=>{
    if(resting||carry||(alone[who]||profiles[who].mood===2))return feedback('暂不接单')
    if(done)return feedback('先重摆一摞干浴巾')
    const reason=utility.reserve()
    if(reason)return feedback(reason)
    nod=0;hi=0;carry={t:0,by:who};follow=true;go('走向折衣台')
  })
  bind('again',()=>{if(!carry){done=false;focus('折衣台')}})
  bind('follow',()=>{follow=true;go(carry?phase(carry.t):'认识知秋')})
  bind('close',()=>focus((carry?.t??0)<9.7?'夹好两侧':'放上搁板'))
  for(const k of ['aisle','aisle2'])bind(k,()=>focus('过道让行'))
  bind('see',camera)
  for(const k of ['take','collect'])bind(k,()=>{
    if(active&&lounge.travel().cups&&permitted(active))end('已完成')
    else feedback('托盘还没到')
  })
  bind('no',()=>{declined=true;message='';cancel('已谢绝')})
  bind('cancel',()=>cancel())
  bind('recall',()=>{cancel('已召回');focus('认识知秋')})
  bind('rest',rest)
  bind('daily',()=>{paused=resting=declined=false;message='';reconcile()})
  bind('pause',()=>{paused=!paused;if(active&&!active.result)active.paused=paused})
  bind('log',()=>choose(3))
  bind('clean',()=>{
    const m=lounge.travel()
    if(system.entryJob||resting||blocked(0)||(alone[who]||profiles[who].mood===2)||active||m.pending||m.clean||m.robot||m.aim||sweep)return feedback('暂缓清扫')
    sweep={by:who};system.assignedSweep=true
    el('denClean').click()
  })
  for(const [id,k] of [['safe','Clear'],['pool','Clean'],['back','Recall']])bind(id,()=>{
    if(resting&&id!=='back')return feedback('请使用庭院手动操作')
    const before=outside.pool()
    if(id==='pool'&&(alone[who]||profiles[who].mood===2))return feedback('暂缓清洁')
    el('y'+k).click()
    if(id==='pool'&&!before.run&&outside.pool().run){poolJob={by:who};system.assignedPool=true}
    if(id==='back'&&poolJob)poolJob.cancel=true
  })
  function status(){
    const m=lounge.travel()
    if(!active)return ''
    return active.result?'收杯返航':m.cups?'待取 · '+Math.ceil(active.left)+' 秒':paused?'已暂停':m.yielding||m.parking<.94?'等扫地机让行':'途中'
  }
  function task(){
    if(!carry)return ''
    const t=carry.t
    return carry.abort?'退回安全位置':paused?'已暂停':!utility.ready()?'等待开柜或清晨':t<6.3?'前往折衣台':t<8.5?'夹好两侧':t<12.3?'转身归柜':t<13.62?'放上搁板':'回到门边'
  }
  function refresh(){
    const p=profiles[who],pool=outside.pool(),m=lounge.travel()
    for(const [k,val,n] of [['dest',zone,4],['room',p.zone,4],['mood',p.mood,3],['ask',who,2],['who',who,2]])for(let i=0;i<n;i++)mark(k+i,val===i)
    const granted=invitation?.by===who&&invitation.zone===zone||active?.by===who&&active.invited&&active.zone===zone
    mark('allow',granted);mark('safe',pool.confirmed);mark('rest',resting)
    put('allow',granted?'撤回邀请':'仅邀这次')
    put('permit',zone<2?'公共交接点':granted?'仅此一单':'默认不进入')
    put('pause',paused?'继续':'暂停')
    put('face',carry?task():resting?'休息':muted()?'静音':hi?'招手':'待命')
    put('line',muted()||resting||declined?'':message||'需要我的时候，叫我一声就好。')
    at('progress').value=carry?.t??(done?21:0)
    const rows=queue.map(j=>label(j)+' · 等茶车回柜')
    if(active)rows.unshift(label(active)+' · '+status())
    if(carry)rows.unshift(people[carry.by]+' · 净衣柜 · 知秋 · '+task())
    if(system.entryJob)rows.push(system.entryJob)
    if(m.pending||m.clean)rows.push((sweep?people[sweep.by]:'手动')+' · 扫地机 · 客厅 · '+(sweep?.cancel?'正在归位':m.yielding?'让行，等收杯':paused&&sweep?'已暂停':m.pending?'等通道清空':'清扫中'))
    if(pool.run)rows.push((poolJob?people[poolJob.by]:'手动')+' · 清池机 · 泳池 · '+(pool.returning?'回收中':paused&&poolJob?'已暂停':'清洁中'))
    put('count',rows.length+' 项'+(paused?' · 已暂停派单':''))
    put('board',[...rows,note||(!rows.length&&(history[0]||'暂无任务。'))].filter(Boolean).join('\n'))
    put('past',history.join('\n'));at('past').style.whiteSpace='pre-line'
    put('poolState',pool.run?'清池机在池内':!pool.ready?'需开盖、上岸并结束观星':pool.confirmed?'已确认无人':'先确认池内无人')
  }
  function update(dt){
    let change=dirty;dirty=false
    const m=lounge.travel()
    if(sweep&&blocked(0))stopSweep()
    if(sweep&&!m.clean&&!m.pending){
      log(people[sweep.by]+' · 扫地机 · 客厅 · '+(sweep.cancel?'已取消':'已完成'))
      sweep=null;system.assignedSweep=system.stopSweep=false
    }
    if(poolJob&&!outside.pool().run){
      log(people[poolJob.by]+' · 清池机 · 泳池 · '+(poolJob.cancel?'已召回':'已完成'))
      poolJob=null;system.assignedPool=false
    }
    system.holdSweep=!!sweep&&paused
    system.holdPool=!!poolJob&&paused
    reconcile()
    if(active){
      change=true
      if(active.result){if(!m.robot)finish()}
      else if(!lounge.travel().aim)end('已召回')
      else if(m.cups){
        active.left-=dt
        if(active.left<=0)end('无人取杯 · 已返回')
      }else active.paused=paused
    }
    if(carry){
      const before=phase(carry.t)
      if(carry.abort||!paused&&utility.ready())carry.t=Math.max(0,Math.min(21,carry.t+(carry.returning?-dt:dt)))
      sample(tracks.carry,carry.t);change=true
      if(follow&&phase(carry.t)!==before){
        if(current().label===before)go(phase(carry.t))
        else follow=false
      }
      if(carry.t===21||carry.returning&&!carry.t){
        done=carry.t===21
        log(people[carry.by]+' · 知秋 · 净衣柜 · '+(carry.abort?'已召回':'已完成'))
        carry=null;utility.release()
      }
    }else{

      if(hi){hi+=dt;if(hi>=3)hi=0;change=true}
      sample(tracks.hello,hi,true)
      sampleLinen(done)
      if(nod&&!hi){
        nod=Math.min(3,nod+dt)
        sample(tracks.bow,nod,true)
        if(nod>=3)nod=0
        change=true
      }
    }
    for(const shadow of contact)shadow()
    parts.linen.visible=!utility.usingTable()
    if(change||dirty||m.clean||m.pending||outside.pool().run||tab===3)refresh()
    return change
  }

  function sampleLinen(stored){
    const p=tracks.carry.linen.at(stored?-1:0)
    parts.linen.position.fromArray(p);parts.linen.quaternion.fromArray(p,3)
  }
  window.readZhiqiu=()=>({who:people[who],preference:moods[profiles[who].mood],zone:zones[zone],resting,paused,declined,
    active:active&&{...active,status:status()},queue:queue.map(label),history:[...history],carry:carry&&{...carry,phase:task()},
    done,invited:invitation?.by===who,travel:lounge.travel(),pool:outside.pool(),note})
  choose(0);refresh()
  return {update,rest,muted,
    quietFor:i=>alone[i],
    isPrivate:()=>alone.some(Boolean)||profiles.some(p=>p.mood===2),
    privacy(i,value){
      alone[i]=value
      if(value){
        invalidate(i);message='';hi=0
        if(carry?.by===i){carry.abort=true;carry.returning=carry.t<12.27}
        if(sweep?.by===i)stopSweep()
        if(poolJob?.by===i)stopPool()
      }else reconcile()
      dirty=true;refresh()
    },
    pickup(i,dest){
      if(resting||declined||paused||active?.by===i||queue.some(j=>j.by===i))return false
      who=i;zone=dest;invitation=null
      request('水',true);refresh()
      return active?.by===i&&!active.result||queue.some(j=>j.by===i)
    },
    ready:()=>!resting&&!declined&&!paused,
available:()=>!resting&&!declined&&!paused&&!blocked(0)&&!system.dock,log,changed:()=>{dirty=true}}
}

