import os; _D=os.path.dirname(os.path.abspath(__file__)); exec(open(_D+'/umum.py').read())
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
    for q in (-.5,0,.5): box('bg',(cx+q*wd,WY-.0265,(z0+z1)/2),(.05,.06,z1-z0+.05),M['putih'],.004)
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
def pegs(x,Z=LZ,t=.0055):
    z=sag(x,Z)
    for s in (-1,1): box('pg',(x,LY+s*t,z-.018),(.011,.008,.07),M['penyepit'],.002,rot=(s*.09,0,0))
    tube('pgs',[(x-.007,LY,z-.012),(x+.007,LY,z-.012)],.006,M['wayar'])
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
# --- seluar dalam: potongan sebenar (getah pinggang, bukaan kaki melengkung, jahitan tepi)
e=IT['seluar']=empty('seluar'); cx=-.08; zt=sag(cx)-.006; SW,SS,SH=.158,.085,.235; NX,NZ=44,46; PGX=.105
def sw(z):
    if z<=SS: return SW-.01*math.exp(-z/.02)+.004*z/SS
    u=(z-SS)/(SH-SS); return .042+(SW+.004-.042)*(1-u)**1.75
def sp(px,z,sd):   # px -1..1 merentas lebar; sd -1 depan, +1 belakang
    w=sw(z); x=px*w; g=.016*(1-px*px)**.5 if abs(px)<1 else 0
    g*=1-.75*max(0,(z-.15)/(SH-.15)); g+=.012*math.exp(-((x/.05)**2+((z-.13)/.06)**2))*(sd<0)
    kd=.0045*noise.noise(Vector((x*22,z*9,sd*3+2)))+.003*math.sin(x*60+z*25)*max(0,1-z/.16)
    lendut=.010*max(0,1-(x/PGX)**2)*math.exp(-z/.06)+(.014*max(0,abs(x)-PGX)/.05)*math.exp(-z/.1)
    return (cx+x,LY+sd*g+kd,zt-z-lendut-(.005 if sd>0 and z<.02 else 0)*0)
V=[];F_=[];PM=[]
for sd in (-1,1):
    b0=len(V); V+=[sp(-1+2*i/NX,SH*j/NZ,sd) for j in range(NZ+1) for i in range(NX+1)]
    for j in range(NZ):
        for i in range(NX): q=b0+j*(NX+1)+i; F_.append((q,q+1,q+NX+2,q+NX+1) if sd<0 else (q,q+NX+1,q+NX+2,q+1)); PM.append(1 if SH*(j+.5)/NZ<.03 else 0)
o=mesh('seluarM',V,F_,m=M['seluar']); o.data.materials.append(M['getah'])
for p_,k in zip(o.data.polygons,PM): p_.material_index=k
bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=[q for q in bm.verts if zt-q.co.z<SS or zt-q.co.z>SH-.002],dist=.0004); bm.to_mesh(o.data); bm.free()
solid(o,.0028); subs(o); o.parent=e
for sd in (-1,1):
    for si in (-1,1):   # bis putih di bukaan kaki
        tube('bis',[sp(si*.995,SS+(SH-SS)*i/40,sd) for i in range(41)],.0042,M['getah'],e)
for si in (-1,1):   # jahitan hadapan
    tube('jh',[(lambda q:(q[0],q[1]-.0025,q[2]))(sp(si*(.030+.022*math.sin(i/30*math.pi))/sw(.032+(SH-.045)*i/30),.032+(SH-.045)*i/30,-1)) for i in range(31)],.0013,M['getah'],e)
for z_ in (.004,.029): tube('jg',[(lambda q:(q[0],q[1]-.002,q[2]))(sp(-.98+1.96*i/50,z_,-1)) for i in range(51)],.0012,M['putih'],e)
for s_ in (-1,1): pegs(cx+s_*PGX,t=.021)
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
# --- anak tudung: serkup bulat, bukaan muka bujur licin, leher pendek
e=IT['anak']=empty('anak'); cx=-.56; zt=sag(cx)-.004; K=144; J=96; HT=.315; FA,FB,FZ=.066,.084,.142
def rad(z):
    if z<.115: return .1*(1-(1-max(z,.0016)/.115)**2.5)**.4
    if z<.235: q=(z-.115)/.12; return .1-.021*(q*q*(3-2*q))
    q=(z-.235)/(HT-.235); return .079+.036*(q*q*(3-2*q))
def ap(c,z):
    r_=rad(z); lip=1+.085*math.sin(c*8+z*9+1.2*math.sin(c*2))*max(0,(z-.17)/.145)+.05*noise.noise(Vector((math.cos(c)*2.4,math.sin(c)*2.4,z*16)))+.018*math.sin(z*150+3*math.cos(c*2))*max(0,1-abs(z-.235)/.05)
    return Vector((cx+r_*lip*math.cos(c),LY+.58*r_*lip*math.sin(c),zt-z))
def tepi(q):   # titik pada bujur muka -> permukaan
    dx,z=FA*math.cos(q),FZ+FB*math.sin(q); return ap(-math.acos(max(-1,min(1,dx/rad(z)))),z)
V=[];P2=[]
for j in range(J+1):
    for i in range(K): V.append(ap(2*math.pi*i/K,HT*j/J)); P2.append((2*math.pi*i/K,HT*j/J))
def er(k): c,z=P2[k]; return math.hypot(math.cos(c)*rad(z)/FA,(z-FZ)/FB) if math.sin(c)<0 else 9
F_=[f for f in ((j*K+i,j*K+(i+1)%K,(j+1)*K+(i+1)%K,(j+1)*K+i) for j in range(J) for i in range(K)) if min(er(k) for k in f)>=1 or sum(er(k)>=1 for k in f)>=3]
for f in F_:   # tepi dilekatkan tepat pada bujur
    for k in f:
        if er(k)<1.0: c,z=P2[k]; V[k]=tepi(math.atan2((z-FZ)/FB,math.cos(c)*rad(z)/FA))
kena={k for f in F_ for k in f}; ed={}
for f in F_:
    for a_,b_ in zip(f,f[1:]+f[:1]): ed[frozenset((a_,b_))]=ed.get(frozenset((a_,b_)),0)+1
for q,n_ in ed.items():
    if n_==1:
        for k in q:
            if er(k)<1.6: c,z=P2[k]; V[k]=tepi(math.atan2((z-FZ)/FB,math.cos(c)*rad(z)/FA))
F_.append(tuple(range(K)))
o=mesh('anakM',[tuple(q) for q in V],F_,m=M['anak'])
bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[q for q in bm.verts if not q.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free()
solid(o,.003); o.parent=e
MT=mat('anakT','#e6a3b5',.8,sheen=.6,bump=(300,.4,.002))
tube('bisM',[tuple(tepi(2*math.pi*i/90)+Vector((0,-.001,0))) for i in range(90)],.0044,MT,e,cyc=True)
tube('bisL',[tuple(ap(2*math.pi*i/120,HT)) for i in range(120)],.0036,MT,e,cyc=True)
for s_ in (-1,1): pegs(cx+s_*.03,t=.012)
# --- hanger (2)
e=IT['hanger']=empty('hanger')
def hanger(cx,m,ry):
    h=empty('hh',(cx,LY,sag(cx,RZ))); h.parent=e; h.rotation_euler=(0,.03,ry)
    pts=[(math.sin(q)*.022,0,-.018+.022*math.cos(q)) for q in [math.radians(d) for d in range(-110,181,15)]]+[(0,0,-.06),(0,0,-.085)]
    tube('hk',pts,.0028,M['wayar'],h)
    tube('hb',[(0,0,-.08),(.03,0,-.088),(.17,0,-.165),(.2,0,-.185),(.2,0,-.2),(.185,0,-.207),(0,0,-.207),(-.185,0,-.207),(-.2,0,-.2),(-.2,0,-.185),(-.17,0,-.165),(-.03,0,-.088)],.0052,m,h,cyc=True,bez=True)
    for s in (-1,1): tube('hc',[(s*.115,0,-.135),(s*.112,0,-.15),(s*.105,0,-.152),(s*.1,0,-.142)],.0028,m,h,bez=True)
hanger(.24,M['hanger'],.12); hanger(.47,M['hanger2'],-.16)
d=Vector((1.0,.85,-.95)).normalized()
sun=lampu('SUN','matahari',(0,0,5),d.to_track_quat('-Z','Y').to_euler(),5.5,(1,.84,.63),angle=.012)
KAM,TUJU,LENSA,BUKA,FOKUS=(-.1,-2.85,1.2),(-.01,.2,1.0),29.5,.9,(0,LY,1)
exec(open(_D+'/akhir.py').read())
