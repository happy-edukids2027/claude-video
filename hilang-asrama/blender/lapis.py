"""Gabung plat Blender jadi tekstur lapisan untuk enjin: python lapis.py PLAT_DIR OUT_DIR"""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
import imageio.v3 as iio
i,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True)
def g16(n): 
    x=iio.imread(f'{i}/{n}.png').astype(np.float64); return x/65535 if x.max()>255 or x.dtype==np.uint16 else x/255
TEX={}
import base64, io
def simpan(nm,im,fmt='PNG',**k):
    f=io.BytesIO(); im.save(f,fmt,**k); TEX[nm]=f'data:image/{fmt.lower()};base64,'+base64.b64encode(f.getvalue()).decode()
for n in ('penuh','tengah_s','tengah_n','bilik_s','bilik_n'): simpan(n,Image.open(f'{i}/{n}.jpg'),'JPEG',quality=90)
def isi(z,m):  # isi luar topeng dengan nilai terdekat dalam topeng
    ix=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); return z[tuple(ix)]
def rg(z,b): z=np.clip(np.round(z*65535),0,65535).astype(np.uint32); return np.dstack([z>>8,z&255,b]).astype(np.uint8)
idm=g16('id_penuh'); mp=g16('m_penuh'); mt=g16('m_tengah'); ids=np.round(idm[...,2]*16).astype(int); inb=idm[...,0]>.5
zp=g16('z_penuh')[...,0]; zt=g16('z_tengah')[...,0]; zb=g16('z_bilik')[...,0]
near=isi(ids,inb)
zi=np.zeros_like(zp); 
K=ids.max()
for k in range(1,K+1):
    m=inb&(ids==k); m2=nd.binary_erosion(m) if m.sum()>50 else m; zi=np.where(near==k,isi(zp,m2 if m2.any() else m),zi)
h=lambda z: rg(z[::2,::2],np.full(z[::2,::2].shape,0))
simpan('z_bilik',Image.fromarray(h(zb)),optimize=True); simpan('z_tengah',Image.fromarray(h(isi(zt,mt[...,1]>.9))),optimize=True); simpan('z_barang',Image.fromarray(h(zi)),optimize=True)
q8=lambda x: np.round(np.clip(x,0,1)*255)
simpan('topeng',Image.fromarray(np.dstack([q8(mt[...,1]),q8(mp[...,0]),near*16]).astype(np.uint8)),optimize=True)
k=json.load(open(f'{i}/kamera.json')); b={}
for q,nm in enumerate(k['barang'],1):
    ys,xs=np.where(inb&(ids==q)); b[nm]=dict(id=q,x0=float(xs.min()/ids.shape[1]),x1=float(xs.max()/ids.shape[1]),y0=float(ys.min()/ids.shape[0]),y1=float(ys.max()/ids.shape[0]),z=float(zp[inb&(ids==q)].mean()*16))
k['barang']=b; k['tex']=TEX; nm=os.path.basename(i.rstrip('/')); open(f'{o}/{nm}.js','w').write(f'(window.PLAT=window.PLAT||{{}})[{nm!r}]='+json.dumps(k)+';'); print(json.dumps(b,indent=0)[:900])
