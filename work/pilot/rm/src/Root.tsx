import React from 'react';
import {Composition} from 'remotion';
import './fonts';
import {Pilot, TOTAL} from './Pilot';
export const RemotionRoot: React.FC = () => (
  <Composition id="Pilot" component={Pilot} durationInFrames={TOTAL} fps={30} width={1920} height={1080} />
);
