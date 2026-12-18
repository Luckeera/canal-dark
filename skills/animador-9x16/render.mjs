#!/usr/bin/env node
// Renderiza uma cena HTML (window.DURATION + window.renderFrame(t)) em MP4 1080x1920, sem dependências npm.
// Uso: node render.mjs cena.html saida.mp4 [--audio narracao.mp3] [--fps 30] [--chromium /usr/bin/chromium]
// shortcut: 1 aba, quadros PNG via CDP (~minutos para 30 s); para lotes grandes, trocar por render paralelo.
import { spawn } from 'node:child_process';
import { mkdtempSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const a = process.argv.slice(2);
const opt = (k, d) => { const i = a.indexOf(k); return i >= 0 ? a[i + 1] : d; };
const [html, out] = a.filter((x, i) => !x.startsWith('--') && !(i > 0 && a[i - 1].startsWith('--')));
if (!html || !out) { console.error('uso: render.mjs cena.html saida.mp4 [--audio f] [--fps 30]'); process.exit(2); }
const audio = opt('--audio'), fps = +opt('--fps', 30);
const bin = opt('--chromium', ['/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/google-chrome'].find(existsSync));
if (!bin) { console.error('Chromium não encontrado (use --chromium).'); process.exit(3); }
if (audio && !existsSync(audio)) { console.error('Áudio não existe: ' + audio); process.exit(2); }

const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(bin, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'anim-'))}`,
  '--hide-scrollbars', '--force-color-profile=srgb', '--disable-gpu', '--no-first-run', '--allow-file-access-from-files',
  pathToFileURL(resolve(html)).href], { stdio: 'ignore' });
const stop = () => { try { chrome.kill(); } catch {} };
process.on('exit', stop);

let ws;
for (let i = 0; i < 100 && !ws; i++) {
  try { const l = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); ws = l.find(t => t.type === 'page')?.webSocketDebuggerUrl; } catch {}
  if (!ws) await new Promise(r => setTimeout(r, 100));
}
if (!ws) { console.error('Chromium não respondeu.'); process.exit(3); }
const sock = new WebSocket(ws); await new Promise((r, j) => { sock.onopen = r; sock.onerror = j; });
let id = 0; const pend = new Map();
sock.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { const [r, j] = pend.get(d.id); pend.delete(d.id); d.error ? j(new Error(d.error.message)) : r(d.result); } };
const cdp = (method, params = {}) => new Promise((r, j) => { pend.set(++id, [r, j]); sock.send(JSON.stringify({ id, method, params })); });
const js = async expr => { const r = await cdp('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || 'erro na página'); return r.result.value; };

await cdp('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false });
await js('document.fonts.ready.then(()=>true)');
const dur = await js('window.DURATION');
if (!(dur > 0) || await js('typeof window.renderFrame') !== 'function') { console.error('A cena precisa definir window.DURATION (s) e window.renderFrame(t).'); process.exit(4); }
const n = Math.round(dur * fps);

const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
  ...(audio ? ['-i', audio] : []), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-r', String(fps),
  ...(audio ? ['-c:a', 'aac', '-b:a', '192k', '-t', String(dur)] : []), '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
const done = new Promise(r => ff.on('close', r));
for (let f = 0; f < n; f++) {
  await js(`window.renderFrame(${(f / fps).toFixed(5)})`);
  const { data } = await cdp('Page.captureScreenshot', { format: 'png' });
  if (!ff.stdin.write(Buffer.from(data, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  if (f % fps === 0) process.stderr.write(`\r${f}/${n} quadros`);
}
ff.stdin.end(); const code = await done; stop();
console.error(`\n${code === 0 ? 'ok' : 'ffmpeg falhou'}: ${out} (${dur}s, ${n} quadros)`);
process.exit(code);
