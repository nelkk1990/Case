import React from 'react';
import {AbsoluteFill, Sequence} from 'remotion';
import {S1File, SClip, S3Soc, S4Soc, S5Sey, S7P14, S8P13, S9View, S10Az, S11Count, S12Money, S14Name, S15Docs, S16P14, S17P20, S18Dd} from './Shots';
// v2 shot boundaries in frames @30fps (VO starts at 0.5 s); 2-s silence 13.608-15.608 s; total 44.9 s
export const CUTS = [0, 79, 161, 212, 268, 351, 409, 472, 583, 623, 661, 760, 872, 937, 1009, 1061, 1151, 1215, 1347];
export const TOTAL = 1347;
const shots: React.ReactNode[] = [
  <S1File />,
  <SClip src="clips/room.mp4" from={4} sub="AI-GENERATED ILLUSTRATION · NO REAL PEOPLE" />,
  <S3Soc />, <S4Soc />, <S5Sey />,
  <SClip src="clips/macro.mp4" from={0} sub="AI-GENERATED ILLUSTRATION" />,
  <S7P14 />, <S8P13 />, <S9View />, <S10Az />, <S11Count d={99} />, <S12Money />, <S14Name />,
  <S15Docs phase="a" />, <S15Docs phase="b" />, <S16P14 />, <S17P20 />, <S18Dd d={132} />,
];
export const Pilot: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    {shots.map((s, i) => <Sequence key={i} from={CUTS[i]} durationInFrames={CUTS[i + 1] - CUTS[i]}>{s}</Sequence>)}
  </AbsoluteFill>
);
