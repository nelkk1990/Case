import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, staticFile, useCurrentFrame, Easing, random} from 'remotion';
import {C, MONO, COND, Stage, useCam, Desk, Paper, Hi, Box, Lamp, Bug, Source, Type, DateChip, lerp, keys} from './kit';
import sey from '../public/maps/seychelles.json';
import az from '../public/maps/arizona.json';
import ddw from '../public/maps/dandong_wide.json';
import ddc from '../public/maps/dandong_close.json';

const shadowTxt = '0 2px 14px rgba(0,0,0,0.95)';

// ---------------- S1 case file cover ------------------------------------------------
export const S1File: React.FC = () => {
  const f = useCurrentFrame();
  const cam = useCam([0, 80], [{x: 1250, y: 820, z: 0.62, rx: 24, rz: -4}, {x: 1300, y: 760, z: 0.70, rx: 20, rz: -2.5}], 0.6);
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk x={-3600} y={-1800} />
      {/* a sheet peeking out under the folder */}
      <Paper src="jdg2" w={1700} h={2200} x={900} y={-420} rot={7} dim={0.75} />
      <div style={{position: 'absolute', left: 0, top: 0, width: 2600, height: 1800, transform: 'rotate(-2deg)', boxShadow: '0 50px 140px rgba(0,0,0,0.9)'}}>
        <Img src={staticFile('img/folder.jpg')} style={{position: 'absolute', inset: 0, width: 2600, height: 1800}} />
        {/* tab */}
        <div style={{position: 'absolute', left: 1700, top: -120, width: 620, height: 130, borderRadius: '24px 24px 0 0', background: '#8f7d5f', boxShadow: 'inset 0 -6px 12px rgba(0,0,0,0.25)'}}>
          <div style={{fontFamily: MONO, fontWeight: 500, fontSize: 64, letterSpacing: 10, color: '#2a241b', padding: '26px 0 0 50px'}}>FILE 001</div>
        </div>
        {/* typed label */}
        <div style={{position: 'absolute', left: 260, top: 300, fontFamily: MONO, fontWeight: 500, fontSize: 92, letterSpacing: 8, color: '#1f1a14', opacity: 0.9}}>U.S. v. CHAPMAN</div>
        <div style={{position: 'absolute', left: 260, top: 430, fontFamily: MONO, fontSize: 52, letterSpacing: 6, color: '#3a3226', opacity: 0.85}}>D.D.C. · 1:24-cr-00220-RDM</div>
        {/* highlighter strip headline (amber, black condensed caps) */}
        <div style={{position: 'absolute', left: 230, top: 640, height: 210, width: 1900 * lerp(f, 14, 30, 0, 1), overflow: 'hidden', background: C.amber, opacity: 0.93, transform: 'rotate(-1.2deg)', borderRadius: '10px 26px 14px 18px', mixBlendMode: 'multiply'}}>
          <div style={{fontFamily: COND, fontSize: 170, lineHeight: '210px', color: '#14110c', paddingLeft: 40, whiteSpace: 'nowrap', letterSpacing: 2}}>300+ COMPANIES · $17.1M</div>
        </div>
        {/* docket stamp */}
        <div style={{position: 'absolute', left: 1640, top: 1180, border: '8px solid rgba(60,52,40,0.55)', borderRadius: 14, padding: '18px 34px', transform: 'rotate(-7deg)', fontFamily: MONO, fontWeight: 500, fontSize: 56, letterSpacing: 6, color: 'rgba(60,52,40,0.6)',
          opacity: lerp(f, 30, 34, 0, 1), scale: `${lerp(f, 30, 35, 1.25, 1)}`}}>AFFIDAVIT · p.14</div>
      </div>
    </Stage>
    <Lamp cx={44} cy={46} r={58} />
    <Bug kind="RECORD" sub="STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA" delay={8} />
    <DateChip text="MAY 8, 2023" start={3} />
  </AbsoluteFill>;
};

// ---------------- AI reconstruction clips ------------------------------------------
export const SClip: React.FC<{src: string; from?: number; sub: string}> = ({src, from = 0, sub}) => (
  <AbsoluteFill style={{background: '#000'}}>
    <OffthreadVideo src={staticFile(src)} startFrom={from} muted style={{width: 1920, height: 1080}} />
    <Bug kind="RECON" sub={sub} delay={4} />
  </AbsoluteFill>
);

// ---------------- SOC monitor (filmed screen) ----------------------------------------
const Bokeh: React.FC = () => {
  const f = useCurrentFrame();
  const dots = Array.from({length: 14}, (_, i) => ({x: random('bx' + i) * 1920, y: 200 + random('by' + i) * 700, r: 30 + random('br' + i) * 90, a: 0.03 + random('ba' + i) * 0.07}));
  return <AbsoluteFill style={{background: 'radial-gradient(ellipse at 30% 40%, #0c1418 0%, #040506 70%)'}}>
    {dots.map((d, i) => <div key={i} style={{position: 'absolute', left: d.x + Math.sin(f / 40 + i) * 8, top: d.y, width: d.r, height: d.r, borderRadius: '50%', background: i % 4 === 0 ? 'rgba(242,169,59,1)' : 'rgba(150,190,200,1)', opacity: d.a, filter: 'blur(6px)'}} />)}
  </AbsoluteFill>;
};
const LogRow: React.FC<{t: string; k: string; v: string; note?: string; start: number; hot?: boolean}> = ({t, k, v, note, start, hot}) => {
  const f = useCurrentFrame();
  if (f < start) return <div style={{height: 88}} />;
  const col = hot ? C.amber : '#cfd8d6';
  return <div style={{display: 'flex', gap: 40, fontSize: 50, height: 88, alignItems: 'center', color: col, textShadow: hot ? '0 0 18px rgba(242,169,59,0.65)' : '0 0 12px rgba(200,230,230,0.35)'}}>
    <span style={{width: 210, color: '#7f8f92'}}>{t}</span>
    <span style={{width: 230}}>{k}</span>
    <Type text={v} start={start} cps={40} />
    {note && <span style={{color: '#7f8f92', marginLeft: 'auto', paddingRight: 40, opacity: lerp(f, start + 12, start + 18, 0, 1)}}>{note}</span>}
  </div>;
};
export const Monitor: React.FC<{rowsStart: number[]}> = ({rowsStart}) => {
  const f = useCurrentFrame();
  const flick = 0.93 + 0.04 * Math.sin(f * 1.7) + 0.03 * random('fl' + f);
  return <div style={{position: 'absolute', left: 0, top: 0, width: 2000, height: 1180, borderRadius: 26, background: '#0b0d0e', padding: 34, boxShadow: '0 0 160px rgba(120,190,200,0.18), 0 60px 120px rgba(0,0,0,0.9)'}}>
    <div style={{position: 'relative', width: '100%', height: '100%', borderRadius: 10, overflow: 'hidden', background: 'radial-gradient(ellipse at 50% 40%, #102026 0%, #081114 75%)', opacity: flick, fontFamily: MONO}}>
      <div style={{padding: '46px 60px'}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 34, letterSpacing: 6, color: '#7f8f92', borderBottom: '2px solid #22343a', paddingBottom: 22, marginBottom: 30}}>
          <span>SECURITY OPERATIONS · ENDPOINT ALERTS</span><span>08 MAY 2023 · DAY 1</span>
        </div>
        <LogRow t="T+00:00" k="ENDPOINT" v="NEW HIRE · COMPANY LAPTOP" start={rowsStart[0]} />
        <LogRow t="T+00:00" k="REQUEST" v="anydesk.com" note="REMOTE-ACCESS SOFTWARE" start={rowsStart[1]} hot />
        <LogRow t="T+00:38" k="LOGIN" v="src [REDACTED] · LINUX" start={rowsStart[2]} />
        <LogRow t="" k="ORIGIN" v="VPS HOST · VICTORIA, SEYCHELLES" start={rowsStart[3]} hot />
      </div>
      {/* scanlines + moving refresh band */}
      <div style={{position: 'absolute', inset: 0, background: 'repeating-linear-gradient(to bottom, rgba(0,0,0,0.28) 0 2px, transparent 2px 5px)'}} />
      <div style={{position: 'absolute', left: 0, right: 0, height: 220, top: ((f * 14) % 1400) - 220, background: 'linear-gradient(to bottom, transparent, rgba(170,220,230,0.05), transparent)'}} />
    </div>
  </div>;
};
export const S3Soc: React.FC = () => {
  const cam = useCam([0, 52], [{x: 900, y: 380, z: 1.2, rx: 4, rz: 0, ry: -20}, {x: 960, y: 370, z: 1.32, rx: 3, rz: 0, ry: -16}], 0.8);
  return <AbsoluteFill>
    <Bokeh />
    <Stage cam={cam} persp={1800} bg="transparent"><Monitor rowsStart={[2, 22, 999, 999]} /></Stage>
    <Lamp cx={50} cy={48} r={70} k={0.7} />
    <Bug kind="RECON" sub="BASED ON FBI AFFIDAVIT ¶¶22–23 · NOT THE REAL LOG" delay={3} />
  </AbsoluteFill>;
};
export const S4Soc: React.FC = () => {
  const f = useCurrentFrame();
  const cam = useCam([0, 57], [{x: 720, y: 330, z: 1.85, rx: 2, rz: -1, ry: -14}, {x: 780, y: 330, z: 2.05, rx: 2, rz: -1, ry: -12}], 1.2);
  const blur = lerp(f, 0, 12, 7, 0);
  return <AbsoluteFill>
    <Bokeh />
    <div style={{position: 'absolute', inset: 0, filter: `blur(${blur}px)`}}>
      <Stage cam={cam} persp={1800} bg="transparent"><Monitor rowsStart={[-99, -99, 26, 40]} /></Stage>
    </div>
    <Lamp cx={45} cy={45} r={65} k={0.8} />
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, rgba(0,0,0,0.85), transparent 28%)'}} />
    <Bug kind="RECON" sub="BASED ON FBI AFFIDAVIT ¶23 · NOT THE REAL LOG" delay={2} />
  </AbsoluteFill>;
};

// ---------------- maps ----------------------------------------------------------------
type MapJ = {W: number; H: number; s: number; points: Record<string, number[]>; paths: Record<string, string>};
const MapPlane: React.FC<{name: string; j: MapJ; children?: React.ReactNode}> = ({name, j, children}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: j.W, height: j.H}}>
    <Img src={staticFile(`maps/${name}.jpg`)} style={{position: 'absolute', inset: 0, width: j.W, height: j.H, filter: 'brightness(1.7) contrast(1.12)'}} />
    {children}
  </div>
);
const Pin: React.FC<{x: number; y: number; start: number; scale: number}> = ({x, y, start, scale}) => {
  const f = useCurrentFrame();
  const t = f - start;
  if (t < 0) return null;
  const pop = lerp(t, 0, 8, 0, 1, Easing.out(Easing.back(2)));
  const rings = [0, 20, 40].map((o) => ((t + o) % 60) / 60);
  return <div style={{position: 'absolute', left: x, top: y, transform: `scale(${scale})`}}>
    {rings.map((r, i) => <div key={i} style={{position: 'absolute', left: -110 * r, top: -110 * r, width: 220 * r, height: 220 * r, borderRadius: '50%', border: `3px solid ${C.amber}`, opacity: (1 - r) * 0.8}} />)}
    <div style={{position: 'absolute', left: -14, top: -14, width: 28, height: 28, borderRadius: '50%', background: C.amber, transform: `scale(${pop})`, boxShadow: '0 0 30px 8px rgba(242,169,59,0.7)'}} />
  </div>;
};
const MapLabel: React.FC<{x: number; y: number; scale: number; start: number; lines: [string, string?, string?]; dx?: number}> = ({x, y, scale, start, lines, dx = 60}) => {
  const f = useCurrentFrame();
  const o = lerp(f, start, start + 8, 0, 1);
  return <div style={{position: 'absolute', left: x, top: y, transform: `scale(${scale})`, transformOrigin: '0 0', opacity: o}}>
    <div style={{position: 'absolute', left: dx, top: -36, whiteSpace: 'nowrap', fontFamily: MONO, textShadow: shadowTxt}}>
      <div style={{fontSize: 58, fontWeight: 500, letterSpacing: 5, color: C.bone}}>{lines[0]}</div>
      {lines[1] && <div style={{fontSize: 42, letterSpacing: 2.5, color: C.amber, marginTop: 8}}>{lines[1]}</div>}
      {lines[2] && <div style={{fontSize: 38, letterSpacing: 2, color: '#b4bcc2', marginTop: 6}}>{lines[2]}</div>}
    </div>
  </div>;
};
export const S5Sey: React.FC = () => {
  const f = useCurrentFrame();
  const j = sey as unknown as MapJ; const [px, py] = j.points.victoria;
  const cam = useCam([0, 84], [{x: px + 300, y: py - 200, z: 0.40, rx: 26, rz: -3}, {x: px - 220, y: py + 40, z: 0.68, rx: 18, rz: -1}], 0.4);
  return <AbsoluteFill>
    <Stage cam={cam} bg="#06080a"><MapPlane name="seychelles" j={j}>
      <Pin x={px} y={py} start={14} scale={1 / cam.z} />
      <MapLabel x={px} y={py} scale={1 / cam.z} start={22} lines={['VICTORIA, SEYCHELLES', 'LOGIN ATTEMPT · 38 MIN LATER', 'FROM A RENTED VIRTUAL SERVER']} />
    </MapPlane></Stage>
    <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse 75% 70% at 50% 50%, transparent 40%, rgba(0,0,0,0.75) 100%)'}} />
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, rgba(5,7,9,0.85), transparent 30%)'}} />
    <Bug kind="ALLEGE" sub="SWORN FBI AFFIDAVIT ¶23" delay={4} />
  </AbsoluteFill>;
};
export const S10Az: React.FC = () => {
  const f = useCurrentFrame();
  const j = az as unknown as MapJ; const [px, py] = j.points.az;
  const cam = useCam([0, 41], [{x: px + 260, y: py - 160, z: 0.52, rx: 24, rz: 2}, {x: px + 60, y: py - 20, z: 0.74, rx: 20, rz: 1}], 0.4);
  const dash = lerp(f, 2, 22, 0, 1);
  return <AbsoluteFill>
    <Stage cam={cam} bg="#06080a"><MapPlane name="arizona" j={j}>
      <svg width={j.W} height={j.H} style={{position: 'absolute', inset: 0}}>
        <path d={j.paths.az} fill={C.amber} fillOpacity={0.16 * dash} stroke={C.amber} strokeWidth={5 / cam.z} pathLength={1} strokeDasharray="1" strokeDashoffset={1 - dash} style={{filter: 'drop-shadow(0 0 10px rgba(242,169,59,0.8))'}} />
      </svg>
      <MapLabel x={px - 120} y={py + 40} scale={1 / cam.z} start={10} lines={['ARIZONA']} dx={0} />
    </MapPlane></Stage>
    <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse 75% 70% at 50% 50%, transparent 40%, rgba(0,0,0,0.75) 100%)'}} />
    <Bug kind="ALLEGE" sub="FBI AFFIDAVIT ¶21" delay={2} />
  </AbsoluteFill>;
};
export const S18Dd: React.FC<{d?: number}> = ({d = 147}) => {
  const f = useCurrentFrame();
  const W = ddw as unknown as MapJ, Cc = ddc as unknown as MapJ;
  const k = Cc.s / W.s; // close-map px per wide-map px
  const zw = Math.exp(keys(f, [0, 46, d - 20], [Math.log(0.36), Math.log(3.3), Math.log(5.0)])); // wide-equivalent zoom (log-space fall)
  const [wx, wy] = W.points.dd, [cx, cy] = Cc.points.dd;
  const off = keys(f, [0, 60], [1, 0]);
  const t = f / 30;
  const dr = {x: 5 * Math.sin(t * 1.1), y: 4 * Math.cos(t * 1.3)};
  const rx = keys(f, [0, 80], [28, 20]);
  const camW = {x: wx + 300 * off + dr.x / zw, y: wy - 100 * off + dr.y / zw, z: zw, rx, rz: -2 * off};
  const camC = {x: cx + (300 * off + dr.x / zw) * k, y: cy + (-100 * off + dr.y / zw) * k, z: zw / k, rx, rz: -2 * off};
  const xf = lerp(f, 34, 46, 0, 1);
  const bd = lerp(f, 44, 78, 0, 1);
  const brand = lerp(f, d - 62, d - 48, 0, 1);
  const end = lerp(f, d - 9, d - 1, 1, 0);
  return <AbsoluteFill style={{background: '#000'}}>
    <div style={{position: 'absolute', inset: 0, opacity: end}}>
      <Stage cam={camW} bg="#06080a"><MapPlane name="dandong_wide" j={W} /></Stage>
      <div style={{position: 'absolute', inset: 0, opacity: xf}}>
        <Stage cam={camC} bg="#06080a"><MapPlane name="dandong_close" j={Cc}>
          <svg width={Cc.W} height={Cc.H} style={{position: 'absolute', inset: 0}}>
            <path d={Cc.paths.border} fill="none" stroke={C.amber} strokeWidth={6 / camC.z} pathLength={1} strokeDasharray="1" strokeDashoffset={1 - bd} strokeLinecap="round" style={{filter: 'drop-shadow(0 0 12px rgba(242,169,59,0.9))'}} />
          </svg>
          <div style={{position: 'absolute', left: Cc.points.pyongyang[0] + 150, top: Cc.points.pyongyang[1] - 420, transform: `scale(${1 / camC.z})`, transformOrigin: '0 0', fontFamily: MONO, fontSize: 50, letterSpacing: 12, color: '#aab2b8', opacity: bd, whiteSpace: 'nowrap', textShadow: shadowTxt}}>NORTH KOREA</div>
          <Pin x={cx} y={cy} start={52} scale={1 / camC.z} />
          <MapLabel x={cx} y={cy} scale={1 / camC.z} start={60} dx={-860} lines={['██████, CHINA', 'UNMASKED LOGIN · JULY 3, 2022', 'NO ANONYMISER · CHINA UNICOM IP']} />
        </MapPlane></Stage>
      </div>
      <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse 75% 70% at 50% 50%, transparent 40%, rgba(0,0,0,0.78) 100%)'}} />
      <Bug kind="ALLEGE" sub="SWORN FBI AFFIDAVIT ¶38(b)" delay={4} />
      {/* brand lockup with the sting */}
      <div style={{position: 'absolute', right: 90, bottom: 70, opacity: brand, textAlign: 'right'}}>
        <div style={{display: 'inline-block', background: '#8f7d5f', color: '#1f1a14', fontFamily: MONO, fontWeight: 500, fontSize: 34, letterSpacing: 6, padding: '6px 20px', borderRadius: '10px 10px 0 0'}}>FILE 001</div>
        <div style={{fontFamily: COND, fontSize: 88, letterSpacing: 6, color: C.bone, lineHeight: 1, textShadow: shadowTxt, borderTop: `3px solid ${C.amber}`, paddingTop: 10}}>THE SOFT HEIST</div>
      </div>
    </div>
  </AbsoluteFill>;
};

// ---------------- documents -----------------------------------------------------------
const QuoteStrip: React.FC<{text: string; start: number}> = ({text, start}) => {
  const f = useCurrentFrame();
  return <div style={{position: 'absolute', left: 0, right: 0, bottom: 175, display: 'flex', justifyContent: 'center', opacity: lerp(f, start - 4, start, 0, 1)}}>
    <div style={{maxWidth: 1720, background: 'rgba(6,7,8,0.78)', padding: '20px 36px', borderLeft: `6px solid ${C.amber}`, fontFamily: MONO, fontSize: 48, lineHeight: 1.4, color: C.bone}}>
      <Type text={text} start={start} cps={52} />
    </div>
  </div>;
};
// p14 during the silence
export const S7P14: React.FC = () => {
  const cam = useCam([0, 64], [{x: 1300, y: 1990, z: 1.02, rx: 26, rz: -3}, {x: 1080, y: 2070, z: 1.10, rx: 22, rz: -2}], 0.5);
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="aff14" w={2550} h={3300} rot={0} focus={[1880, 2200]}>
        <Hi x0={1505} y0={1960} x1={2228} y1={2018} start={4} dur={14} />
        <Hi x0={350} y0={2062} x1={1268} y1={2122} start={18} dur={16} />
      </Paper>
    </Stage>
    <Lamp cx={50} cy={50} r={64} k={0.85} />
    <QuoteStrip text={'“…turned on the laptop’s camera. The camera captured a screenshot of CHAPMAN.”'} start={10} />
    <Bug kind="ALLEGE" sub="SWORN FBI AFFIDAVIT · D. ARIZ. · OCT 2023" delay={2} />
    <Source text="AFFIDAVIT FOR SEARCH WARRANT · 2:23-mb-06160 · p.14 ¶24" delay={8} />
  </AbsoluteFill>;
};
export const S8P13: React.FC = () => {
  const cam = useCam([0, 113], [{x: 900, y: 2040, z: 1.18, rx: 20, rz: 2.5}, {x: 1720, y: 2080, z: 1.22, rx: 18, rz: 1.5}], 0.5);
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="aff13" w={2550} h={3300} focus={[1960, 2200]}>
        <Hi x0={712} y0={2058} x1={1250} y1={2116} start={10} dur={14} />
        <Hi x0={1702} y0={2058} x1={2140} y1={2116} start={58} dur={14} />
      </Paper>
    </Stage>
    <Lamp cx={50} cy={50} r={62} k={0.85} />
    <Bug kind="ALLEGE" sub="FBI AFFIDAVIT · p.13 ¶21" delay={3} />
    <Source text="WHAT THE NEW HIRE TOLD THE INSURER" delay={10} />
  </AbsoluteFill>;
};
export const S16P14: React.FC = () => {
  const cam = useCam([0, 91], [{x: 1000, y: 2110, z: 1.55, rx: 16, rz: 5}, {x: 960, y: 2100, z: 1.78, rx: 14, rz: 4}], 0.6);
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="aff14" w={2550} h={3300} focus={[1940, 2180]}>
        <Hi x0={350} y0={2062} x1={1268} y1={2122} start={-40} dur={1} op={0.55} />
        <Box x0={730} y0={2052} x1={1268} y1={2130} start={8} dur={18} />
      </Paper>
    </Stage>
    <Lamp cx={48} cy={50} r={60} k={0.9} />
    <Bug kind="ALLEGE" sub="SWORN FBI AFFIDAVIT · p.14" delay={2} />
    <Source text="THE PHOTO ITSELF HAS NOT BEEN MADE PUBLIC" delay={14} />
  </AbsoluteFill>;
};
export const S17P20: React.FC = () => {
  const cam = useCam([0, 65], [{x: 1150, y: 2720, z: 1.22, rx: 24, rz: -4}, {x: 1520, y: 2740, z: 1.3, rx: 22, rz: -3}], 0.5);
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="aff20" w={2550} h={3300} focus={[2610, 2830]} soft={1.5}>
        <Hi x0={760} y0={2628} x1={2221} y1={2684} start={6} dur={18} />
        <Hi x0={648} y0={2750} x1={954} y1={2796} start={24} dur={8} />
      </Paper>
    </Stage>
    <Lamp cx={50} cy={55} r={58} k={0.95} />
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.75) 22%, transparent 45%)'}} />
    <Bug kind="ALLEGE" sub="SWORN FBI AFFIDAVIT · p.20 ¶38(b)" delay={2} />
  </AbsoluteFill>;
};
export const S14Name: React.FC = () => {
  const f = useCurrentFrame();
  const cam = useCam([0, 66], [{x: 520, y: 520, z: 1.28, rx: 18, rz: -2}, {x: 560, y: 500, z: 1.38, rx: 16, rz: -1.5}], 0.5);
  const st = 39; // "Convicted."
  const sp = lerp(f, st, st + 5, 0, 1, Easing.out(Easing.quad));
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="jdg2" w={1700} h={2200} focus={[160, 560]}>
        <Hi x0={135} y0={452} x1={305} y1={478} start={4} dur={10} />
      </Paper>
    </Stage>
    <Lamp cx={42} cy={44} r={60} k={0.9} />
    <div style={{position: 'absolute', left: 0, bottom: 0, width: 1500, height: 420, background: 'radial-gradient(ellipse 100% 100% at 0% 100%, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.6) 50%, transparent 80%)'}} />
    <div style={{position: 'absolute', left: 84, bottom: 150}}>
      <div style={{width: 120 * lerp(f, 2, 12, 0, 1), height: 5, background: C.amber, marginBottom: 18}} />
      <div style={{fontFamily: COND, fontSize: 104, letterSpacing: 3, color: C.bone, lineHeight: 1, textShadow: shadowTxt, opacity: lerp(f, 4, 10, 0, 1)}}>CHRISTINA CHAPMAN</div>
      <div style={{fontFamily: MONO, fontWeight: 500, fontSize: 44, letterSpacing: 3, color: '#dde1e3', marginTop: 14, textShadow: shadowTxt, opacity: lerp(f, 10, 16, 0, 1)}}>PLEADED GUILTY · SENTENCED TO 102 MONTHS</div>
    </div>
    <div style={{position: 'absolute', right: 120, top: 400, opacity: sp, transform: `rotate(-7deg) scale(${1.35 - 0.35 * sp})`, border: `8px solid ${C.amber}`, borderRadius: 14, padding: '8px 30px', fontFamily: COND, fontSize: 100, letterSpacing: 10, color: C.amber, textShadow: '0 0 24px rgba(242,169,59,0.4)', mixBlendMode: 'screen'}}>CONVICTED</div>
    <Bug kind="RECORD" sub="JUDGMENT · ECF 44 · JUL 2025" delay={2} />
  </AbsoluteFill>;
};
// v2: her position and the prosecution's, on the real pages (GSM p8; sentencing transcript p17)
export const S15Docs: React.FC<{phase: 'a' | 'b'}> = ({phase}) => {
  const f = useCurrentFrame();
  if (phase === 'a') {
    const cam = useCam([0, 72], [{x: 1520, y: 1500, z: 0.98, rx: 20, rz: -2.5}, {x: 1170, y: 1545, z: 1.03, rx: 18, rz: -2}], 0.5);
    return <AbsoluteFill>
      <Stage cam={cam}>
        <Desk />
        <Paper src="gsm8" w={2550} h={3300} focus={[1400, 1660]} soft={6}>
          <Hi x0={1147} y0={1452} x1={2250} y1={1508} start={5} dur={16} />
          <Hi x0={300} y0={1567} x1={634} y1={1623} start={21} dur={7} />
        </Paper>
      </Stage>
      <Lamp cx={50} cy={50} r={62} k={0.9} />
      <Bug kind="CLAIM" sub="AS STATED IN GOVT. SENTENCING MEMO p.8" delay={2} />
      <Source text="U.S. v. CHAPMAN · ECF 33 · p.8 · JUL 2025" delay={8} />
    </AbsoluteFill>;
  }
  const cam = useCam([0, 52], [{x: 1260, y: 2450, z: 1.0, rx: 20, rz: 2.5}, {x: 1380, y: 2460, z: 1.08, rx: 18, rz: 2}], 0.5);
  const slide = lerp(f, 0, 11, 1, 0, Easing.out(Easing.cubic));
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="gsm8" w={2550} h={3300} x={-2150} y={-900} rot={-3} dim={0.6} />
      <div style={{position: 'absolute', left: 0, top: 0, transform: `translate(${900 * slide}px, ${120 * slide}px)`}}>
        <Paper src="tr17" w={2550} h={3300} rot={1.5} focus={[2300, 2560]} soft={5}>
          <Hi x0={510} y0={2440} x1={2283} y1={2492} start={3} dur={14} op={0.55} />
          <Box x0={1289} y0={2436} x1={1953} y1={2496} start={16} dur={14} />
        </Paper>
      </div>
    </Stage>
    <Lamp cx={52} cy={50} r={62} k={0.9} />
    <Bug kind="ALLEGE" sub="PROSECUTOR AT SENTENCING · TRANSCRIPT p.17" delay={2} />
    <Source text="U.S. v. CHAPMAN · ECF 50 · p.17 · JUL 24, 2025" delay={6} />
  </AbsoluteFill>;
};

// ---------------- viewfinder reconstruction -----------------------------------------------
export const S9View: React.FC = () => {
  const f = useCurrentFrame();
  const flash = lerp(f, 0, 7, 1, 0);
  const ox = Math.floor(random('nx' + f) * 400), oy = Math.floor(random('ny' + f) * 300);
  const z = lerp(f, 0, 40, 1.0, 1.06);
  const br = [[100, 90, 0], [1820, 90, 90], [1820, 990, 180], [100, 990, 270]];
  return <AbsoluteFill style={{background: '#020303'}}>
    <div style={{position: 'absolute', inset: 0, transform: `scale(${z})`}}>
      <div style={{position: 'absolute', inset: 0, backgroundImage: `url(${staticFile('img/noise.png')})`, backgroundPosition: `${ox}px ${oy}px`, opacity: 0.10, mixBlendMode: 'screen'}} />
      <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse 45% 55% at 50% 52%, rgba(60,80,85,0.35), transparent 70%)'}} />
      <div style={{position: 'absolute', inset: 0, background: 'repeating-linear-gradient(to bottom, rgba(0,0,0,0.35) 0 2px, transparent 2px 4px)'}} />
      {br.map(([x, y, r], i) => <div key={i} style={{position: 'absolute', left: x - 40, top: y - 40, width: 80, height: 80, borderLeft: `4px solid ${C.bone}`, borderTop: `4px solid ${C.bone}`, transform: `rotate(${r}deg)`, opacity: 0.85}} />)}
      <div style={{position: 'absolute', left: 170, top: 210, fontFamily: MONO, fontSize: 42, letterSpacing: 3, color: C.bone, display: 'flex', gap: 14, alignItems: 'center'}}>
        <div style={{width: 22, height: 22, borderRadius: '50%', background: C.amber, opacity: Math.floor(f / 10) % 2 ? 1 : 0.25}} /> CAPTURE · BUILT-IN CAMERA</div>
      <div style={{position: 'absolute', right: 170, top: 210, fontFamily: MONO, fontSize: 42, letterSpacing: 3, color: C.bone}}>08 MAY 2023</div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 470, textAlign: 'center', fontFamily: MONO, fontWeight: 500, fontSize: 50, letterSpacing: 8, color: C.bone}}>
        <Type text="SCREENSHOT CAPTURED" start={4} cps={40} caret={false} /></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 550, textAlign: 'center', fontFamily: MONO, fontSize: 46, fontWeight: 500, letterSpacing: 4, color: C.amber, opacity: lerp(f, 10, 14, 0, 1)}}>IMAGE NOT IN THE PUBLIC RECORD</div>
    </div>
    <div style={{position: 'absolute', inset: 0, background: '#fff', opacity: flash * 0.85}} />
    <Bug kind="RECON" sub="BASED ON FBI AFFIDAVIT ¶24" delay={3} />
  </AbsoluteFill>;
};

// ---------------- number cards in the evidence void -------------------------------------
const Floor: React.FC<{children?: React.ReactNode; cam: {y: number; rx: number; z: number}}> = ({children, cam}) => (
  <div style={{position: 'absolute', inset: 0, perspective: 1400, perspectiveOrigin: '50% 20%'}}>
    <div style={{position: 'absolute', left: -1500, top: 520, width: 4920, height: 3000, transformOrigin: '50% 0', transform: `translateY(${cam.y}px) rotateX(${cam.rx}deg) scale(${cam.z})`,
      background: 'repeating-linear-gradient(90deg, rgba(140,160,170,0.07) 0 2px, transparent 2px 120px), repeating-linear-gradient(0deg, rgba(140,160,170,0.07) 0 2px, transparent 2px 120px)'}}>
      {children}
    </div>
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(to bottom, #050607 0%, rgba(5,6,7,0.95) 46%, rgba(5,6,7,0.2) 75%, rgba(5,6,7,0.7) 100%)'}} />
  </div>
);
const BigNum: React.FC<{top: string; num: string; bottom?: string; pop: number; suffix?: React.ReactNode; y?: number; topOp?: number}> = ({top, num, bottom, pop, suffix, y = 170, topOp = 1}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center'}}>
    <div style={{fontFamily: MONO, fontWeight: 500, fontSize: 48, letterSpacing: 12, color: C.bone, opacity: topOp}}>{top}</div>
    <div style={{fontFamily: COND, fontSize: 300, lineHeight: 1.05, color: C.amber, textShadow: '0 0 60px rgba(242,169,59,0.35)', transform: `scale(${pop})`}}>
      <span style={{position: 'relative'}}>{num}{suffix && <span style={{position: 'absolute', left: '100%', top: 0, marginLeft: 8}}>{suffix}</span>}</span></div>
    {bottom && <div style={{fontFamily: MONO, fontWeight: 500, fontSize: 44, letterSpacing: 12, color: C.bone}}>{bottom}</div>}
  </div>
);
export const S11Count: React.FC<{d?: number}> = ({d = 99}) => {
  // v2: stipulated figure (SoO ¶10 "more than 300 U.S. companies"); counter lands on 300, then the "+" pops
  const f = useCurrentFrame();
  const land = 58;
  const n = Math.round(keys(f, [6, land], [0, 300]));
  const pop = f > land ? 1 + 0.06 * Math.max(0, 1 - (f - land) / 8) : 1;
  const plus = lerp(f, land, land + 5, 0, 1);
  const tiles = Array.from({length: 300}, (_, i) => i);
  return <AbsoluteFill style={{background: '#050607'}}>
    <Floor cam={{y: lerp(f, 0, d, 40, -50), rx: 66, z: lerp(f, 0, d, 1, 1.07)}}>
      {tiles.map((i) => {
        const c = i % 26, r = Math.floor(i / 26); const on = i < n;
        return <div key={i} style={{position: 'absolute', left: 900 + c * 120 + 30, top: 140 + r * 120 + 30, width: 64, height: 44, borderRadius: 4,
          background: on ? 'rgba(220,230,228,0.85)' : 'rgba(120,130,135,0.12)', boxShadow: on ? '0 0 24px rgba(190,220,225,0.45)' : 'none'}} />;
      })}
    </Floor>
    <BigNum top=" " num={String(n)} bottom="U.S. COMPANIES IMPACTED" pop={pop} suffix={<span style={{opacity: plus}}>+</span>} y={215} topOp={0} />
    <Bug kind="RECORD" sub="STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA" delay={2} />
  </AbsoluteFill>;
};
export const S12Money: React.FC = () => {
  // the stipulated Statement of Offense itself becomes the number card: push from ¶10 into "$17.1 million"
  const cam = useCam([0, 30, 60, 108], [{x: 1250, y: 1330, z: 1.0, rx: 22, rz: -3}, {x: 1100, y: 1380, z: 1.15, rx: 20, rz: -2.5}, {x: 640, y: 1418, z: 2.5, rx: 12, rz: -1}, {x: 600, y: 1420, z: 2.62, rx: 11, rz: -1}], 0.6);
  return <AbsoluteFill>
    <Stage cam={cam}>
      <Desk />
      <Paper src="soo3" w={2550} h={3300} focus={[1160, 1470]} soft={6}>
        <Hi x0={1990} y0={1296} x1={2140} y1={1342} start={6} dur={8} />
        <Hi x0={395} y0={1398} x1={828} y1={1446} start={14} dur={14} />
      </Paper>
    </Stage>
    <Lamp cx={48} cy={50} r={60} k={0.9} />
    <Bug kind="RECORD" sub="STATEMENT OF OFFENSE ¶10 · AGREED IN HER PLEA" delay={2} />
    <Source text="U.S. v. CHAPMAN · ECF 23 · p.3 · FEB 2025" delay={8} />
  </AbsoluteFill>;
};
export const S13Cut: React.FC = () => {
  const f = useCurrentFrame();
  const lit = lerp(f, 22, 30, 0, 1);
  return <AbsoluteFill style={{background: '#050607'}}>
    <Floor cam={{y: lerp(f, 0, 77, 10, -70), rx: 62, z: lerp(f, 0, 77, 0.98, 1.10)}}>
      {Array.from({length: 100}, (_, i) => {
        const c = i % 10, r = Math.floor(i / 10); const me = i === 34;
        return <div key={i} style={{position: 'absolute', left: 1820 + c * 130, top: 20 + r * 118, width: 80, height: 80, borderRadius: '50%',
          background: me ? `rgba(242,169,59,${0.15 + 0.85 * lit})` : 'rgba(200,210,212,0.22)', boxShadow: me ? `0 0 ${(50 + 14 * Math.sin(f / 4)) * lit}px ${16 * lit}px rgba(242,169,59,0.6)` : 'none'}} />;
      })}
    </Floor>
    <div style={{position: 'absolute', inset: 0, transform: `scale(${lerp(f, 0, 77, 0.96, 1.07)})`}}><BigNum top="HER FEES" num="$176,850" bottom={f > 24 ? 'ABOUT $1 IN EVERY $100' : ' '} pop={1} /></div>
    <Bug kind="RECORD" sub="STATEMENT OF OFFENSE ¶22 · % IS OUR MATH" delay={2} />
  </AbsoluteFill>;
};
