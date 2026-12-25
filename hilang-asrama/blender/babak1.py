"""Babak 1 - ampaian luar di belakang blok asrama, 8 barang (bpy 5.3 + Cycles).
   python babak1.py OUT_DIR [--spp 40] [--skala 1] [--hanya penuh,...]   -> plat foto + kedalaman + topeng"""
import bpy, bmesh, math, random, sys, os, time, argparse, json
from mathutils import Vector, noise
A=argparse.ArgumentParser(); A.add_argument('out'); A.add_argument('--spp',type=int,default=40); A.add_argument('--skala',type=float,default=1.0); A.add_argument('--hanya',default=''); a=A.parse_args()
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
# ------------------------------------------------------------------ luar: blok asrama, rumput, lantai simen
box('simen',(0,-1.6,-.05),(9,7.6,.1),M['simen'],.01)
for x in (-1.5,0,1.5): box('sendi',(x,-1.6,.0005),(.012,7.6,.002),M['tanah'],0)
box('tanah',(0,3.9,-.07),(16,3.6,.1),M['tanah'],0)
V=[];F_=[]
for i in range(42000):
    x=random.uniform(-3.4,3.4); y=2.2+2.45*random.random(); h=random.uniform(.035,.12); q=random.uniform(0,6.28); w=.0045; dx,dy=w*math.cos(q),w*math.sin(q); lx,ly=random.gauss(0,.025),random.gauss(0,.025); n=len(V)
    V+=[(x-dx,y-dy,-.02),(x+dx,y+dy,-.02),(x+lx,y+ly,h)]; F_.append((n,n+1,n+2))
mesh('rumput',V,F_,m=M['rumput'],smooth=False)
WY=5.0
box('longkang',(0,4.72,-.01),(16,.3,.08),M['simen'],.01)
box('dA',(0,WY+.1,2.05),(16,.2,1.9),M['dindingA'],0); box('dB',(0,WY+.095,.55),(16,.21,1.1),M['dindingB'],0); box('dJ',(0,WY-.012,1.1),(16,.03,.04),M['putih'],.004)
box('dA2',(0,WY+.1,6.2),(16,.2,6.2),M['dindingA'],0)
box('lantai2',(0,WY-.45,3.05),(16,1.1,.18),M['putih'],.01); box('parapet',(0,WY-.95,3.62),(16,.1,.96),M['dindingB'],.01); box('kepala',(0,WY-.95,4.13),(16,.16,.07),M['putih'],.01)
for x in (-2.75,.95,4.6): box('tgk',(x,WY-.93,3.0 if False else 1.5),(.0001,.0001,.0001),M['putih'],0); box('tiangB',(x+.0,WY-.95,1.48),(.2,.2,2.96),M['dindingA'],.012); box('tiangB2',(x,WY-.95,5.6),(.2,.2,2.95),M['dindingA'],.012)
def nako(cx,z0,z1,wd):
    box('lubang',(cx,WY-.005,(z0+z1)/2),(wd,.03,z1-z0),M['gelapT'],0)
    for q in (-.5,0,.5): box('bg',(cx+q*wd,WY-.03,(z0+z1)/2),(.05,.06,z1-z0+.05),M['putih'],.004)
    for z in (z0,z1): box('bg2',(cx,WY-.03,z),(wd+.05,.06,.05),M['putih'],.004)
    n=9
    for i in range(n): box('nk',(cx,WY-.035,z0+(i+.5)*(z1-z0)/n),(wd-.05,.09,.008),M['kunci'],.001,rot=(math.radians(-42),0,0))
nako(-.35,1.25,2.45,1.5); nako(2.5,1.25,2.45,1.3); nako(-.2,4.5,5.7,1.6); nako(2.6,4.5,5.7,1.4)
box('pintu',(-1.85,WY-.01,1.03),(.86,.05,2.06),M['pintu'],.006); box('pintu2',(-2.0,WY-.01,4.2),(.86,.05,2.1),M['pintu'],.006); box('tombol',(-1.53,WY-.05,1.0),(.03,.06,.12),M['wayar'],.006)
tube('paipair',[(1.62,WY-.06,0),(1.62,WY-.06,8)],.04,M['putih'])
# pokok renek di kaki dinding + dahan (bayang bertompok), semuanya daun kecil
def daun(name,pus,rad,n,sz):
    V=[];F_=[]
    for i in range(n):
        while 1:
            p=Vector([random.uniform(-1,1) for _ in range(3)])
            if .55<p.length<1: break
        c=Vector(pus)+Vector((p.x*rad[0],p.y*rad[1],p.z*rad[2])); a_=Vector([random.gauss(0,1) for _ in range(3)]).normalized(); b_=a_.orthogonal().normalized(); k=len(V); L_=sz*random.uniform(.6,1.3)
        V+=[tuple(c-a_*L_),tuple(c+b_*L_*.4),tuple(c+a_*L_),tuple(c-b_*L_*.4)]; F_.append((k,k+1,k+2,k+3))
    return mesh(name,V,F_,m=M['daun'],smooth=False)
for x,q in ((-2.9,.5),(.55,.36),(1.15,.42),(2.6,.5)): daun('renek',(x,4.35,q*.8),(q,.3,q*.85),2600,.045)
o=daun('dahan',(-5.6,-1.4,4.7),(1.6,2.2,.8),2300,.09); o.visible_camera=False
BILIK=set(COL.objects)
# ------------------------------------------------------------------ ampaian besi: dua tingkat dawai
BX0,BX1,LY=-.88,.88,.06; BY0=LY; RZ=1.78; LZ=1.24
for x in (BX0,BX1):
    tube('tiang',[(x,LY,0),(x,LY,1.9)],.024,M['paip']); box('tapak',(x,LY,.02),(.2,.2,.04),M['simen'],.01)
    for z in (RZ,LZ): tube('palang',[(x,LY-.16,z),(x,LY+.16,z)],.013,M['paip'])
def sag(x,Z=LZ): u=(x-BX0)/(BX1-BX0); return Z-.045*4*u*(1-u)
for Z in (LZ,RZ): tube('tali',[(BX0+(BX1-BX0)*i/40,LY,sag(BX0+(BX1-BX0)*i/40,Z)) for i in range(41)],.0032,M['tali'])
def pegs(x,Z=LZ):
    z=sag(x,Z)
    for s in (-1,1): box('pg',(x,LY+s*.0055,z-.018),(.011,.008,.07),M['penyepit'],.002,rot=(s*.09,0,0))
    tube('pgs',[(x-.007,LY,z-.012),(x+.007,LY,z-.012)],.006,M['wayar'])
IT={}   # nama -> empty (barang)
def cloth(o,pins,frames,mass=.25,stiff=12,bend=.4,cols=(),shrink=0,self_=False,press=0,damp=6):
    g=o.vertex_groups.new(name='pin'); g.add(pins,1,'REPLACE')
    c=o.modifiers.new('c','CLOTH'); s=c.settings; s.quality=7; s.mass=mass; s.tension_stiffness=stiff; s.compression_stiffness=stiff; s.shear_stiffness=stiff*.5; s.bending_stiffness=bend
    s.air_damping=damp
    if pins: s.vertex_group_mass='pin'
    s.shrink_min=shrink
    if press: s.use_pressure=True; s.uniform_pressure_force=press
    c.collision_settings.distance_min=.004; c.collision_settings.use_self_collision=self_; c.collision_settings.self_distance_min=.004
    c.point_cache.frame_start=1; c.point_cache.frame_end=frames
    cm=[]
    for q in cols: q.modifiers.new('col','COLLISION'); q.collision.thickness_outer=.004; q.collision.cloth_friction=30
    S.frame_start=1; S.frame_end=frames
    for f in range(1,frames+1): S.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; S.frame_set(1)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
# --- tuala: jatuhkan ke atas rel
e=IT['tuala']=empty('tuala'); W_,H_=.46,.86; TX=-.5; RT=sag(TX,RZ); nx,ny=56,124
v_=[(TX+W_*(i/nx-.5),BY0+H_*(j/ny-.42),RT+.02+.004*noise.noise(Vector((i*.1,j*.1,0)))) for j in range(ny+1) for i in range(nx+1)]
f_=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=24,radius1=.006,radius2=.006,depth=2,cap_ends=True); me=bpy.data.meshes.new('k'); bm.to_mesh(me); bm.free(); kol=ob('kol',me); kol.rotation_euler=(0,math.pi/2,0); kol.location=(0,BY0,RT)
o=mesh('tualaM',v_,f_,m=M['tuala']); o.data.materials.append(M['tualaJ'])
for p in o.data.polygons:
    j=p.index//nx
    if any(lo<=j<hi for lo,hi in ((8,12),(14,16),(ny-12,ny-8),(ny-16,ny-14))): p.material_index=1
cloth(o,[(ny*42//100)*(nx+1)+i for i in range(0,nx+1)],70,mass=.5,stiff=20,bend=1.5,cols=[kol]); solid(o,.007); subs(o); o.parent=e; bpy.data.objects.remove(kol)
# --- seluar dalam (boxer)
e=IT['seluar']=empty('seluar'); cx=-.08; zt=sag(cx)-.005; n_=64; rows=[]; V=[]; F_=[]; PM=[]
def ring(cx0,z,wx,wy,nn=n_): return [(cx0+wx*math.cos(2*math.pi*i/nn),LY+wy*math.sin(2*math.pi*i/nn),z) for i in range(nn)]
NB=22; hb=.2
for j in range(NB+1):
    k=j/NB; V+=ring(cx,zt-hb*k,.155+.03*k,.012+.03*k)
for j in range(NB):
    for i in range(n_): F_.append((j*n_+i,j*n_+(i+1)%n_,(j+1)*n_+(i+1)%n_,(j+1)*n_+i)); PM.append(1 if j<3 else 0)
base=NB*n_; ft,bk=n_//4,3*n_//4
for sgn in (1,-1):
    idx=[(bk+i)%n_ for i in range(n_//2+1)] if sgn>0 else [(ft+i)%n_ for i in range(n_//2+1)]
    prev=[base+i for i in idx]; NL=14
    for j in range(1,NL+1):
        k=j/NL; cur=[]
        for q,i in enumerate(idx):
            x0,y0,z0=V[base+i]; cur.append(len(V)); dx=.035*k*sgn+ (0 if 0<q<n_//2 else .006*sgn)
            V.append((x0+dx,y0,z0-.14*k))
        m_=len(idx)
        for q in range(m_): F_.append((prev[q],prev[(q+1)%m_],cur[(q+1)%m_],cur[q])); PM.append(0)
        prev=cur
o=mesh('seluarM',V,F_,m=M['seluar']); o.data.materials.append(M['getah'])
for p,k in zip(o.data.polygons,PM): p.material_index=k
pin=[i for i in range(n_) if abs(abs(V[i][0]-cx)-.115)<.016]
cloth(o,pin,45,mass=.15,stiff=8,bend=.25,shrink=-.02,press=.25); solid(o,.0025); subs(o); o.parent=e
for s in (-1,1): pegs(cx+s*.115)
# --- stokin sepasang
e=IT['stokin']=empty('stokin')
def stokin(cx,flip,seed):
    P=[]; L1,L2=.2,.15
    for i in range(46):
        s=i/45*(L1+.07+L2)
        if s<L1: p=(0,-s); t=(0,-1)
        elif s<L1+.07: q=(s-L1)/.07*math.radians(72); R_=.056; p=(R_*(1-math.cos(q)),-L1-R_*math.sin(q)); t=(math.sin(q),-math.cos(q))
        else: q=math.radians(72); R_=.056; d=s-L1-.07; p=(R_*(1-math.cos(q))+d*math.sin(q),-L1-R_*math.sin(q)-d*math.cos(q)); t=(math.sin(q),-math.cos(q))
        P.append((p,t,s/(L1+.07+L2)))
    V=[];F_=[];MI=[];K=28
    for (p,t,u) in P:
        w=.043+.006*math.sin(max(0,min(1,(u-.4)/.25))*math.pi); 
        if u>.9: w*=math.sqrt(max(0.02,1-((u-.9)/.1)**2))
        nx_,nz_=-t[1],t[0]
        for i in range(K):
            c=2*math.pi*i/K; off=w*math.cos(c); th=.011*math.sin(c)*(w/.043)+.007*noise.noise(Vector((p[0]*16+seed,p[1]*13,seed)))
            wob=.004*noise.noise(Vector((seed,p[1]*12,3)))
            V.append((cx+flip*(p[0]+nx_*off)+wob,LY+th,sag(cx)-.002+p[1]+nz_*off))
    for j in range(45):
        for i in range(K): F_.append((j*K+i,j*K+(i+1)%K,(j+1)*K+(i+1)%K,(j+1)*K+i)); u=P[j][2]; MI.append(1 if (.03<u<.07 or .1<u<.14 or u>.86) else 0)
    o=mesh('st',V,F_,m=M['stokin'],parent=e); o.data.materials.append(M['stokinB'])
    for p,k in zip(o.data.polygons,MI): p.material_index=k
    solid(o,.003); subs(o); pegs(cx)
stokin(.36,1,1.3); stokin(.55,1,5.1)
# --- anak tudung
e=IT['anak']=empty('anak'); cx=-.56; zt=sag(cx)-.004; K=72; J=40; V=[];F_=[]
prof=[(0,.012),(.03,.05),(.08,.086),(.15,.102),(.2,.1),(.24,.092),(.28,.105),(.33,.135),(.36,.15)]
def rad(z):
    for (a0,b0),(a1,b1) in zip(prof,prof[1:]):
        if z<=a1: q=(z-a0)/(a1-a0); q=q*q*(3-2*q); return b0+(b1-b0)*q
    return prof[-1][1]
for j in range(J+1):
    z=.36*(j/J)**1.0
    for i in range(K): c=2*math.pi*i/K; V.append((cx+rad(z)*1.0*math.cos(c),LY+.62*rad(z)*math.sin(c),zt-z))
def muka(i,z): c=2*math.pi*i/K; dx=math.cos(c)*rad(z); return math.sin(c)<0 and (dx/.07)**2+((z-.145)/.083)**2<1
for j in range(J):
    for i in range(K):
        z=.36*(j+.5)/J
        if not muka(i+.5,z): F_.append((j*K+i,j*K+(i+1)%K,(j+1)*K+(i+1)%K,(j+1)*K+i))
o=mesh('anakM',V,F_,m=M['anak'])
bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[q for q in bm.verts if not q.link_faces],context='VERTS')
# licinkan tepi bukaan muka
for _ in range(6):
    be=[q for q in bm.verts if q.is_boundary and q.co.z>zt-.34 and q.co.z<zt-.02]
    new={q:sum((ed.other_vert(q).co for ed in q.link_edges if ed.is_boundary),Vector())/2 for q in be if sum(ed.is_boundary for ed in q.link_edges)==2}
    for q,c in new.items(): q.co=q.co.lerp(c,.5)
bm.verts.ensure_lookup_table(); pin=[q.index for q in bm.verts if q.co.z>zt-.012]; bm.verts.index_update(); pin=[q.index for q in bm.verts if q.co.z>zt-.014]; bm.to_mesh(o.data); bm.free()
cloth(o,pin,7,mass=.12,stiff=30,bend=6); solid(o,.003); subs(o); o.parent=e; pegs(cx)
# --- hanger (2)
e=IT['hanger']=empty('hanger')
def hanger(cx,m,ry):
    h=empty('hh',(cx,LY,sag(cx,RZ))); h.parent=e; h.rotation_euler=(0,.03,ry)
    pts=[(math.sin(q)*.022,0,-.018+.022*math.cos(q)) for q in [math.radians(d) for d in range(-110,181,15)]]+[(0,0,-.06),(0,0,-.085)]
    tube('hk',pts,.0028,M['wayar'],h)
    tube('hb',[(0,0,-.08),(.03,0,-.088),(.17,0,-.165),(.2,0,-.185),(.2,0,-.2),(.185,0,-.207),(0,0,-.207),(-.185,0,-.207),(-.2,0,-.2),(-.2,0,-.185),(-.17,0,-.165),(-.03,0,-.088)],.0052,m,h,cyc=True,bez=True)
    for s in (-1,1): tube('hc',[(s*.115,0,-.135),(s*.112,0,-.15),(s*.105,0,-.152),(s*.1,0,-.142)],.0028,m,h,bez=True)
hanger(.24,M['hanger'],.12); hanger(.47,M['hanger2'],-.16)
# --- selipar jepun
e=IT['selipar']=empty('selipar')
def selipar(x,y,rot,side):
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
    lapis(0,.011,M['biruSel'],1,.002); lapis(.011,.02,M['putih'],1,.003)
    for sg in (-1,1):
        o=tube('tl',[(side*-.004,.078,.012),(side*-.004,.074,.03),(sg*.012,.055,.042),(sg*.032,.015,.044),(sg*.043,-.02,.034),(sg*.042,-.04,.012)],.0062,M['biruSel'],s,bez=True)
def sstep(a_,b_,x): x=max(0,min(1,(x-a_)/(b_-a_))); return x*x*(3-2*x)
selipar(-.56,-.42,.2,1); selipar(-.41,-.36,-.1,-1)
# --- baldi
e=IT['baldi']=empty('baldi'); bx,by=.06,-.3; n=72
pr=[(0,.004),(.105,.004),(.112,.01),(.118,.05),(.135,.17),(.137,.172),(.137,.18),(.139,.182),(.151,.262),(.158,.264),(.161,.27),(.158,.275),(.15,.275),(.146,.268),(.115,.05),(.108,.014),(0,.014)]
V=[(bx+rr*math.cos(2*math.pi*i/n),by+rr*math.sin(2*math.pi*i/n),z) for rr,z in pr for i in range(n)]
F_=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)]
o=mesh('bd',V,F_,m=M['baldi'],parent=e); 
for s in (-1,1): box('tg',(bx+s*.162,by,.245),(.014,.034,.04),M['baldi'],.004,parent=e)
tube('pm',[(bx+.168*math.cos(q),by-.05*math.sin(q)-.02*math.sin(q),.245-.1*math.sin(q)) for q in [math.pi*i/30 for i in range(31)]],.0028,M['wayar'],e)
# --- sabun
e=IT['sabun']=empty('sabun'); box('sb',(.4,-.4,.122),(.175,.062,.24),M['sabun'],.004,rot=(0,0,.22),parent=e)
# ------------------------------------------------------------------ cahaya
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.55,.72,1,1); bg.inputs[1].default_value=.95
def lampu(t,name,loc,rot,en,col,**k):
    l=bpy.data.lights.new(name,t); l.energy=en; l.color=col
    for q,z in k.items(): setattr(l,q,z)
    o=bpy.data.objects.new(name,l); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
d=Vector((1.0,.85,-.95)).normalized()
sun=lampu('SUN','matahari',(0,0,5),d.to_track_quat('-Z','Y').to_euler(),5.5,(1,.84,.63),angle=.012)
# ------------------------------------------------------------------ kamera (tengah laluan) & plat
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.lens=29.5
p=Vector((-.1,-2.85,1.2)); tgt=Vector((-.01,.2,1.0)); co.location=p; co.rotation_euler=(tgt-p).to_track_quat('-Z','Y').to_euler()
cam.dof.use_dof=True; cam.dof.aperture_fstop=.9; cam.dof.focus_distance=(Vector((0,LY,1))-p).length
R=S.render; R.engine='CYCLES'; C=S.cycles; C.samples=a.spp; C.use_adaptive_sampling=True; C.adaptive_threshold=.035; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'
C.max_bounces=5; C.diffuse_bounces=4; C.glossy_bounces=2; C.transmission_bounces=2; C.caustics_reflective=False; C.caustics_refractive=False; C.sample_clamp_indirect=4
R.resolution_x=864; R.resolution_y=1536; R.resolution_percentage=int(100*a.skala); R.use_persistent_data=True
VS=S.view_settings; VS.view_transform='AgX'; VS.look='AgX - High Contrast'; VS.exposure=-.12
R.image_settings.file_format='JPEG'; R.image_settings.quality=95
os.makedirs(a.out,exist_ok=True); bpy.context.view_layer.update()
BR=[o for e in IT.values() for o in e.children_recursive]; BRS=set(BR)|set(IT.values())
TG=[o for o in COL.objects if o not in BILIK and o not in BRS and o.type in('MESH','CURVE')]
mw=co.matrix_world; json.dump(dict(pos=list(mw.translation),x=list(mw.col[0])[:3],y=list(mw.col[1])[:3],z=list(mw.col[2])[:3],tan=18/cam.lens,barang=list(IT)),open(a.out+'/kamera.json','w'))
def render(nm):
    if a.hanya and nm not in a.hanya.split(','): return
    t=time.time(); R.filepath=os.path.join(a.out,nm); bpy.ops.render.render(write_still=True); print('PLAT',nm,round(time.time()-t,1),flush=True)
def lihat(objs,v):
    for o in objs: o.visible_camera=v
def sorok(objs,v):
    for o in objs: o.hide_render=v
render('penuh')
lihat(BR,False); render('tengah_s'); lihat(TG,False); render('bilik_s')
sorok(BR,True); render('bilik_n'); lihat(TG,True); render('tengah_n')
sorok(BR,False); lihat(BR,True)
# data: kedalaman (z kamera/16) dan topeng, bahan pancar
cam.dof.use_dof=False; C.use_denoising=False; VS.view_transform='Raw'; VS.look='None'; VS.exposure=0; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGB'; R.image_settings.color_depth='16'; C.max_bounces=0; S.world=None
def pancar(nm,f):
    m=bpy.data.materials.new(nm); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); L.new(e.outputs[0],o.inputs[0]); f(N,L,e); return m
def fz(N,L,e):
    c=N.new('ShaderNodeCameraData'); d=N.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=16; L.new(c.outputs['View Z Depth'],d.inputs[0]); L.new(d.outputs[0],e.inputs[0])
def fm(N,L,e): c=N.new('ShaderNodeObjectInfo'); L.new(c.outputs['Color'],e.inputs[0])
VL=bpy.context.view_layer; VL.material_override=pancar('z',fz); C.samples=1; C.filter_width=.01; C.use_adaptive_sampling=False
render('z_penuh'); sorok(BR,True); render('z_tengah'); sorok(TG,True); render('z_bilik'); sorok(BR,False); sorok(TG,False)
for o in COL.objects: o.color=(0,0,0,1)
for o in TG: o.color=(0,1,0,1)
for k,e in enumerate(IT.values()):
    for o in e.children_recursive: o.color=(1,0,(k+1)/16,1)
VL.material_override=pancar('m',fm); render('id_penuh'); C.samples=32; C.filter_width=1.5; render('m_penuh'); sorok(BR,True); render('m_tengah')
