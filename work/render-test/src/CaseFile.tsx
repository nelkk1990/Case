import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing, getInputProps} from 'remotion';
// LITE=1 strips blur-based effects (box-shadow, text-shadow glow, SVG drop-shadow) to measure their cost
const LITE = (getInputProps() as any).lite === true;
const NOCAM = (getInputProps() as any).nocam === true;
const sh = (v: string) => (LITE ? 'none' : v);

export const C = {ink:'#0E1116', slate:'#1A2029', paper:'#EDE6D6', muted:'#8B95A5', red:'#E5484D', deepRed:'#B4232A', amber:'#F5A524', cyan:'#4CC9F0', green:'#3DD68C'};
const mono = "'Plex Mono', monospace", anton = "'Anton', sans-serif", inter = "'Inter', sans-serif";
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const Sheet: React.FC<{x:number;y:number;w:number;h:number;rot:number;op:number}> = ({x,y,w,h,rot,op}) => (
  <div style={{position:'absolute', left:x, top:y, width:w, height:h, background:'#d9d1c0', opacity:op, transform:`rotate(${rot}deg)`, borderRadius:4, padding:'48px 44px', boxSizing:'border-box', boxShadow: sh('0 30px 80px rgba(0,0,0,0.6)')}}>
    <div style={{height:22, width:'55%', background:'#2a2a2a', marginBottom:28}} />
    {Array.from({length:14}).map((_,i)=>(<div key={i} style={{height:9, width: i%5===4?'45%':'100%', background:'#555', marginBottom:17}} />))}
  </div>
);

const Desk: React.FC<{f:number}> = ({f}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 45%, #18202b 0%, ${C.ink} 62%, #07090c 100%)`}}>
    {/* faint ruled grid on the desk */}
    <svg width={1920} height={1080} style={{position:'absolute', opacity:0.07}}>
      <defs><pattern id="g" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke={C.muted} strokeWidth="1"/></pattern></defs>
      <rect width="1920" height="1080" fill="url(#g)"/>
    </svg>
    {/* background paper documents, tilted, slow parallax */}
    <Sheet x={1180 - f*0.15} y={600} w={560} h={720} rot={-8} op={0.11} />
    <Sheet x={120 + f*0.1} y={660} w={480} h={620} rot={6} op={0.08} />
  </AbsoluteFill>
);

const LossCounter: React.FC<{f:number}> = ({f}) => {
  const target = 25_600_000;
  // ticks in steps (like 15 transfers), each with ease-out
  const p = interpolate(f, [60, 330], [0, 1], {...clamp, easing: Easing.bezier(0.3, 0, 0.2, 1)});
  const v = Math.round(target * p);
  const pulse = f > 330 && f < 345 ? 1 + 0.06 * Math.sin(((f - 330) / 15) * Math.PI) : 1;
  const op = interpolate(f, [40, 55], [0, 1], clamp);
  return (
    <div style={{position:'absolute', right:96, top:80, textAlign:'right', opacity: op}}>
      <div style={{fontFamily: mono, fontSize: 24, color: C.muted, letterSpacing: 4}}>TOTAL LOST</div>
      <div style={{fontFamily: mono, fontWeight: 500, fontSize: 88, color: C.red, transform:`scale(${pulse})`, transformOrigin:'right center', fontVariantNumeric:'tabular-nums', textShadow: sh(`0 0 24px ${C.red}55`)}}>
        ${v.toLocaleString('en-US')}
      </div>
    </div>
  );
};

const Title: React.FC<{f:number; fps:number}> = ({f, fps}) => {
  const s = spring({frame: f, fps, config: {damping: 200}});
  return (
    <div style={{position:'absolute', left:96, top:80, transform:`translateX(${(1 - s) * -60}px)`, opacity: s}}>
      <div style={{fontFamily: mono, fontSize: 26, color: C.muted, letterSpacing: 6}}>CASE 014 · DEEPFAKE CFO</div>
      <div style={{fontFamily: anton, fontSize: 150, lineHeight: 1.0, color: C.paper, letterSpacing: 2, marginTop: 8}}>THE VIDEO CALL</div>
      <div style={{fontFamily: anton, fontSize: 64, color: C.amber, letterSpacing: 3, marginTop: 6}}>EXHIBIT A</div>
    </div>
  );
};

const Typed: React.FC<{f:number}> = ({f}) => {
  const lines = [
    {t: 'JAN 2024 · 10:12 HKT', c: C.muted},
    {t: '"We need a confidential transaction.', c: C.paper},
    {t: ' Join the video call. The CFO is on it."', c: C.paper},
  ];
  const cps = 1.6; // characters per frame (~48/s)
  let budget = Math.max(0, (f - 50) * cps);
  return (
    <div style={{position:'absolute', left:96, top:430, width: 1050, padding:'36px 40px', background: C.slate, borderLeft:`6px solid ${C.red}`, borderRadius: 10, boxShadow: sh('0 30px 60px rgba(0,0,0,0.45)'), opacity: interpolate(f,[35,50],[0,1],clamp)}}>
      {lines.map((l, i) => {
        const n = Math.min(l.t.length, Math.floor(budget)); budget -= l.t.length;
        const showCaret = n < l.t.length && n >= 0 && budget > -l.t.length;
        return (
          <div key={i} style={{fontFamily: mono, fontSize: i === 0 ? 26 : 40, color: l.c, minHeight: i===0?40:56, whiteSpace:'pre'}}>
            {l.t.slice(0, Math.max(0, n))}
            {showCaret && Math.floor(f / 8) % 2 === 0 ? <span style={{color: C.cyan}}>▌</span> : null}
          </div>
        );
      })}
      {/* amber underline draws under 'confidential' */}
      <div style={{position:'absolute', left: 40 + 11*24, top: 36+40+54, height: 4, background: C.amber, width: interpolate(f,[150,175],[0, 12*24],clamp)}} />
    </div>
  );
};

const RedFlag: React.FC<{f:number; fps:number}> = ({f, fps}) => {
  const start = 175;
  const s = spring({frame: f - start, fps, config: {damping: 9, stiffness: 120, mass: 0.8}});
  const y = interpolate(s, [0, 1], [-420, 0]);
  const stamp = spring({frame: f - start - 14, fps, config: {damping: 12}});
  if (f < start) return null;
  return (
    <div style={{position:'absolute', left: 1000, top: 330}}>
      <svg width={90} height={130} style={{transform:`translateY(${y}px)`, filter: sh('drop-shadow(0 12px 10px rgba(0,0,0,0.5))')}}>
        <line x1="45" y1="50" x2="45" y2="128" stroke="#c9c9c9" strokeWidth="5" strokeLinecap="round"/>
        <circle cx="45" cy="38" r="32" fill={C.amber}/>
        <circle cx="35" cy="28" r="9" fill="#fff" opacity="0.35"/>
      </svg>
      <div style={{position:'absolute', left: 92, top: 18, whiteSpace:'nowrap', fontFamily: anton, fontSize: 46, color: C.amber, border:`4px solid ${C.amber}`, padding:'2px 16px', transform:`rotate(-6deg) scale(${interpolate(stamp,[0,1],[1.8,1])})`, opacity: stamp, letterSpacing: 3}}>RED FLAG 1/5</div>
    </div>
  );
};

const Node: React.FC<{x:number; y:number; label:string; sub:string; color:string; op:number}> = ({x, y, label, sub, color, op}) => (
  <div style={{position:'absolute', left: x - 150, top: y - 55, width: 300, height: 110, background: C.slate, border:`2px solid ${color}`, borderRadius: 12, opacity: op, display:'flex', flexDirection:'column', justifyContent:'center', alignItems:'center', boxShadow: sh('0 20px 40px rgba(0,0,0,0.45)')}}>
    <div style={{fontFamily: inter, fontWeight: 700, fontSize: 30, color: C.paper}}>{label}</div>
    <div style={{fontFamily: mono, fontSize: 22, color: C.muted, marginTop: 4}}>{sub}</div>
  </div>
);

const MoneyFlow: React.FC<{f:number}> = ({f}) => {
  const a = {x: 340, y: 880}, b = {x: 1480, y: 880};
  const op = interpolate(f, [230, 250], [0, 1], clamp);
  const draw = interpolate(f, [255, 330], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const x0 = a.x + 150, x2 = b.x - 150, cx = (a.x + b.x) / 2, cy = a.y - 280;
  const t = draw;
  const px = (1-t)*(1-t)*x0 + 2*(1-t)*t*cx + t*t*x2;
  const py = (1-t)*(1-t)*a.y + 2*(1-t)*t*cy + t*t*b.y;
  const x1 = px;
  const path = `M ${x0} ${a.y} Q ${cx} ${cy} ${x2} ${b.y}`;
  const amountOp = interpolate(f, [300, 320], [0, 1], clamp);
  return (
    <>
      <svg width={1920} height={1080} style={{position:'absolute', left:0, top:0, opacity: op}}>
        <defs><clipPath id="reveal"><rect x={0} y={0} width={Math.max(0, x1)} height={1080} /></clipPath></defs>
        <path d={path} fill="none" stroke={C.cyan} strokeWidth={5} strokeLinecap="round" strokeDasharray="2 16" strokeDashoffset={-f * 1.5}
          clipPath="url(#reveal)" />
        <circle cx={px} cy={py} r={draw>0&&draw<1?10:0} fill={C.cyan} style={{filter: sh(`drop-shadow(0 0 8px ${C.cyan})`)}} />
      </svg>
      <div style={{position:'absolute', left: cx - 160, top: a.y - 210, width: 320, textAlign:'center', fontFamily: mono, fontWeight: 500, fontSize: 34, color: C.cyan, opacity: amountOp}}>15 transfers →</div>
      <Node x={a.x} y={a.y} label="COMPANY ACCT" sub="Hong Kong" color={C.muted} op={op} />
      <Node x={b.x} y={b.y} label="5 MULE ACCTS" sub="HK banks · ****4417" color={C.red} op={interpolate(f,[240,260],[0,1],clamp)} />
    </>
  );
};

export const CaseFile: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const cam = NOCAM ? 1 : interpolate(f, [0, 450], [1.0, 1.045]);
  const fadeOut = interpolate(f, [430, 450], [1, 0], clamp);
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <AbsoluteFill style={{transform: NOCAM ? 'none' : `scale(${cam}) translateX(${-f * 0.04}px)`, opacity: fadeOut}}>
        <Desk f={f} />
        <Title f={f} fps={fps} />
        <Typed f={f} />
        <RedFlag f={f} fps={fps} />
        <MoneyFlow f={f} />
        <LossCounter f={f} />
        <div style={{position:'absolute', left: 96, bottom: 40, fontFamily: inter, fontSize: 24, color: C.muted}}>RECONSTRUCTION · based on Hong Kong Police briefing, Feb 2024 (test scene)</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
