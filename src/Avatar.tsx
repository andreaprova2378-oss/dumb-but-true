import React, { useEffect, useRef } from "react";
import { AbsoluteFill } from "remotion";
import { Pen, bodyFront, INK, SKINS } from "./videos/bridge/toon";

// channel avatar: the captain mascot, head and shoulders, on a sky disc with a red tail fin
export const Avatar: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const g = ref.current!.getContext("2d")!;
    g.fillStyle = "#3e7fd2"; g.fillRect(0, 0, 1000, 1000);
    const gr = g.createRadialGradient(500, 420, 80, 500, 500, 640); gr.addColorStop(0, "#9cc8f2"); gr.addColorStop(1, "#3373cc");
    g.fillStyle = gr; g.beginPath(); g.arc(500, 500, 500, 0, Math.PI * 2); g.fill();
    for (const [x, y, r] of [[170, 760, 120], [300, 820, 140], [760, 790, 130], [880, 720, 110]]) { g.fillStyle = "#ffffff"; g.beginPath(); g.ellipse(x, y, r, r * 0.6, 0, 0, Math.PI * 2); g.fill(); }
    g.save(); g.translate(-273, -240); g.scale(2.4, 2.4);
    bodyFront(new Pen(g), { jacket: "#24345e", pants: "#24345e", boots: INK, hat: "cap", cap: "#24345e", buttons: "#e8c45a", moustache: "#9a9a9a", skin: SKINS[0] },
      { mode: "stand", expr: "grin", light: -Math.PI * 0.75, seed: 3 });
    g.restore();
  }, []);
  return <AbsoluteFill><canvas ref={ref} width={1000} height={1000} style={{ width: 1000, height: 1000 }} /></AbsoluteFill>;
};
