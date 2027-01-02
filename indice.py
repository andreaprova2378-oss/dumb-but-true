"""Rebuilds README.md (the page Andrea opens): python3 indice.py, then commit. Dates live in QUANDO."""
import os, re, subprocess
QUANDO = {  # name: (order, text)
 "ghost": (1, "PROGRAMMATO 24/12 ore 22:30"), "babymail": (2, "PROGRAMMATO 25/12 ore 19:30"), "robot": (3, "PROGRAMMATO 25/12 ore 22:30"), "marathon": (4, "PROGRAMMATO 26/12 ore 19:30"),
 "jack": (5, "PROGRAMMATO 26/12 ore 22:30"), "meat": (6, "PROGRAMMATO 27/12 ore 19:30"), "vasa": (7, "PROGRAMMATO 27/12 ore 22:30"), "dagenh": (8, "PROGRAMMATO 28/12 ore 15:30"),
 "coffee": (9, "PROGRAMMATO 28/12 ore 19:30"), "umbrella": (10, "PROGRAMMATO 28/12 ore 22:30"), "lawnchair": (11, "PROGRAMMATO 29/12 ore 15:30"), "wrongway": (12, "PROGRAMMATO 29/12 ore 19:30"),
 "catspy": (13, "PROGRAMMATO 29/12 ore 22:30"), "hippo": (14, "PROGRAMMATO 30/12 ore 15:30"), "potato": (15, "PROGRAMMATO 30/12 ore 19:30"), "dance": (39.5, "NON USCITO il 30/12 (limite Metricool), da ricaricare"), "moon": (40, "BOZZA su Metricool, da programmare"),
 "eggnog": (0.9, "PROGRAMMATO 24/12 ore 21:00"), "window": (5.7, "PROGRAMMATO 27/12 ore 16:30"), "harbour": (1.7, "PROGRAMMATO 25/12 ore 16:30"), "truce": (1.5, "PROGRAMMATO 25/12 ore 13:30"), "roof": (3.7, "PROGRAMMATO 26/12 ore 16:30"), "lemon": (3.5, "PROGRAMMATO 26/12 ore 13:30"), "carrots": (5.5, "PROGRAMMATO 27/12 ore 13:30"), "samoa": (13.5, "PROGRAMMATO 30/12 ore 13:30"),
 "movewall": (94, "USCITO 24/12"), "lastcar": (8.5, "PROGRAMMATO 28/12 ore 17:30"), "norton": (40.1, "BOZZA su Metricool, da programmare"), "bucket": (40.2, "BOZZA su Metricool, da programmare"), "deadpope": (40.3, "BOZZA su Metricool, da programmare"), "fakeland": (40.4, "BOZZA su Metricool, da programmare"), "icedrink": (40.5, "BOZZA su Metricool, da programmare"),
 "whale": (91, "USCITO 22/12"), "lake": (92, "USCITO 23/12"), "maple": (0.8, "PROGRAMMATO 24/12 ore 19:30"),
 "whistle": (1.6, "PRONTO 25/12, da programmare presto (Krampus va adesso)"),
 "santa": (1.8, "25/12 sera, da programmare"), "giftwrap": (1.9, "Natale, da programmare"),
 "letter": (11.5, "29/12 ore 17:30"), "rope": (14.5, "30/12 ore 17:30"), "ladder": (22.5, "USCITO 2/1"),
 "plug": (22.9, "PROGRAMMATO 2/1 ore 16:30"), "sawbridge": (23, "PROGRAMMATO 3/1"), "nine": (21, "USCITO 31/12"), "glue": (21.8, "USCITO 1/1"), "test20": (26, "PROGRAMMATO 5/1 ore 16:30"), "midnight": (21.5, "USCITO 1/1"), "wolfsheep": (27, "PROGRAMMATO 6/1 ore 16:30"), "clamp": (28, "PROGRAMMATO 7/1 ore 16:30"), "toll": (30, "MUTO, aspetta la voce"), "snowcar": (28.4, "PROGRAMMATO 10/1 ore 16:30"), "dragon": (28.9, "PROGRAMMATO 15/1 ore 16:30"), "balloon": (33, "MUTO, aspetta la voce"), "river": (34, "MUTO, aspetta la voce"), "zebra": (28.5, "PROGRAMMATO 11/1 ore 16:30"), "float": (28.95, "PROGRAMMATO 16/1 ore 16:30"), "giant": (41, "MUTO, aspetta la voce"), "hook": (35, "MUTO, aspetta la voce"), "owntree": (36, "MUTO, aspetta la voce"), "beavers": (37, "MUTO, aspetta la voce"), "whisky": (38, "MUTO, aspetta la voce"), "snail": (42, "MUTO, aspetta la voce"), "islands": (43, "MUTO, aspetta la voce"), "krakensong": (44, "MUTO, aspetta la voce"), "dentist": (45, "MUTO, aspetta la voce"), "insult": (46, "MUTO, aspetta la voce"), "backwards": (47, "MUTO, aspetta la voce"), "frogtax": (48, "MUTO, aspetta la voce"), "cloudnet": (49, "MUTO, aspetta la voce"), "lever": (50, "MUTO, aspetta la voce"), "taster": (51, "MUTO, aspetta la voce"), "rock": (52, "MUTO, aspetta la voce"), "wave": (53, "MUTO, aspetta la voce"), "icedisc": (54, "MUTO, aspetta la voce"), "drum": (55, "MUTO, aspetta la voce"), "knots": (56, "MUTO, aspetta la voce"), "border": (28.7, "PROGRAMMATO 13/1 ore 16:30"), "skytown": (31, "MUTO, aspetta la voce"), "tunnel": (28.3, "PROGRAMMATO 9/1 ore 16:30"), "cork": (33, "MUTO, aspetta la voce"), "pyramid": (34, "MUTO, aspetta la voce"), "mirror": (35, "MUTO, aspetta la voce"), "yeti": (28.8, "PROGRAMMATO 14/1 ore 16:30"), "castaway": (37, "MUTO, aspetta la voce"), "nightlight": (38, "MUTO, aspetta la voce"), "statue": (28.6, "PROGRAMMATO 12/1 ore 16:30"), "echo": (41, "MUTO, aspetta la voce"), "goldfish": (42, "MUTO, aspetta la voce"), "bats": (95, "RISERVA, non programmare"), "rats": (99, "NON CARICARE: storia già uscita il 21/12"),
 "sleepguard": (60, "MUTO, aspetta la voce"),
 "pigeon": (60, "MUTO, aspetta la voce"),
 "busstop": (60, "MUTO, aspetta la voce"),
 "spire": (60, "MUTO, aspetta la voce"),
 "squeakfloor": (60, "MUTO, aspetta la voce"),
 "flexglass": (60, "MUTO, aspetta la voce"),
 "goldwall": (60, "MUTO, aspetta la voce"),
 "gaps": (60, "MUTO, aspetta la voce"),
 "stormoil": (60, "MUTO, aspetta la voce"),
 "lastplank": (59, "MUTO, aspetta il parere di Andrea"),
 "dragonjar": (60, "MUTO, aspetta la voce"),
 "knit": (28.1, "PROGRAMMATO 4/1 ore 16:30"),
 "ceiling": (28.97, "MUTO, proposto per il 17/1 ore 16:30, aspetta il parere di Andrea"),
 "door": (28.2, "PROGRAMMATO 8/1 ore 16:30")}
def parse(t):
    p = re.split(r"(?m)^(?:TITOLO|TITLE|DESCRIZIONE|DESCRIPTION|TAGS?)\s*:?[ \t]*\n?", t); assert len(p) == 4, t[:80]
    return [x.strip() for x in p[1:]]
os.makedirs("img", exist_ok=True)
def page(folder, title, out_file, up=""):  # silent films live in video-muti/: git mv them to scorta/ when they get a voice
    url = "https://github.com/andreaprova2378-oss/dumb-but-true/raw/scorta/" + folder + "/"; rows = []
    for f in sorted(os.listdir(folder)):
        if not f.endswith(".mp4"): continue
        b = f[:-4]; n = b[11:]; o, q = QUANDO.get(n, (50, "DA DECIDERE")); im = f"img/{n}.jpg"
        if not os.path.exists(im): subprocess.run(["ffmpeg", "-v", "error", "-ss", "1.2", "-i", f"{folder}/{f}", "-frames:v", "1", "-vf", "scale=240:-1", "-q:v", "4", im], check=True)
        rows.append((o, n, q, f, im, *parse(open(f"{folder}/{b}.txt").read())))
    rows.sort(); out = [f"# {title}", "", "Tocca **Scarica il video**; per titolo, descrizione e tag usa il tasto copia nel riquadro. Contenuti alterati o sintetici: **No**.", ""]
    if folder == "scorta": out += ["**[Video muti, in attesa della voce](video-muti/README.md)**", ""]
    out += ["| Quando | Video |", "|---|---|"] + [f"| {q} | [{t}](#{n}) |" for _, n, q, _, _, t, _, _ in rows]
    for _, n, q, f, im, t, d, g in rows: out += ["", "---", "", f'<a name="{n}"></a>', "", f"## {q}", f"### {t}", "", f'<img src="{up}{im}" width="180">', "", f"**[⬇️ Scarica il video]({url}{f})**", "", "Titolo", "```", t, "```", "Descrizione", "```", d, "```", "Tag", "```", g, "```"]
    open(out_file, "w").write("\n".join(out) + "\n"); print(folder, len(rows), "video")
page("scorta", "Video pronti", "README.md"); page("video-muti", "Video muti", "video-muti/README.md", "../")
