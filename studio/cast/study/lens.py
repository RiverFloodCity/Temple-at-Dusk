"""A wet cap at the surface supplied in the original eye. No replacement
iris or sclera. Use only incoming rays for the polished reflections."""
from lib.finish import Graph
from math import cos,radians
lenses={
 'S06':{'Issa':((19.53,83.34,3.587),6.91,103.),
        'Eran':((12.326,89.542,4.04),5.17,87.),
        'Oren':((10.325,84.05,2.768),6.39,108.)},
 'S20':{'Vela':((1.854,.345,2.548),5.998,117.),
        'Eran':((-1.772,.485,1.963),5.472,106.)},
 'S21':{'Vela':((1.854,.345,2.548),5.998,117.),
        'Eran':((-1.772,.485,1.963),5.472,106.)}
}
def reflect(g,s,name,p,integral=1.,normal=None):
 k=s.name[:3]
 if k not in lenses or name not in lenses[k]:return
 pole,angle,power=lenses[k][name]
 geom=g.node('NewGeometry','Eye   /   surface')
 if normal is None:normal=geom.outputs['Normal']
 pos=geom.outputs['Position']
 incidence=g.vec('MULTIPLY',geom.outputs['Incoming'],(-1.,)*3)
 out=g.vec('REFLECT',incidence,normal)
 ray=g.vec('NORMALIZE',g.vec('SUBTRACT',pole,pos))
 u=g.dot(out,ray)
 halo=g.map(u,cos(radians(angle*1.47)),cos(radians(angle*.69)),.0,.136)
 flux=g.map(u,cos(radians(angle)),cos(radians(angle*.316)),.0,.864)
 visible=g.node('LightPath').outputs['Is Camera Ray']
 g.set(p,'Emission Strength',g.mul(visible,g.add(halo,flux),power*integral))
 g.set(p,'Emission Color',(.78,.895,1.,1.))
def basic(m):
 return next(p for p in m.node_tree.nodes if p.type=='BSDF_PRINCIPLED')
def eye(m,s,refract):
 g=Graph(m.node_tree,False)
 p=basic(m)
 for k,val in [('Base Color',(1.,1.,1.)),('Metallic',1.),('Roughness',.134),('Alpha',1.)]:g.set(p,k,val)
 reflect(g,s,'Issa',p,.66)
 surf=g.node('Fresnel','Eye   /   tear film')
 g.set(surf,'IOR',1.35)
 other=g.node('BsdfTransparent')
 if refract:
  clear=g.node('BsdfRefraction')
  g.set(clear,'Roughness',.031);g.set(clear,'IOR',1.318)
 else:clear=other
 active=g.node('LightPath').outputs['Is Camera Ray']
 bsdf=g.wire(g.node('MixShader'),surf,clear,p)
 mix=g.wire(g.node('MixShader'),active,other,bsdf)
 out=next(n for n in g.ns if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
 g.set(out,'Surface',mix);g.arrange(out)
def blue(s,ob,setting):
 seen=set()
 for i in (6,9):
  m=ob[i].active_material
  if m not in seen:eye(m,s,'glass' in setting);seen.add(m)
 for i in (4,7):
  p=basic(ob[i].active_material)
  p.inputs['Base Color'].default_value=(.584,.567,.544,1.)
  p.inputs['Roughness'].default_value=.531
 for i in (5,8):
  p=basic(ob[i].active_material);p.inputs['Roughness'].default_value=.565
 p=basic(ob[10].active_material);p.inputs['Roughness'].default_value=.475
 p=basic(ob[2].active_material);p.inputs['Roughness'].default_value=.649

