"""One command for a film in the 3D-world style. Works with the cloud Python (pip install bpy) and with a Blender program (set BLENDER=path).
  python3 film.py door mondi [01a,02b]     build the 3D worlds of the shots (only after changing a set or the acting)
  python3 film.py door bozza [01a,02b]     contact sheets, 5 pictures a shot: LOOK AT THEM before the film
  python3 film.py door fermi 01a:0,20,41   full-size stills
  python3 film.py door film [01a,02b]      every frame; with ffmpeg also <work>/door.mp4, silent, 720x1280, 24 fps
Work folder: $LAVORO or /tmp/stile3d/<film>. Finished frames are kept: after a crash run it again; "film" skips complete shots, delete out/<shot>_* to redo one."""
import sys, os, json, subprocess, threading, shutil, time, http.server, importlib, tempfile, glob
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [H, os.path.join(H, "film")]
NAME, CMD = sys.argv[1:3]
ARG = sys.argv[3] if len(sys.argv) > 3 else ""
WORK = os.path.join(os.environ.get("LAVORO") or os.path.join(tempfile.gettempdir(), "stile3d"), NAME)
WD, OD = os.path.join(WORK, "w"), os.path.join(WORK, "out")
WORKERS = int(os.environ.get("OPERAI", 2))
[os.makedirs(d, exist_ok=True) for d in (WD, OD)]


def order():
    import recita
    importlib.import_module(NAME)
    return {n: recita.SH[n]["n"] for n in recita.SH}


def pool(items, job):
    items, bad = list(items), []

    def run():
        while items:
            x = items.pop(0)
            job(x) or bad.append(x)
    t = [threading.Thread(target=run) for _ in range(WORKERS)]
    [x.start() for x in t]; [x.join() for x in t]
    if bad:
        raise SystemExit("FAILED: " + ", ".join(map(str, bad)))


def world(s):
    bl = os.environ.get("BLENDER")
    cmd = [bl, "-b", "--factory-startup", "-P", os.path.join(H, "scena.py")] if bl else [sys.executable, os.path.join(H, "scena.py")]
    r = subprocess.run(cmd + ["--", NAME, s, WD], capture_output=True, text=True, errors="replace")
    ok = "WORLD " + s in r.stdout
    print(next((l for l in r.stdout.splitlines() if l.startswith("WORLD")), (r.stdout + r.stderr)[-1500:]), flush=True)
    return ok


def chrome():
    for p in (os.environ.get("CHROME"), "/usr/bin/google-chrome", shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser"), r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"):
        if p and os.path.exists(p):
            return p
    raise SystemExit("no Chrome: set CHROME=path")


FONT = [p for p in (os.path.join(H, "..", "paper", "node_modules", "@fontsource", "lilita-one", "files", "lilita-one-latin-400-normal.woff2"),) if os.path.exists(p)]


def draw(jobs, workers=WORKERS):
    jobs, ends, lock, seen = list(jobs), [], threading.Lock(), [time.time()]

    class Q(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, b, code=200, t="application/octet-stream"):
            self.send_response(code); self.send_header("Content-Type", t); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

        def do_GET(self):
            seen[0] = time.time()
            p = self.path
            f = {"/": "motore.html", "/figure.js": "figure.js", "/motore.js": "motore.js"}.get(p)
            f = os.path.join(H, f) if f else os.path.join(WD, os.path.basename(p)) if p.startswith("/w/") else FONT[0] if p == "/font" and FONT else None
            if p == "/setup":
                return self.reply(json.dumps(dict(ss=float(os.environ.get("NITIDO", 1)))).encode())
            if not f or not os.path.exists(f):
                return self.reply(b"", 404)
            self.reply(open(f, "rb").read(), t="text/html" if f.endswith("html") else "text/javascript" if f.endswith("js") else "application/octet-stream")

        def do_POST(self):
            seen[0] = time.time()
            b = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            r = b""
            if self.path == "/job":
                with lock:
                    r = json.dumps(jobs.pop(0) if jobs else None).encode()
            elif self.path == "/log":
                print(b.decode(), flush=True)
            elif self.path == "/end":
                ends.append(b.decode())
            elif self.path.startswith("/out/"):
                p = os.path.join(OD, os.path.basename(self.path))
                open(p + ".tmp", "wb").write(b); os.replace(p + ".tmp", p)
            self.reply(r)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Q)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    n, ps, ds = min(workers, len(jobs)), [], []
    gpu = [] if os.environ.get("GPU") else ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
    for _ in range(n):
        ds.append(tempfile.mkdtemp(prefix="stile3d_"))
        ps.append(subprocess.Popen([chrome(), "--headless=new", "--no-sandbox", "--no-first-run", "--disable-extensions", "--disable-background-timer-throttling", "--remote-debugging-port=0", "--user-data-dir=" + ds[-1], *gpu, "http://127.0.0.1:%d/" % srv.server_port], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    while len(ends) < n and time.time() - seen[0] < 240:
        time.sleep(0.2)
    [p.terminate() for p in ps]; [p.wait() for p in ps]
    srv.shutdown()
    [shutil.rmtree(d, ignore_errors=True) for d in ds]
    err = [e for e in ends if e]
    if err or len(ends) < n:
        raise SystemExit("\n".join(err) or "the browser stopped answering: run it again")


SH = order()
pick = [s for s in ARG.split(",") if s] or list(SH)
if CMD == "mondi":
    pool(pick, world)
elif CMD == "bozza":
    draw(dict(shot=s, frames=[0, .25, .5, .75, -1], sheet=1) for s in pick)
    print("sheets:", OD)
elif CMD == "fermi":
    draw(dict(shot=x.split(":")[0], frames=[int(f) for f in x.split(":")[1].split(",")], clean=bool(os.environ.get("PULITO"))) for x in ARG.split(";"))
    print("stills:", OD)
elif CMD == "film":
    have = lambda s: len(glob.glob(os.path.join(OD, s + "_*.jpg")))
    todo = [s for s in pick if have(s) < SH[s]]
    if todo:
        draw(dict(shot=s, frames=["all"]) for s in todo)
    miss = [s for s in SH if have(s) < SH[s]]
    if miss:
        raise SystemExit("shots still to draw: " + ", ".join(miss))
    if not shutil.which("ffmpeg"):
        raise SystemExit("frames ready in %s, no ffmpeg here" % OD)
    mp4 = os.path.join(WORK, NAME + ".mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "24", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for s, n in SH.items():
        for f in range(n):
            p.stdin.write(open(os.path.join(OD, "%s_%04d.jpg" % (s, f)), "rb").read())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("FILM", mp4, sum(SH.values()), "frames", os.path.getsize(mp4) >> 20, "MB")
else:
    raise SystemExit(__doc__)