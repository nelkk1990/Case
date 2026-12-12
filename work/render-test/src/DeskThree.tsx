import React, {useMemo} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';
import {useThree} from '@react-three/fiber';
import {C} from './CaseFile';

// Draws a document page to a 2D canvas, used as a texture (fonts already loaded by fonts.ts)
function makeDocTexture(): THREE.CanvasTexture {
  const w = 1240, h = 1754; // A4-ish @150dpi
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const g = cv.getContext('2d')!;
  g.fillStyle = C.paper; g.fillRect(0, 0, w, h);
  g.fillStyle = '#1b1b1b'; g.font = "64px Anton"; g.fillText('UNITED STATES DISTRICT COURT', 90, 170);
  g.font = "500 30px 'Plex Mono'"; g.fillStyle = '#444'; g.fillText('CASE NO. 1:24-CR-00014 · SEALED EXHIBIT A', 90, 230);
  g.fillStyle = '#333'; g.font = "30px Inter";
  const para = 'On or about January 2024, an employee of the victim company received an invitation to a video conference in which every other participant, including the apparent chief financial officer, was a digitally generated likeness.';
  const words = para.split(' '); let line = '', y = 330;
  for (const wd of words) { const t = line + wd + ' '; if (g.measureText(t).width > w - 180) { g.fillText(line, 90, y); y += 46; line = wd + ' '; } else line = t; }
  g.fillText(line, 90, y); y += 80;
  for (let i = 0; i < 16; i++) { g.fillStyle = '#c8c0ae'; g.fillRect(90, y + i * 46, (i % 4 === 3 ? 600 : w - 180), 18); }
  // highlighted line
  g.fillStyle = C.amber + 'aa'; g.fillRect(84, 1210, w - 168, 52);
  g.fillStyle = '#111'; g.font = "500 34px 'Plex Mono'"; g.fillText('TOTAL TRANSFERRED: HK$200,000,000 (~US$25.6M)', 96, 1248);
  g.save(); g.translate(820, 1560); g.rotate(-0.12); g.strokeStyle = C.deepRed; g.lineWidth = 8; g.strokeRect(-20, -80, 360, 110);
  g.fillStyle = C.deepRed; g.font = "72px Anton"; g.fillText('EVIDENCE', 10, 10); g.restore();
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return tex;
}

const Scene: React.FC<{f: number}> = ({f}) => {
  const tex = useMemo(() => makeDocTexture(), []);
  const t = interpolate(f, [0, 300], [0, 1], {easing: Easing.inOut(Easing.sin)});
  const camX = interpolate(t, [0, 1], [-1.2, 0.9]);
  const camY = interpolate(t, [0, 1], [6.2, 4.6]);
  const camZ = interpolate(t, [0, 1], [5.2, 3.6]);
  return (
    <>
      <PerspectiveCam x={camX} y={camY} z={camZ} />
      <ambientLight intensity={0.35} />
      <spotLight position={[2.5, 7, 3]} angle={0.6} penumbra={0.7} intensity={85} decay={1.5} color={'#fff4e0'} castShadow shadow-mapSize-width={1024} shadow-mapSize-height={1024} shadow-bias={-0.0005} />
      <directionalLight position={[-4, 3, -2]} intensity={0.4} color={C.cyan} />
      {/* desk */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} receiveShadow>
        <planeGeometry args={[30, 20]} />
        <meshStandardMaterial color={'#1c2430'} roughness={0.85} />
      </mesh>
      {/* back document */}
      <mesh rotation={[-Math.PI / 2, 0, 0.35]} position={[-2.2, 0.01, -0.6]} castShadow>
        <planeGeometry args={[2.1, 2.97]} />
        <meshStandardMaterial color={'#cfc7b6'} roughness={1} />
      </mesh>
      {/* main document, slightly lifted & tilted */}
      <mesh rotation={[-Math.PI / 2 + 0.04, 0, -0.12 + 0.03 * Math.sin(f / 60)]} position={[0.3, 0.12, 0.2]} castShadow>
        <planeGeometry args={[2.48, 3.508]} />
        <meshStandardMaterial map={tex} roughness={0.95} />
      </mesh>
      {/* amber pin */}
      <mesh position={[1.45, 0.22, 1.3]} castShadow>
        <sphereGeometry args={[0.1, 24, 16]} />
        <meshStandardMaterial color={C.amber} roughness={0.35} />
      </mesh>
    </>
  );
};

const PerspectiveCam: React.FC<{x: number; y: number; z: number}> = ({x, y, z}) => {
  // use R3F default camera, mutate per frame
  
  const camera = useThree((s: any) => s.camera);
  camera.position.set(x, y, z); camera.lookAt(0.2, 0, 0); camera.updateProjectionMatrix();
  return null;
};

export const DeskThree: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{backgroundColor: C.ink}}>
      <ThreeCanvas width={1920} height={1080} camera={{fov: 40, position: [0, 6, 5]}} gl={{antialias: true}} shadows>
        <Scene f={f} />
      </ThreeCanvas>
      <div style={{position: 'absolute', right: 96, top: 80, fontFamily: "'Plex Mono'", fontWeight: 500, fontSize: 72, color: C.red}}>
        ${Math.round(interpolate(f, [30, 240], [0, 25600000], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})).toLocaleString('en-US')}
      </div>
      <div style={{position: 'absolute', left: 96, bottom: 40, fontFamily: 'Inter', fontSize: 24, color: C.muted}}>THREE.JS TEST · tilted document plane, slow camera dolly</div>
    </AbsoluteFill>
  );
};
