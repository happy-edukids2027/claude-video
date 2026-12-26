# render 720p berperingkat: 8 bahagian, 4 serentak, enjin Halaman daripada ml.py
import sys,subprocess,pathlib,importlib.util,multiprocessing as mp,json
ML=sys.argv[1]; P=pathlib.Path(sys.argv[2]).resolve(); FPS=30; N=8
sp=importlib.util.spec_from_file_location('ml',ML); ml=importlib.util.module_from_spec(sp); sp.loader.exec_module(ml)
def bah(a):
    i,f0,f1=a; h=ml.Halaman(P/'index.html',''); o=P/f'bah{i}.mp4'
    e=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=720:1280','-c:v','libx264','-threads','1','-preset','medium','-crf','21','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p',str(o)],stdin=subprocess.PIPE)
    try:
        for f in range(f0,f1): h.ke(f/FPS); e.stdin.write(h.foto(93,2/3))
        err=h.ralat()
    finally: h.tutup(); e.stdin.close(); e.wait()
    print('bahagian',i,f1-f0,'bingkai',err or 'tiada ralat',flush=True); return err
if __name__=='__main__':
    h=ml.Halaman(P/'index.html',''); d=float(h.info['d']); plan=h.info['a']; h.tutup(); n=round(d*FPS)
    b=[round(n*i/N) for i in range(N+1)]
    with mp.Pool(4) as p: p.map(bah,[(i,b[i],b[i+1]) for i in range(N)],chunksize=1)
    (P/'s.txt').write_text(''.join(f"file 'bah{i}.mp4'\n" for i in range(N)))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',str(P/'s.txt'),'-c','copy',str(P/'sunyi.mp4')],check=True)
    ml.mix_audio(P,plan,n/FPS,P/'mix.m4a','ffmpeg')
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(P/'sunyi.mp4'),'-i',str(P/'mix.m4a'),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(P/'akhir.mp4')],check=True)
    print('SIAP',n)
