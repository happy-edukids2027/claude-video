"""Render 720p selari guna fungsi ml.py: python3 alat/render_selari.py <ml.py> <keluaran.mp4> [mula tamat]"""
import sys,importlib.util,subprocess,pathlib,argparse,time
from concurrent.futures import ProcessPoolExecutor
P=pathlib.Path(__file__).resolve().parent.parent;FPS=30;N=4
def ml(path):
    sys.path.insert(0,str(pathlib.Path(path).parent));sp=importlib.util.spec_from_file_location('mlmod',path);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def bahagian(x):
    mp,html,i0,i1,out=x;m=ml(mp);h=m.Halaman(pathlib.Path(html),'hemat=1')
    try:
        e=subprocess.Popen([m.cari_ffmpeg(),'-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=720:1280','-c:v','libx264','-preset','medium','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(i0,i1): h.ke(i/FPS);e.stdin.write(h.foto(95,2/3))
        e.stdin.close();assert e.wait()==0;r=h.ralat();assert not r,r
    finally:h.tutup()
    return out
if __name__=='__main__':
    mp,out=sys.argv[1:3];m=ml(mp);html=m.rakit(P);h=m.Halaman(html);d=float(h.info['d']);plan=h.info['a'];h.tutup()
    a,b=(map(float,sys.argv[3:5]) if len(sys.argv)>4 else (0,d));i0,i1=round(a*FPS),round(min(b,d)*FPS);n=i1-i0;t=time.time()
    pot=[i0+n*k//N for k in range(N+1)];kerja=[(mp,str(html),pot[k],pot[k+1],str(P/f'.bhg{k}.mp4')) for k in range(N)]
    with ProcessPoolExecutor(N) as ex: f=list(ex.map(bahagian,kerja))
    print(n,'bingkai',round(time.time()-t),'saat')
    (P/'.senarai.txt').write_text(''.join(f"file '{x}'\n" for x in f));ff=m.cari_ffmpeg();sn=P/'.video-sunyi.mp4'
    subprocess.run([ff,'-y','-loglevel','error','-f','concat','-safe','0','-i',str(P/'.senarai.txt'),'-c','copy',str(sn)],check=True)
    o=P/out
    if i0==0:
        mix=P/'.mix.m4a';assert m.mix_audio(P,plan,n/FPS,mix,ff)
        subprocess.run([ff,'-y','-loglevel','error','-i',str(sn),'-i',str(mix),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(o)],check=True);mix.unlink()
        q=subprocess.run(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,nb_read_frames,duration','-of','csv=p=0',str(o)],capture_output=True,text=True).stdout.split()
        v=q[0].split(',');u=q[1].split(',');assert int(v[-1])==n and abs(float(u[1])-n/FPS)<.1,q;print('semakan lulus',q)
    else: sn.replace(o)
    for x in f+[P/'.senarai.txt',sn]: pathlib.Path(x).unlink(missing_ok=True)
    print(o,round(o.stat().st_size/1e6,1),'MB')
