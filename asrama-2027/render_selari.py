"""Render --hemat (720x1280) dalam N bahagian serentak, guna fungsi ml.py; bingkai disahkan dengan ffprobe."""
import sys,glob,subprocess,pathlib,importlib.util
G=glob.glob('/root/.claude/plugins/synced/*/motionlah/skills/motionlah/scripts/ml.py')[0]
sys.path.insert(0,str(pathlib.Path(G).parent));sp=importlib.util.spec_from_file_location('ml',G);ml=importlib.util.module_from_spec(sp);sp.loader.exec_module(ml)
FPS,N=30,4;p=pathlib.Path('.').resolve();T=p/'.seg';T.mkdir(exist_ok=True);ff=ml.cari_ffmpeg()
if len(sys.argv)>1:
    j=int(sys.argv[1]);h=ml.Halaman(p/'index.html','');n=round(float(h.info['d'])*FPS);a,b=n*j//N,n*(j+1)//N
    e=subprocess.Popen([ff,'-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=720:1280','-c:v','libx264','-preset','medium','-crf','22','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p',str(T/f'{j}.mp4')],stdin=subprocess.PIPE)
    for i in range(a,b):
        h.ke(i/FPS);e.stdin.write(h.foto(95,720/1080))
        if (i-a)%150==0:print(j,i-a,'/',b-a,flush=True)
    e.stdin.close();e.wait();print('ralat',h.ralat());h.tutup();sys.exit()
ml.rakit(p)
ps=[subprocess.Popen([sys.executable,__file__,str(j)]) for j in range(N)]
assert all(q.wait()==0 for q in ps)
h=ml.Halaman(p/'index.html','');plan,dur=h.info['a'],float(h.info['d']);h.tutup()
ml.mix_audio(p,plan,dur,T/'mix.m4a',ff)
(T/'l.txt').write_text(''.join(f"file '{j}.mp4'\n" for j in range(N)))
out=p/'asrama-2027-9x16.mp4'
subprocess.run([ff,'-y','-loglevel','error','-f','concat','-i',str(T/'l.txt'),'-i',str(T/'mix.m4a'),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(out)],check=True)
r=subprocess.run(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,nb_read_frames,duration,width,height','-of','csv',str(out)],capture_output=True,text=True).stdout
print(r,'sepatutnya',round(dur*FPS),'loudness',ml.loudness(ff,out),out.stat().st_size/1e6,'MB')
