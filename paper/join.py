"""Join pieces of a film, so that one changed shot costs one minute and not a whole render.
python3 join.py out.mp4 mix.wav 0.mp4@0 1.mp4@260 ... new_shot.mp4@320      (file@its first frame in the film; where two pieces overlap the LATER one wins)
Render a piece with: node film.mjs <name> part <from> <to> new_shot.mp4"""
import subprocess as sp, sys
out, mix, *ps = sys.argv[1:]; own = {}
for k, p in enumerate(ps):
    f, a = p.rsplit("@", 1); n = int(sp.check_output(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f]).decode().strip().strip(",")); ps[k] = (f, int(a))
    for i in range(int(a), int(a) + n): own[i] = k
total = max(own) + 1; holes = [i for i in range(total) if i not in own]; assert not holes, f"missing frames {holes[0]}-{holes[-1]}"
runs = [] # [piece, from, to)
for i in range(total):
    if runs and runs[-1][0] == own[i]: runs[-1][2] = i + 1
    else: runs.append([own[i], i, i + 1])
g = "".join(f"[{j}:v]trim=start_frame={a - ps[k][1]}:end_frame={b - ps[k][1]},setpts=PTS-STARTPTS[v{j}];" for j, (k, a, b) in enumerate(runs)) + "".join(f"[v{j}]" for j in range(len(runs))) + f"concat=n={len(runs)}:v=1[v]"
print(f"{total} frames, {total / 30:.2f} s:", ", ".join(f"{ps[k][0].split('/')[-1]} {a}-{b}" for k, a, b in runs))
sp.check_call(["ffmpeg", "-v", "error", "-y", *sum([["-i", ps[k][0]] for k, _, _ in runs], []), "-i", mix, "-filter_complex", g, "-map", "[v]", "-map", f"{len(runs)}:a", "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out])
