// "The Rat Tail Bounty": same render pipeline as the Gimli short (world.ts posed per frame from story.ts).








import React, { useEffect, useMemo, useState } from "react";
import * as THREE from "three";
import { AbsoluteFill, continueRender, delayRender, getInputProps, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { EffectComposer } from "@react-three/postprocessing";
import { BlendFunction, BloomEffect, ToneMappingEffect, ToneMappingMode } from "postprocessing";
import { World } from "./world";
import { InkPass, noInkFallback } from "../bridge/ink";
import { LensBlur, GrainEffect } from "../bridge/lensblur";
import { GradeEffect, GRADES, GRADE_STRENGTH, gradeFor } from "../bridge/grade";
import { TOTAL, FLASH_AT, SHOTS, layersAt, dofAt, FPS, whipAt, POPS } from "./story";
import WORDS from "./words.json";

export const RATS_FRAMES = TOTAL;

/** A/B switches for test stills only (Remotion inputProps `{ post: { ink: false, ... } }`); everything is on by default. */
type PostToggles = { ink: boolean; lens: boolean; pre: boolean; bloom: boolean; grade: boolean; grain: boolean };
const toggles = (): PostToggles => ({ ink: true, lens: true, pre: true, bloom: true, grade: true, grain: false, ...((getInputProps() as { post?: Partial<PostToggles> }).post ?? {}) });

/** Bloom for emissive sources only (depth.md 6.4). Its MIP chain always starts at 540x960 (half of 1080x1920),
 *  whatever the output size, so the glow keeps the same size relative to the frame (e-fold ~30 px at 1080p,
 *  ~1.5 % of the frame height) at 540, 1080 and 1440 widths. ADD blend: HDR-safe (SCREEN darkens values > 1). */
const makeBloom = () => {
  const b = new BloomEffect({ blendFunction: BlendFunction.ADD, intensity: 0.5, luminanceThreshold: 1.0, luminanceSmoothing: 0.2, mipmapBlur: true, levels: 6, radius: 0.6 });
  const mip = b.mipmapBlurPass;
  const setSize = mip.setSize.bind(mip);
  mip.setSize = (w: number, h: number) => setSize(Math.round((1920 * w) / Math.max(h, 1)), 1920);
  return b;
};

const fwd = new THREE.Vector3(), fpt = new THREE.Vector3();

const Inner: React.FC<{ id: number }> = ({ id }) => {
  const f = useCurrentFrame();
  const { camera, scene } = useThree();
  const world = useMemo(() => new World(), []);
  const target = useMemo(() => new THREE.Vector3(), []);
  const on = useMemo(toggles, []);
  const fx = useMemo(() => ({
    ink: new InkPass(scene, camera as THREE.PerspectiveCamera),
    lens: new LensBlur({ maxCoC: 24, nearScale: 1.2 }),
    bloom: makeBloom(),
    tone: new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }),
    grade: new GradeEffect(GRADES.day, GRADE_STRENGTH.day),
    grain: new GrainEffect({ amount: 0.025, cellPx: 1.5 }), // film grain, OFF by default (inputProps post.grain): the reference measures no grain and it quadruples the file size
  }), [camera, scene]);
  useEffect(() => () => fx.ink.dispose(), [fx]);
  const post = useMemo(() => (
    <EffectComposer multisampling={4}>
      {on.ink ? <primitive object={fx.ink} dispose={null} /> : null}
      {on.lens && on.pre ? <primitive object={fx.lens.pre} dispose={null} /> : null}
      {on.lens ? <primitive object={fx.lens.main} dispose={null} /> : null}
      {on.bloom ? <primitive object={fx.bloom} dispose={null} /> : null}
      <primitive object={fx.tone} dispose={null} />
      {on.grade ? <primitive object={fx.grade} dispose={null} /> : null}
      {on.grain ? <primitive object={fx.grain} dispose={null} /> : null}
    </EffectComposer>
  ), [fx, on]);
  const cam = camera as THREE.PerspectiveCamera;
  target.copy(world.update(id, f, cam, scene));
  noInkFallback(world.root);
  // thin-lens focus: distance along the view axis to the shot's focus point (default: the camera's look target)
  const d = dofAt(f);
  cam.getWorldDirection(fwd);
  if (d.focus) fpt.set(...d.focus()); else fpt.copy(target);
  fx.lens.focus = Math.max(0.3, fpt.sub(cam.position).dot(fwd));
  fx.lens.cInf = d.cInf;
  gradeFor(fx.grade, SHOTS[id - 1].light);
  fx.grain.seed = f; // deterministic per frame
  return (
    <>
      <primitive object={world.root} dispose={null} />
      {post}
    </>
  );
};

/** test stills only: inputProps `{ post: { dpr: 0.5 } }` forces the WebGL buffer size (R3F clamps dpr to >= 1 by default) */
const dprOverride = () => (getInputProps() as { post?: { dpr?: number } }).post?.dpr;
const ShotView: React.FC<{ id: number; alpha: number }> = ({ id, alpha }) => (
  <AbsoluteFill style={{ opacity: alpha }}>
    <ThreeCanvas width={1080} height={1920} {...(dprOverride() ? { dpr: dprOverride() } : {})} shadows gl={{ antialias: false, stencil: false, powerPreference: "high-performance", toneMappingExposure: 1.0 }}
      camera={{ fov: 40, near: 0.2, far: 1500 }}>
      <Inner id={id} />
    </ThreeCanvas>
  </AbsoluteFill>
);


/** one word at a time, white bold with a black outline, lower middle; hard swap on each word onset (style bible) */
const Caption: React.FC<{ f: number }> = ({ f }) => {
  const t = f / FPS, W = WORDS as { word: string; start: number; end: number }[];
  let i = -1;
  for (let k = 0; k < W.length; k++) if (W[k].start - 1 / FPS <= t) i = k;
  if (i < 0 || t > W[i].end + 0.35) return null;
  const age = f - Math.round(W[i].start * FPS), sc = age < 3 ? 1.14 - 0.045 * age : 1;
  const word = W[i].word; // reference keeps case and punctuation
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", paddingTop: 1300 }}>
      <div style={{ fontFamily: "'DejaVu Sans', Arial, sans-serif", fontWeight: 900, fontSize: 74, color: "#ffffff", WebkitTextStroke: "9px #000000",
        paintOrder: "stroke fill", transform: `scale(${sc})`, letterSpacing: 1, textShadow: "0 3px 0 rgba(0,0,0,0.35)" }}>{word}</div>
    </AbsoluteFill>
  );
};


/** number pops: screen space, centred, width-fitted so the overshoot never leaves the safe area (x 6-94 %) */
const Pops: React.FC<{ f: number }> = ({ f }) => {
  const t = f / FPS;
  return (<>{POPS.filter((p) => t >= p[0] && t < p[1]).map((p) => {
    const age = (t - p[0]) * FPS, sc = age < 4 ? 0.3 + 0.85 * (age / 4) : age < 7 ? 1.15 - 0.05 * (age - 4) : 1;
    const fs = Math.min(150, (0.74 * 1080) / (0.78 * p[2].length));
    return (
      <AbsoluteFill key={p[2]} style={{ justifyContent: "flex-start", alignItems: "center", paddingTop: Math.round(p[3] * 1920 - fs / 2) }}>
        <div style={{ fontFamily: "'DejaVu Sans', Arial, sans-serif", fontWeight: 900, fontSize: fs, color: p[4], WebkitTextStroke: `${Math.round(fs * 0.11)}px #000000`,
          paintOrder: "stroke fill", whiteSpace: "nowrap", transform: `scale(${sc.toFixed(3)}) rotate(-3deg)`, textShadow: "0 6px 0 rgba(0,0,0,0.35)" }}>{p[2]}</div>
      </AbsoluteFill>
    );
  })}</>);
};

export const RatsShort: React.FC = () => {
  const f = useCurrentFrame();
  const flash = f >= FLASH_AT && f < FLASH_AT + 4 ? [0.55, 0.35, 0.2, 0.08][f - FLASH_AT] : 0;
  const whip = Math.abs(whipAt(f)); // motion blur on whip pans
  return (
    <AbsoluteFill style={{ background: "#cfe3f2" }}>
      <AbsoluteFill style={{ filter: whip > 0.05 ? `blur(${(whip * 16).toFixed(1)}px)` : undefined }}>
        {layersAt(f).map((l, i) => <ShotView key={i ? "over" : "base"} id={l.id} alpha={l.alpha} />)}
      </AbsoluteFill>
      {flash > 0 && <AbsoluteFill style={{ background: "#ffffff", opacity: flash }} />}
      <Pops f={f} />
      <Caption f={f} />
    </AbsoluteFill>
  );
};
