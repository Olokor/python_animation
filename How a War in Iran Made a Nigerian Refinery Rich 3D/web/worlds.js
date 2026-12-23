// worlds.js - the 3D worlds for "How a War in Iran Made a Nigerian Refinery Rich" (three.js, cartoon shading).
// renderAt(tg) draws film time tg using plan.json (written by video.py) and returns the frame plus anchors:
// anchors[name] = [screen x, screen y, pixels per metre] so python can stand the 2D characters inside the world.
import * as THREE from './three.module.js';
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

// ------------------------------------------------------------------ WORLD 1: a Lagos street at night, a pump, a refinery gate, rain
const street = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2(C('#1a2140'), .012);
  skyDome(S, [[0, '#050814'], [.55, '#141c3a'], [.75, '#3a3358'], [1, '#2a2440']]);
  S.add(new THREE.HemisphereLight('#8a9cd8', '#3a3038', 1.1));
  const moon = new THREE.DirectionalLight('#9fb4ff', .6); moon.position.set(-30, 50, 20); moon.castShadow = true; moon.shadow.mapSize.set(2048, 2048); Object.assign(moon.shadow.camera, { left: -40, right: 40, top: 40, bottom: -40, far: 200 }); S.add(moon);
  const ground = mesh(new THREE.PlaneGeometry(400, 400), M('#2c2e36'), 0, 0, -60); ground.rotation.x = -Math.PI / 2; S.add(ground);
  const road = mesh(new THREE.PlaneGeometry(9, 160), M('#3a3c44'), 0, .01, -60); road.rotation.x = -Math.PI / 2; S.add(road);
  for (let z = 8; z > -58; z -= 5) { const l = mesh(new THREE.PlaneGeometry(.25, 2.2), E('#e9e4d8', .9), 0, .02, z, false); l.rotation.x = -Math.PI / 2; S.add(l); }
  const r = rng(11);
  for (const side of [-1, 1]) for (let i = 0; i < 9; i++) {
    const h = 6 + r() * 14, z = -4 - i * 7.5, x = side * (11 + r() * 3);
    const b = box(6, h, 6, M('#2a3050', { map: windowsTex(i * 7 + (side + 3), .45) }), x, h / 2, z); S.add(ink(b, .1));
    if (r() < .5) { const sg = mesh(new THREE.PlaneGeometry(3.4, 1), new THREE.MeshBasicMaterial({ map: label(['JOLLOF HUB', 'TOP UP HERE', 'BUKA', 'PHONE REPAIRS', 'GOD IS GOOD'][(i + side + 5) % 5], 512, 150, ['#d8487a', '#3b82d8', '#f4d35e', '#4b8b5a', '#e0a63a'][i % 5], '#ffffff', 92), toneMapped: false }), x - side * 3.05, 3.2, z, false); sg.rotation.y = -side * Math.PI / 2; S.add(sg); }
  }
  // street lamps with dusty beams
  const lamps = [];
  for (let i = 0; i < 6; i++) { const z = -2 - i * 10, x = (i % 2 ? 1 : -1) * 5.6; S.add(ink(cyl(.09, 6, '#4a4f5a', x, 3, z, 8), .05)); S.add(box(1.4, .12, .3, '#4a4f5a', x - Math.sign(x) * .6, 6, z)); const bulb = mesh(new THREE.SphereGeometry(.18, 10, 8), E('#ffe2a8', 2), x - Math.sign(x) * 1.1, 5.9, z, false); bulb.userData.noink = true; S.add(bulb); lamps.push(beam(S, x - Math.sign(x) * 1.1, 5.9, z, 2.6, 6, '#ffd89a', .07)); const pl = new THREE.PointLight('#ffcf87', 22, 14, 1.6); pl.position.set(x - Math.sign(x) * 1.1, 5.5, z); S.add(pl); }
  // filling station (foreground left)
  const st = new THREE.Group(); st.position.set(-7.5, 0, 3); S.add(st);
  st.add(box(9, .6, 6, '#1f8a4c', 0, 5.2, 0)); for (const [x, z] of [[-4, -2.6], [4, -2.6], [-4, 2.6], [4, 2.6]]) st.add(cyl(.18, 5, '#e9e4d8', x, 2.5, z, 10));
  const fs = mesh(new THREE.PlaneGeometry(8.6, .55), new THREE.MeshBasicMaterial({ map: label('FILLING STATION', 1024, 72, '#1f8a4c', '#ffffff', 60), toneMapped: false }), 0, 5.2, 3.02, false); fs.userData.noink = true; st.add(fs);
  ink(st, .06); const cl = new THREE.RectAreaLight ? null : null;
  const pump = pumpMesh(); pump.position.set(1.0, 0, .5); st.add(pump);
  const under = new THREE.PointLight('#fff2d0', 40, 16, 1.4); under.position.set(0, 4.6, 0); st.add(under);
  const taxi = car('#f2c12e'); taxi.position.set(-9.8, 0, 4.2); taxi.rotation.y = .1; S.add(taxi);
  // the gate and the refinery behind it
  const gate = new THREE.Group(); gate.position.set(0, 0, -62); S.add(gate);
  gate.add(box(.9, 7, .9, '#6a707a', -6, 3.5, 0), box(.9, 7, .9, '#6a707a', 6, 3.5, 0));
  const bars = new THREE.Group(); gate.add(bars); for (let i = 0; i < 15; i++) bars.add(box(.14, 5.6, .14, '#9aa3ad', -5.2 + i * .74, 3, 0)); bars.add(box(11, .22, .22, '#9aa3ad', 0, 5.6, 0), box(11, .22, .22, '#9aa3ad', 0, .7, 0));
  for (const s of [-1, 1]) for (let i = 0; i < 14; i++) gate.add(box(.1, 3.2, .1, '#5a606a', s * (7 + i * 1.6), 1.6, 0));
  const signTex = canvasTex(1024, 256, () => {}); const sign = mesh(new THREE.PlaneGeometry(5.2, 1.3), new THREE.MeshBasicMaterial({ map: signTex, toneMapped: false }), 0, 3.4, .25, false); sign.userData.noink = true; gate.add(sign);
  ink(gate, .05);
  const ref = new THREE.Group(); ref.position.set(0, 0, -100); S.add(ref);
  for (let i = 0; i < 6; i++) ref.add(cyl(1.1 + (i % 2) * .5, 18 + i * 4, '#5a6478', -22 + i * 8.5, (18 + i * 4) / 2, -10 - (i % 3) * 6, 18));
  for (let i = 0; i < 6; i++) { const x = [-34, -24, -14, 14, 24, 34][i]; ref.add(cyl(4.5, 6, '#b8c2cf', x, 3, 4 + (i % 2) * 7, 28)); }
  for (let i = 0; i < 4; i++) ref.add(box(60, .5, .5, '#6a707a', 0, 2 + i * 1.6, 0));
  ref.add(cyl(.5, 30, '#7d8794', 26, 15, -4, 10)); const flame = mesh(new THREE.ConeGeometry(1.1, 4, 14), E('#ffb347', 2.2), 26, 32, -4, false); flame.userData.noink = true; ref.add(flame);
  const flareL = new THREE.PointLight('#ff9a3c', 400, 90, 1.5); flareL.position.set(26, 32, -4); ref.add(flareL);
  ink(ref, .08); const yardL = new THREE.PointLight('#ffd89a', 60, 30, 1.4); yardL.position.set(0, 8, -74); S.add(yardL);
  for (let i = 0; i < 40; i++) { const lt = mesh(new THREE.SphereGeometry(.18, 6, 4), E('#ffd27a', 2), -30 + (i * 7.3) % 60, 2 + (i * 3.1) % 18, -8 + (i % 5) * 3, false); lt.userData.noink = true; ref.add(lt); }
  // the tanker queue
  const tankers = [tankerTruck('#c8463c'), tankerTruck('#3b6ea5'), tankerTruck('#e0a63a')];
  tankers.forEach((t, k) => { t.position.set(2.2, 0, -54 + k * 10); S.add(t); });
  // rain
  const N = 2600, rp = new Float32Array(N * 6), rr = rng(5), base = [];
  for (let i = 0; i < N; i++) base.push([(rr() - .5) * 60, rr() * 24, 8 - rr() * 80]);
  const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.BufferAttribute(rp, 3));
  const rain = new THREE.LineSegments(rg, new THREE.LineBasicMaterial({ color: '#9fb6e8', transparent: true, opacity: .45 })); S.add(rain);
  const anchors = { kunle: V(-5.4, 0, 5.6), att: V(-8.2, 0, 5.4), driver: V(2.2, 2.3, -58.2), tank: V(0, 0, -76) };
  function update(t, sh) {
    for (let i = 0; i < N; i++) { const [x, y0, z] = base[i]; const y = ((y0 - t * 22) % 24 + 24) % 24; rp.set([x, y, z, x - .1, y + .55, z], i * 6); } rg.attributes.position.needsUpdate = true;
    flame.scale.set(1 + .15 * Math.sin(t * 13), 1 + .25 * Math.sin(t * 9) * Math.sin(t * 4), 1); flareL.intensity = 380 + 60 * Math.sin(t * 11);
    const k = sh.kw || {}, md = k.mode, e = sh.ev;
    // price on the pump
    const P = k.p || [774]; let v = P[0]; const ro = k.ro || 0; for (let i = 0; i < P.length - 1; i++) { const u = t - (e[i + ro] ?? 99); if (u > 0) v = lerp(P[i], P[i + 1], smooth(u / .8)); } paintPrice(pump.userData.disp, v);
    // the gate sign
    const susp = (md === 'sign' && t > (e[0] ?? 99)) || (md === 'sign80' && t > (e[1] ?? 99)); const txt = (md === 'sign' || md === 'sign80') ? (susp ? 'LOADING SUSPENDED' : 'LOADING') : 'DANGOTE REFINERY GATE';
    if (signTex.userData.last !== txt) { const g = signTex.userData.g; g.fillStyle = susp ? '#c8312c' : '#f4efe0'; g.fillRect(0, 0, 1024, 256); g.strokeStyle = '#161414'; g.lineWidth = 14; g.strokeRect(7, 7, 1010, 242); g.fillStyle = susp ? '#ffffff' : '#161414'; g.font = 'bold 110px "Caveat", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 512, 132); signTex.needsUpdate = true; signTex.userData.last = txt; }
    const flip = (md === 'sign' && t > e[0] && t < e[0] + .35) || (md === 'sign80' && t > e[1] && t < e[1] + .35); sign.rotation.x = flip ? Math.PI * 2 * smooth((t - (md === 'sign' ? e[0] : e[1])) / .35) : 0;
    // gate rattle, gate opening, the queue arriving
    bars.position.x = md === 'shut' && t > e[0] && t < e[0] + .6 ? Math.sin(t * 60) * .08 * (1 - (t - e[0]) / .6) : (md === 'open' && t > e[0] ? 11 * smooth((t - e[0]) / 1.4) : 0);
    const arrive = md === 'wait' && !k.day ? smooth(t / 2.5) : 1;
    tankers.forEach((tk, i) => { tk.position.z = -54 + i * 10 + (1 - arrive) * 18 * (i === 2 ? 1 : 0) - (md === 'open' && t > e[0] ? 20 * smooth((t - e[0] - .8) / 3) : 0); });
  }
  // camera moves per shot (position, target) at the start and end of the shot
  const CAMS = {
    station: [[V(-3.2, 1.9, 13), V(-6.2, 1.7, 3.6)], [V(-3.8, 2.4, 11.6), V(-6.2, 1.8, 3.6)]],
    wait: [[V(-1.5, 7, 4), V(1, 2, -50)], [V(1, 4.5, -30), V(1, 2.5, -60)]],
    shut: [[V(10.5, 3.6, -64), V(1.5, 2.6, -57)], [V(9.8, 3.3, -64.3), V(1.5, 2.6, -57.3)]],
    sign: [[V(1.5, 3.3, -52), V(0, 3.4, -62)], [V(.8, 3.4, -55), V(0, 3.4, -62)]],
    sign80: [[V(1.5, 3.3, -50), V(0, 3.4, -62)], [V(.8, 3.4, -54), V(0, 3.4, -62)]],
    open: [[V(-3, 4, -40), V(0, 3, -62)], [V(-3, 5, -46), V(0, 3, -70)]],
    yard: [[V(0, 3.2, -66), V(0, 2.4, -76)], [V(0, 2.7, -69.5), V(0, 2.4, -76)]],
    skit: [[V(-6.8, 1.9, 11.5), V(-6.8, 1.6, 5)], [V(-6.8, 1.8, 10.8), V(-6.8, 1.6, 5)]],
  };
  return { S, update, CAMS, anchors };
})();

// ------------------------------------------------------------------ WORLD 2: a war room; the Gulf is a 3D map on the table
const PX = (x, y) => V((x - 960) / 1920 * 14, 0, (y - 540) / 1080 * 8);
const IRAN = [[-300, -200], [-300, 380], [200, 330], [600, 300], [900, 330], [1150, 380], [1330, 470], [1440, 470], [1600, 420], [2300, 400], [2300, -200]];
const ARAB = [[-300, 1400], [-300, 780], [200, 700], [650, 600], [900, 560], [1040, 640], [1120, 600], [1250, 560], [1350, 610], [1420, 560], [1480, 640], [1600, 720], [1900, 800], [2300, 820], [2300, 1400]];
const table = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.Fog(C('#120c0a'), 14, 40);
  S.add(new THREE.HemisphereLight('#8a7a6a', '#201410', 1.1)); const fill = new THREE.DirectionalLight('#ffe0c0', .9); fill.position.set(-6, 10, 8); S.add(fill);
  const room = mesh(new THREE.BoxGeometry(40, 16, 40), M('#3a2a20', { side: THREE.BackSide }), 0, 7, 0, false); S.add(room);
  for (let i = 0; i < 5; i++) { const mp = mesh(new THREE.PlaneGeometry(4, 2.8), M('#c9b48e', { map: label(['GULF ROUTES', 'TANKER TRAFFIC', 'BRENT', 'EUROPE JET', 'AFRICA FUEL'][i], 512, 360, '#d9c49a', '#4a3020', 64) }), -10 + i * 5, 6, -19.8, false); S.add(mp); }
  const top = box(17, .5, 11, '#6a4428', 0, .75, 0); S.add(ink(top, .06)); for (const [x, z] of [[-8, -5], [8, -5], [-8, 5], [8, 5]]) S.add(box(.6, 1, .6, '#5a3a22', x, 0, z));
  const map = new THREE.Group(); map.position.set(0, 1.0, 0); S.add(map);
  const water = mesh(new THREE.PlaneGeometry(14.6, 8.6), M('#2b6f8f'), 0, .02, 0); water.rotation.x = -Math.PI / 2; map.add(water);
  for (let i = 0; i < 9; i++) { const w = mesh(new THREE.PlaneGeometry(14.6, .02), E('#ffffff', .25), 0, .03, -4 + i, false); w.rotation.x = -Math.PI / 2; map.add(w); }
  function land(pts, col) { const sh = new THREE.Shape(); pts.forEach(([x, y], i) => { const p = PX(Math.max(-60, Math.min(1980, x)), Math.max(-30, Math.min(1110, y))); i ? sh.lineTo(p.x, -p.z) : sh.moveTo(p.x, -p.z); }); const g = new THREE.ExtrudeGeometry(sh, { depth: .32, bevelEnabled: true, bevelSize: .06, bevelThickness: .06, bevelSegments: 2 }); g.rotateX(-Math.PI / 2); const m = mesh(g, M(col), 0, .0, 0); map.add(m); return m; }
  edges(land(IRAN, '#d9c08a')); edges(land(ARAB, '#e6cc96'));
  const lab = (t, x, y, s = 1) => { const p = PX(x, y); const m = mesh(new THREE.PlaneGeometry(2.6 * s, .3 * s), new THREE.MeshBasicMaterial({ map: label(t, 1024, 120, 'rgba(0,0,0,0)', '#5a3a20', 86), transparent: true, toneMapped: false }), p.x, .42, p.z, false); m.rotation.x = -Math.PI / 2; m.userData.noink = true; map.add(m); return m; };
  lab('IRAN', 700, 160, 1.3); lab('ARABIAN PENINSULA', 600, 900, 1.6); const hz = lab('STRAIT OF HORMUZ', 1440, 380, .9); hz.material.map = label('STRAIT OF HORMUZ', 1024, 120, 'rgba(0,0,0,0)', '#ffffff', 70); hz.position.y = .06;
  const ships = []; for (let i = 0; i < 9; i++) { const s = shipMini(); s.scale.setScalar(.42); map.add(s); ships.push(s); }
  const path = new THREE.CatmullRomCurve3([PX(400, 480), PX(800, 470), PX(1150, 470), PX(1440, 515), PX(1700, 560), PX(2050, 600)]);
  const gate = new THREE.Group(); const gp = PX(1440, 515); gate.position.set(gp.x, -1, gp.z); map.add(gate);
  gate.add(box(.25, 1.1, 1.6, '#6a707a', 0, .55, 0)); for (let i = 0; i < 4; i++) gate.add(box(.3, .08, 1.62, '#c8312c', 0, .2 + i * .25, 0)); ink(gate, .03);
  const lamp = cyl(.6, .5, '#2a2a2a', 0, 8.5, 0); S.add(lamp); const bulb = mesh(new THREE.SphereGeometry(.3, 12, 8), E('#ffe2a8', 2.5), 0, 8.2, 0, false); S.add(bulb);
  const spot = new THREE.SpotLight('#ffdca0', 110, 30, .62, .6, 1.4); spot.position.set(0, 8.2, 0); spot.target.position.set(0, 1, 0); spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); S.add(spot, spot.target);
  beam(S, 0, 8.2, 0, 5.2, 7.2, '#ffd89a', .045);
  const dust = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ color: '#ffe8c0', size: .05, transparent: true, opacity: .7 })); const dn = 400, dp = new Float32Array(dn * 3), dr = rng(3), db = []; for (let i = 0; i < dn; i++) db.push([(dr() - .5) * 8, 1.2 + dr() * 6.5, (dr() - .5) * 8, dr()]); dust.geometry.setAttribute('position', new THREE.BufferAttribute(dp, 3)); S.add(dust);
  // strikes: flash spheres, smoke puffs, arcs
  const STR = [[520, 160], [760, 120], [980, 220], [360, 260]].map(([x, y]) => PX(x, y));
  const flashes = STR.map(p => { const g = new THREE.Group(); g.position.set(p.x, .45, p.z); const f = mesh(new THREE.SphereGeometry(.16, 14, 10), E('#ffb347', 3), 0, 0, 0, false); f.userData.noink = true; g.add(f); const L = new THREE.PointLight('#ff9a3c', 0, 6, 1.4); g.add(L); const puffs = []; for (let k = 0; k < 5; k++) { const p_ = mesh(new THREE.SphereGeometry(.22, 10, 8), M('#5a5a60', { transparent: true, opacity: .9 }), 0, 0, 0, false); p_.userData.noink = true; g.add(p_); puffs.push(p_); } map.add(g); return { g, f, L, puffs }; });
  const TGT = [[600, 700], [900, 620], [1250, 640], [1500, 700]].map(([x, y]) => PX(x, y)); const src = PX(800, 250);
  const arcs = TGT.map(p => { const cv = new THREE.QuadraticBezierCurve3(V(src.x, .5, src.z), V((src.x + p.x) / 2, 3, (src.z + p.z) / 2), V(p.x, .45, p.z)); const g = new THREE.TubeGeometry(cv, 48, .035, 6, false); const m = mesh(g, E('#ff7040', 1.6), 0, 0, 0, false); m.userData.noink = true; map.add(m); return m; });
  const hits = TGT.map(p => { const f = mesh(new THREE.SphereGeometry(.13, 12, 8), E('#ffb347', 3), p.x, .45, p.z, false); f.userData.noink = true; map.add(f); return f; });
  const glowS = mesh(new THREE.CircleGeometry(1.6, 32), new THREE.MeshBasicMaterial({ color: '#fff2c4', transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }), gp.x, .07, gp.z, false); glowS.rotation.x = -Math.PI / 2; glowS.userData.noink = true; map.add(glowS);
  const anchors = { strait: V(gp.x, 1.5, gp.z), iran: V(PX(700, 200).x, 1.5, PX(700, 200).z) };
  function puff(F, u, s = 1) { F.f.visible = u > 0 && u < 1; F.f.scale.setScalar(Math.max(.01, s * (1 + 2 * clamp(u / .3)) * (1 - clamp((u - .3) / .6)))); F.L.intensity = u > 0 ? 40 * (1 - clamp(u / 1.2)) : 0; F.puffs.forEach((p, k) => { const v = u - .15; p.visible = v > 0; const a = k * 1.3; p.position.set(Math.cos(a) * .25 * clamp(v), .2 + k * .12 * clamp(v / 1.5) + v * .15, Math.sin(a) * .25 * clamp(v)); p.scale.setScalar(.6 + clamp(v / 1.2) * 1.2); p.material.opacity = .85 * (1 - clamp((v - 2) / 2)); }); }
  function update(t, sh) {
    const k = sh.kw || {}, md = k.mode, e = sh.ev; const ev = (i) => t - (e[i] ?? 99);
    for (let i = 0; i < dn; i++) { const [x, y, z, s] = db[i]; dp.set([x + .3 * Math.sin(t * .3 + s * 9), 1.2 + ((y - 1.2 + t * .08 * (.5 + s)) % 6.5), z + .3 * Math.cos(t * .2 + s * 7)], i * 3); } dust.geometry.attributes.position.needsUpdate = true;
    let speed = 0; if (md === 'freeze') speed = ev(1) > 0 ? 0 : 1; if (md === 'strike' && !k.label) speed = 1; if (md === 'zoom' || md === 'hitback') speed = 0; if (md === 'reopen') speed = ev(1) > 0 ? .25 : 0; if (md === 'flow' || md === 'dawn') speed = .6;
    ships.forEach((s, i) => { const off = speed ? (i / 9 + t * speed * .03) % 1 : (i / 9 + .03) % 1; const p = path.getPointAt(off); const p2 = path.getPointAt(Math.min(1, off + .01)); s.position.set(p.x, .04, p.z); s.lookAt(p2.x, 1.04, p2.z); });
    let gk = 0; if (md === 'shut') gk = smooth(ev(0) / .35); if (['zero', 'zoom', 'ceasefire', 'mines'].includes(md)) gk = 1; if (md === 'reopen') gk = 1 - .5 * smooth(ev(0) / 1); if (md === 'creak') gk = .55; if (md === 'dawn') gk = .5 - .4 * smooth(ev(0) / 2);
    gate.position.y = -1.1 + 1.1 * gk + (md === 'shut' && ev(0) > 0 && ev(0) < .5 ? Math.sin(ev(0) * 50) * .03 : 0);
    flashes.forEach((F, i) => puff(F, md === 'strike' ? ev(0) - i * .18 : -1));
    arcs.forEach((a, i) => { const u = md === 'hitback' ? clamp((ev(0) - i * .15) / .8) : 0; a.visible = u > 0; a.geometry.setDrawRange(0, Math.floor(a.geometry.index.count * u / 3) * 3); });
    hits.forEach((h, i) => { const u = md === 'hitback' ? ev(0) - i * .15 - .8 : -1; h.visible = u > 0 && u < 1; h.scale.setScalar(Math.max(.01, 1 + 3 * clamp(u / .3))); });
    glowS.material.opacity = md === 'zoom' ? .35 * clamp(ev(0) / .5) : (md === 'freeze' ? .25 * clamp(ev(0) / .5) : 0);
    bulb.material.color.setScalar(2.5 + .1 * Math.sin(t * 17));
  }
  const s0 = PX(1440, 515);
  const CAMS = {
    strike: [[V(-3, 9, 10), V(-1.5, 1, -1)], [V(-2.2, 8, 8.4), V(-1.2, 1, -1.4)]],
    freeze: [[V(2, 8, 8.5), V(2, 1, 0)], [V(s0.x - .5, 5, s0.z + 6.5), V(s0.x - .5, 1, s0.z)]],
    hitback: [[V(0, 10, 9), V(0, 1, -.5)], [V(0, 9.4, 8), V(0, 1, -.2)]],
    shut: [[V(s0.x - 3, 4.5, s0.z + 6), V(s0.x, 1.2, s0.z)], [V(s0.x - 2.2, 3.6, s0.z + 4.6), V(s0.x, 1.3, s0.z)]],
    zoom: [[V(0, 11, 9.5), V(0, 1, 0)], [V(s0.x - .3, 4.2, s0.z + 4.8), V(s0.x, 1, s0.z)]],
    zero: [[V(s0.x - 4, 4.5, s0.z + 6.5), V(s0.x - 1, 1, s0.z)], [V(s0.x - 3, 4, s0.z + 5.6), V(s0.x - 1, 1, s0.z)]],
  };
  return { S, update, CAMS, anchors };
})();

// ------------------------------------------------------------------ WORLD 3: Third Mainland Bridge at sunset, cars turning into oil tankers
const bridge = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.Fog(C('#f0a070'), 60, 260);
  skyDome(S, [[0, '#2a3a7a'], [.42, '#7a5aa0'], [.62, '#f39a6a'], [.7, '#ffd08a'], [1, '#ffd08a']]);
  S.add(new THREE.HemisphereLight('#ffd0a0', '#304060', .9));
  const sun = new THREE.DirectionalLight('#ffb070', 2.2); sun.position.set(60, 18, -120); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -60, right: 60, top: 30, bottom: -30, far: 300 }); S.add(sun);
  const sunD = mesh(new THREE.SphereGeometry(9, 24, 16), new THREE.MeshBasicMaterial({ color: '#fff2c4', fog: false, toneMapped: false }), 70, 14, -300, false); sunD.userData.noink = true; S.add(sunD);
  const water = mesh(new THREE.PlaneGeometry(800, 800), new THREE.MeshPhongMaterial({ color: '#2d6a8a', shininess: 90, specular: C('#ffd0a0') }), 0, 0, 0, false); water.rotation.x = -Math.PI / 2; S.add(water);
  const streak = mesh(new THREE.PlaneGeometry(10, 240), new THREE.MeshBasicMaterial({ color: '#ffd08a', transparent: true, opacity: .35, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }), 40, .05, -170, false); streak.rotation.x = -Math.PI / 2; streak.rotation.z = .15; streak.userData.noink = true; S.add(streak);
  const deck = box(320, .8, 8, '#9aa3ad', 0, 5, 0); S.add(ink(deck, .08)); S.add(box(320, .6, .3, '#e9e4d8', 0, 5.7, 4), box(320, .6, .3, '#e9e4d8', 0, 5.7, -4));
  for (let x = -156; x < 160; x += 8) S.add(ink(box(1.2, 5, 1.6, '#8a929c', x, 2.4, 0), .06));
  const r = rng(21); for (let i = 0; i < 26; i++) { const h = 8 + r() * 30; S.add(ink(box(8, h, 8, M('#8199b5', { map: windowsTex(i, .4, false) }), -120 + i * 10, h / 2, -110 - r() * 30), .2)); }
  const veh = []; for (let i = 0; i < 16; i++) { const lane = i % 2; const c = car(['#c8463c', '#3b6ea5', '#e0a63a', '#f2c12e', '#4b8b5a'][i % 5]); const tk = tankerTruck(['#c8463c', '#3b6ea5', '#e0a63a'][i % 3]); [c, tk].forEach(o => { o.rotation.y = lane ? Math.PI / 2 : -Math.PI / 2; o.position.y = 5.4; S.add(o); }); veh.push({ c, tk, lane, off: i * 20 }); }
  function update(t, sh) {
    const k = sh.kw || {}, md = k.mode, e = sh.ev; const conv = md === 'tankers' ? clamp((t - (e[0] ?? 99)) / 1.5) : (md === 'counter' ? 1 : 0);
    veh.forEach((v, i) => { const sp = md === 'rush' ? 9 : 5; const x = ((v.off + t * sp * (v.lane ? -1 : 1)) % 320 + 320) % 320 - 160; const isT = conv > ((i * 7) % 16) / 16; v.c.visible = !isT; v.tk.visible = isT; [v.c, v.tk].forEach(o => { o.position.x = x; o.position.z = v.lane ? 2 : -2; o.scale.setScalar(isT ? .55 : 1); }); });
    streak.material.opacity = .3 + .08 * Math.sin(t * 2);
  }
  const CAMS = {
    rush: [[V(-30, 2, 26), V(0, 5, 0)], [V(-20, 3, 22), V(10, 5, 0)]],
    tankers: [[V(-6, 8, 14), V(4, 5, 0)], [V(-2, 7, 11), V(6, 5, 0)]],
    counter: [[V(10, 16, 30), V(0, 5, 0)], [V(14, 22, 36), V(0, 5, -10)]],
  };
  return { S, update, CAMS, anchors: {} };
})();

// ------------------------------------------------------------------ WORLD 4: the globe, then a 3D Africa under a searchlight
const AF = [[.30, .05], [.45, .03], [.60, .07], [.72, .10], [.86, .12], [.90, .22], [.97, .37], [.88, .46], [.81, .60], [.79, .75], [.70, .88], [.60, .97], [.52, .95], [.48, .80], [.45, .62], [.42, .50], [.38, .44], [.28, .45], [.15, .40], [.05, .30], [.08, .18], [.20, .10]];
const AFP = (x, y) => V((x - .5) * 18, 0, (y - .5) * 20);
const space = (() => {
  const S = new THREE.Scene(); S.background = C('#050814');
  const sp = new Float32Array(1800 * 3), r = rng(9); for (let i = 0; i < 1800; i++) { const v = V(r() - .5, r() - .5, r() - .5).normalize().multiplyScalar(300); sp.set([v.x, v.y, v.z], i * 3); }
  const stars = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(sp, 3)), new THREE.PointsMaterial({ color: '#ffffff', size: .9 })); S.add(stars);
  S.add(new THREE.AmbientLight('#4060a0', .5)); const key = new THREE.DirectionalLight('#ffffff', 1.4); key.position.set(-20, 10, 20); S.add(key);
  const earthTex = canvasTex(1024, 512, (g, w, h) => { g.fillStyle = '#2b6fae'; g.fillRect(0, 0, w, h); g.fillStyle = '#5fbf6a'; const blobs = [[.53, .55, .07, .14], [.52, .34, .06, .05], [.58, .28, .12, .06], [.72, .3, .1, .08], [.25, .3, .08, .1], [.3, .62, .05, .12], [.82, .65, .05, .04]]; blobs.forEach(([x, y, a, b]) => { g.beginPath(); g.ellipse(x * w, y * h, a * w, b * h, 0, 0, Math.PI * 2); g.fill(); }); g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, 20); g.fillRect(0, h - 20, w, 20); });
  const earth = mesh(new THREE.SphereGeometry(6, 64, 48), new THREE.MeshToonMaterial({ map: earthTex, gradientMap: grad }), 0, 0, 0, false); S.add(ink(earth, .2));
  const searchL = new THREE.SpotLight('#fff2c4', 260, 60, .12, .5, 1); S.add(searchL, searchL.target); const cone = beam(S, 0, 0, 0, 1.6, 22, '#fff2c4', .08);
  // Africa relief world, in the same scene far away
  const S2 = new THREE.Scene(); S2.background = C('#081428'); S2.fog = new THREE.Fog(C('#081428'), 40, 90); const af = new THREE.Group(); S2.add(af); const key2 = new THREE.DirectionalLight('#fff4e0', 1.3); key2.position.set(-10, 20, 12); S2.add(key2);
  const sea = mesh(new THREE.PlaneGeometry(120, 120), M('#1d4a6a'), 0, 0, 0, false); sea.rotation.x = -Math.PI / 2; af.add(sea);
  const sh = new THREE.Shape(); AF.forEach(([x, y], i) => { const p = AFP(x, y); i ? sh.lineTo(p.x, -p.z) : sh.moveTo(p.x, -p.z); }); const ag = new THREE.ExtrudeGeometry(sh, { depth: .7, bevelEnabled: true, bevelSize: .2, bevelThickness: .2 }); ag.rotateX(-Math.PI / 2); const afm = mesh(ag, M('#e6c88f'), 0, 0, 0); af.add(edges(afm));
  const ng = AFP(.40, .40); const pin = mesh(new THREE.SphereGeometry(.28, 14, 10), E('#1f8a4c', 1.3), ng.x, 1.1, ng.z, false); af.add(pin);
  const eastGlow = new THREE.PointLight('#ff6a4a', 0, 18, 1.2); const ep = AFP(.8, .62); eastGlow.position.set(ep.x, 3, ep.z); af.add(eastGlow); const eastDisc = mesh(new THREE.CircleGeometry(4.5, 40), new THREE.MeshBasicMaterial({ color: '#ff5a3a', transparent: true, opacity: 0, depthWrite: false, toneMapped: false }), ep.x - 1, 1.15, ep.z + 1, false); eastDisc.rotation.x = -Math.PI / 2; eastDisc.userData.noink = true; af.add(eastDisc);
  const afSpot = new THREE.SpotLight('#fff2c4', 0, 60, .16, .5, 1); af.add(afSpot, afSpot.target); const afCone = beam(af, 0, 18, 0, 2.4, 17, '#fff2c4', .09);
  af.add(new THREE.HemisphereLight('#8aa0c8', '#203040', 1.2));
  const anchors = { lekki: V(ng.x + 1.2, .9, ng.z + .8) };
  function update(t, sh) {
    const k = sh.kw || {}, md = k.mode, e = sh.ev; earth.rotation.y = t * .15 - .6;
    const a = t * 1.7; const sx = Math.cos(a) * 3.5, sy = Math.sin(a) * 2.5; searchL.position.set(sx * 3, sy * 3, 22); searchL.target.position.set(sx, sy, 0); cone.position.set(sx * 3, sy * 3, 22); cone.lookAt(sx, sy, 0); cone.rotateX(-Math.PI / 2); searchL.intensity = md === 'globe' ? 260 : 0; cone.visible = md === 'globe';
    let tx = ng.x, tz = ng.z; if (md === 'africa') { const kk = clamp(t / 3.5); tx = lerp(8, ng.x, kk) + 1.5 * Math.cos(t * 1.4) * (1 - kk); tz = lerp(-8, ng.z, kk) + 1.2 * Math.sin(t * 1.4) * (1 - kk); }
    afSpot.intensity = (md === 'africa' || md === 'lekki') ? 220 : 0; afSpot.position.set(tx, 18, tz); afSpot.target.position.set(tx, 0, tz); afCone.visible = md === 'africa' || md === 'lekki'; afCone.position.set(tx, 18, tz);
    eastGlow.intensity = md === 'east' ? 90 * clamp(t / 1.2) : 0; eastDisc.material.opacity = md === 'east' ? .35 * clamp(t / 1.2) : 0;
  }
  const CAMS = {
    globe: [[V(0, 2, 26), V(0, 0, 0)], [V(3, 1, 22), V(0, 0, 0)]],
    africa: [[V(4, 30, 22), V(0, 0, 0)], [V(2, 22, 16), V(ng.x * .6, 0, ng.z * .6)]],
    lekki: [[V(ng.x + 4, 9, ng.z + 9), V(ng.x, 0, ng.z)], [V(ng.x + 3, 5.5, ng.z + 6.5), V(ng.x + .6, .6, ng.z + .4)]],
    east: [[V(0, 30, 20), V(2, 0, 2)], [V(4, 24, 16), V(4, 0, 3)]],
  };
  const pick = (sh) => (sh.kw.mode === 'globe' ? S : S2);
  return { S, S2, pick, update, CAMS, anchors };
})();

const WORLDS = { street, table, bridge, space }; window.__R = R; window.__S = space.S; window.__T = THREE;
let PLAN = null;
async function loadPlan() { PLAN = await (await fetch('plan.json?' + Date.now())).json(); }
function shotAt(tg) { const s = PLAN.shots; let lo = 0; for (let i = 0; i < s.length; i++) if (s[i].a <= tg) lo = i; return s[lo]; }
const shakeAt = (tg) => { let x = 0, y = 0; for (const [t0, amp] of PLAN.shakes || []) { const d = tg - t0; if (d >= 0 && d < .6) { const k = Math.exp(-d / .14); x += amp * k * Math.sin(d * 75); y += amp * k * Math.cos(d * 61); } } return [x, y]; };
window.renderAt = (tg) => {
  const sh = shotAt(tg); const w = WORLDS[sh.world]; const t = tg - sh.a; const T = Math.max(.1, sh.b - sh.a);
  w.update(t, sh);
  const key = sh.cam || sh.kw.mode; const cp = w.CAMS[key] || Object.values(w.CAMS)[0]; const k = smooth(t / T);
  const pos = cp[0][0].clone().lerp(cp[1][0], k), tgt = cp[0][1].clone().lerp(cp[1][1], k);
  // impacts shake the camera a little (screen pixels -> a tiny sideways nudge)
  const [sx, sy] = shakeAt(tg); cam.position.copy(pos); cam.lookAt(tgt); cam.translateX(sx * .004); cam.translateY(sy * .004);
  cam.updateMatrixWorld(); R.render(w.pick ? w.pick(sh) : w.S, cam);
  const an = {}; const all = Object.assign({}, w.anchors || {});
  for (const [n, p] of Object.entries(all)) { const v = p.clone().project(cam); const d = p.distanceTo(cam.position); const ppm = (HEIGHT / 2) / Math.tan(cam.fov * Math.PI / 360) / Math.max(.01, d); an[n] = [Math.round((v.x + 1) / 2 * WIDTH), Math.round((1 - v.y) / 2 * HEIGHT), +ppm.toFixed(2), v.z < 1 ? 1 : 0]; }
  return { img: canvas.toDataURL('image/jpeg', .92), anchors: an };
};
window.boot = async () => { await document.fonts.load('bold 80px Caveat'); await document.fonts.load('bold 80px "Patrick Hand"'); await document.fonts.ready; await loadPlan(); window.ready = true; };
