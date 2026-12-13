"""Parallel frame rendering: N worker processes each encode a slice of frames, then ffmpeg concatenates."""
import multiprocessing as mp
import os
import subprocess

from core.gfx import W, H
from core.look import render_frame

FPS = 30
_LOOK = None


def _work(args):
    i, f0, f1, total, out = args
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        surf = render_frame(_LOOK, f / FPS, total)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    return out


def render(look, total, out, workdir, workers=None):
    global _LOOK
    _LOOK = look
    workers = workers or max(1, (os.cpu_count() or 2))
    n = int(round(total * FPS))
    workdir.mkdir(parents=True, exist_ok=True)
    step = -(-n // workers)
    jobs = [(i, i * step, min(n, (i + 1) * step), total, str(workdir / f'seg{i:02d}.mp4')) for i in range(workers) if i * step < n]
    ctx = mp.get_context('fork')
    with ctx.Pool(len(jobs)) as pool:
        segs = pool.map(_work, jobs)
    lst = workdir / 'segs.txt'
    lst.write_text(''.join(f"file '{s}'\n" for s in segs))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)


def still(look, t, total, path):
    surf = render_frame(look, t, total)
    surf.write_to_png(str(path))
