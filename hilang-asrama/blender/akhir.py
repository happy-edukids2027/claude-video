# ------------------------------------------------------------------ kamera (tengah laluan) & plat
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.lens=LENSA
p=Vector(KAM); tgt=Vector(TUJU); co.location=p; co.rotation_euler=(tgt-p).to_track_quat('-Z','Y').to_euler()
cam.dof.use_dof=True; cam.dof.aperture_fstop=BUKA; cam.dof.focus_distance=(Vector(FOKUS)-p).length
R=S.render; R.engine='CYCLES'; C=S.cycles; C.samples=a.spp; C.use_adaptive_sampling=True; C.adaptive_threshold=.035; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'
C.max_bounces=5; C.diffuse_bounces=4; C.glossy_bounces=2; C.transmission_bounces=2; C.caustics_reflective=False; C.caustics_refractive=False; C.sample_clamp_indirect=4
R.resolution_x=864; R.resolution_y=1536; R.resolution_percentage=int(100*a.skala); R.use_persistent_data=True
if a.dekat: R.use_border=True; R.use_crop_to_border=True; R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=.05,.62,.42,.62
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
