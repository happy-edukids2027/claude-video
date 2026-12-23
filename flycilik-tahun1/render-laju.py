"""Render 720p berbilang proses. Guna: render-laju.py <folder scripts motionlah> [bilangan proses]"""
import sys, subprocess, pathlib, re
sys.path.insert(0, sys.argv[1]); import ml
P=pathlib.Path(__file__).resolve().parent; ff=ml.cari_ffmpeg(); FPS=30
if len(sys.argv)>4:
    a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; hal=ml.Halaman(P/'index.html')
    e=subprocess.Popen([ff,'-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=720:1280','-c:v','libx264','-preset','medium','-crf','20','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b): hal.ke(i/FPS); e.stdin.write(hal.foto(95,2/3))
    e.stdin.close(); e.wait(); r=hal.ralat(); hal.tutup(); print(a,b,'ralat:',r); sys.exit(1 if r else 0)
ml.rakit(P); h=ml.Halaman(P/'index.html'); dur=float(h.info['d']); plan=h.info['a']; h.tutup()
n=round(dur*FPS); K=int(sys.argv[2]) if len(sys.argv)>2 else 3; bts=[n*i//K for i in range(K+1)]
ps=[subprocess.Popen([sys.executable,__file__,sys.argv[1],str(bts[i]),str(bts[i+1]),str(P/f'.bhg{i}.mp4')]) for i in range(K)]
if any([p.wait() for p in ps]): sys.exit('ada bahagian gagal')
(P/'.senarai.txt').write_text(''.join(f"file '.bhg{i}.mp4'\n" for i in range(K)))
assert ml.mix_audio(P,plan,dur,P/'.mix.m4a',ff)
out=P/f'{P.name}.mp4'
subprocess.run([ff,'-y','-loglevel','error','-f','concat','-safe','0','-i',str(P/'.senarai.txt'),'-i',str(P/'.mix.m4a'),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(out)],check=True)
for f in P.glob('.bhg*.mp4'): f.unlink()
(P/'.senarai.txt').unlink(); (P/'.mix.m4a').unlink()
print(out, n,'bingkai sasaran')
