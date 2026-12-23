// worlds.js - the 3D worlds for "How a War in Iran Made a Nigerian Refinery Rich" (three.js, cartoon shading).
// renderAt(tg) draws film time tg using plan.json (written by video.py) and returns the frame plus anchors:
// anchors[name] = [screen x, screen y, pixels per metre] so python can stand the 2D characters inside the world.
import * as THREE from './three.module.js';
export { THREE };
const WIDTH = 1920, HEIGHT = 1080;
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
R.setSize(WIDTH, HEIGHT, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.3; R.outputColorSpace = THREE.SRGBColorSpace;
const cam = new THREE.PerspectiveCamera(38, WIDTH / HEIGHT, 0.1, 900);

// ------------------------------------------------------------------ helpers
const C = (h) => new THREE.Color(h);
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const clamp = (x) => Math.max(0, Math.min(1, x));
const smooth = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const grad = (() => { const d = new Uint8Array([70, 150, 255]); const t = new THREE.DataTexture(d, 3, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
function M(col, o = {}) { return new THREE.MeshToonMaterial(Object.assign({ color: C(col), gradientMap: grad }, o)); }
function E(col, k = 1) { return new THREE.MeshBasicMaterial({ color: C(col).multiplyScalar(k), toneMapped: false }); }
const INK = new THREE.MeshBasicMaterial({ color: 0x161414, side: THREE.BackSide });
function ink(obj, w = 0.045) {
  // cartoon outline: a slightly bigger black copy seen from inside
  obj.traverse(o => { if (o.isMesh && !o.userData.noink && !o.userData.isInk) { const s = new THREE.Mesh(o.geometry, INK); s.userData.isInk = true; s.userData.noink = true; const b = new THREE.Box3().setFromBufferAttribute(o.geometry.attributes.position); const sz = b.getSize(V(0, 0, 0)); s.scale.set(1 + w / Math.max(sz.x, .05), 1 + w / Math.max(sz.y, .05), 1 + w / Math.max(sz.z, .05)); s.castShadow = false; s.receiveShadow = false; o.add(s); } });
  return obj;
}
function edges(m, col = '#161414') { const l = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 30), new THREE.LineBasicMaterial({ color: col })); l.userData.noink = true; m.add(l); m.userData.noink = true; return m; }
function mesh(geo, mat, x = 0, y = 0, z = 0, cast = true) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = cast; m.receiveShadow = true; return m; }
function box(w, h, d, col, x, y, z) { return mesh(new THREE.BoxGeometry(w, h, d), typeof col === 'string' ? M(col) : col, x, y, z); }
function cyl(r, h, col, x, y, z, seg = 20) { return mesh(new THREE.CylinderGeometry(r, r, h, seg), typeof col === 'string' ? M(col) : col, x, y, z); }
function canvasTex(w, h, draw) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d'); draw(g, w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData = { cv, g, draw }; return t; }
function label(text, w, h, bg, fg, size, font = 'bold') {
  return canvasTex(w, h, (g, W_, H_) => { g.fillStyle = bg; g.fillRect(0, 0, W_, H_); g.fillStyle = fg; g.font = `${font} ${size}px "Caveat", "Patrick Hand", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, W_ / 2, H_ / 2); });
}
function windowsTex(seed, lit = 0.5, night = true) {
  const r = rng(seed);
  return canvasTex(256, 512, (g, w, h) => { g.fillStyle = night ? '#232a44' : '#8199b5'; g.fillRect(0, 0, w, h); for (let y = 20; y < h - 20; y += 46) for (let x = 18; x < w - 20; x += 44) { g.fillStyle = r() < lit ? (night ? '#ffd27a' : '#dfeef7') : (night ? '#1a2036' : '#6f87a6'); g.fillRect(x, y, 26, 30); } });
}
function skyTex(stops) { const t = canvasTex(16, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); stops.forEach(([p, c]) => gr.addColorStop(p, c)); g.fillStyle = gr; g.fillRect(0, 0, w, h); }); return t; }
function skyDome(scene, stops) { const s = new THREE.Mesh(new THREE.SphereGeometry(600, 32, 16), new THREE.MeshBasicMaterial({ map: skyTex(stops), side: THREE.BackSide, fog: false, toneMapped: false })); scene.add(s); return s; }
function beam(scene, x, y, z, r, h, col, op) {
  // a visible cone of light (the dusty beam look)
  const g = new THREE.ConeGeometry(r, h, 32, 1, true); g.translate(0, -h / 2, 0);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: C(col), transparent: true, opacity: op, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false }));
  m.position.set(x, y, z); m.userData.noink = true; scene.add(m); return m;
}
function person(col = '#3b6ea5') { const g = new THREE.Group(); g.add(cyl(.22, .9, col, 0, .45, 0, 10), mesh(new THREE.SphereGeometry(.2, 12, 10), M('#5a3a26'), 0, 1.1, 0)); return g; }

// ------------------------------------------------------------------ vehicles
function tankerTruck(cabCol = '#c8463c') {
  const g = new THREE.Group();
  const tank = mesh(new THREE.CapsuleGeometry(1.05, 4.6, 6, 16), M('#d9dde2'), 0, 1.75, 0); tank.rotation.x = Math.PI / 2; g.add(tank);
  g.add(box(2.1, .35, 7.4, '#3a3d45', 0, .75, -.4));
  const cab = new THREE.Group(); cab.position.set(0, 0, -4.1); g.add(cab);
  cab.add(box(2.1, 2.1, 1.8, cabCol, 0, 1.75, 0), box(1.8, .8, .05, M('#bfe3f2', { emissive: C('#223344') }), 0, 2.25, -.93));
  for (const x of [-.7, .7]) { const hl = mesh(new THREE.SphereGeometry(.14, 10, 8), E('#fff2c4', 2.2), x, 1.2, -.95, false); hl.userData.noink = true; cab.add(hl); }
  for (const z of [-4, -1.6, 2.2]) for (const x of [-1.05, 1.05]) { const w = mesh(new THREE.CylinderGeometry(.48, .48, .35, 16), M('#1c1c22'), x, .48, z); w.rotation.z = Math.PI / 2; g.add(w); }
  for (const x of [-.7, .7]) { const tl = mesh(new THREE.SphereGeometry(.1, 8, 6), E('#ff3a2a', 1.5), x, 1.1, 3.25, false); tl.userData.noink = true; g.add(tl); }
  ink(g); return g;
}
function car(col = '#f2c12e') {
  const g = new THREE.Group(); g.add(box(1.8, .6, 4, col, 0, .65, 0), box(1.6, .55, 2.1, col, 0, 1.2, .2));
  g.add(box(1.62, .4, 1.9, M('#bfe3f2', { emissive: C('#1a2a3a') }), 0, 1.22, .2));
  for (const z of [-1.3, 1.3]) for (const x of [-.92, .92]) { const w = mesh(new THREE.CylinderGeometry(.36, .36, .25, 14), M('#1c1c22'), x, .36, z); w.rotation.z = Math.PI / 2; g.add(w); }
  ink(g, .03); return g;
}
function shipMini(col = '#30343c') { const g = new THREE.Group(); g.add(box(.5, .12, 1.5, col, 0, .06, 0), box(.36, .16, .3, '#e9e4d8', 0, .2, .5), box(.12, .14, .12, '#c8463c', 0, .33, .5)); ink(g, .015); return g; }

// ------------------------------------------------------------------ the pump (its display is a canvas the price is painted on)
function pumpMesh() {
  const g = new THREE.Group();
  g.add(box(1.0, 2.2, .7, '#c8463c', 0, 1.1, 0));
  const disp = canvasTex(256, 128, (gg, w, h) => { gg.fillStyle = '#0d1114'; gg.fillRect(0, 0, w, h); });
  const scr = mesh(new THREE.PlaneGeometry(.78, .39), new THREE.MeshBasicMaterial({ map: disp, toneMapped: false }), 0, 1.75, .36, false); scr.userData.noink = true; g.add(scr);
  g.add(box(.6, .5, .05, '#f4efe0', 0, 1.1, .36));
  const hose = new THREE.Mesh(new THREE.TorusGeometry(.45, .05, 8, 24, Math.PI * 1.1), M('#202024')); hose.position.set(.5, 1.2, .1); hose.rotation.z = -1.4; g.add(hose);
  ink(g, .03); g.userData.disp = disp; return g;
}
function paintPrice(tex, v) { const g = tex.userData.g, w = 256, h = 128; g.fillStyle = '#0d1114'; g.fillRect(0, 0, w, h); g.fillStyle = '#7dffb0'; g.font = 'bold 84px "Patrick Hand", monospace'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(Math.round(v).toLocaleString('en-US'), w / 2, h / 2 + 4); tex.needsUpdate = true; }


// ------------------------------------------------------------------ more props shared by the worlds
function danfoBus() {
  const g = new THREE.Group(); g.add(box(2.2, 2.2, 5.4, '#f2c12e', 0, 1.5, 0), box(2.22, .3, 5.42, '#26262c', 0, 1.3, 0));
  for (let k = 0; k < 4; k++) for (const x of [-1.11, 1.11]) { const w = mesh(new THREE.PlaneGeometry(1, .8), M('#bfe0f0', { emissive: C('#1a2a3a') }), x, 2.05, -1.8 + k * 1.2, false); w.rotation.y = x > 0 ? Math.PI / 2 : -Math.PI / 2; w.userData.noink = true; g.add(w); }
  for (const z of [-1.8, 1.8]) for (const x of [-1.1, 1.1]) { const w = mesh(new THREE.CylinderGeometry(.45, .45, .3, 14), M('#1c1c22'), x, .45, z); w.rotation.z = Math.PI / 2; g.add(w); }
  ink(g, .04); return g;
}
function plane3d(col = '#f4f4f4', tail = '#c8463c') {
  const g = new THREE.Group(); const body = mesh(new THREE.CapsuleGeometry(1.1, 10, 6, 16), M(col), 0, 2.4, 0); body.rotation.x = Math.PI / 2; g.add(body);
  const wing = box(14, .25, 2.6, col, 0, 2.1, .5); g.add(wing); g.add(box(5, .2, 1.4, col, 0, 2.8, 5.4), box(.25, 2.4, 1.8, tail, 0, 3.9, 5.6));
  for (const x of [-3.5, 3.5]) { const e = mesh(new THREE.CylinderGeometry(.55, .55, 1.8, 14), M('#9aa3ad'), x, 1.5, -.2); e.rotation.x = Math.PI / 2; g.add(e); }
  for (let k = 0; k < 8; k++) for (const x of [-1.08, 1.08]) { const w = mesh(new THREE.CircleGeometry(.16, 10), M('#3b82d8'), x, 2.7, -4 + k * 1.1, false); w.rotation.y = x > 0 ? Math.PI / 2 : -Math.PI / 2; w.userData.noink = true; g.add(w); }
  g.add(box(.3, 1.2, .3, '#30343c', 0, .6, -4), box(.3, 1.2, .3, '#30343c', -2, .6, 1), box(.3, 1.2, .3, '#30343c', 2, .6, 1)); ink(g, .06); return g;
}
function bigShip(col = '#30343c', deck = '#c8463c') {
  const g = new THREE.Group(); const hull = new THREE.Shape(); hull.moveTo(-3, 0); hull.lineTo(3, 0); hull.lineTo(3.4, 3); hull.lineTo(-3.4, 3); hull.closePath();
  const hg = new THREE.ExtrudeGeometry(hull, { depth: 30, bevelEnabled: false }); hg.translate(0, 0, -15); const h = mesh(hg, M(col)); g.add(h);
  g.add(box(6.6, .3, 29.6, deck, 0, 3.1, 0)); g.add(box(5, 4, 4, '#e9e4d8', 0, 5, 12), box(3, 1.4, 3, '#e9e4d8', 0, 7.6, 12), box(.8, 2.4, .8, '#c8463c', 0, 9.4, 12.5));
  for (let k = 0; k < 6; k++) g.add(cyl(.35, 1, '#9aa3ad', -1.5 + (k % 2) * 3, 3.6, -10 + k * 3.4, 10)); ink(g, .1); return g;
}
function towerCrane(h = 30) { const g = new THREE.Group(); g.add(box(1, h, 1, '#e0a63a', 0, h / 2, 0), box(24, .8, .8, '#e0a63a', 6, h, 0), box(2, 2, 2, '#30343c', -5, h - .4, 0), box(1.6, 1.6, 1.6, '#e0a63a', 0, h + 1, 0)); ink(g, .08); return g; }
function pumpjack() {
  const g = new THREE.Group(); g.add(box(3, .4, 1.2, '#3a3d45', 0, .2, 0)); const tri = new THREE.Group(); g.add(tri);
  tri.add(box(.25, 2.6, .25, '#3a3d45', -.2, 1.5, -.4), box(.25, 2.6, .25, '#3a3d45', -.2, 1.5, .4));
  const beamG = new THREE.Group(); beamG.position.set(-.2, 2.8, 0); g.add(beamG); beamG.add(box(4.2, .35, .35, '#e0a63a', 0, 0, 0)); const head = box(.5, 1.1, .5, '#e0a63a', 2.1, -.4, 0); beamG.add(head); beamG.add(box(.9, .9, .9, '#3a3d45', -2, -.3, 0));
  g.add(cyl(.12, 1.6, '#30343c', 1.9, .8, 0, 8)); ink(g, .04); g.userData.beam = beamG; return g;
}
function mangrove(r) { const g = new THREE.Group(); const h = 2 + r() * 3; g.add(cyl(.18, h, '#5a4030', 0, h / 2, 0, 6)); for (let k = 0; k < 3; k++) g.add(mesh(new THREE.SphereGeometry(1 + r(), 8, 6), M(['#2f6f3e', '#3f8f4a', '#4b8b5a'][k]), (r() - .5) * 1.4, h + (r() - .2), (r() - .5) * 1.4)); return g; }
function stall(col) { const g = new THREE.Group(); g.add(box(3.4, .9, 1.6, '#8a5a35', 0, .45, 0)); for (const x of [-1.6, 1.6]) for (const z of [-.7, .7]) g.add(cyl(.06, 2.4, '#5a3a22', x, 1.2, z, 6)); const roof = box(3.8, .12, 2.2, col, 0, 2.45, 0); roof.rotation.x = -.12; g.add(roof); ink(g, .04); return g; }
function desk(col = '#8a6a4a') { const g = new THREE.Group(); g.add(box(2.4, .1, 1.1, col, 0, .78, 0), box(.1, .76, 1, col, -1.1, .38, 0), box(.1, .76, 1, col, 1.1, .38, 0)); ink(g, .03); return g; }
function monitor(tex) { const g = new THREE.Group(); g.add(box(1.1, .7, .06, '#202024', 0, 1.25, 0)); const sc = mesh(new THREE.PlaneGeometry(1, .6), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }), 0, 1.25, .035, false); sc.userData.noink = true; g.add(sc, box(.1, .3, .1, '#202024', 0, .95, 0)); return g; }
function chair(col = '#3b82d8') { const g = new THREE.Group(); g.add(box(.6, .08, .6, col, 0, .5, 0), box(.6, .6, .08, col, 0, .8, -.28)); for (const x of [-.25, .25]) for (const z of [-.25, .25]) g.add(cyl(.03, .5, col, x, .25, z, 6)); return g; }
function screenMesh(w, h, tex) { const m = mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }), 0, 0, 0, false); m.userData.noink = true; const fr = mesh(new THREE.BoxGeometry(w + .3, h + .3, .2), M('#1c1c22'), 0, 0, -.12); const g = new THREE.Group(); g.add(fr, m); return g; }
function dayLights(S, sun = [40, 60, 30], top = '#8fc3e6', bot = '#f4e9d2', hemi = 1.3, sunI = 2.4, size = 60) {
  S.add(new THREE.HemisphereLight(top, '#5a4a3a', hemi)); const d = new THREE.DirectionalLight('#fff2dc', sunI); d.position.set(...sun); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); Object.assign(d.shadow.camera, { left: -size, right: size, top: size, bottom: -size, far: 300 }); d.shadow.bias = -.0005; S.add(d); return d;
}

// ------------------------------------------------------------------ boards: a screen or sign painted from the shot's kw.board[name]
const FONT = (s) => `bold ${s}px "Caveat", "Patrick Hand", sans-serif`;
function boardTex(w = 1024, h = 576) { return canvasTex(w, h, (g, W_, H_) => { g.fillStyle = '#101418'; g.fillRect(0, 0, W_, H_); }); }
function paintBoard(tex, spec, t, ev) {
  const g = tex.userData.g, W_ = tex.image.width, H_ = tex.image.height; const u = (i) => t - (ev[i] ?? 99);
  const key = JSON.stringify(spec) + Math.round(t * 30); if (tex.userData.key === key) return; tex.userData.key = key;
  g.fillStyle = spec.bg || '#101418'; g.fillRect(0, 0, W_, H_); g.textAlign = 'center'; g.textBaseline = 'middle';
  const title = (s, y = H_ * .17) => { g.fillStyle = '#ffffff'; g.font = FONT(H_ * .12); g.fillText(s, W_ / 2, y); };
  const big = (s, col = '#7dffb0', y = H_ * .55, sz = H_ * .32) => { g.fillStyle = col; g.font = `bold ${sz}px "Patrick Hand", monospace`; g.fillText(s, W_ / 2, y); };
  const fmt = (v, dec = 0, pre = '', suf = '') => pre + Number(v).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }) + suf;
  if (spec.type === 'num') {
    const i = spec.ev ?? 0; const v = u(i) > 0 ? lerp(spec.a, spec.b, smooth(u(i) / (spec.dur || 1.2))) : spec.a;
    title(spec.title || ''); big(fmt(v, spec.dec || 0, spec.pre || '', spec.suf || ''), spec.col || '#7dffb0'); if (spec.sub) { g.fillStyle = '#f4d35e'; g.font = FONT(H_ * .1); g.fillText(spec.sub, W_ / 2, H_ * .85); }
  } else if (spec.type === 'rows') {
    title(spec.title || ''); spec.rows.forEach(([lab, val, i], k) => { if (i !== undefined && u(i) < 0) return; g.font = FONT(H_ * .12); g.fillStyle = '#ffffff'; g.textAlign = 'left'; g.fillText(lab, W_ * .1, H_ * (.42 + k * .2)); g.textAlign = 'right'; g.fillStyle = '#7dffb0'; g.font = `bold ${H_ * .15}px "Patrick Hand", monospace`; g.fillText(val, W_ * .9, H_ * (.42 + k * .2)); g.textAlign = 'center'; });
  } else if (spec.type === 'ticker') {
    const P = spec.vals; let v = P[0]; for (let k = 0; k < P.length - 1; k++) { const uu = u(k + (spec.ro || 0)); if (uu > 0) v = lerp(P[k], P[k + 1], smooth(uu / 1)); }
    g.fillStyle = '#1a2a50'; g.fillRect(0, 0, W_, H_ * .26); title(spec.sym || 'DANGREF', H_ * .14); big(fmt(v, spec.dec || 0, spec.pre || 'N'), v >= (spec.base || 0) ? '#7dffb0' : '#ff7a6a'); if (spec.sub) { g.fillStyle = '#f4d35e'; g.font = FONT(H_ * .1); g.fillText(spec.sub, W_ / 2, H_ * .86); }
    for (let k = 0; k < 6; k++) { g.fillStyle = '#7d8a9a'; g.font = FONT(H_ * .07); g.fillText(['MTNN', 'GTCO', 'ZENITH', 'BUACEM', 'SEPLAT', 'ARADEL'][k] + ' ...', ((k * 230 - t * 120) % (W_ + 230) + W_ + 230) % (W_ + 230) - 115, H_ * .96); }
  } else if (spec.type === 'pie') {
    const i = spec.ev ?? 0; const k = u(i) > 0 ? smooth(u(i) / .9) : (spec.static ? 1 : 0); const fr = spec.frac2 !== undefined && u(spec.ev2 ?? 1) > 0 ? lerp(spec.frac, spec.frac2, smooth(u(spec.ev2 ?? 1) / 1.2)) : spec.frac;
    title(spec.title || ''); const cx = W_ * .38, cy = H_ * .58, r = H_ * .3; g.fillStyle = spec.rest || '#1f8a4c'; g.beginPath(); g.arc(cx, cy, r, 0, Math.PI * 2); g.fill();
    g.fillStyle = spec.col || '#c8463c'; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * fr * k); g.closePath(); g.fill();
    g.fillStyle = '#ffffff'; g.font = FONT(H_ * .12); g.textAlign = 'left'; if (k > .5) g.fillText(spec.label || '', W_ * .62, H_ * .58); g.textAlign = 'center';
  } else if (spec.type === 'cal') {
    g.fillStyle = '#fdfbf4'; g.fillRect(0, 0, W_, H_); g.fillStyle = '#c8312c'; g.fillRect(0, 0, W_, H_ * .26); g.fillStyle = '#ffffff'; g.font = FONT(H_ * .18); g.fillText(spec.top, W_ / 2, H_ * .13);
    const i = spec.ev ?? 1; let s = spec.a; if (u(i) > 0) { if (/^\d{4}$/.test(spec.a) && /^\d{4}$/.test(spec.b)) s = String(Math.round(lerp(+spec.a, +spec.b, smooth(u(i) / 1.5)))); else s = u(i) > .25 ? spec.b : spec.a; }
    g.fillStyle = '#161414'; g.font = FONT(H_ * .5); g.fillText(s, W_ / 2, H_ * .64);
    if (spec.circle && u(spec.circle_ev ?? 0) > 0) { g.strokeStyle = '#d62f2f'; g.lineWidth = 18; g.beginPath(); g.arc(W_ / 2, H_ * .62, H_ * .3, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * clamp(u(spec.circle_ev ?? 0) / .6)); g.stroke(); }
  } else if (spec.type === 'text') {
    title(spec.title || ''); (spec.lines || []).forEach((l, k) => { if (spec.evs && u(spec.evs[k] ?? 0) < 0) return; g.fillStyle = k === (spec.hi ?? -1) ? '#f4d35e' : '#ffffff'; g.font = FONT(H_ * (spec.size || .13)); g.fillText(l, W_ / 2, H_ * (.4 + k * .18)); });
  } else if (spec.type === 'bars') {
    title(spec.title || ''); const n = spec.items.length; spec.items.forEach(([lab, val, col], k) => { const kk = u(spec.ev ?? 0) > 0 ? smooth((u(spec.ev ?? 0) - k * .2) / .8) : 0; const bw = W_ * .5 / n, x = W_ * .25 + k * W_ * .5 / n + bw * .15, h = H_ * .55 * val / Math.max(...spec.items.map(i => i[1])) * kk; g.fillStyle = col || '#3b82d8'; g.fillRect(x, H_ * .85 - h, bw * .7, h); g.fillStyle = '#ffffff'; g.font = FONT(H_ * .08); g.fillText(lab, x + bw * .35, H_ * .93); });
  }
  tex.needsUpdate = true;
}

const WORLDS = {};
export { WIDTH, HEIGHT, canvas, R, cam, C, rng, clamp, smooth, lerp, V, grad, M, E, INK, ink, edges, mesh, box, cyl, canvasTex, label, windowsTex, skyTex, skyDome, beam, person, tankerTruck, car, shipMini, pumpMesh, paintPrice,
  danfoBus, plane3d, bigShip, towerCrane, pumpjack, mangrove, stall, desk, monitor, chair, screenMesh, dayLights, boardTex, paintBoard, WORLDS };
