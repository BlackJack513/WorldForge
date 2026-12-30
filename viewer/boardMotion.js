import * as T from 'three'

// Cache a view of the *current* reliefs once. During wide orbits the actual
// lacquer bodies still render, with the miniature faces projected on top.
export function boardMotion(renderer,scene,model){
  const shells=[],ornaments=[]
  model.updateMatrixWorld(true)
  model.traverse(o=>{
    if(!o.isMesh) return
    if(o.name.startsWith('漆胎')) shells.push(o)
    else {
      const box=new T.Box3().setFromObject(o)
      if(box.max.y>.08) ornaments.push(o)
    }
  })
  if(!shells.length) return
  const extent=10
  const top=new T.OrthographicCamera(-extent,extent,extent,-extent,.1,40)
  top.position.set(0,24,0)
  top.up.set(0,0,-1)
  top.lookAt(0,0,0)
  const atlas=new T.WebGLRenderTarget(2048,2048,{
    colorSpace:T.SRGBColorSpace,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter
  })
  renderer.setRenderTarget(atlas)
  renderer.render(scene,top)
  renderer.setRenderTarget(null)
  const material=new T.MeshBasicMaterial({map:atlas.texture})
  const faces=new T.Group()
  for(const shell of shells){
    const center=shell.getWorldPosition(new T.Vector3())
    const disc=new T.CircleGeometry(.77,64).rotateX(-Math.PI/2)
    const {position,uv}=disc.attributes
    for(let i=0;i<position.count;i++){
      uv.setXY(i,.5+(center.x+position.getX(i))/(2*extent),
                 .5-(center.z+position.getZ(i))/(2*extent))
    }
    const face=new T.Mesh(disc,material)
    face.position.copy(center)
    face.position.y+=.49
    faces.add(face)
  }
  scene.add(faces)
  faces.visible=false
  return moving=>{
    if(moving===faces.visible)return
    faces.visible=moving
    for(const o of ornaments)o.visible=!moving
  }
}
