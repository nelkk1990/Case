import React from 'react';
import {Composition, Loop} from 'remotion';
import './fonts';
import {CaseFile} from './CaseFile';
import {DeskThree} from './DeskThree';
import {DeskCSS3D} from './DeskCSS3D';
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="CaseFile" component={CaseFile} durationInFrames={450} fps={30} width={1920} height={1080} />
    <Composition id="DeskThree" component={DeskThree} durationInFrames={300} fps={30} width={1920} height={1080} />
    <Composition id="DeskCSS3D" component={DeskCSS3D} durationInFrames={300} fps={30} width={1920} height={1080} />
    <Composition id="CaseFileLong" component={() => <Loop durationInFrames={450}><CaseFile /></Loop>} durationInFrames={1800} fps={30} width={1920} height={1080} />
  </>
);
