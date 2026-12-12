import {continueRender, delayRender, staticFile} from 'remotion';
const faces: [string, string, string][] = [
  ['Anton', 'fonts/Anton.ttf', '400'],
  ['Plex Mono', 'fonts/IBMPlexMono-Medium.ttf', '500'],
  ['Plex Mono', 'fonts/IBMPlexMono-Regular.ttf', '400'],
  ['Inter', 'fonts/Inter-var.ttf', '100 900'],
];
if (typeof window !== 'undefined') {
  const h = delayRender('fonts');
  Promise.all(faces.map(([fam, f, w]) => {
    const ff = new FontFace(fam, `url(${staticFile(f)})`, {weight: w});
    return ff.load().then((l) => document.fonts.add(l));
  })).then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
}
