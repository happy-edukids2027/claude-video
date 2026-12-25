"""Asas bersama semua set (bpy 5.3 + Cycles).
   python set_<nama>.py OUT_DIR [--spp 40] [--skala 1] [--hanya penuh,...]   -> plat foto + kedalaman + topeng"""
import bpy, bmesh, math, random, sys, os, time, argparse, json
from mathutils import Vector, noise
A=argparse.ArgumentParser(); A.add_argument('out'); A.add_argument('--spp',type=int,default=40); A.add_argument('--skala',type=float,default=1.0); A.add_argument('--hanya',default=''); A.add_argument('--dekat',action='store_true'); a=A.parse_args()
HERE=os.path.dirname(os.path.abspath(__file__)); 
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; COL=S.collection
random.seed(7)
def lin(h):
    h=h.lstrip('#'); return tuple(((v/255+.055)/1.055)**2.4 if v>10 else v/255/12.92 for v in (int(h[i:i+2],16) for i in (0,2,4)))+(1,)
def mat(name,hexw,rough=.5,metal=0,sheen=0,coat=0,trans=0,sss=0,bump=None,var=None,img=None,imgscale=None):
    """bump=(skala,kuat,jarak) hingar; var=(skala,hex2,jumlah) tompok warna"""
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    I=b.inputs; I['Base Color'].default_value=lin(hexw); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Sheen Weight'].default_value=sheen; I['Coat Weight'].default_value=coat; I['Transmission Weight'].default_value=trans
    if sss and False: I['Subsurface Weight'].default_value=sss; I['Subsurface Scale'].default_value=.01
    tc=N.new('ShaderNodeTexCoord')
    if img:
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(HERE+'/tex/'+img); L.new(tc.outputs['UV'],t.inputs['Vector']); L.new(t.outputs['Color'],I['Base Color'])
        if imgscale:
            mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(imgscale,)*3; L.new(tc.outputs['UV'],mp.inputs[0]); L.new(mp.outputs[0],t.inputs['Vector'])
    if var:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=var[0]; n.inputs['Detail'].default_value=4; L.new(tc.outputs['Object'],n.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.45; r.color_ramp.elements[1].position=.7
        r.color_ramp.elements[0].color=lin(hexw); c2=lin(var[1]); c1=lin(hexw); r.color_ramp.elements[1].color=tuple(c1[i]+(c2[i]-c1[i])*var[2] for i in range(3))+(1,)
        L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],I['Base Color'])
    if bump:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bump[0]; n.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],n.inputs['Vector'])
        bb=N.new('ShaderNodeBump'); bb.inputs['Strength'].default_value=bump[1]; bb.inputs['Distance'].default_value=bump[2]
        L.new(n.outputs[0],bb.inputs['Height']); L.new(bb.outputs[0],I['Normal'])
    m['b']=b.name; return m
def ob(name,me,m=None,parent=None,smooth=True):
    o=bpy.data.objects.new(name,me); COL.objects.link(o)
    if m: me.materials.append(m)
    if smooth and hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if parent: o.parent=parent
    return o
def mesh(name,v,f,**k):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); return ob(name,me,**k)
def box(name,loc,size,m,bev=.004,rot=(0,0,0),parent=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    uv=bm.loops.layers.uv.new()
    for f in bm.faces:
        n=f.normal; 
        for l in f.loops:
            c=l.vert.co
            if abs(n.y)>.5: l[uv].uv=(c.x/size[0]*(1 if n.y<0 else -1)+.5,c.z/size[2]+.5)
            elif abs(n.x)>.5: l[uv].uv=(.02,.5)
            else: l[uv].uv=(.02,.02)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=ob(name,me,m,parent); o.location=loc; o.rotation_euler=rot
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def tube(name,pts,r,m,parent=None,cyc=False,res=6,kind='POLY',bez=False):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    if bez:
        s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u=3; s.use_endpoint_u=not cyc; s.resolution_u=10
    else: s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyc; o=bpy.data.objects.new(name,c); COL.objects.link(o); c.materials.append(m)
    if parent: o.parent=parent
    return o
def empty(name,loc=(0,0,0)):
    o=bpy.data.objects.new(name,None); COL.objects.link(o); o.location=loc; return o
def subs(o,l=1): m=o.modifiers.new('s','SUBSURF'); m.levels=l; m.render_levels=l
def solid(o,t): m=o.modifiers.new('t','SOLIDIFY'); m.thickness=t; m.offset=0
# ------------------------------------------------------------------ bahan
M=dict(
 dindingA=mat('dA','#efe6d0',.75,bump=(9,.12,.02),var=(1.6,'#c9bb98',.55)), dindingB=mat('dB','#8fb7a6',.45,bump=(9,.1,.02),var=(2.2,'#6d9384',.6)),
 besi=mat('besi','#5f7f95',.33,metal=.0,coat=.35,bump=(60,.05,.002),var=(14,'#3f5260',.5)), kunci=mat('kunci','#a9b2ae',.38,metal=.25,coat=.2,bump=(25,.05,.003),var=(5,'#87918d',.6)),
 tilam=mat('tilam','#ffffff',.85,sheen=.3,img='cadar.png',imgscale=3), bantal=mat('bantal','#f3efe6',.9,sheen=.4,bump=(18,.25,.01)),
 tali=mat('tali','#e6dfcf',.8,bump=(400,.6,.002)), putih=mat('putih','#f2f2ee',.55,sss=.1), biruSel=mat('biruSel','#1f6fd0',.42,sss=.1),
 tuala=mat('tuala','#e8743b',.95,sheen=.8,bump=(420,.9,.004)), tualaJ=mat('tualaJ','#fbe9cf',.95,sheen=.8,bump=(420,.9,.004)),
 baldi=mat('baldi','#e0342f',.28,sss=.15,coat=.2,bump=(30,.03,.003)), wayar=mat('wayar','#c9ccce',.25,metal=1),
 hanger=mat('hanger','#22b5a3',.25,sss=.1,coat=.2), hanger2=mat('hanger2','#f4c430',.25,sss=.1,coat=.2),
 anak=mat('anak','#c46a86',.85,sheen=.7,bump=(300,.4,.002)), stokin=mat('stokin','#f1f1ee',.92,sheen=.6,bump=(350,.5,.002)), stokinB=mat('stokinB','#26324d',.92,sheen=.5,bump=(350,.5,.002)),
 seluar=mat('seluar','#2f66b3',.88,sheen=.5,bump=(300,.35,.002)), getah=mat('getah','#f5f5f0',.8,sheen=.3,bump=(300,.4,.002)),
 sabun=mat('sabun','#ffffff',.3,coat=.3,img='sabun.png'), penyepit=mat('pny','#d8a35d',.6,bump=(80,.3,.002)), kayu=mat('kayu','#8a5a35',.45,bump=(30,.15,.003)), kaca=mat('kaca','#e8f4f2',.12,trans=.9))
# corak titik pada seluar (lucu, sopan)
m=M['seluar']; N=m.node_tree.nodes; L=m.node_tree.links; b=N[m['b']]
tc=N.new('ShaderNodeTexCoord'); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=24; v.inputs['Randomness'].default_value=.25
r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; r.color_ramp.elements[0].color=lin('#ffd34d'); r.color_ramp.elements[1].color=lin('#2f66b3'); r.color_ramp.elements[1].position=.27
v.voronoi_dimensions='2D'; v.inputs['Randomness'].default_value=.12; sx=N.new('ShaderNodeSeparateXYZ'); cx_=N.new('ShaderNodeCombineXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); L.new(sx.outputs[0],cx_.inputs[0]); L.new(sx.outputs[2],cx_.inputs[1]); L.new(cx_.outputs[0],v.inputs['Vector']); L.new(v.outputs['Distance'],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
M['simen']=mat('simen','#a9a498',.7,bump=(38,.5,.006),var=(1.3,'#6f6b62',.8)); M['paip']=mat('paip','#9aa3a6',.38,metal=.7,bump=(50,.1,.002),var=(9,'#7a4a2c',.75))
M['rumput']=mat('rumput','#5d8a34',.6,var=(1.1,'#8fa347',.7)); M['tanah']=mat('tanah','#6b5a3e',.95,bump=(20,.8,.03)); M['daun']=mat('daun','#3f6b2a',.55); M['pintu']=mat('pintu','#7a4b2b',.45); M['gelapT']=mat('gelapT','#2c3a3c',.15,coat=.3)
# lantai jubin
m=mat('lantai','#d8d2c4',.22,coat=.1); N=m.node_tree.nodes; L=m.node_tree.links; b=N[m['b']]
tc=N.new('ShaderNodeTexCoord'); br=N.new('ShaderNodeTexBrick'); br.offset=0; I=br.inputs
I['Scale'].default_value=1; I['Brick Width'].default_value=.3; I['Row Height'].default_value=.3; I['Mortar Size'].default_value=.0028; I['Mortar Smooth'].default_value=.3
I['Color1'].default_value=lin('#d9d0bd'); I['Color2'].default_value=lin('#cdc3ae'); I['Mortar'].default_value=lin('#6f675a')
L.new(tc.outputs['Object'],br.inputs['Vector'])
n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=260; n.inputs['Detail'].default_value=3; L.new(tc.outputs['Object'],n.inputs['Vector'])
r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.44; r.color_ramp.elements[0].color=(.5,.45,.38,1); r.color_ramp.elements[1].color=(1,1,1,1); L.new(n.outputs[0],r.inputs[0])
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.8; L.new(br.outputs['Color'],mx.inputs[6]); L.new(r.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=5; n2.inputs['Detail'].default_value=4; L.new(tc.outputs['Object'],n2.inputs['Vector'])
mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.12; mr.inputs[4].default_value=.45; L.new(n2.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],b.inputs['Roughness'])
bu=N.new('ShaderNodeBump'); bu.invert=True; bu.inputs['Distance'].default_value=.002; bu.inputs['Strength'].default_value=.6; L.new(br.outputs['Fac'],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal'])
M['lantai']=m
IT={}
# --- selipar jepun
def selipar(x,y,rot,side,e,m=None):
    m=m or M['biruSel']
    s=empty('sl',(x,y,0)); s.parent=e; s.rotation_euler=(0,0,rot)
    n=64; out=[]
    for i in range(n):
        q=2*math.pi*i/n; yy=.135*math.sin(q); u=(yy+.135)/.27; w=.034+.018*sstep(.3,.8,u)-.004*math.sin(u*math.pi*1.2)
        c=math.cos(q); out.append((math.copysign(abs(c)**.8,c)*w+side*.006*math.sin(u*math.pi),yy))
    def lapis(z0,z1,m,sc,b):
        bm=bmesh.new(); vs=[bm.verts.new((px*sc,py*sc,z0)) for px,py in out]; f=bm.faces.new(vs); r_=bmesh.ops.extrude_face_region(bm,geom=[f])
        for g in r_['geom']:
            if isinstance(g,bmesh.types.BMVert): g.co.z=z1
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('l'); bm.to_mesh(me); bm.free(); o=ob('l',me,m,s,False); mb=o.modifiers.new('b','BEVEL'); mb.width=b; mb.segments=3; return o
    lapis(0,.011,m,1,.002); lapis(.011,.02,M['putih'],1,.003)
    for sg in (-1,1):
        o=tube('tl',[(side*-.004,.078,.012),(side*-.004,.074,.03),(sg*.012,.055,.042),(sg*.032,.015,.044),(sg*.043,-.02,.034),(sg*.042,-.04,.012)],  .0062,m,s,bez=True)
def sstep(a_,b_,x): x=max(0,min(1,(x-a_)/(b_-a_))); return x*x*(3-2*x)
def baldi(bx,by):
    e=IT['baldi']=empty('baldi'); n=72
    pr=[(0,.004),(.105,.004),(.112,.01),(.118,.05),(.135,.17),(.137,.172),(.137,.18),(.139,.182),(.151,.262),(.158,.264),(.161,.27),(.158,.275),(.15,.275),(.146,.268),(.115,.05),(.108,.014),(0,.014)]
    V=[(bx+rr*math.cos(2*math.pi*i/n),by+rr*math.sin(2*math.pi*i/n),z) for rr,z in pr for i in range(n)]
    F_=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)]
    o=mesh('bd',V,F_,m=M['baldi'],parent=e); 
    for s in (-1,1): box('tg',(bx+s*.162,by,.245),(.014,.034,.04),M['baldi'],.004,parent=e)
    tube('pm',[(bx+.168*math.cos(q),by-.05*math.sin(q)-.02*math.sin(q),.245-.1*math.sin(q)) for q in [math.pi*i/30 for i in range(31)]],.0028,M['wayar'],e)
def sabun(loc,rot=.22):
    e=IT['sabun']=empty('sabun'); box('sb',loc,(.175,.062,.24),M['sabun'],.004,rot=(0,0,rot),parent=e)
# ------------------------------------------------------------------ cahaya
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.55,.72,1,1); bg.inputs[1].default_value=.95
def lampu(t,name,loc,rot,en,col,**k):
    l=bpy.data.lights.new(name,t); l.energy=en; l.color=col
    for q,z in k.items(): setattr(l,q,z)
    o=bpy.data.objects.new(name,l); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def jubin(name,c1,c2,mort,sz,rough,dinding=False,basah=False):
    m=mat(name,c1,rough,coat=.2); N=m.node_tree.nodes; L=m.node_tree.links; b=N[m['b']]; tc=N.new('ShaderNodeTexCoord'); br=N.new('ShaderNodeTexBrick'); br.offset=0; I=br.inputs
    I['Scale'].default_value=1; I['Brick Width'].default_value=sz; I['Row Height'].default_value=sz; I['Mortar Size'].default_value=.0022; I['Mortar Smooth'].default_value=.3
    I['Color1'].default_value=lin(c1); I['Color2'].default_value=lin(c2); I['Mortar'].default_value=lin(mort)
    if dinding:
        sx=N.new('ShaderNodeSeparateXYZ'); cb=N.new('ShaderNodeCombineXYZ'); ad=N.new('ShaderNodeMath'); L.new(tc.outputs['Object'],sx.inputs[0]); L.new(sx.outputs[0],ad.inputs[0]); L.new(sx.outputs[1],ad.inputs[1]); L.new(ad.outputs[0],cb.inputs[0]); L.new(sx.outputs[2],cb.inputs[1]); L.new(cb.outputs[0],br.inputs['Vector'])
    else: L.new(tc.outputs['Object'],br.inputs['Vector'])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=5; L.new(tc.outputs['Object'],n.inputs['Vector'])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.35; L.new(br.outputs['Color'],mx.inputs[6]); L.new(n.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
    mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.6; mr.inputs[3].default_value=.04 if basah else rough*.7; mr.inputs[4].default_value=.4 if basah else rough*1.3; L.new(n.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],b.inputs['Roughness'])
    bu=N.new('ShaderNodeBump'); bu.invert=True; bu.inputs['Distance'].default_value=.0025; bu.inputs['Strength'].default_value=.7; L.new(br.outputs['Fac'],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal']); return m
