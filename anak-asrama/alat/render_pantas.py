"""Render selari: python3 alat/render_pantas.py <folder skill> [potret 1.2,3.4 | video]. Setiap pekerja = satu Chrome, julat bingkai sendiri."""
import sys,subprocess,pathlib,json
from multiprocessing import Pool
S=sys.argv[1];sys.path.insert(0,S+'/scripts');import ml
P=pathlib.Path('.').resolve();FPS=30;N=4
def kerja(a):
    k,mod,isi=a;h=ml.Halaman(P/'index.html')
    try:
        if mod=='potret':
            for i,t in isi: h.ke(t);(P/f'.potret/{i:02d}.jpg').write_bytes(h.foto(88,.5))
        else:
            e=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=720:1280','-c:v','libx264','-preset','medium','-crf','20','-threads','1','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p',str(P/f'.bhg{k}.mp4')],stdin=subprocess.PIPE)
            for f in range(*isi): h.ke(f/FPS);e.stdin.write(h.foto(95,720/1080))
            e.stdin.close()
            if e.wait(): raise SystemExit('ffmpeg gagal')
        return h.ralat(),h.info
    finally: h.tutup()
if __name__=='__main__':
    ml.rakit(P);(P/'.potret').mkdir(exist_ok=True)
    if sys.argv[2]=='potret':
        for f in (P/'.potret').glob('*.jpg'): f.unlink()
        ts=list(enumerate(map(float,sys.argv[3].split(','))))
        with Pool(N) as p: r=p.map(kerja,[(k,'potret',ts[k::N]) for k in range(N)])
        print('ralat:',[e for x,_ in r for e in x] or 'tiada','tempoh',r[0][1]['d'])
    else:
        n=round(float(sys.argv[3])*FPS);b=[n*k//N for k in range(N+1)]
        with Pool(N) as p: r=p.map(kerja,[(k,'video',(b[k],b[k+1])) for k in range(N)])
        print('ralat:',[e for x,_ in r for e in x] or 'tiada')
        (P/'.senarai.txt').write_text(''.join(f"file '.bhg{k}.mp4'\n" for k in range(N)))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','.senarai.txt','-c','copy','.sunyi.mp4'],check=True)
        ml.mix_audio(P,r[0][1]['a'],n/FPS,P/'.mix.m4a','ffmpeg')
        subprocess.run(['ffmpeg','-y','-v','error','-i','.sunyi.mp4','-i','.mix.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',P.name+'.mp4'],check=True)
        for f in ['.senarai.txt','.sunyi.mp4','.mix.m4a']+[f'.bhg{k}.mp4' for k in range(N)]: (P/f).unlink()
