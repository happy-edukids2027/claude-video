"""Render hemat selari: python3 render_laju.py <ml.py> <keluar.mp4>. Bingkai dibahagi 3 proses Chrome."""
import sys,pathlib,shutil,subprocess,tempfile,importlib.util
from concurrent.futures import ProcessPoolExecutor
ml,out=sys.argv[1:3];p=pathlib.Path(__file__).resolve().parent;FPS=30;N=3
def muat():
    sp=importlib.util.spec_from_file_location('ml',ml);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def kerja(a):
    html,d,i0,i1=a;m=muat();h=m.Halaman(html,'')
    try:
        sk=720/min(h.W,h.H)
        for i in range(i0,i1):
            h.ke(i/FPS);pathlib.Path(d,f'{i:05d}.jpg').write_bytes(h.foto(95,sk))
        return h.ralat()
    finally:h.tutup()
if __name__=='__main__':
    m=muat();html=m.rakit(p,None,'index.html');h=m.Halaman(html,'');dur=float(h.info['d']);plan=h.info.get('a');h.tutup()
    n=round(dur*FPS);d=tempfile.mkdtemp();b=[n*i//N for i in range(N+1)]
    with ProcessPoolExecutor(N) as ex: ralat=sum(ex.map(kerja,[(html,d,b[i],b[i+1]) for i in range(N)]),[])
    ff='ffmpeg';mix=p/'.mix.m4a';m.mix_audio(p,plan,n/FPS,mix,ff)
    subprocess.run([ff,'-y','-loglevel','error','-framerate',str(FPS),'-i',d+'/%05d.jpg','-i',str(mix),'-vf','scale=720:1280','-c:v','libx264','-crf','19','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(p/out)],check=True)
    shutil.rmtree(d);mix.unlink()
    k=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',str(p/out)],capture_output=True,text=True).stdout.strip()
    print('bingkai',k,'/',n,'· audio',m.durasi_audio(ff,p/out),'· LUFS',m.loudness(ff,p/out),'· ralat',ralat)
