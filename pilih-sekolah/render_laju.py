"""Render 720p dengan 4 Chrome serentak, guna fungsi ml.py (MotionLah).
Guna: python3 render_laju.py <folder scripts motionlah> <folder sementara>"""
import sys, subprocess, pathlib, multiprocessing as mp
sys.path.insert(0, sys.argv[1]); import ml
P=pathlib.Path(__file__).resolve().parent; T=pathlib.Path(sys.argv[2]); FPS, N = 30, 4
def kerja(a):
    j,i0,i1,html=a; h=ml.Halaman(html,'')
    try:
        with open(T/f'seg{j}.mjpeg','wb') as f:
            for i in range(i0,i1): h.ke(i/FPS); f.write(h.foto(92,720/1080))
        return h.ralat()
    finally: h.tutup()
if __name__=='__main__':
    html=ml.rakit(P); h=ml.Halaman(html,''); dur=float(h.info['d']); plan=h.info['a']; h.tutup()
    n=round(dur*FPS); b=[n*j//N for j in range(N+1)]
    with mp.get_context('fork').Pool(N) as pool: r=pool.map(kerja,[(j,b[j],b[j+1],html) for j in range(N)],1)
    print('ralat halaman:',[x for x in r if x] or 'tiada')
    ff=ml.cari_ffmpeg(); mix=T/'mix.m4a'; ml.mix_audio(P,plan,n/FPS,mix,ff)
    e=subprocess.Popen([ff,'-y','-v','error','-f','mjpeg','-framerate',str(FPS),'-i','-','-i',str(mix),'-map','0:v','-map','1:a','-vf','scale=720:1280','-c:v','libx264','-preset','medium','-crf','20','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(P/'pemilihan-sekolah.mp4')],stdin=subprocess.PIPE)
    for j in range(N): e.stdin.write((T/f'seg{j}.mjpeg').read_bytes())
    e.stdin.close(); sys.exit(e.wait())
