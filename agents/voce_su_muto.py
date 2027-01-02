"""Real voice on a finished silent film, without drawing it again: the film is slowed or sped up a little, word by word, until pictures and burnt-in captions follow the voice.
python3 agents/voce_su_muto.py <old words.json> <new words.json> <silent.mp4> <out.mp4>   -> out.mp4 (video only) + prints length and the worst caption delay"""
import json, subprocess, sys, numpy as np


def warp(old, new, dur_old, step=.01, sigma=.3):
    """for every moment of the new film the moment of the old one to show"""
    o, n = (np.array([w["start"] for w in W]) for W in (old, new)); assert len(o) == len(n)
    tail = dur_old - old[-1]["end"]; end = new[-1]["end"] + tail; t = np.arange(0, end + step, step)
    raw = np.interp(t, np.r_[0, n[1:], new[-1]["end"], end], np.r_[0, o[1:], old[-1]["end"], dur_old]) - t      # offset old - new
    k = np.exp(-.5 * (np.arange(-4 * sigma, 4 * sigma + step, step) / sigma) ** 2); k /= k.sum(); h = len(k) // 2
    m = t + np.convolve(np.pad(raw, h, mode="edge"), k, "valid")[:len(t)]
    m = np.maximum.accumulate(np.clip(m, 0, dur_old)); m[0] = 0
    return t, m, end, np.abs(np.interp(n, t, m) - o).max()


def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate,nb_frames", "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout.strip().split(",")
    a, b = r[2].split("/"); return int(r[0]), int(r[1]), int(a) / int(b), int(r[3])


if __name__ == "__main__":
    old, new = (json.load(open(f)) for f in sys.argv[1:3]); src, out = sys.argv[3:5]; w, h, fps, nf = probe(src)
    t, m, end, err = warp(old, new, nf / fps); N = round(end * fps); pick = np.minimum(nf - 1, np.round(np.interp(np.arange(N) / fps, t, m) * fps).astype(int))
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    size, i, buf = w * h * 3 // 2, -1, None
    for p in pick:
        while i < p: buf = dec.stdout.read(size); i += 1; assert len(buf) == size, i
        enc.stdin.write(buf)
    enc.stdin.close(); dec.kill(); assert enc.wait() == 0
    print(f"{out}: {nf / fps:.1f} -> {N / fps:.2f} s, {N} frames at {fps:g}, worst caption delay {err:.2f} s, speed {np.percentile(np.gradient(m, t), 2):.2f}-{np.percentile(np.gradient(m, t), 98):.2f}")
