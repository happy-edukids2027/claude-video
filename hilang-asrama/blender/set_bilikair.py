import os; _D=os.path.dirname(os.path.abspath(__file__)); exec(open(_D+'/umum.py').read())
# ------------------------------------------------------------------ bilik air: jubin, kolah, paip; baldi + sabun
WY=1.15
box('lantai',(0,-1.0,-.05),(5,4.6,.1),jubin('ltB','#c3cbc4','#b4beb7','#6d7672',.1,.2,basah=True),0)
JP=jubin('jpB','#eef1ec','#e3e8e2','#8f9691',.15,.14,True); JB=jubin('jbB','#a9d3c4','#9ccab9','#f2f5f0',.15,.12,True)
box('dBawah',(0,WY+.05,.6),(5,.1,1.2),JB,0); box('dAtas',(0,WY+.05,2.2),(5,.1,2.0),JP,0); box('jalur',(0,WY-.004,1.2),(5,.012,.03),M['putih'],.003)
box('kn',(1.35,-.6,1.6),(.1,3.6,3.2),JP,0); box('siling',(0,-.6,3.2),(5,3.6,.1),M['putih'],0)
# tingkap nako tinggi
box('kotak',(-.42,WY-.004,2.16),(.95,.02,.56),mat('langitT','#dff0ff',.4),0); m=M['x']=COL.objects['kotak'].data.materials[0]; b=m.node_tree.nodes[m['b']]; b.inputs['Emission Color'].default_value=(.8,.92,1,1); b.inputs['Emission Strength'].default_value=2.2
for q in (-.91,-.42,.07): box('bg',(q,WY-.0265,2.16),(.04,.06,.6),M['putih'],.004)
for z in (1.87,2.45): box('bg2',(-.42,WY-.03,z),(1.02,.06,.04),M['putih'],.004)
for i in range(5): box('nk',(-.42,WY-.035,1.93+i*.115),(.96,.08,.007),M['kunci'],.001,rot=(math.radians(-40),0,0))
# kolah air berjubin
KX0,KX1,KY,KH=.12,1.3,.42,.72
box('klD',(( KX0+KX1)/2,KY,KH/2),(KX1-KX0,.09,KH),JB,.006); box('klK',(KX0+.045,(KY+WY)/2,KH/2),(.09,WY-KY,KH),JB,.006)
box('klT',((KX0+KX1)/2,KY,KH+.012),(KX1-KX0+.03,.13,.024),M['putih'],.008); box('klT2',(KX0+.0455,(KY+WY)/2+.066,KH+.0115),(.13,WY-KY,.024),M['putih'],.008)
box('air',((KX0+KX1)/2+.05,(KY+WY)/2+.03,KH-.1),(KX1-KX0-.1,WY-KY-.06,.02),mat('air','#2f7f93',.02,coat=1,bump=(9,.25,.01)),0)
BILIK=set(COL.objects)
# paip air (tengah)
TX_=-.34
tube('paipT',[(TX_,WY-.03,1.0),(TX_,WY-.03,3.1)],.014,M['wayar']); tube('paipK',[(TX_,WY-.03,1.0),(TX_,WY-.12,1.0),(TX_,WY-.2,.995),(TX_,WY-.23,.95)],.016,M['wayar'],bez=True)
tube('kepala',[(TX_,WY-.12,1.0),(TX_,WY-.12,1.05)],.011,M['wayar']); tube('pemulas',[(TX_-.045,WY-.12,1.055),(TX_+.045,WY-.12,1.055)],.008,M['wayar'])
# sabun buku dalam bekas di bibir kolah (hiasan)
box('bekas',(.68,KY,KH+.034),(.13,.09,.02),M['hanger'],.008); box('buku',(.68,KY,KH+.056),(.09,.055,.028),mat('buku','#f5e9b8',.35,coat=.2),.012)
baldi(TX_,.72); sabun((.42,KY,KH+.024+.12),.12)
o=lampu('AREA','lampu',(-.1,-.9,3.05),(0,0,0),105,(1,.97,.9),shape='RECTANGLE',size=1.3,size_y=.5)
o=lampu('AREA','isi',(-1.6,-1.9,1.9),Vector((1.4,2.2,-.9)).to_track_quat('-Z','Y').to_euler(),60,(.9,.95,1),shape='RECTANGLE',size=1.4,size_y=1.4); o.visible_glossy=False
KAM,TUJU,LENSA,BUKA,FOKUS=(.06,-1.5,1.25),(.09,.6,.76),29.5,2.0,(0,.55,.5)
exec(open(_D+'/akhir.py').read())
