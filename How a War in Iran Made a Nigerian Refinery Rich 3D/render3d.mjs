// render3d.mjs - renders the three.js worlds to frames: work/bg3d/000123.jpg + 000123.json (where to stand the characters).
// Run by video.py automatically, or by hand:  node render3d.mjs          (add --soft to force software WebGL)
// Needs: npm install puppeteer-core   and Google Chrome or Microsoft Edge installed. Finished frames are kept.
import puppeteer from 'puppeteer-core'; import fs from 'fs'; import http from 'http'; import path from 'path'; import os from 'os'; import { fileURLToPath } from 'url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.join(HERE, 'web'), OUT = path.join(HERE, 'work', 'bg3d'); fs.mkdirSync(OUT, { recursive: true });
const plan = JSON.parse(fs.readFileSync(path.join(WEB, 'plan.json')));
const FPS = 30, frames = new Set();
for (const s of plan.shots) for (let f = Math.max(0, Math.floor((s.a - .5) * FPS)); f <= Math.ceil((s.b + .5) * FPS); f++) frames.add(f);
const todo = [...frames].sort((a, b) => a - b).filter(f => !fs.existsSync(path.join(OUT, String(f).padStart(6, '0') + '.json')));
console.log(`3D frames: ${frames.size}, ${frames.size - todo.length} already done, ${todo.length} to render`);
if (!todo.length) process.exit(0);
const CANDIDATES = [process.env.CHROME, 'C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].filter(Boolean);
const exe = CANDIDATES.find(p => fs.existsSync(p)); if (!exe) { console.error('Chrome or Edge not found. Install Google Chrome, or set CHROME=path\\to\\chrome.exe'); process.exit(1); }
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.ttf': 'font/ttf' };
const srv = http.createServer((q, s) => { const f = path.join(WEB, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); s.end(fs.readFileSync(f)); });
await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
const soft = process.argv.includes('--soft');
const args = ['--no-sandbox', '--ignore-gpu-blocklist', '--enable-gpu-rasterization', '--disable-background-timer-throttling', '--disable-renderer-backgrounding'];
if (soft || os.platform() === 'linux' && !process.env.DISPLAY) args.push('--use-angle=swiftshader', '--enable-unsafe-swiftshader');
const b = await puppeteer.launch({ executablePath: exe, headless: true, args });
const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080 });
p.on('pageerror', e => console.error('page error:', e.message)); p.on('console', m => { if (m.type() === 'error') console.error('page:', m.text()); });
await p.goto(`http://127.0.0.1:${port}/index.html`); await p.waitForFunction('window.ready === true', { timeout: 120000 });
console.log('renderer:', await p.evaluate(() => { const g = document.getElementById('c').getContext('webgl2'); const d = g && g.getExtension('WEBGL_debug_renderer_info'); return d ? g.getParameter(d.UNMASKED_RENDERER_WEBGL) : 'unknown'; }));
const t0 = Date.now(); let n = 0;
for (const f of todo) {
  const r = await p.evaluate(t => window.renderAt(t), f / FPS);
  const nm = path.join(OUT, String(f).padStart(6, '0'));
  fs.writeFileSync(nm + '.jpg', Buffer.from(r.img.split(',')[1], 'base64')); fs.writeFileSync(nm + '.json', JSON.stringify(r.anchors));
  if (++n % 30 === 0) { const el = (Date.now() - t0) / 1000; process.stdout.write(`\r  ${n}/${todo.length} frames, ${(el / n).toFixed(2)} s each, about ${Math.round(el / n * (todo.length - n) / 60)} min left   `); }
}
console.log(`\n3D done in ${((Date.now() - t0) / 60000).toFixed(1)} min`); await b.close(); srv.close();
