import React from 'react';
import {interpolate, Easing, useCurrentFrame, staticFile, Img} from 'remotion';

export const C = {
  amber: '#F2A93B', amberDeep: '#C98318', bone: '#E9E2D3', grey: '#8D969E', ink: '#0A0C0E',
};
export const MONO = "'Plex Mono', monospace";
export const COND = "'Anton', sans-serif";
export const SANS = "'Inter', sans-serif";

export const ez = Easing.bezier(0.45, 0, 0.25, 1);
export const lerp = (f: number, a: number, b: number, from: number, to: number, e = ez) =>
  interpolate(f, [a, b], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
// multi-key interpolation
export const keys = (f: number, ks: number[], vs: number[]) =>
  interpolate(f, ks, vs, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ez});

// ---------- 3D camera stage --------------------------------------------------
export type Cam = {x: number; y: number; z: number; rx: number; rz: number; ry?: number};
export const Stage: React.FC<{cam: Cam; children: React.ReactNode; persp?: number; bg?: string}> = ({cam, children, persp = 2200, bg = '#050607'}) => (
  <div style={{position: 'absolute', inset: 0, overflow: 'hidden', background: bg, perspective: persp, perspectiveOrigin: '50% 45%'}}>
    <div style={{position: 'absolute', left: 0, top: 0, transformOrigin: '0 0', transformStyle: 'preserve-3d',
      transform: `translate(960px,540px) scale(${cam.z}) rotateX(${cam.rx}deg) rotateY(${cam.ry ?? 0}deg) rotateZ(${cam.rz}deg) translate(${-cam.x}px,${-cam.y}px)`}}>
      {children}
    </div>
  </div>
);

// a camera that eases between keyframes over the shot (with slight handheld drift)
export const useCam = (ks: number[], cams: Cam[], drift = 1): Cam => {
  const f = useCurrentFrame();
  const g = (k: keyof Cam) => keys(f, ks, cams.map((c) => (c[k] as number) ?? 0));
  const t = f / 30;
  return {
    x: g('x') + drift * (6 * Math.sin(t * 1.1) + 3 * Math.sin(t * 2.7)),
    y: g('y') + drift * (5 * Math.cos(t * 1.3) + 2 * Math.sin(t * 3.1)),
    z: g('z'), rx: g('rx') + drift * 0.15 * Math.sin(t * 0.9), rz: g('rz') + drift * 0.08 * Math.sin(t * 1.7), ry: g('ry'),
  };
};

// ---------- desk world --------------------------------------------------------
export const Desk: React.FC<{w?: number; h?: number; x?: number; y?: number}> = ({w = 9000, h = 5600, x = -3000, y = -1300}) => (
  <Img src={staticFile('img/desk.png')} style={{position: 'absolute', left: x, top: y, width: w, height: h, filter: 'brightness(0.55) saturate(0.7)'}} />
);

// paper with optional far-edge defocus (pre-blurred copy masked in)
export const Paper: React.FC<{src: string; w: number; h: number; x?: number; y?: number; rot?: number; focus?: [number, number]; children?: React.ReactNode; dim?: number; soft?: number}> =
  ({src, w, h, x = 0, y = 0, rot = 0, focus, children, dim = 1, soft = 14}) => {
    const fy0 = focus ? (focus[0] / h) * 100 : 0, fy1 = focus ? (focus[1] / h) * 100 : 100;
    const mask = `linear-gradient(to bottom, black 0%, black ${Math.max(0, fy0 - soft)}%, transparent ${fy0}%, transparent ${fy1}%, black ${Math.min(100, fy1 + 16)}%, black 100%)`;
    return (
      <div style={{position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${rot}deg)`, boxShadow: '0 40px 120px rgba(0,0,0,0.85), 0 6px 18px rgba(0,0,0,0.6)', filter: `brightness(${dim})`}}>
        <Img src={staticFile(`img/${src}.jpg`)} style={{position: 'absolute', inset: 0, width: w, height: h}} />
        {focus && <Img src={staticFile(`img/${src}_blur.jpg`)} style={{position: 'absolute', inset: 0, width: w, height: h, WebkitMaskImage: mask, maskImage: mask}} />}
        {children}
      </div>
    );
  };

// highlighter sweep (amber, multiply) in paper pixel coords
export const Hi: React.FC<{x0: number; y0: number; x1: number; y1: number; start: number; dur?: number; op?: number}> = ({x0, y0, x1, y1, start, dur = 14, op = 0.85}) => {
  const f = useCurrentFrame();
  const p = lerp(f, start, start + dur, 0, 1, Easing.bezier(0.3, 0, 0.2, 1));
  return <div style={{position: 'absolute', left: x0 - 10, top: y0 - 6, height: y1 - y0 + 12, width: (x1 - x0 + 20) * p, background: C.amber, opacity: op, mixBlendMode: 'multiply',
    borderRadius: '6px 14px 10px 8px', filter: 'blur(0.6px)'}} />;
};
// drawn box (marker) around a region
export const Box: React.FC<{x0: number; y0: number; x1: number; y1: number; start: number; dur?: number; sw?: number}> = ({x0, y0, x1, y1, start, dur = 16, sw = 9}) => {
  const f = useCurrentFrame();
  const p = lerp(f, start, start + dur, 0, 1);
  const w = x1 - x0, h = y1 - y0, per = 2 * (w + h);
  return <svg style={{position: 'absolute', left: x0 - 20, top: y0 - 20, overflow: 'visible'}} width={w + 40} height={h + 40}>
    <rect x={20} y={20} width={w} height={h} rx={14} fill="none" stroke={C.amber} strokeWidth={sw} strokeDasharray={per} strokeDashoffset={per * (1 - p)} strokeLinecap="round" style={{filter: 'drop-shadow(0 0 6px rgba(242,169,59,0.6))'}} />
  </svg>;
};

// lamp pool + vignette over a desk shot (screen-space)
export const Lamp: React.FC<{cx?: number; cy?: number; r?: number; k?: number}> = ({cx = 46, cy = 46, r = 62, k = 0.9}) => (
  <>
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse ${r}% ${r * 1.15}% at ${cx}% ${cy}%, rgba(0,0,0,0) 0%, rgba(0,0,0,${0.35 * k}) 55%, rgba(0,0,0,${0.88 * k}) 100%)`}} />
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse 50% 50% at ${cx}% ${cy}%, rgba(255,190,110,0.10), rgba(255,190,110,0) 70%)`, mixBlendMode: 'screen'}} />
  </>
);

// ---------- text system (5 styles) ---------------------------------------------
export type Trust = 'RECORD' | 'ALLEGE' | 'RECON' | 'CLAIM';
const trustLabel: Record<Trust, string> = {RECORD: 'COURT RECORD', ALLEGE: 'PROSECUTORS ALLEGE', RECON: 'RECONSTRUCTION', CLAIM: 'HER POSITION'};
export const Bug: React.FC<{kind: Trust; sub?: string; delay?: number}> = ({kind, sub, delay = 3}) => {
  const f = useCurrentFrame();
  const o = lerp(f, delay, delay + 6, 0, 1);
  const sq: React.CSSProperties = kind === 'RECORD' ? {background: C.bone} : kind === 'ALLEGE' ? {border: `3px solid ${C.amber}`} :
    kind === 'RECON' ? {border: `3px dashed ${C.grey}`} : {background: `repeating-linear-gradient(45deg, ${C.grey} 0 3px, transparent 3px 7px)`};
  return <>
  <div style={{position: 'absolute', left: 0, top: 0, width: 1500, height: 330, opacity: o, background: 'radial-gradient(ellipse 100% 100% at 0% 0%, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.7) 48%, transparent 80%)'}} />
  <div style={{position: 'absolute', left: 60, top: 50, display: 'flex', alignItems: 'center', gap: 20, opacity: o, fontFamily: MONO, fontWeight: 500, background: 'rgba(6,7,8,0.74)', padding: '12px 22px 14px 18px', borderRadius: 6, boxShadow: '0 4px 30px rgba(0,0,0,0.5)'}}>
    <div style={{width: 32, height: 32, flexShrink: 0, ...sq}} />
    <div>
      <div style={{fontSize: 48, letterSpacing: 4, color: kind === 'ALLEGE' ? C.amber : C.bone, textShadow: '0 2px 10px rgba(0,0,0,0.9)'}}>{trustLabel[kind]}</div>
      {sub && <div style={{fontSize: 38, letterSpacing: 1.5, color: '#d6dbdd', marginTop: 4, textShadow: '0 2px 8px rgba(0,0,0,0.9)'}}>{sub}</div>}
    </div>
  </div></>;
};
export const Source: React.FC<{text: string; delay?: number}> = ({text, delay = 6}) => {
  const f = useCurrentFrame();
  const w = lerp(f, delay, delay + 10, 0, 1);
  return <><div style={{position: 'absolute', left: 0, bottom: 0, width: 1920, height: 250, opacity: w, background: 'radial-gradient(ellipse 100% 100% at 0% 100%, rgba(0,0,0,0.92), rgba(0,0,0,0.65) 50%, transparent 80%)'}} />
  <div style={{position: 'absolute', left: 78, bottom: 56, fontFamily: MONO, fontWeight: 500, fontSize: 40, letterSpacing: 1.5, color: '#dde1e3', display: 'flex', alignItems: 'center', gap: 14, textShadow: '0 2px 8px rgba(0,0,0,0.95)'}}>
    <div style={{width: 46 * w, height: 2, background: C.amber}} />
    <span style={{opacity: w, background: 'rgba(6,7,8,0.74)', padding: '6px 14px', borderRadius: 5}}>{text}</span>
  </div></>;
};
// typewriter text
export const Type: React.FC<{text: string; start: number; cps?: number; style?: React.CSSProperties; caret?: boolean}> = ({text, start, cps = 28, style, caret = true}) => {
  const f = useCurrentFrame();
  const n = Math.max(0, Math.floor(((f - start) / 30) * cps));
  const shown = text.slice(0, n);
  const blink = Math.floor(f / 8) % 2 === 0;
  return <span style={style}>{shown}{caret && n < text.length + 20 && n > 0 ? <span style={{opacity: blink ? 1 : 0}}>▍</span> : null}</span>;
};
export const DateChip: React.FC<{text: string; start?: number}> = ({text, start = 4}) => (
  <div style={{position: 'absolute', left: 84, bottom: 110, fontFamily: MONO, fontWeight: 500, fontSize: 54, letterSpacing: 6, color: C.bone, textShadow: '0 2px 14px rgba(0,0,0,0.95)'}}>
    <Type text={text} start={start} cps={22} />
  </div>
);
export const Fade: React.FC<{inF?: number; outAt?: number; outF?: number; children: React.ReactNode}> = ({inF = 0, outAt, outF = 6, children}) => {
  const f = useCurrentFrame();
  let o = inF ? lerp(f, 0, inF, 0, 1) : 1;
  if (outAt !== undefined) o *= lerp(f, outAt, outAt + outF, 1, 0);
  return <div style={{position: 'absolute', inset: 0, opacity: o}}>{children}</div>;
};
