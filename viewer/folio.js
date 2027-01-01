import * as T from 'three'
import assets from '../works/004-our-courtyard/source/assets/records.js'
export const titles=['下雨的午后','一扇朝西的窗','光的颜色','把雨留下来','两人小冒险','沿溪而行','慢一点的早餐','我们的家']
export const categories=['文学','建筑','艺术','科技','游戏','旅行','生活','私藏']
const fragments=[
 ['雨点碰到第一片叶子时，屋里还亮着。','那天你说，只坐五分钟。','后来茶凉了，灯亮了两次。','黄昏把书里的影子拉到另一页。','我伸手调暗唱片机，你却把窗推开。','我们谁也没有看完那一章。'],
 ['先在纸上画出两个人的视线。','坐着看得见树，躺下还能看见天空。','屋檐伸出去，雨被留在门外。','树影替房间画出会走动的边界。','贴着地面的轨道把椅子并起来。','家也可以从一把椅子开始设计。'],
 ['青绿留给树，琥珀留给木头。','画面的空白里，还有没落下来的雨。','先用灰蓝画远山。','再将近处的枫叶点成朱红。','用最浅的一层金色勾勒叶脉。','最后别忘了在窗边留一盏灯。'],
 ['玻璃上两颗小水珠相遇。','合在一起的水珠慢慢往下滑。','在灯下辨认雨的轨迹。','近处的雨清晰，远处的雨连成雾。','推开门，再闭上眼。','只凭声音，也能听见空间变了。'],
 ['各选一扇窗，五分钟后交换座位。','一人找出三件属于对方的东西。','轮流用书脊上的字编一个故事。','每人只能往下接一句。','把喜欢的那一句写在便签上。','藏进下一个人会打开的抽屉。'],
 ['从西面的木廊出发。','过桥以前，听听石缝里的溪水。','到红枫下数一数桥上的灯。','拐过弯，短短一条石径。','长椅朝着家，坐下看窗里的灯。','回程只有十几步，天却黑了。'],
 ['先温杯，别急着磨豆。','把两片面包烤到边缘微微上色。','第一杯留给先醒来的人。','第二杯加热牛奶，拉出很小的心。','把面包、果酱和两只杯子摆好。','桌子推到床边，早晨才算开始。']]
export function folio(scene,tag,save){
  const group=new T.Group();scene.add(group)
  const sheet=()=>{const m=new T.Mesh(new T.PlaneGeometry(.26,.342,32,1),new T.MeshBasicMaterial({side:T.DoubleSide}));group.add(m);return m}
  const left=sheet(),right=sheet(),leaf=sheet()
  left.position.x=-.13;right.position.x=.13
  const atlas=new Image();atlas.src='data:image/jpeg;base64,'+assets.folio
  const map=new Map()
  let id=7,page=0,from=0,turn=1,dir=1,ready=false
  function print(p){
    const key=id+'-'+p
    if(map.has(key))return map.get(key)
    const canvas=document.createElement('canvas');canvas.width=512;canvas.height=640
    const g=canvas.getContext('2d'),j=p>>1
    if(id===7&&atlas.naturalWidth)g.drawImage(atlas,j%2*1024+(p%2)*512,Math.floor(j/2)*640,512,640,0,0,512,640)
    else{
      g.fillStyle='#ffefd5';g.fillRect(0,0,512,640)
      g.strokeStyle='#b89c71';g.strokeRect(24,24,464,592)
      const line=(s,x,y,n,c)=>{g.font='bold '+n+'px "Microsoft YaHei",sans-serif';g.fillStyle=c;g.fillText(s,x,y)}
      line('西 窗 书 房    /    '+categories[id],56,77,18,'#945422')
      line(titles[id],52,148,42,'#18493f')
      const s=fragments[id]?.[p]||''
      for(let j=0;j<s.length;j+=13)line(s.slice(j,j+13),56,219+Math.floor(j/13)*45,28,'#4e3729')
      g.fillStyle='#e3b063';g.beginPath();g.arc(260+89*Math.sin(p+id),384,52,0,Math.PI*2);g.fill()
      for(let j=0;j<3;j++){
        g.fillStyle=['#ba794c','#54715d','#20453e'][j];g.beginPath();g.moveTo(55,516)
        for(let k=55;k<458;k++)g.lineTo(k,425+j*30+24*Math.cos(k*.019+j*2+p+id))
        g.lineTo(457,518);g.fill()
      }
      line('0'+(p+1),238,574,18,'#945422')
    }
    const texture=new T.CanvasTexture(canvas);texture.colorSpace=T.SRGBColorSpace;texture.anisotropy=4;map.set(key,texture)
    if(map.size>24){const old=map.keys().next().value;map.get(old).dispose();map.delete(old)}
    return texture
  }
  function draw(o,p){o.material.map=print(p);o.material.needsUpdate=true}
  const display=()=>{draw(left,2*Math.min(from,page));draw(right,2*Math.max(from,page)+1)}
  atlas.onload=()=>{map.clear();display();ready=true}
  function select(i,j){id=i;page=from=Math.max(0,Math.min(i===7?7:2,j));turn=1;display()}
  function flip(d){
    const next=page+d
    if(turn<1||next<0||next>(id===7?7:2))return false
    from=page;page=next;turn=0;dir=d;display();save(id,page)
    return true
  }
  function update(dt,book,tilt){
    group.visible=book.visible&&book.scale.x>.4
    if(!group.visible)return
    if(!ready&&atlas.naturalWidth){ready=true;map.clear();display()}
    const c=Math.cos(tilt),s=Math.sin(tilt)
    group.position.copy(book.position);group.position.x+=.015*s;group.position.y+=.015*c
    group.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(new T.Vector3(0,0,-1),new T.Vector3(-c,s,0),new T.Vector3(s,c,0)))
    group.scale.setScalar(book.scale.x)
    turn=Math.min(1,turn+dt*1.29)
    leaf.visible=turn<1
    if(turn<1){
      const f=dir===1?turn:1-turn,q=f*f*(3-2*f)
      leaf.material.map=print(q<.5?2*Math.min(from,page)+1:2*Math.max(from,page))
      leaf.material.needsUpdate=true;leaf.material.color.setScalar(1-.19*Math.sin(q*Math.PI))
      const {position:v,uv}=leaf.geometry.attributes
      for(let i=0;i<v.count;i++){
        const u=i%33/32,a=q*Math.PI+.31*Math.sin(q*Math.PI)*(1-u)
        v.setX(i,u*.26*Math.cos(a));v.setZ(i,.0025+u*.26*Math.sin(a));uv.setX(i,q>.5?1-u:u)
      }
      v.needsUpdate=uv.needsUpdate=true
      left.material.color.setScalar(1-.13*Math.sin(q*Math.PI));right.material.color.copy(left.material.color)
    }else if(from!==page){from=page;display();left.material.color.setScalar(1);right.material.color.setScalar(1)}
  }
  return {select,flip,update,get page(){return page},get id(){return id}}
}
