// node render.mjs R01 [draft|final] [t0 t1] : overlay frames from Chrome (CDP) composited on build/R01.base.mp4
import { spawn } from 'child_process';
import fs from 'fs';
import http from 'http';
import path from 'path';
const ROOT = 'D:/dd-reels', FF = ROOT + '/bin/ffmpeg.exe', CHROME = process.env.CHROME || 'C:/Users/raika/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe';
const [cid, mode = 'final', a0, a1] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(`${ROOT}/build/${cid}.plan.json`));
const port = 9300 + Math.floor(Math.random() * 600);
const prof = `${ROOT}/build/prof_${cid}_${port}`;
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.replace(/\\/g, '/').startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } const m = { '.html': 'text/html', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg' }[path.extname(f)] || 'application/octet-stream'; r.writeHead(200, { 'content-type': m }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1');
await new Promise(r => srv.once('listening', r));
const sp = srv.address().port;
const ch = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, '--hide-scrollbars', '--no-first-run', '--no-default-browser-check', '--force-device-scale-factor=1', '--window-size=1080,1920', '--font-render-hinting=none', '--disable-extensions', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--disable-frame-rate-limit', '--disable-gpu-vsync', ...(process.env.GPU ? ['--use-angle=d3d11', '--enable-gpu-rasterization', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] : []), 'about:blank'], { stdio: 'ignore' });
const get = u => new Promise((res, rej) => http.get(u, r => { let s = ''; r.on('data', d => s += d); r.on('end', () => res(JSON.parse(s))); }).on('error', rej));
let tgt; for (let i = 0; i < 80; i++) { try { tgt = (await get(`http://127.0.0.1:${port}/json`)).find(t => t.type === 'page'); if (tgt) break; } catch { } await new Promise(r => setTimeout(r, 150)); }
const ws = new WebSocket(tgt.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map(); ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { const [a, b] = pend.get(m.id); pend.delete(m.id); m.error ? b(new Error(JSON.stringify(m.error))) : a(m.result); } };
const send = (method, params = {}) => new Promise((a, b) => { const i = ++id; pend.set(i, [a, b]); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async x => { const r = await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails.exception?.description || r.exceptionDetails)); return r.result.value; };
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false });
await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
await send('Page.navigate', { url: `http://127.0.0.1:${sp}/overlay.html` });
for (let i = 0; i < 60; i++) { if (await ev('typeof window.init').catch(() => 0) === 'function') break; await new Promise(r => setTimeout(r, 100)); }
const caps = await ev(`init(${JSON.stringify(plan)})`);
fs.writeFileSync(`${ROOT}/build/${cid}.caps.json`, JSON.stringify(caps));
let TS = 0, TC = 0; const shot = async t => { const a = Date.now(); await ev(`seek(${t});1`); const b = Date.now(); const x = Buffer.from((await send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true, captureBeyondViewport: false })).data, 'base64'); TS += b - a; TC += Date.now() - b; return x; };
if (mode === 'stills') {  // composited stills at given times
  const ts = process.argv.slice(4).map(Number); fs.mkdirSync(`${ROOT}/look/st`, { recursive: true });
  for (const t of ts) { fs.writeFileSync(`${ROOT}/look/st/${cid}_${t}.ov.png`, await shot(t)); }
} else {
  const t0 = a0 ? +a0 : 0, t1 = a1 ? +a1 : plan.dur; const N = Math.round((t1 - t0) * 30);
  const out = mode === 'draft' ? `${ROOT}/build/${cid}.draft.mp4` : (plan.out || `${ROOT}/out/${cid}_${plan.slug}.mp4`);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const ff = spawn(FF, ['-y', '-v', 'error', '-ss', String(t0), '-i', `${ROOT}/build/${cid}.base.mp4`, '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-', '-ss', String(t0), '-i', `${ROOT}/build/${cid}.mix.wav`,
    '-filter_complex', '[1:v]format=rgba,scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuva420p[o];[0:v][o]overlay=0:0:format=yuv420:shortest=1,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-frames:v', String(N), '-t', String(N / 30),
    '-c:v', 'libx264', '-preset', mode === 'draft' ? 'ultrafast' : 'medium', '-crf', mode === 'draft' ? '23' : '17', '-profile:v', 'high', '-r', '30', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  ff.stdin.on('error', () => { });
  const T = Date.now();
  for (let i = 0; i < N; i++) { if (process.env.BENCH && i && i % 30 == 0) console.log('frame', i, 'seek', TS, 'ms shot', TC, 'ms'); const b = await shot(t0 + i / 30); if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log(cid, out, N, 'frames', ((Date.now() - T) / 1000).toFixed(0) + 's');
}
ws.close(); ch.kill(); srv.close();
setTimeout(() => { try { fs.rmSync(prof, { recursive: true, force: true }); } catch { } process.exit(0); }, 600);
