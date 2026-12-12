import React from 'react';
import {AbsoluteFill, Sequence} from 'remotion';
import {S1File, SClip, S3Soc, S4Soc, S5Sey, S7P14, S8P13, S9View, S10Az, S11Count, S12Money, S13Cut, S14Name, S15Cards, S16P14, S17P20, S18Dd} from './Shots';
// shot boundaries in frames @30fps (VO starts at 0.5 s)
export const CUTS = [0, 80, 164, 216, 273, 357, 415, 478, 591, 631, 672, 825, 933, 1010, 1076, 1149, 1227, 1318, 1383, 1530];
export const TOTAL = 1530;
const shots: React.ReactNode[] = [
  <S1File />,
  <SClip src="clips/room.mp4" from={4} sub="AI-GENERATED ILLUSTRATION · NO REAL PEOPLE" />,
  <S3Soc />, <S4Soc />, <S5Sey />,
  <SClip src="clips/macro.mp4" from={0} sub="AI-GENERATED ILLUSTRATION" />,
  <S7P14 />, <S8P13 />, <S9View />, <S10Az />, <S11Count />, <S12Money />, <S13Cut />, <S14Name />,
  <S15Cards phase="a" />, <S15Cards phase="b" />, <S16P14 />, <S17P20 />, <S18Dd />,
];
export const Pilot: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    {shots.map((s, i) => <Sequence key={i} from={CUTS[i]} durationInFrames={CUTS[i + 1] - CUTS[i]}>{s}</Sequence>)}
  </AbsoluteFill>
);
