"""Render 720p hemat, N bahagian serentak, guna enjin MotionLah. python3 render_selari.py <folder skrip skill> [bahagian]"""
import sys, pathlib, subprocess, json, multiprocessing as mp, time
sys.path.insert(0, sys.argv[1]); import ml
P = pathlib.Path(__file__).resolve().parent.parent; N = int(sys.argv[2]) if len(sys.argv) > 2 else 4; FPS = 30; FF = ml.cari_ffmpeg() if hasattr(ml, 'cari_ffmpeg') else 'ffmpeg'
def kerja(a):
    i, f0, f1, html = a; h = ml.Halaman(html, 'rs=0.66667'); o = P / f'.bhg{i}.mp4'
    e = subprocess.Popen([FF, '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', str(o)], stdin=subprocess.PIPE)
    try:
        for k in range(f0, f1): h.ke(k / FPS); e.stdin.write(h.foto(95, 720 / 1080))
        e.stdin.close(); e.wait(); return i, h.ralat()
    finally: h.tutup()
if __name__ == '__main__':
    t = time.time(); html = ml.rakit(P); h = ml.Halaman(html, 'rs=0.2'); plan, dur = h.info['a'], float(h.info['d']); h.tutup(); n = round(dur * FPS); b = [round(i * n / N) for i in range(N + 1)]
    with mp.Pool(N) as pool: r = pool.map(kerja, [(i, b[i], b[i + 1], html) for i in range(N)])
    print('ralat JS:', [x for _, x in r if x] or 'tiada')
    (P / '.senarai').write_text(''.join(f"file '.bhg{i}.mp4'\n" for i in range(N))); mix = P / '.mix.m4a'; ml.mix_audio(P, plan, n / FPS, mix, FF); out = P / 'cold-moon.mp4'
    subprocess.run([FF, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(P / '.senarai'), '-i', str(mix), '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', str(out)], check=True)
    for x in [mix, P / '.senarai', *P.glob('.bhg*.mp4')]: x.unlink()
    q = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=codec_type,nb_read_frames,duration,width,height', '-of', 'json', str(out)]))['streams']
    print('jangkaan bingkai', n, q, 'LUFS', ml.loudness(FF, out), f'{out.stat().st_size / 1e6:.1f} MB', f'{time.time() - t:.0f}s')
