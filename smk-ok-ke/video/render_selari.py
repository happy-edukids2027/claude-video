# Render 720p secara berpecah: python3 render_selari.py <folder-scripts-motionlah> [bahagian]
import sys, subprocess, pathlib, time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1])
import ml
P, FPS = pathlib.Path('.').resolve(), 30

def bahagian(arg):
    k, a, b, html, ff = arg
    hal = ml.Halaman(html)
    out = P / f'.bahagian{k}.mp4'
    try:
        enc = subprocess.Popen([ff, '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
            '-vf', 'scale=720:1280', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
        for i in range(a, b):
            hal.ke(i / FPS); enc.stdin.write(hal.foto(92, 720 / 1080))
            if (i - a) % 150 == 0: print(f'bahagian {k}: {i - a}/{b - a}', flush=True)
        enc.stdin.close(); enc.wait()
        if hal.ralat(): print('ralat:', hal.ralat())
    finally:
        hal.tutup()
    return str(out)

if __name__ == '__main__':
    ff = ml.cari_ffmpeg(); html = ml.rakit(P)
    hal = ml.Halaman(html); dur, plan = float(hal.info['d']), hal.info.get('a'); hal.tutup()
    n, K = int(round(dur * FPS)), int(sys.argv[2])
    kerja = [(k, n * k // K, n * (k + 1) // K, html, ff) for k in range(K)]
    with ProcessPoolExecutor(K) as ex: fail = list(ex.map(bahagian, kerja))
    (P / '.senarai.txt').write_text(''.join(f"file '{f}'\n" for f in fail))
    ml.mix_audio(P, plan, dur, P / '.mix.m4a', ff)
    subprocess.run([ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', '.senarai.txt', '-i', '.mix.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', 'smk-ok-ke.mp4'], check=True)
    print('SIAP', n, 'bingkai', dur, 'saat')
