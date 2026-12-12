import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, Easing} from 'remotion';
import {C} from './CaseFile';
// Same shot as DeskThree, but with CSS 3D transforms (no WebGL): perspective camera on a DOM "desk".
const Doc: React.FC = () => (
  <div style={{width: 620, height: 877, background: C.paper, padding: '46px 44px', boxSizing: 'border-box', boxShadow: '0 40px 60px rgba(0,0,0,0.55), 0 8px 14px rgba(0,0,0,0.4)'}}>
    <div style={{fontFamily: 'Anton', fontSize: 34, color: '#1b1b1b'}}>UNITED STATES DISTRICT COURT</div>
    <div style={{fontFamily: "'Plex Mono'", fontWeight: 500, fontSize: 15, color: '#444', marginTop: 6}}>CASE NO. 1:24-CR-00014 · SEALED EXHIBIT A</div>
    <div style={{fontFamily: 'Inter', fontSize: 15, color: '#333', lineHeight: 1.5, marginTop: 22}}>On or about January 2024, an employee of the victim company received an invitation to a video conference in which every other participant, including the apparent chief financial officer, was a digitally generated likeness.</div>
    {Array.from({length: 12}).map((_, i) => (<div key={i} style={{height: 9, width: i % 4 === 3 ? '45%' : '100%', background: '#cfc7b6', marginTop: 14}} />))}
    <div style={{marginTop: 22, background: C.amber + 'aa', padding: '6px 6px', fontFamily: "'Plex Mono'", fontWeight: 500, fontSize: 17, color: '#111'}}>TOTAL TRANSFERRED: HK$200,000,000 (~US$25.6M)</div>
    <div style={{marginTop: 60, marginLeft: 330, width: 190, border: `4px solid ${C.deepRed}`, color: C.deepRed, fontFamily: 'Anton', fontSize: 40, textAlign: 'center', transform: 'rotate(-7deg)'}}>EVIDENCE</div>
  </div>
);
export const DeskCSS3D: React.FC = () => {
  const f = useCurrentFrame();
  const t = interpolate(f, [0, 300], [0, 1], {easing: Easing.inOut(Easing.sin)});
  const rotX = interpolate(t, [0, 1], [48, 34]);
  const rotZ = interpolate(t, [0, 1], [-6, 4]);
  const tz = interpolate(t, [0, 1], [-300, 40]);
  const tx = interpolate(t, [0, 1], [60, -40]);
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 55% 55%, #2a323d 0%, ${C.ink} 55%, #050608 100%)`, perspective: 1400, perspectiveOrigin: '50% 30%', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transformStyle: 'preserve-3d', transform: `translateX(${tx}px) translateZ(${tz}px) rotateX(${rotX}deg) rotateZ(${rotZ}deg)`}}>
        <div style={{position: 'absolute', left: 330, top: 120, width: 560, height: 790, background: '#cfc7b6', transform: 'rotate(-20deg)', boxShadow: '0 30px 50px rgba(0,0,0,0.5)'}} />
        <div style={{position: 'absolute', left: 860, top: 90, transform: `rotate(${6 + 1.5 * Math.sin(f / 60)}deg) translateZ(14px)`}}><Doc /></div>
        <div style={{position: 'absolute', left: 1470, top: 520, width: 46, height: 46, borderRadius: 23, background: `radial-gradient(circle at 35% 35%, #ffd68a, ${C.amber} 55%, #a86a08)`, transform: 'translateZ(30px)', boxShadow: '0 18px 14px rgba(0,0,0,0.5)'}} />
      </div>
      <div style={{position: 'absolute', right: 96, top: 80, fontFamily: "'Plex Mono'", fontWeight: 500, fontSize: 72, color: C.red}}>
        ${Math.round(interpolate(f, [30, 240], [0, 25600000], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})).toLocaleString('en-US')}
      </div>
      <div style={{position: 'absolute', left: 96, bottom: 40, fontFamily: 'Inter', fontSize: 24, color: C.muted}}>CSS 3D TEST · same shot, no WebGL</div>
    </AbsoluteFill>
  );
};
