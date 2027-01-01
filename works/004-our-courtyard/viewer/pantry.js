import {el} from './console.js'

const ease=x=>x*x*(3-2*x)
const slide=(a,b,step)=>a+Math.sign(b-a)*Math.min(step,Math.abs(b-a))
// All positions are local to this page. Inventory reads return new objects.
export function pantry({items,go,say,button,row,bind,panel,cold,open,tomato}){
  const find=(key,seat)=>items.find(a=>a.key===key&&(!seat||a.seat===seat))
  const goods=[
    {id:'OATS',name:'燕麦',zone:'粮篮',cam:'食品储藏室',place:'basket',y:.146},
    {id:'DAIRY',name:'鲜奶',zone:'冷藏',cam:'上层冷藏',place:'cold',y:.146},
    {id:'GELATO',name:'冰淇淋',zone:'冷冻',cam:'下层冷冻',place:'lower',y:.086}
  ]
  const motor={entry:0,fresh:0,upper:0,lower:0,store:0,basket:0}
  const goal={...motor}
  let bag=0,loaded=false,dirty=true
  const state=g=>g.at==='shelf'?g.zone:g.at==='bag'?'袋中':'台上'
  window.readPantry=()=>[...goods.map(g=>({id:g.id,name:g.name,zone:g.zone,location:state(g),quantity:1,available:g.at==='shelf'})),
    {id:'TOMATO',name:'番茄',zone:'果蔬',location:tomato(),quantity:tomato()==='果蔬'?2:0,available:tomato()==='果蔬'}]
  panel.insertAdjacentHTML('afterbegin',
    '<h3>买菜回家<span id="bagState"></span></h3>'+
    row(button('arrival','北门'),button('dropBag','放下购物袋'),button('shelve','分区入柜'),button('putBack','全部收回'))+
    row(...goods.map(g=>button('take'+g.id,g.name)))+
    '<h3>分层冰箱<span>点亮的抽屉可再点收回</span></h3>'+
    row(button('upperCold','双门冷藏'),button('fresh','鲜食屉'),button('upper','牛排海鲜'),button('lower','冰淇淋屉'))+
    row(button('store','储藏移门'),button('basket','抽拉粮篮'),button('waterBar','冰水吧'),button('bagView','落袋台'))+
    '<p id="inventory"></p>')
  function refresh(){
    dirty=true
    const left=goods.filter(g=>g.at==='bag').length
    el('bagState').textContent=left?'还剩 '+left+' 件':loaded?'袋子空了':'北门进来，右转'
    el('shelve').disabled=!left
    el('dropBag').disabled=loaded
    for(const g of goods){
      const b=el('take'+g.id)
      b.textContent=({bag:'存',shelf:'取',bench:'放回'})[g.at]+g.name
      b.setAttribute('aria-pressed',g.at==='bench')
    }
    for(const k of Object.keys(goal))el(k==='entry'?'arrival':k).setAttribute('aria-pressed',!!goal[k])
    el('inventory').textContent=goods.map(g=>g.name+' · '+state(g)).join('　')+'　番茄 × 2 · '+tomato()
  }
  function reset(){
    loaded=false;bag=0
    for(const k in goal)goal[k]=motor[k]=0
    for(const g of goods)g.at='shelf'
    refresh()
  }
  function set(k,v){
    goal[k]=+v
    if(v&&k==='basket')goal.store=1
    if(!v&&k==='store')goal.basket=0
    if(v&&k==='upper')goal.lower=0
    if(v&&k==='lower')goal.upper=0
    refresh()
  }
  function home(g){
    if(g.place==='cold'){if(!open(true))return false}
    else set(g.place,true)
    g.at='shelf'
    return true
  }
  function transfer(g){
    if(g.at==='shelf'){
      g.at='bench';go('落袋台')
    }else if(home(g))go(g.cam)
    refresh()
  }
  bind('arrival',()=>{set('entry',!goal.entry);go('北门回家')})
  bind('dropBag',()=>{
    loaded=true
    for(const g of goods)g.at='bag'
    set('entry',0);go('落袋台')
  })
  bind('shelve',()=>{
    if(goods[1].at==='bag'&&!open(true))return
    for(const g of goods)if(g.at==='bag')home(g)
    go('厨房冰箱');refresh();say('燕麦放进粮篮，鲜奶冷藏，冰淇淋在最下层')
  })
  bind('putBack',()=>{
    for(const g of goods)g.at='shelf'
    loaded=false
    for(const k in goal)goal[k]=0
    open(false);go('大厨房');refresh()
  })
  for(const g of goods)bind('take'+g.id,()=>transfer(g))
  for(const [k,cam] of Object.entries({fresh:'果蔬与鲜食',upper:'下层冷冻',lower:'下层冷冻',store:'储藏移门',basket:'食品储藏室'})){
    bind(k,()=>{set(k,!goal[k]);go(cam)})
  }
  bind('waterBar',()=>go('冰水吧'));bind('bagView',()=>go('落袋台'))
  bind('upperCold',()=>{if(open(!cold()))go('上层冷藏')})
  reset()
  let last=''
  function update(dt){
    const signature=[...Object.values(motor),bag,cold(),tomato()].join('/')
    if(!dirty&&last===signature)return false
    last=signature;dirty=false
    for(const k in motor){
      let target=goal[k]
      if(k==='basket'&&motor.store<1)target=0
      if(k==='store'&&motor.basket>0)target=1
      if(k==='lower'&&motor.upper>0||k==='upper'&&motor.lower>0)target=0
      motor[k]=slide(motor[k],target,dt*1.13)
    }
    const move=(k,s,d)=>{const a=find(k,s);a.o.position.z=a.p.z+d}
    for(const [i,d] of [1.61,.81].entries()){const a=find('ENTRY',String(i));a.o.position.x=a.p.x+d*ease(motor.entry)}
    move('FRESH',null,.59*ease(motor.fresh))
    move('DEEP','A',.59*ease(motor.upper))
    move('DEEP','B',.59*ease(motor.lower))
    move('BASKET',null,.39*ease(motor.basket))
    for(let i=0;i<3;i++){
      const a=find('STORE',String(i))
      a.o.position.x=a.p.x+(1.16-.38*i)*ease(motor.store)
    }
    bag=slide(bag,+loaded,dt*1.55)
    const tote=find('BAG')
    tote.o.visible=bag>0
    tote.o.position.y=tote.p.y+.34*(1-ease(bag))
    goods.forEach((g,i)=>{
      const {o,p}=find(g.id)
      o.visible=g.at!=='bag'||bag>0
      o.position.copy(p)
      if(g.at==='bag')o.position.set(-.792-[-.77,-.64,-.708][i],1.026+g.y+.34*(1-ease(bag)),[9.367,9.363,9.196][i]-21.077)
      else if(g.at==='bench')o.position.set(-.792-[-.792,-.598,-.701][i],.892+g.y,[8.968,8.966,8.763][i]-21.077)
      else if(g.place!=='cold')o.position.z+=(i===0?.39:.59)*ease(motor[g.place])
    })
    el('upperCold').setAttribute('aria-pressed',cold())
    refresh();dirty=false
    return true
  }
  function click(k,s){
    const id={ENTRY:'arrival',BAG:'bagView',FRESH:'fresh',DEEP:s==='A'?'upper':'lower',STORE:'store',BASKET:'basket',OATS:'takeOATS',DAIRY:'takeDAIRY',GELATO:'takeGELATO'}[k]
    if(id){el(id).click();return true}
    return false
  }
  return {click,update,reset,freezer:v=>set('upper',v),get pull(){return ease(motor.upper)}}
}
