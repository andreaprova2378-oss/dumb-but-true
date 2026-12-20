import React, { useEffect, useRef } from "react";
import { AbsoluteFill, getInputProps } from "remotion";
import { Pen, bodyFront, INK, SKINS, KID, Outfit, Expr, FrontOpts } from "./videos/bridge/toon";

// YouTube banner 2560x1440: everything that matters sits in the 1546x423 centre safe area (TV shows the whole frame)
const NAVY = "#24345e";
const CAST: [Outfit, Expr, FrontOpts["prop"] | null, number][] = [
  [{ jacket: "#e2852f", pants: "#3b4a6b", boots: "#5a3b2a", hat: "cap", cap: "#e2453c", skin: SKINS[1] }, "laugh", null, 2],
  [{ jacket: NAVY, pants: NAVY, boots: INK, hat: "cap", cap: NAVY, buttons: "#e8c45a", moustache: "#9a9a9a", skin: SKINS[0] }, "grin", null, 3],
  [{ ...KID, jacket: "#3f6fb5", cap: "#efb72f", skin: SKINS[2] }, "grin", "icecream", 5],
  [{ jacket: "#f4f1ea", pants: "#c0353a", boots: INK, hat: "cap", cap: "#c0353a", skin: SKINS[2] }, "shock", null, 6],
];
export const Banner: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null);
  const name = (getInputProps() as { name?: string }).name ?? "DUMB BUT TRUE";
  useEffect(() => {
    const g = ref.current!.getContext("2d")!, p = new Pen(g);
    const sky = g.createLinearGradient(0, 0, 0, 1440); sky.addColorStop(0, "#3373cc"); sky.addColorStop(0.55, "#6a9fe0"); sky.addColorStop(1, "#b8d0ec");
    g.fillStyle = sky; g.fillRect(0, 0, 2560, 1440);
    const cloud = (x: number, y: number, s: number) => { for (const [dx, dy, r] of [[-1, 0.2, 0.8], [-0.35, -0.25, 1], [0.4, -0.1, 0.9], [1.05, 0.25, 0.7], [0, 0.35, 1.2]]) { g.fillStyle = "#ffffff"; g.beginPath(); g.ellipse(x + dx * 110 * s, y + dy * 80 * s, 120 * r * s, 85 * r * s, 0, 0, Math.PI * 2); g.fill(); } };
    cloud(420, 560, 1.3); cloud(2180, 520, 1.4); cloud(1280, 1180, 2.2); cloud(250, 1100, 1.6); cloud(2350, 1080, 1.7);
    // paper airplane crossing the sky, dashed trail
    g.setLineDash([26, 22]); g.lineWidth = 9; g.strokeStyle = "rgba(255,255,255,0.85)";
    g.beginPath(); g.moveTo(1250, 650); g.quadraticCurveTo(1450, 500, 1640, 520); g.stroke(); g.setLineDash([]);
    g.save(); g.translate(1630, 470); g.scale(0.45, 0.45); g.rotate(-0.12);
    p.poly([[40, 170], [560, 110], [250, 190]], "#ffffff", 10); p.poly([[250, 190], [560, 110], [300, 250]], "#dfe6f0", 10); p.poly([[40, 170], [250, 190], [210, 215]], "#c7d1df", 8);
    g.restore();
    // title (two lines) + tagline on the left of the 1546x423 safe area, cast on the right
    const words = name.split(" "), l1 = words.slice(0, -1).join(" ") || name, l2 = words.length > 1 ? words[words.length - 1] : "";
    g.textAlign = "left"; g.textBaseline = "middle"; g.lineJoin = "round";
    g.font = '900 150px "DejaVu Sans", Arial, sans-serif'; g.lineWidth = 30; g.strokeStyle = "#111";
    for (const [txt, y] of [[l1, 610], [l2, 755]] as const) { if (!txt) continue; g.strokeText(txt, 560, y); g.fillStyle = "#ffffff"; g.fillText(txt, 560, y); }
    g.font = '900 50px "DejaVu Sans", Arial, sans-serif'; g.lineWidth = 14;
    g.strokeText("TRUE STORIES THAT SOUND MADE UP", 566, 870); g.fillStyle = "#ffd84a"; g.fillText("TRUE STORIES THAT SOUND MADE UP", 566, 870);
    const xs = [1560, 1700, 1840, 1985], sc = 0.38;
    CAST.forEach(([o, e, prop, seed], i) => {
      g.save(); g.translate(xs[i] - 300 * sc, 930 - 975 * sc); g.scale(sc, sc);
      bodyFront(new Pen(g), o, { mode: "stand", expr: e, prop: prop ?? null, light: -Math.PI * 0.75, seed, wave: i === 0 || i === 3 ? 0.8 : undefined });
      g.restore();
    });
  }, [name]);
  return <AbsoluteFill><canvas ref={ref} width={2560} height={1440} style={{ width: 2560, height: 1440 }} /></AbsoluteFill>;
};
