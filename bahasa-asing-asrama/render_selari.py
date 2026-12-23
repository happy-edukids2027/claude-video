# render selari: python3 render_selari.py <projek> <keluar.mp4> [pekerja] [sampai]
import sys,glob,os,pathlib,subprocess,time,argparse
from multiprocessing import Process
sys.path.insert(0,glob.glob('/root/.claude/plugins/synced/*/motionlah/skills/motionlah/scripts')[0])
import ml
p=pathlib.Path(sys.argv[1]).resolve();out=p/sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 3;S=float(sys.argv[4]) if len(sys.argv)>4 else 0
ff='ffmpeg';FPS=30;tmp=pathlib.Path('/tmp/claude-0/s/120363381020/scratchpad/bhg');tmp.mkdir(exist_ok=True)
def kerja(html,a,b,f):
    h=ml.Halaman(html,'')
    e=subprocess.Popen([ff,'-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=720:1280','-c:v','libx264','-preset','medium','-crf','20','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p',str(f)],stdin=subprocess.PIPE)
    for i in range(a,b): h.ke(i/FPS);e.stdin.write(h.foto(95,720/1080))
    e.stdin.close();e.wait();r=h.ralat();h.tutup()
    if r: print('RALAT',r[:3])
if __name__=='__main__':
    html=ml.rakit(p,None,'index.html');h=ml.Halaman(html,'');dur=float(h.info['d']);plan=h.info.get('a');h.tutup()
    if S:dur=min(dur,S)
    n=round(dur*FPS);dur=n/FPS;t0=time.time();B=[round(i*n/W) for i in range(W+1)]
    P=[Process(target=kerja,args=(html,B[i],B[i+1],tmp/f'{i}.mp4')) for i in range(W)];[x.start() for x in P];[x.join() for x in P]
    (tmp/'l.txt').write_text(''.join(f"file '{tmp}/{i}.mp4'\n" for i in range(W)))
    ml.mix_audio(p,plan,dur,tmp/'mix.m4a',ff)
    subprocess.run([ff,'-y','-loglevel','error','-f','concat','-safe','0','-i',tmp/'l.txt','-i',tmp/'mix.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(out)],check=True)
    k=subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_type,nb_read_packets,duration','-of','csv=p=0',str(out)],capture_output=True,text=True).stdout
    print(f'sepatutnya {n} bingkai {dur:.2f}s | dapat: {k.split()} | LUFS {ml.loudness(ff,out)} | {out.stat().st_size/1e6:.1f} MB | {time.time()-t0:.0f}s')
