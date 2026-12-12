import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
import path from 'path';
const frames = process.argv.slice(3).map(Number); const outDir = process.argv[2];
const serveUrl = path.resolve('build');
const browser = await openBrowser('chrome');
const comp = await selectComposition({serveUrl, id: 'Pilot', puppeteerInstance: browser});
for (const f of frames) {
  const t = Date.now();
  await renderStill({serveUrl, composition: comp, frame: f, output: `${outDir}/f${String(f).padStart(4,'0')}.png`, puppeteerInstance: browser, imageFormat: 'png'});
  console.log(f, Date.now() - t, 'ms');
}
await browser.close({silent: true});
