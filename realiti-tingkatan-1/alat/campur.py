# campur VO + SFX daripada SCENE.audio, gabung dengan video sedia ada
import re,sys,subprocess
html,vid,out,dur=sys.argv[1:]; s=open(html).read()
k=[(a,float(b),1.0) for a,b in re.findall(r"src:'([^']*vo\d+\.mp3)',at:([\d.]+)",s)]+[(a,float(b),float(c)) for a,b,c in re.findall(r"src:'([^']*sfx[^']*)',at:([\d.]+),vol:([\d.]+)",s)]
inp=sum((['-i',a] for a,_,_ in k),[]); f=[f'[{i+1}:a]aresample=44100,volume={v},adelay={int(t*1000)}:all=1[a{i}]' for i,(_,t,v) in enumerate(k)]
f.append(''.join(f'[a{i}]' for i in range(len(k)))+f'amix=inputs={len(k)}:normalize=0,apad,atrim=0:{dur},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[m]')
subprocess.run(['ffmpeg','-v','error','-y','-i',vid,*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True); print(len(k),'klip')
