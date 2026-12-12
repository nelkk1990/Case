import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
const RED='#E5484D', AMBER='#F5A524', CYAN='#3DD6F5', DESK='#0E1116';
const fmt=(n:number)=>'$'+Math.round(n).toLocaleString('en-US');
export const CaseFile: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const loss = interpolate(f,[20,140],[0,243000000],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:Easing.out(Easing.cubic)});
  const path = 'M 300 700 C 600 400, 900 900, 1200 600 S 1600 300, 1700 500';
  const draw = interpolate(f,[60,200],[1,0],{extrapolateLeft:'clamp',extrapolateRight:'clamp'});
  const pins=[{x:300,y:700,t:70,l:'FAKE SUPPORT CALL'},{x:1200,y:600,t:130,l:'SEED PHRASE ASKED'},{x:1700,y:500,t:190,l:'FUNDS SPLIT x14'}];
  const words='THEY NEVER HACKED A THING'.split(' ');
  return (
    <AbsoluteFill style={{background:`radial-gradient(circle at 50% 40%, #1a2030, ${DESK})`,fontFamily:'Inter, DejaVu Sans, sans-serif'}}>
      <svg width={1920} height={1080} style={{position:'absolute'}}>
        {Array.from({length:40}).map((_,i)=>(<line key={i} x1={i*50} y1={0} x2={i*50} y2={1080} stroke={CYAN} strokeOpacity={0.05}/>))}
        <path d={path} fill="none" stroke={CYAN} strokeWidth={5} strokeDasharray="2 14" strokeLinecap="round" pathLength={1} style={{strokeDasharray:'0.004 0.012'}} strokeDashoffset={0} opacity={0.9}
          mask="url(#m)"/>
        <defs><mask id="m"><path d={path} fill="none" stroke="#fff" strokeWidth={12} pathLength={1} strokeDasharray="1 1" strokeDashoffset={draw}/></mask></defs>
      </svg>
      {pins.map((p,i)=>{const s=spring({frame:f-p.t,fps,config:{damping:12}});return (
        <div key={i} style={{position:'absolute',left:p.x-12,top:p.y-12,transform:`scale(${s})`}}>
          <div style={{width:24,height:24,borderRadius:12,background:AMBER,boxShadow:`0 0 0 6px ${AMBER}44`}}/>
          <div style={{marginTop:10,marginLeft:-40,background:AMBER,color:'#111',padding:'6px 12px',fontWeight:800,fontSize:22,fontFamily:'IBM Plex Mono, DejaVu Sans Mono, monospace',whiteSpace:'nowrap',transform:'rotate(-2deg)'}}>⚑ {p.l}</div>
        </div>);})}
      <div style={{position:'absolute',right:80,top:60,border:`3px solid ${RED}`,padding:'14px 28px',background:'#00000088'}}>
        <div style={{color:RED,fontSize:22,letterSpacing:4,fontFamily:'DejaVu Sans Mono, monospace'}}>LOSS COUNTER</div>
        <div style={{color:'#fff',fontSize:84,fontWeight:900,fontVariantNumeric:'tabular-nums'}}>{fmt(loss)}</div>
      </div>
      <div style={{position:'absolute',left:80,bottom:90,display:'flex',gap:22}}>
        {words.map((w,i)=>{const s=spring({frame:f-210-i*5,fps,config:{damping:14,stiffness:160}});return <span key={i} style={{color:i===4?RED:'#fff',fontSize:96,fontWeight:900,opacity:s,transform:`translateY(${(1-s)*60}px)`}}>{w}</span>;})}
      </div>
    </AbsoluteFill>);
};
