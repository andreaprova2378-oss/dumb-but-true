// Renders a paper-engine video. usage: node film.mjs <name> stills 0,30,95 out_dir | node film.mjs <name> part <from> <to> out.mp4 | node film.mjs <name> all out.mp4
import { build } from "esbuild"; import puppeteer from "puppeteer-core"; import http from "http"; import fs from "fs"; import path from "path"; import { spawn, spawnSync } from "child_process";
const [name, mode, ...a] = process.argv.slice(2), here = path.dirname(new URL(import.meta.url).pathname);
if (mode === "all") { // two workers, then join without re-encoding
  const total = JSON.parse(spawnSync("node", [import.meta.filename, name, "info"], { encoding: "utf8" }).stdout).total, n = 8, out = a[0], dir = out + ".parts"; fs.mkdirSync(dir, { recursive: true });
  const jobs = [...Array(n).keys()].map((k) => [Math.round((k * total) / n), Math.round(((k + 1) * total) / n), `${dir}/${k}.mp4`]).filter((j) => !fs.existsSync(j[2])), files = [...Array(n).keys()].map((k) => `file '${path.resolve(dir)}/${k}.mp4'`).join("\n");
  const run = () => { const j = jobs.shift(); return j ? new Promise((ok, no) => spawn("node", [import.meta.filename, name, "part", j[0], j[1], j[2]], { stdio: "inherit" }).on("exit", (c) => c ? no(new Error("part " + j)) : ok())).then(run) : null; };
  await Promise.all([run(), run()]); fs.writeFileSync(dir + "/list.txt", files); const r = spawnSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", dir + "/list.txt", "-c", "copy", out], { stdio: "inherit" }); process.exit(r.status);
}
const js = (await build({ entryPoints: [`${here}/videos/${name}.js`], bundle: true, write: false, format: "iife", loader: { ".json": "json", ".glb": "binary", ".bin": "binary", ".jpg": "dataurl", ".png": "dataurl" }, logLevel: "error" })).outputFiles[0].text;
const font = fs.readFileSync(`${here}/node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2`).toString("base64");
const html = `<!doctype html><style>@font-face{font-family:"Lilita One";src:url(data:font/woff2;base64,${font})}</style><body><script src="/v.js"></script>`;
const srv = http.createServer((q, r) => { r.setHeader("content-type", q.url === "/v.js" ? "text/javascript" : "text/html; charset=utf-8"); r.end(q.url === "/v.js" ? js : html); }).listen(0);
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"], protocolTimeout: 600000 });
const pg = await b.newPage(); pg.on("pageerror", (e) => { console.error("PAGE", e.message); process.exitCode = 1; }); pg.on("console", (m) => m.type() === "error" && console.error("PAGE", m.text()));
await pg.goto(`http://127.0.0.1:${srv.address().port}/`); await pg.evaluate(async () => { await document.fonts.load("40px \"Lilita One\""); await Promise.all(globalThis.READY ?? []); });
const shot = async (f) => Buffer.from((await pg.evaluate((n) => window.film.frame(n).toDataURL("image/jpeg", 0.94), f)).split(",")[1], "base64");
if (mode === "info") console.log(JSON.stringify(await pg.evaluate(() => ({ total: window.film.total, acts: window.film.acts.map((x) => x.from) }))));
else if (mode === "stills") { fs.mkdirSync(a[1], { recursive: true }); for (const f of a[0].split(",")) { const t0 = Date.now(); fs.writeFileSync(`${a[1]}/${f.padStart(4, "0")}.jpg`, await shot(+f)); console.log(f, Date.now() - t0, "ms"); } }
else {
  const [from, to, out] = [+a[0], +a[1], a[2]], tmp = out.replace(/\.mp4$/, ".tmp.mp4"), ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", tmp], { stdio: ["pipe", "inherit", "inherit"] });
  for (let f = from; f < to; f++) if (!ff.stdin.write(await shot(f))) await new Promise((r) => ff.stdin.once("drain", r));
  ff.stdin.end(); const c = await new Promise((r) => ff.on("exit", r)); if (c) process.exitCode = 1; else fs.renameSync(tmp, out);
}
await b.close(); srv.close();
