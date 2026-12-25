import os; _D=os.path.dirname(os.path.abspath(__file__)); exec(open(_D+'/umum.py').read())
# ------------------------------------------------------------------ luar bilik asrama: kaki lima, pintu, selipar disusun
WY=1.15
LT=jubin('ltK','#b9b3a4','#aaa392','#5f594e',.3,.28)
box('lantai',(0,-1.2,-.05),(6,4.8,.1),LT,0)
box('dA',(0,WY+.05,2.1),(6,.1,1.9),M['dindingA'],0); box('dB',(0,WY+.045,.575),(6,.11,1.15),M['dindingB'],0); box('kaki',(0,WY-.012,.05),(6,.03,.1),M['kunci'],.003); box('siling',(0,-.6,3.05),(6,3.6,.1),M['dindingA'],0)
# pintu + bingkai + nombor bilik
PX=-.3; box('pintu',(PX,WY-.02,1.02),(.84,.05,2.04),M['pintu'],.004)
for x in (-.46,.46): box('bgk',(PX+x,WY-.03,1.05),(.08,.1,2.1),M['putih'],.006)
box('bgkA',(PX,WY-.03,2.1),(1.0,.1,.08),M['putih'],.006)
for z,h in ((.52,.72),(1.42,.86)): box('panel',(PX,WY-.05,z),(.62,.016,h),M['pintu'],.012)
tube('tombol',[(PX+.33,WY-.05,.98),(PX+.33,WY-.11,.98),(PX+.22,WY-.115,.98)],.011,M['wayar'])
c=bpy.data.curves.new('n','FONT'); c.body='BILIK 8'; c.size=.12; c.extrude=.003; c.align_x='CENTER'; o=bpy.data.objects.new('n',c); COL.objects.link(o); c.materials.append(M['putih']); o.rotation_euler=(math.pi/2,0,0); o.location=(PX,WY-.062,1.66)
box('kotak',(.95,WY,1.75),(1.1,.03,1.2),M['gelapT'],0)
for q in (.4,.95,1.5): box('bg',(q,WY-.0265,1.75),(.05,.08,1.25),M['putih'],.004)
for z in (1.13,2.37): box('bg2',(.95,WY-.03,z),(1.15,.08,.05),M['putih'],.004)
for i in range(9): box('nk',(.95,WY-.03,1.2+i*.137),(1.06,.1,.008),M['kunci'],.001,rot=(math.radians(-42),0,0))
box('alas',(PX,.86,.008),(.7,.36,.016),mat('alas','#6b3f35',.95,sheen=.5,bump=(260,1,.006)),.004)
BILIK=set(COL.objects)
W1=[mat('s%d'%i,c,.42) for i,c in enumerate(('#d8342c','#1d8a4e','#22262b','#f0b321','#8a3fa0','#e8743b','#138a9c','#3a3f8f'))]
def pasang(x,y,e,m): j=random.uniform(-.05,.05); selipar(x-.062,y+random.uniform(-.008,.008),j+.05,1,e,m); selipar(x+.062,y+random.uniform(-.008,.008),j-.05,-1,e,m)
L_=empty('lain'); IT['selipar']=empty('selipar')
for i in range(5): pasang(-.64+i*.32,.5,L_,W1[i])
for i in range(5):
    if i==2: pasang(0,.08,IT['selipar'],None)
    else: pasang(-.64+i*.32,.08,L_,W1[(i+5)%8 if i<2 else i-3+ (0 if i==3 else 1)])
COL.objects.unlink(L_) if False else None
# pagar kaki lima (di belakang kamera) = bayang jalur
for i in range(26): tube('pg',[(-3+i*.24,-3.0,0),(-3+i*.24,-3.0,1.0)],.011,M['paip'])
tube('pgA',[(-3.2,-3.0,1.02),(3.2,-3.0,1.02)],.028,M['paip']); [setattr(o,'visible_camera',False) for o in COL.objects if o.name.startswith('pg')]; BILIK|={o for o in COL.objects if o.name.startswith('pg')}
d=Vector((.5,1.0,-.52)); lampu('SUN','matahari',(0,0,5),d.to_track_quat('-Z','Y').to_euler(),5.5,(1,.82,.6),angle=.012)
o=lampu('AREA','langit',(0,-3.4,2.2),(math.radians(72),0,0),70,(.82,.91,1),shape='RECTANGLE',size=5,size_y=2); o.visible_glossy=False
KAM,TUJU,LENSA,BUKA,FOKUS=(.0,-1.75,1.36),(.0,.42,.50),29.5,2.0,(0,.1,.02)
exec(open(_D+'/akhir.py').read())
