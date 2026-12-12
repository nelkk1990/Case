import React from 'react';
import {Composition} from 'remotion';
import {CaseFile} from './CaseFile';
export const Root: React.FC = () => (
  <Composition id="CaseFile" component={CaseFile} durationInFrames={300} fps={30} width={1920} height={1080} />
);
