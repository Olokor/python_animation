// worlds_b.js - the nine new worlds: site, delta, market, dock, office, hall, exchange, airport, compound.
// Each world returns { S, update(t, sh), CAMS, anchors, boards }. Boards are screens or signs painted from kw.board.
import { THREE, C, rng, clamp, smooth, lerp, V, grad, M, E, ink, edges, mesh, box, cyl, canvasTex, label, windowsTex, skyTex, skyDome, beam, person, tankerTruck, car, pumpMesh,
  danfoBus, plane3d, bigShip, towerCrane, pumpjack, mangrove, stall, desk, monitor, chair, screenMesh, dayLights, boardTex, WORLDS } from './lib.js';

const ground = (S, w, d, col, x = 0, z = 0) => { const g = mesh(new THREE.PlaneGeometry(w, d), M(col), x, 0, z, false); g.rotation.x = -Math.PI / 2; S.add(g); return g; };
const flame = (S, x, y, z, s = 1) => { const g = new THREE.Group(); g.position.set(x, y, z); const f1 = mesh(new THREE.ConeGeometry(.8 * s, 3 * s, 12), E('#ff8a2a', 2), 0, 1.5 * s, 0, false), f2 = mesh(new THREE.ConeGeometry(.45 * s, 2 * s, 10), E('#ffe08a', 2.5), 0, 1 * s, 0, false); f1.userData.noink = f2.userData.noink = true; g.add(f1, f2); const L = new THREE.PointLight('#ff9a3c', 60 * s, 40 * s, 1.4); L.position.y = 2 * s; g.add(L); S.add(g); g.userData.tick = (t) => { const k = 1 + .15 * Math.sin(t * 17) * Math.sin(t * 7); f1.scale.set(1, k, 1); f2.scale.set(1, 2 - k, 1); L.intensity = 60 * s * k; }; return g; };
const smokeCol = (S, x, y, z, n = 10, col = '#6a6a70') => { const ps = []; for (let i = 0; i < n; i++) { const p = mesh(new THREE.SphereGeometry(.6, 10, 8), M(col, { transparent: true, opacity: .7 }), x, y, z, false); p.userData.noink = true; S.add(p); ps.push(p); } return (t) => ps.forEach((p, i) => { const u = (t * .25 + i / n) % 1; p.position.set(x + u * 3 + Math.sin(t + i) * .3, y + u * 9, z + Math.cos(t * .7 + i) * .4); p.scale.setScalar(.6 + u * 2.2); p.material.opacity = .7 * (1 - u); }); };
const crowd = (S, n, cx, cz, w, d, seed, cols = ['#3b6ea5', '#c8463c', '#e0a63a', '#1f8a4c', '#8a4ab0', '#e9e4d8']) => { const r = rng(seed), ps = []; for (let i = 0; i < n; i++) { const p = person(cols[i % cols.length]); p.position.set(cx + (r() - .5) * w, 0, cz + (r() - .5) * d); p.scale.setScalar(.9 + r() * .3); p.userData.ph = r() * 6; S.add(p); ps.push(p); } ink({ traverse: (f) => ps.forEach(p => p.traverse(f)) }, .03); return (t, k = 1) => ps.forEach(p => { p.position.y = Math.abs(Math.sin(t * 3 * k + p.userData.ph)) * .08 * k; }); };
const column = (h, r, col = '#c9cdd4') => { const g = new THREE.Group(); g.add(cyl(r, h, col, 0, h / 2, 0, 18)); for (let y = 3; y < h; y += 4) g.add(cyl(r + .15, .25, '#8a9098', 0, y, 0, 18)); g.add(mesh(new THREE.SphereGeometry(r, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M(col), 0, h, 0)); const ld = box(.1, h, .6, '#e0a63a', r + .1, h / 2, 0); g.add(ld); ink(g, .06); return g; };
const storage = (r, h, col = '#e9e4d8') => { const g = new THREE.Group(); g.add(cyl(r, h, col, 0, h / 2, 0, 28), cyl(r * 1.01, .4, '#c8463c', 0, h * .75, 0, 28)); const st = mesh(new THREE.CylinderGeometry(.08, .08, h, 6), M('#5a5f68'), r * .7, h / 2, r * .72); st.rotation.z = .5; g.add(st); ink(g, .07); return g; };
const pipeRack = (len, x, z, rot = 0) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; for (let i = 0; i <= len; i += 4) g.add(box(.3, 3, .3, '#7a808a', i - len / 2, 1.5, -.8), box(.3, 3, .3, '#7a808a', i - len / 2, 1.5, .8), box(.3, .3, 2, '#7a808a', i - len / 2, 3, 0)); ['#c8463c', '#e0a63a', '#3b82d8', '#9aa3ad'].forEach((c, k) => { const p = mesh(new THREE.CylinderGeometry(.18, .18, len, 10), M(c), 0, 3.35, -.6 + k * .4); p.rotation.z = Math.PI / 2; g.add(p); }); return g; };
const tex2 = (w, h, f) => canvasTex(w, h, f);
const signMesh = (txt, w, h, bg, fg, size, x, y, z, ry = 0) => { const m = mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: label(txt, 1024, Math.round(1024 * h / w), bg, fg, size), toneMapped: false }), x, y, z, false); m.rotation.y = ry; m.userData.noink = true; return m; };

// ------------------------------------------------------------------ SITE: the Lekki refinery on the coast (construction, finished plant, cutaway column)
const site = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2('#e8d2b0', .0032);
  const dome = skyDome(S, [[0, '#4f8fd0'], [.6, '#9cc8ea'], [.78, '#f8e2b8'], [1, '#f8e2b8']]); const dusk = skyTex([[0, '#2a2858'], [.55, '#c86a5a'], [.75, '#f4b06a'], [1, '#f4b06a']]), day = dome.material.map;
  const sun = dayLights(S, [60, 70, 40], '#9cc8ea', '#f4e9d2', 1.5, 2.6, 90); ground(S, 400, 400, '#e3c896');
  const sea = mesh(new THREE.PlaneGeometry(400, 160), M('#3a86b8'), 0, .05, 150, false); sea.rotation.x = -Math.PI / 2; S.add(sea);
  const tanks = [], cols = [], cranes = [];
  [[-34, -20], [-20, -24], [-6, -26], [-34, -38], [-20, -40]].forEach(([x, z], i) => { const tk = storage(5, 8); tk.position.set(x, 0, z); S.add(tk); tanks.push(tk); });
  [[14, -18, 40, 2.4], [22, -20, 52, 3], [30, -16, 34, 2]].forEach(([x, z, h, r]) => { const c_ = column(h, r); c_.position.set(x, 0, z); S.add(c_); cols.push(c_); });
  S.add(pipeRack(60, 0, -4), pipeRack(40, 20, -32, Math.PI / 2));
  const stack = cyl(.9, 46, '#9aa3ad', 44, 23, -40); S.add(ink(stack, .05)); const fl = flame(S, 44, 46, -40, 2.2);
  for (let i = 0; i < 3; i++) { const cr = towerCrane(48 + i * 6); cr.position.set(-10 + i * 26, 0, -10 - i * 6); cr.rotation.y = i * 1.2; S.add(cr); cranes.push(cr); }
  const jetty = box(6, .8, 70, '#8a6a4a', 30, .4, 50); S.add(ink(jetty, .05)); const ship = bigShip('#2d3a4a', '#1f8a4c'); ship.position.set(42, 0, 70); S.add(ship);
  const trucks = []; for (let i = 0; i < 5; i++) { const tr = tankerTruck(['#c8463c', '#3b6ea5', '#f2c12e'][i % 3]); tr.position.set(-50 + i * 9, 0, 12); tr.rotation.y = Math.PI / 2; S.add(tr); trucks.push(tr); }
  // the cutaway column that splits a barrel (its own spot at the front)
  const cut = new THREE.Group(); cut.position.set(0, 0, 22); S.add(cut);
  const BANDS = [['GAS', '#c9d6e8'], ['PETROL', '#f2c12e'], ['JET FUEL', '#4fb3e0'], ['DIESEL', '#e07a2e'], ['HEAVY OIL', '#3a2a22']];
  const bandM = BANDS.map(([n, c], i) => { const m = mesh(new THREE.CylinderGeometry(2.2, 2.2, 2.6, 28), new THREE.MeshToonMaterial({ color: C('#9aa3ad'), gradientMap: grad }), 0, 13 - i * 2.7, 0, false); cut.add(ink(m, .05)); const L = signMesh(n, 5, 1.1, '#161414', '#ffffff', 120, 5.2, 13 - i * 2.7, .6); cut.add(L); const pp = mesh(new THREE.CylinderGeometry(.2, .2, 2.4, 8), M('#7a808a'), 3.2, 13 - i * 2.7, 0); pp.rotation.z = Math.PI / 2; cut.add(pp); return { m, L, pp }; });
  cut.add(ink(cyl(1.4, 2, '#e07a2e', 0, 1, 0), .04)); cut.add(ink(mesh(new THREE.SphereGeometry(2.2, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), M('#c9cdd4'), 0, 14.3, 0), .05));
  const heat = new THREE.PointLight('#ff7a2a', 0, 8, 1.4); heat.position.set(0, 1.5, 2); cut.add(heat); const barrel = ink(cyl(.9, 1.8, '#30343c', -5, .9, 0, 18), .04); cut.add(barrel);
  const tick = smokeCol(S, 22, 52, -20, 8, '#d0d0d4');
  const anchors = { tp: V(-3.4, 0, -15.6), tank: V(-6, 0, -18), tank2: V(-20, 0, -16), emeka: V(-1.7, 0, 26), lola: V(1.9, 0, 25.6), w1: V(-12, 0, 4), w2: V(-8, 0, 5), jetty: V(30, .8, 34), jetty2: V(28, .8, 31), ship: V(42, 4, 70), yard: V(6, 0, 8), yard2: V(2, 0, 9), drv: V(-50, 2.3, 12), col: V(0, 8, 22) };
  function update(t, sh) {
    const k = sh.kw || {}, md = k.mode, e = sh.ev, ev = (i) => t - (e[i] ?? 99);
    const dk = !!k.dusk; dome.material.map = dk ? dusk : day; sun.color.set(dk ? '#ffb070' : '#fff2dc'); sun.intensity = dk ? 1.8 : 2.6; S.fog.color.set(dk ? '#c88a6a' : '#e8d2b0');
    const build = md === 'build' || md === 'build2'; const grow = md === 'build' ? clamp((t + 1) / 6) : (md === 'build2' ? 1 : 1);
    cols.forEach((c_, i) => { c_.scale.y = build ? Math.max(.05, lerp(.15, .7, grow) - i * .1) : 1; }); cranes.forEach((c_, i) => { c_.visible = build; c_.rotation.y = i * 1.2 + t * .1; });
    tanks.forEach((tk, i) => tk.visible = !build || i < 2); stack.visible = fl.visible = !build; fl.userData.tick(t); tick(t);
    trucks.forEach((tr, i) => { tr.visible = md === 'trucks' || md === 'gate' || k.trucks; tr.position.x = -50 + i * 9 + ((t * 4) % 9); });
    ship.position.z = md === 'sail' ? 70 + Math.max(0, t - (e[0] ?? 0)) * 3 : 70; ship.visible = md !== 'build';
    // cutaway column: bands light up one by one on events 0..4; the barrel slides in first
    cut.visible = md === 'column'; if (cut.visible) { barrel.position.x = lerp(-5, -2.5, smooth(t / .8)); heat.intensity = 30 + 10 * Math.sin(t * 9);
      bandM.forEach((b, i) => { const on = ev(i) > 0 || (k.all && t > 0); b.m.material.color.set(on ? BANDS[i][1] : '#9aa3ad'); b.m.material.emissive = C(on ? BANDS[i][1] : '#000000'); b.m.material.emissiveIntensity = on ? .25 + (ev(i) > 0 && ev(i) < .6 ? .6 * (1 - ev(i) / .6) : 0) : 0; b.L.visible = on; b.pp.scale.y = on ? 1 : .01; }); }
  }
  const CAMS = {
    wide: [[V(-60, 30, 70), V(0, 8, -20)], [V(-50, 26, 64), V(4, 8, -20)]], aerial: [[V(-10, 72, 64), V(0, 0, -22)], [V(-2, 64, 58), V(0, 0, -22)]],
    build: [[V(-40, 18, 40), V(0, 20, -15)], [V(-34, 22, 36), V(4, 24, -15)]], tanks: [[V(-2, 6, 8), V(-20, 5, -25)], [V(4, 7, 6), V(-20, 5, -25)]],
    tank: [[V(-1, 3, -4), V(-6, 3.5, -18)], [V(-2, 3.2, -6), V(-6, 3.5, -18)]], flare: [[V(60, 10, 0), V(44, 42, -40)], [V(64, 12, -4), V(44, 44, -40)]],
    columns: [[V(4, 4, 10), V(22, 30, -18)], [V(2, 5, 8), V(22, 36, -18)]], jetty: [[V(16, 7, 30), V(36, 4, 66)], [V(18, 8, 26), V(40, 4, 66)]], sail: [[V(10, 12, 40), V(42, 3, 80)], [V(8, 14, 36), V(42, 3, 100)]],
    column: [[V(1, 8, 52), V(1.5, 7.6, 22)], [V(1.5, 7.8, 49), V(1.5, 7.6, 22)]], colclose: [[V(2, 11, 31), V(1, 10, 22)], [V(2, 7, 31), V(1, 6, 22)]],
    duo: [[V(.5, 1.7, 33), V(.5, 1.4, 25.5)], [V(.6, 1.7, 32), V(.5, 1.4, 25.5)]], emeka: [[V(-1.4, 1.7, 30.5), V(-3.5, 1.5, 26)], [V(-1.5, 1.7, 30), V(-3.5, 1.5, 26)]], lola: [[V(2.4, 1.7, 29.5), V(4.5, 1.5, 25)], [V(2.5, 1.7, 29), V(4.5, 1.5, 25)]],
    workers: [[V(-9, 1.9, 11.6), V(-10, 1.5, 4.5)], [V(-9.2, 1.9, 11), V(-10, 1.5, 4.5)]], yard: [[V(4, 2, 17), V(4, 1.5, 8.5)], [V(4.2, 2, 16), V(4, 1.5, 8.5)]], trucks: [[V(-30, 6, 30), V(-34, 2, 12)], [V(-24, 6, 28), V(-30, 2, 12)]],
  };
  return { S, update, CAMS, anchors, boards: {} };
})();

// ------------------------------------------------------------------ DELTA: creeks, pumpjacks, rusty state refineries, crude leaving on ships
const delta = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2('#c8d8c0', .01); const dome = skyDome(S, [[0, '#6aa0c8'], [.6, '#b8d8e0'], [.78, '#e8e4c8'], [1, '#e8e4c8']]); const dusk = skyTex([[0, '#3a2a50'], [.55, '#c8705a'], [.78, '#f4a85a'], [1, '#f4a85a']]), day = dome.material.map;
  const sun = dayLights(S, [-40, 50, 30], '#b8d8e0', '#e8e4c8', 1.5, 2.2, 70); ground(S, 300, 300, '#6a8a4a');
  const water = mesh(new THREE.PlaneGeometry(300, 18), M('#4a6a5a'), 0, .06, 6, false); water.rotation.x = -Math.PI / 2; S.add(water);
  const r = rng(77); for (let i = 0; i < 40; i++) { const m = mangrove(r); m.position.set(-80 + r() * 160, 0, (r() < .5 ? -6 - r() * 20 : 18 + r() * 20)); S.add(m); }
  const jacks = []; [[-24, -14], [-12, -18], [6, -16], [-36, -22]].forEach(([x, z]) => { const j = pumpjack(); j.position.set(x, 0, z); j.scale.setScalar(1.6); S.add(j); jacks.push(j); });
  const old = new THREE.Group(); old.position.set(30, 0, -26); S.add(old); old.add(ink(storage(5, 8, '#9a6a4a'), .06), ink(cyl(1.8, 26, '#8a5a3a', 12, 13, -2, 14), .06)); const o2 = storage(4, 6, '#8a6040'); o2.position.set(-11, 0, 3); old.add(o2);
  const broke = box(2, 18, 2, '#7a4a30', 18, 6, 4); broke.rotation.z = .5; old.add(ink(broke, .05)); old.add(signMesh('STATE REFINERY', 9, 1.6, '#e9e4d8', '#5a3a20', 120, 0, 2.2, 8.2));
  const weeds = []; for (let i = 0; i < 30; i++) { const w = mesh(new THREE.ConeGeometry(.4, 1.6, 6), M('#4a7a3a'), 18 + r() * 26, .8, -22 + r() * 14); S.add(w); weeds.push(w); }
  const boat = new THREE.Group(); boat.add(box(1.6, .5, 5, '#c8463c', 0, .3, 0), box(1.2, .7, 1.2, '#e9e4d8', 0, .8, 1.4)); ink(boat, .04); boat.position.set(-10, 0, 6); S.add(boat);
  const ship = bigShip('#30343c', '#c8463c'); ship.position.set(60, 0, 8); ship.rotation.y = Math.PI / 2; ship.scale.setScalar(.7); S.add(ship);
  const pipe = mesh(new THREE.CylinderGeometry(.35, .35, 120, 10), M('#7a808a'), 0, .5, -4); pipe.rotation.z = Math.PI / 2; S.add(ink(pipe, .03));
  const anchors = { w1: V(-8, 0, -6), w2: V(-4, 0, -6.5), boat: V(-10, .8, 6), oldref: V(28, 0, -14), old1: V(24, 0, -12), old2: V(21, 0, -11.5), jack: V(-12, 0, -14) };
  function update(t, sh) {
    const k = sh.kw || {}, md = k.mode, e = sh.ev; const dk = !!k.dusk; dome.material.map = dk ? dusk : day; sun.color.set(dk ? '#ffb070' : '#fff2dc');
    jacks.forEach((j, i) => { j.userData.beam.rotation.z = .25 * Math.sin(t * 1.6 + i); }); boat.position.x = -10 + Math.sin(t * .3) * 2;
    ship.visible = md === 'export'; ship.position.x = 60 - Math.max(0, t) * 3.5;
  }
  const CAMS = { wide: [[V(-30, 14, 40), V(0, 2, -10)], [V(-24, 12, 36), V(4, 2, -10)]], pumps: [[V(-10, 4, 6), V(-18, 3, -16)], [V(-6, 4.5, 4), V(-18, 3, -16)]],
    oldref: [[V(10, 5, 6), V(30, 7, -26)], [V(14, 4, 2), V(30, 7, -26)]], creek: [[V(-22, 2.5, 14), V(-6, 1, 4)], [V(-20, 2.5, 13), V(-4, 1, 4)]],
    export: [[V(10, 8, 30), V(40, 3, 8)], [V(14, 9, 28), V(30, 3, 8)]], workers: [[V(-6, 1.8, 1), V(-6, 1.5, -6.3)], [V(-6.2, 1.8, .4), V(-6, 1.5, -6.3)]], old2: [[V(22.5, 1.8, -5), V(22.5, 1.5, -11.8)], [V(22.6, 1.8, -5.6), V(22.5, 1.5, -11.8)]] };
  return { S, update, CAMS, anchors, boards: {} };
})();

// ------------------------------------------------------------------ MARKET: Mile 12 stalls, a buka, a kerosene seller, a chalk price board
const market = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2('#f0d8b0', .012); skyDome(S, [[0, '#6aa8d8'], [.6, '#bcdcf0'], [.78, '#f4e2c0'], [1, '#f4e2c0']]);
  dayLights(S, [30, 50, 20], '#bcdcf0', '#f4e2c0', 1.6, 2.3, 50); ground(S, 200, 200, '#b89a72');
  const cols = ['#c8463c', '#3b82d8', '#e0a63a', '#1f8a4c', '#8a4ab0', '#f2c12e']; for (let i = 0; i < 12; i++) for (const sd of [-1, 1]) { const s = stall(cols[(i + (sd > 0 ? 3 : 0)) % 6]); s.position.set(sd * 5, 0, 10 - i * 4); s.rotation.y = sd > 0 ? -Math.PI / 2 : Math.PI / 2; S.add(s);
    const r = rng(i * 7 + sd); for (let k = 0; k < 4; k++) S.add(mesh(new THREE.SphereGeometry(.18, 8, 6), M(['#e04a2a', '#f2c12e', '#5a9a3a', '#e07a2e'][k]), sd * 5 + (r() - .5) * 1.2, 1, 10 - i * 4 + (r() - .5) * 2.4)); }
  const bk = new THREE.Group(); bk.position.set(-9, 0, 12); S.add(bk); bk.add(box(6, 3.2, 4, '#e9c48a', 0, 1.6, 0), box(6.6, .2, 5, '#c8463c', 0, 3.3, .4)); bk.add(signMesh('MAMA T BUKA', 5, .9, '#1f8a4c', '#ffffff', 110, 0, 2.7, 2.02)); ink(bk, .05);
  for (let k = 0; k < 3; k++) bk.add(ink(cyl(.45, .6, '#30343c', -1.5 + k * 1.5, 1.2, 2.6, 14), .03)); bk.add(box(5, .9, 1, '#8a5a35', 0, .45, 2.6));
  const steamP = []; for (let i = 0; i < 9; i++) { const p = mesh(new THREE.SphereGeometry(.15, 8, 6), M('#ffffff', { transparent: true, opacity: .6 }), 0, 0, 0, false); p.userData.noink = true; S.add(p); steamP.push(p); }
  const jer = new THREE.Group(); jer.position.set(3, 0, 12); S.add(jer); for (let k = 0; k < 8; k++) jer.add(box(.5, .7, .3, ['#e0a63a', '#3b82d8', '#c8463c'][k % 3], (k % 4) * .6, .35 + Math.floor(k / 4) * .72, 0)); ink(jer, .03);
  const chalk = boardTex(768, 512); const cb = screenMesh(2.4, 1.6, chalk); cb.position.set(1.6, 2, 12.2); cb.rotation.y = -.25; S.add(cb); S.add(ink(box(.12, 2, .12, '#5a3a22', 1.6, 1, 12), .03));
  const bus = danfoBus(); bus.position.set(0, 0, -30); bus.rotation.y = 0; S.add(bus);
  const bob = crowd(S, 26, 0, -10, 5, 30, 5);
  const anchors = { mama: V(-8.5, 0, 14.8), buyer: V(-6.6, 0, 15.6), seller: V(4.4, 0, 13.2), buyer2: V(2.6, 0, 14.2), chalk: V(1.6, 2, 12.2), c1: V(-1, 0, 6), c2: V(1, 0, 4.5), c3: V(-.8, 0, 3) };
  function update(t, sh) { bob(t); bus.position.z = -30 + (t * 4) % 20; steamP.forEach((p, i) => { const u = (t * .4 + i / 9) % 1; p.position.set(-10.5 + (i % 3) * 1.5 + Math.sin(t * 2 + i) * .1, 1.6 + u * 2, 14.6); p.scale.setScalar(1 + u * 2); p.material.opacity = .6 * (1 - u); }); }
  const CAMS = { wide: [[V(0, 6, 28), V(0, 1.5, -6)], [V(0, 5, 24), V(0, 1.5, -8)]], aisle: [[V(0, 1.8, 14), V(0, 1.6, -20)], [V(0, 1.8, 8), V(0, 1.6, -26)]],
    buka: [[V(-7.4, 1.8, 20.5), V(-7.8, 1.5, 14.8)], [V(-7.5, 1.8, 19.8), V(-7.8, 1.5, 14.8)]], mama: [[V(-6.8, 1.7, 18.6), V(-8.5, 1.5, 14.8)], [V(-6.9, 1.7, 18.2), V(-8.5, 1.5, 14.8)]], buyer: [[V(-8.6, 1.7, 19), V(-6.6, 1.5, 15.6)], [V(-8.5, 1.7, 18.6), V(-6.6, 1.5, 15.6)]],
    kero: [[V(3.4, 1.8, 19.5), V(3.4, 1.4, 13)], [V(3.5, 1.8, 18.8), V(3.4, 1.4, 13)]], seller: [[V(2.6, 1.7, 17.6), V(4.4, 1.5, 13.2)], [V(2.7, 1.7, 17.2), V(4.4, 1.5, 13.2)]], buyer2: [[V(4.4, 1.7, 18), V(2.6, 1.5, 14.2)], [V(4.3, 1.7, 17.6), V(2.6, 1.5, 14.2)]],
    chalk: [[V(.2, 2.2, 16), V(1.6, 2, 12.2)], [V(.4, 2.1, 15.2), V(1.6, 2, 12.2)]], crowd: [[V(3, 3, 14), V(0, 1, 0)], [V(2, 3.4, 12), V(0, 1, -2)]] };
  return { S, update, CAMS, anchors, boards: { chalk } };
})();

// ------------------------------------------------------------------ DOCK: an export jetty at dusk, hoses into a tanker ship, a cargo board
const dock = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2('#d89a7a', .008); skyDome(S, [[0, '#2a3060'], [.5, '#c86a6a'], [.72, '#f4b06a'], [1, '#f4b06a']]);
  const sun = dayLights(S, [-50, 25, -60], '#f0a070', '#f4b06a', 1.2, 2.2, 60); sun.color.set('#ffb070');
  const sea = mesh(new THREE.PlaneGeometry(400, 400), M('#2a5a7a'), 0, -.3, 0, false); sea.rotation.x = -Math.PI / 2; S.add(sea);
  const deck = box(14, 1.2, 80, '#7a6a5a', 0, .3, 0); S.add(ink(deck, .05)); for (let i = 0; i < 8; i++) S.add(ink(cyl(.4, 1.2, '#e0a63a', -6, 1.2, -36 + i * 10, 10), .03));
  const ship = bigShip('#26303e', '#c8463c'); ship.position.set(-22, 0, 0); ship.scale.setScalar(1.3); S.add(ship);
  const arms = []; for (let i = 0; i < 3; i++) { const g = new THREE.Group(); g.position.set(-4, .9, -10 + i * 10); g.add(box(.6, 9, .6, '#9aa3ad', 0, 4.5, 0)); const a = new THREE.Group(); a.position.y = 9; g.add(a); a.add(box(9, .45, .45, '#e0a63a', -4.5, 0, 0)); const hose = cyl(.25, 7, '#30343c', -9, -3.5, 0, 8); a.add(hose); ink(g, .04); S.add(g); arms.push(a); }
  const cargo = boardTex(1024, 576); const cs = screenMesh(5.4, 3, cargo); cs.position.set(4, 4.5, 8); cs.rotation.y = -.5; S.add(cs); S.add(ink(box(.3, 3, .3, '#4a4f5a', 4, 1.5, 8), .04));
  const lights = []; for (let i = 0; i < 6; i++) { const L = new THREE.PointLight('#ffd89a', 18, 14, 1.4); L.position.set(5, 7, -30 + i * 12); S.add(L); lights.push(L); S.add(ink(box(.25, 7, .25, '#4a4f5a', 5.4, 3.5, -30 + i * 12), .03)); }
  const anchors = { d1: V(1, .9, 4), d2: V(3, .9, 3.5), cap: V(-1.5, .9, 6), board: V(4, 4.5, 8) };
  function update(t, sh) { const k = sh.kw || {}, md = k.mode, e = sh.ev; arms.forEach((a, i) => { a.rotation.z = md === 'depart' ? -.6 : -.05 * Math.sin(t * .5 + i); }); ship.position.x = md === 'depart' ? -22 - Math.max(0, t - (e[0] ?? 0)) * 3 : -22; ship.position.y = .2 * Math.sin(t * .8); }
  const CAMS = { wide: [[V(24, 12, 40), V(-12, 3, -4)], [V(20, 10, 36), V(-14, 3, -6)]], ship: [[V(8, 4, 24), V(-20, 6, 0)], [V(10, 5, 20), V(-20, 6, 0)]], depart: [[V(18, 8, 30), V(-30, 3, 0)], [V(16, 9, 28), V(-44, 3, 0)]],
    board: [[V(0, 3, 14), V(4, 4.4, 8)], [V(.6, 3.2, 13), V(4, 4.4, 8)]], duo: [[V(2, 2.4, 11), V(2, 1.9, 3.7)], [V(2.1, 2.4, 10.4), V(2, 1.9, 3.7)]], d1: [[V(2.6, 2.4, 8.8), V(1, 2.3, 4)], [V(2.6, 2.4, 8.4), V(1, 2.3, 4)]], d2: [[V(1.2, 2.4, 8.4), V(3, 2.3, 3.5)], [V(1.2, 2.4, 8), V(3, 2.3, 3.5)]] };
  return { S, update, CAMS, anchors, boards: { cargo } };
})();

// ------------------------------------------------------------------ OFFICE: trading desk and control room with a wall screen and a window onto the plant
const office = (() => {
  const S = new THREE.Scene(); S.background = C('#1a2030');
  const hemi = new THREE.HemisphereLight('#c8d8ff', '#3a3040', 1.4); S.add(hemi); const key = new THREE.DirectionalLight('#fff2dc', 1.4); key.position.set(6, 10, 8); key.castShadow = true; S.add(key);
  ground(S, 30, 30, '#4a4f5c'); const wall = box(30, 10, .4, '#d8d2c4', 0, 5, -8); S.add(wall); S.add(box(.4, 10, 30, '#cfc8b8', -12, 5, 5), box(.4, 10, 30, '#cfc8b8', 12, 5, 5));
  const win = mesh(new THREE.PlaneGeometry(9, 4.6), new THREE.MeshBasicMaterial({ map: canvasTex(1024, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#f4a85a'); gr.addColorStop(.7, '#f8d0a0'); gr.addColorStop(.7, '#c8a878'); gr.addColorStop(1, '#a88a62'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#5a5060'; [[100, 80], [180, 150], [260, 110], [520, 60], [600, 130], [700, 90]].forEach(([x, hh]) => g.fillRect(x, h * .7 - hh * 1.6, 46, hh * 1.6)); g.fillStyle = '#ff9a3c'; g.beginPath(); g.ellipse(840, h * .7 - 300, 24, 46, 0, 0, Math.PI * 2); g.fill(); g.fillStyle = '#5a5060'; g.fillRect(830, h * .7 - 260, 18, 260); }), toneMapped: false }), -5.5, 5, -7.75, false); win.userData.noink = true; S.add(win);
  S.add(box(9.4, .3, .3, '#30343c', -5.5, 2.6, -7.7), box(9.4, .3, .3, '#30343c', -5.5, 7.4, -7.7));
  const wallB = boardTex(1024, 576); const ws = screenMesh(7, 3.94, wallB); ws.position.set(5.6, 5.4, -7.6); S.add(ws);
  const mons = []; for (let i = 0; i < 6; i++) { const d = desk(); const x = -6 + (i % 3) * 6, z = -1 + Math.floor(i / 3) * 5; d.position.set(x, 0, z); S.add(d); const tx = boardTex(512, 288); const m = monitor(tx); m.position.set(x, 0, z - .2); S.add(m); mons.push(tx); const ch = chair(['#3b82d8', '#c8463c', '#1f8a4c'][i % 3]); ch.position.set(x, 0, z + 1); S.add(ink(ch, .02)); }
  const alarm = new THREE.PointLight('#ff3020', 0, 30, 1.2); alarm.position.set(0, 8, 0); S.add(alarm); const plant = person('#1f8a4c'); plant.visible = false; S.add(plant);
  const anchors = { lola: V(-6, 0, .6), emeka: V(0, 0, .6), boss: V(6, 0, .6), s1: V(-2.2, 0, 6.4), s2: V(2.2, 0, 6.4), wall: V(5.6, 5.4, -7.6), win: V(-5.5, 5, -7.7) };
  function update(t, sh) { const k = sh.kw || {}; const red = k.mode === 'alarm'; alarm.intensity = red ? 40 * (.5 + .5 * Math.sin(t * 8)) : 0; hemi.intensity = red ? .9 : 1.4; }
  const CAMS = { wide: [[V(-8, 6, 14), V(2, 3, -4)], [V(-6.5, 5.4, 12.6), V(2, 3, -4)]], wall: [[V(3.6, 4.6, 1.6), V(5.6, 5.4, -7.6)], [V(4, 4.8, .4), V(5.6, 5.4, -7.6)]], window: [[V(-3, 4, 3), V(-5.5, 5, -7.7)], [V(-3.6, 4.4, 1.6), V(-5.5, 5, -7.7)]],
    lola: [[V(-4.3, 1.8, 4.6), V(-6, 1.5, .6)], [V(-4.4, 1.8, 4.2), V(-6, 1.5, .6)]], emeka: [[V(1.7, 1.8, 4.6), V(0, 1.5, .6)], [V(1.6, 1.8, 4.2), V(0, 1.5, .6)]], boss: [[V(4.3, 1.8, 4.6), V(6, 1.5, .6)], [V(4.4, 1.8, 4.2), V(6, 1.5, .6)]],
    duo: [[V(0, 2.2, 11.6), V(0, 1.6, 6.4)], [V(0, 2.2, 11), V(0, 1.6, 6.4)]], s1: [[V(.8, 1.8, 10), V(-2.2, 1.5, 6.4)], [V(.7, 1.8, 9.6), V(-2.2, 1.5, 6.4)]], s2: [[V(-.8, 1.8, 10), V(2.2, 1.5, 6.4)], [V(-.7, 1.8, 9.6), V(2.2, 1.5, 6.4)]],
    desks: [[V(-10, 3, 8), V(0, 1.4, 0)], [V(-9, 3.2, 7), V(1, 1.4, 0)]] };
  return { S, update, CAMS, anchors, boards: { wall: wallB, m0: mons[0], m1: mons[1], m2: mons[2] } };
})();

// ------------------------------------------------------------------ HALL: a press conference with a banner screen, reporters and camera flashes
const hall = (() => {
  const S = new THREE.Scene(); S.background = C('#141826'); S.add(new THREE.HemisphereLight('#a0b0d8', '#302830', 1)); const spot = new THREE.SpotLight('#fff2d8', 400, 40, .45, .4, 1.2); spot.position.set(0, 14, 8); spot.target.position.set(0, 1, -2); spot.castShadow = true; S.add(spot, spot.target);
  ground(S, 40, 40, '#3a2a30'); S.add(box(40, 14, .4, '#26304a', 0, 7, -6)); const stage = box(14, .8, 6, '#5a3a2a', 0, .4, -3); S.add(ink(stage, .05));
  const podium = box(1.6, 1.6, 1, '#8a5a3a', 0, 1.6, -1.6); S.add(ink(podium, .04)); S.add(ink(cyl(.04, .6, '#30343c', 0, 2.6, -1.4, 6), .02));
  const banner = boardTex(1024, 512); const bs = screenMesh(10, 5, banner); bs.position.set(0, 7.2, -5.6); S.add(bs);
  const chairs = []; for (let rI = 0; rI < 3; rI++) for (let i = 0; i < 6; i++) { const ch = chair('#c8463c'); ch.position.set(-6 + i * 2.4, 0, 5 + rI * 2.6); ch.rotation.y = Math.PI; S.add(ch); chairs.push(ch); }
  const heads = crowd(S, 12, 0, 8, 12, 6, 31); const flashes = []; for (let i = 0; i < 4; i++) { const L = new THREE.PointLight('#ffffff', 0, 20, 1.2); L.position.set(-6 + i * 4, 3, 10); S.add(L); flashes.push(L); }
  const anchors = { podium: V(0, .8, -2.4), r1: V(-3.6, 0, 4.6), r2: V(3.6, 0, 4.6), r3: V(0, 0, 4.2) };
  function update(t, sh) { heads(t, .3); flashes.forEach((L, i) => { const ph = (t * 1.3 + i * .37) % 1; L.intensity = ph < .06 ? 120 : 0; }); }
  const CAMS = { wide: [[V(0, 5, 18), V(0, 3.5, -3)], [V(0, 4.4, 16), V(0, 3.8, -3)]], podium: [[V(0, 2.8, 3), V(0, 2.6, -2.4)], [V(0, 2.7, 2.4), V(0, 2.6, -2.4)]], banner: [[V(0, 6, 4), V(0, 7.2, -5.6)], [V(0, 6.4, 3), V(0, 7.2, -5.6)]],
    reporters: [[V(0, 3, -1), V(0, 1.4, 6)], [V(1, 3, -.6), V(0, 1.4, 6)]], r1: [[V(-2, 1.8, 1.2), V(-3.6, 1.5, 4.6)], [V(-2.1, 1.8, 1.6), V(-3.6, 1.5, 4.6)]], r2: [[V(2, 1.8, 1.2), V(3.6, 1.5, 4.6)], [V(2.1, 1.8, 1.6), V(3.6, 1.5, 4.6)]] };
  return { S, update, CAMS, anchors, boards: { banner } };
})();

// ------------------------------------------------------------------ EXCHANGE: the stock exchange floor, a giant ticker, a bell podium
const exchange = (() => {
  const S = new THREE.Scene(); S.background = C('#18203a'); S.add(new THREE.HemisphereLight('#b0c4f0', '#3a3440', 2.2)); const key = new THREE.DirectionalLight('#ffffff', 1.8); key.position.set(4, 12, 10); key.castShadow = true; S.add(key);
  ground(S, 50, 50, '#3a4260'); S.add(box(50, 18, .4, '#24304e', 0, 9, -10)); const fill = new THREE.PointLight('#ffe8c8', 120, 30, 1.2); fill.position.set(0, 8, 8); S.add(fill);
  const tick = boardTex(1280, 576); const tw = screenMesh(16, 7.2, tick); tw.position.set(0, 8, -9.6); S.add(tw); const glow = new THREE.PointLight('#7dffb0', 30, 20, 1.2); glow.position.set(0, 7, -6); S.add(glow);
  const smalls = []; for (let i = 0; i < 8; i++) { const tx = boardTex(512, 288); paintMini(tx, i); const m = screenMesh(2.4, 1.35, tx); m.position.set(-11 + (i % 4) * 7.3, 2.6 + Math.floor(i / 4) * 0 + (i < 4 ? 0 : 0), i < 4 ? -4 : 2); m.rotation.y = i < 4 ? 0 : Math.PI; S.add(m); smalls.push(tx); }
  for (let i = 0; i < 8; i++) { const d = desk('#3a4256'); d.position.set(-11 + (i % 4) * 7.3, 0, i < 4 ? -3.2 : 1.2); S.add(d); }
  const pod = box(4, 1.6, 2, '#6a3a2a', 0, .8, -7); S.add(ink(pod, .04)); const bell = mesh(new THREE.SphereGeometry(.45, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), M('#e0a63a'), 0, 2, -7); S.add(ink(bell, .03));
  const bob = crowd(S, 16, 0, -1.4, 22, 2.4, 12, ['#30343c', '#3b6ea5', '#8a2a2a', '#e9e4d8']);
  function paintMini(tx, i) { const g = tx.userData.g; g.fillStyle = '#081018'; g.fillRect(0, 0, 512, 288); g.strokeStyle = i % 3 ? '#7dffb0' : '#ff7a6a'; g.lineWidth = 8; g.beginPath(); let y = 150; for (let x = 20; x < 500; x += 20) { y += (Math.sin(x * .07 + i) * 18 + (i % 3 ? -3 : 3)); g.lineTo(x, y); } g.stroke(); tx.needsUpdate = true; }
  const anchors = { t1: V(-3, 0, 2.6), t2: V(3, 0, 2.6), bell: V(-1.6, 1.6, -7), bell2: V(1.6, 1.6, -7), ticker: V(0, 8, -9.6) };
  function update(t, sh) { bob(t, (sh.kw || {}).mode === 'frenzy' ? 1.6 : .6); glow.color.set(((sh.kw || {}).mode === 'red') ? '#ff6a5a' : '#7dffb0'); }
  const CAMS = { wide: [[V(0, 6, 18), V(0, 5, -8)], [V(0, 5.4, 15), V(0, 5.6, -8)]], ticker: [[V(0, 6.5, 2), V(0, 8, -9.6)], [V(0, 7, 0), V(0, 8, -9.6)]], bell: [[V(0, 2.6, -1), V(0, 2, -7)], [V(0, 2.5, -2), V(0, 2, -7)]],
    duo: [[V(0, 2.2, 8.6), V(0, 1.6, 2.6)], [V(0, 2.2, 8), V(0, 1.6, 2.6)]], t1: [[V(1.4, 1.8, 6.6), V(-3, 1.5, 2.6)], [V(1.3, 1.8, 6.2), V(-3, 1.5, 2.6)]], t2: [[V(-1.4, 1.8, 6.6), V(3, 1.5, 2.6)], [V(-1.3, 1.8, 6.2), V(3, 1.5, 2.6)]], floor: [[V(-14, 4, 12), V(0, 1.5, 0)], [V(-12, 4.4, 10), V(2, 1.5, 0)]] };
  return { S, update, CAMS, anchors, boards: { ticker: tick } };
})();

// ------------------------------------------------------------------ AIRPORT: an apron with a plane and a fuel truck, a terminal with a departures board
const airport = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2('#d8e0e8', .006); skyDome(S, [[0, '#4f8fd0'], [.6, '#a8d0ee'], [.78, '#e8eef4'], [1, '#e8eef4']]); dayLights(S, [40, 60, 30], '#a8d0ee', '#e8eef4', 1.6, 2.4, 70);
  ground(S, 400, 400, '#8a8e94'); for (let i = 0; i < 12; i++) { const l = mesh(new THREE.PlaneGeometry(.4, 4), E('#f2c12e'), 0, .02, -40 + i * 8, false); l.rotation.x = -Math.PI / 2; l.userData.noink = true; S.add(l); }
  const term = new THREE.Group(); term.position.set(0, 0, -40); S.add(term); term.add(box(80, 10, 12, '#d8dde4', 0, 5, 0)); const glass = mesh(new THREE.PlaneGeometry(76, 6), M('#6aa0c8', { emissive: C('#1a3a5a') }), 0, 5, 6.05, false); glass.userData.noink = true; term.add(glass); term.add(signMesh('LAGOS', 12, 2, '#1f8a4c', '#ffffff', 160, 0, 9, 6.1)); ink(term, .08);
  const pl = plane3d(); pl.position.set(-6, 0, -12); pl.rotation.y = Math.PI / 2 + .3; pl.scale.setScalar(1.6); S.add(pl);
  const fuel = tankerTruck('#f2c12e'); fuel.position.set(8, 0, -6); fuel.rotation.y = -Math.PI / 2; S.add(fuel); const hose = mesh(new THREE.CylinderGeometry(.12, .12, 8, 8), M('#30343c'), 2, .6, -7); hose.rotation.z = Math.PI / 2 - .2; S.add(hose);
  // terminal interior (its own spot far away)
  const inn = new THREE.Group(); inn.position.set(200, 0, 0); S.add(inn); const fl = mesh(new THREE.PlaneGeometry(40, 30), M('#c8c0b0'), 0, .01, 0, false); fl.rotation.x = -Math.PI / 2; inn.add(fl); inn.add(box(40, 9, .4, '#e8e2d4', 0, 4.5, -8));
  const dep = boardTex(1024, 576); const ds = screenMesh(8, 4.5, dep); ds.position.set(0, 5.4, -7.6); inn.add(ds); for (let i = 0; i < 10; i++) { const ch = chair('#3b82d8'); ch.position.set(-9 + i * 2, 0, 3); ch.rotation.y = Math.PI; inn.add(ink(ch, .02)); }
  const L2 = new THREE.PointLight('#fff2dc', 60, 30, 1.2); L2.position.set(0, 8, 4); inn.add(L2); const sleepers = crowd({ add: (o) => inn.add(o) }, 8, 0, 3, 18, 1, 19);
  const anchors = { pilot: V(4.5, 0, 2), fueler: V(7, 0, 1.4), p1: V(197, 0, 4.6), p2: V(199.6, 0, 4.8), p3: V(202.2, 0, 4.4), dep: V(200, 5.4, -7.6) };
  function update(t, sh) { const k = sh.kw || {}; pl.position.x = k.mode === 'takeoff' ? -6 - Math.max(0, t) * 8 : -6; pl.position.y = k.mode === 'takeoff' ? Math.max(0, t - 1.5) * 2 : 0; fuel.visible = hose.visible = k.mode !== 'takeoff'; sleepers(t, .3); }
  const CAMS = { apron: [[V(26, 6, 18), V(-2, 3, -10)], [V(22, 6.6, 16), V(-4, 3, -10)]], fuel: [[V(12, 2.6, 10), V(6, 1.6, -5)], [V(12.6, 2.8, 9), V(6, 1.6, -5)]], takeoff: [[V(20, 4, 20), V(-20, 4, -12)], [V(22, 5, 22), V(-40, 8, -12)]],
    duo: [[V(5.8, 2.2, 8.4), V(5.8, 1.6, 1.7)], [V(5.8, 2.2, 7.8), V(5.8, 1.6, 1.7)]], pilot: [[V(6.4, 1.8, 6), V(4.5, 1.5, 2)], [V(6.3, 1.8, 5.6), V(4.5, 1.5, 2)]], fueler: [[V(5.2, 1.8, 5.6), V(7, 1.5, 1.4)], [V(5.3, 1.8, 5.2), V(7, 1.5, 1.4)]],
    board: [[V(200, 3.8, 2), V(200, 5.4, -7.6)], [V(200, 4.2, 1), V(200, 5.4, -7.6)]], lounge: [[V(199.6, 2.2, 10.6), V(199.6, 1.5, 4.6)], [V(199.6, 2.2, 10), V(199.6, 1.5, 4.6)]], p1: [[V(198.8, 1.8, 8.4), V(197, 1.5, 4.6)], [V(198.7, 1.8, 8), V(197, 1.5, 4.6)]], p3: [[V(200.4, 1.8, 8.4), V(202.2, 1.5, 4.4)], [V(200.5, 1.8, 8), V(202.2, 1.5, 4.4)]] };
  return { S, update, CAMS, anchors, boards: { dep } };
})();

// ------------------------------------------------------------------ COMPOUND: a family yard at night, a humming generator, a TV through the window
const compound = (() => {
  const S = new THREE.Scene(); S.fog = new THREE.FogExp2('#141a30', .03); skyDome(S, [[0, '#060a18'], [.6, '#18204a'], [.8, '#2a2a50'], [1, '#2a2a50']]);
  const hemi = new THREE.HemisphereLight('#8090d0', '#403830', 1.1); S.add(hemi); ground(S, 80, 80, '#5a4a3a');
  const house = new THREE.Group(); house.position.set(0, 0, -6); S.add(house); house.add(box(14, 4, 6, '#e0c8a0', 0, 2, 0)); const roof = mesh(new THREE.ConeGeometry(10.4, 3, 4), M('#7a3a2a'), 0, 5.5, 0); roof.rotation.y = Math.PI / 4; roof.scale.set(1, 1, .6); house.add(roof); house.add(box(1.6, 2.8, .2, '#5a3a22', 0, 1.4, 3.05)); ink(house, .06);
  const tv = boardTex(512, 288); const twin = mesh(new THREE.PlaneGeometry(2.4, 1.5), new THREE.MeshBasicMaterial({ map: tv, toneMapped: false }), -4, 2.2, -2.94, false); twin.userData.noink = true; S.add(twin); const tvL = new THREE.PointLight('#a0c8ff', 10, 8, 1.4); tvL.position.set(-4, 2.2, -2); S.add(tvL);
  const bulb = mesh(new THREE.SphereGeometry(.2, 10, 8), E('#ffe2a8', 2), 2.5, 3.4, -2.6, false); bulb.userData.noink = true; S.add(bulb); const bulbL = new THREE.PointLight('#ffcf87', 40, 16, 1.4); bulbL.position.set(2.5, 3.2, -2.2); S.add(bulbL);
  const gen = new THREE.Group(); gen.position.set(7, 0, -1); S.add(gen); gen.add(box(1.6, 1, 1, '#c8463c', 0, .5, 0), box(.3, .5, .3, '#30343c', .6, 1.2, 0)); ink(gen, .03); const gsmoke = smokeCol(S, 7.6, 1.4, -1, 8, '#4a4a50');
  const chairs = []; [[-2, 2], [0, 2.6], [2, 2]].forEach(([x, z]) => { const ch = chair(['#e9e4d8', '#3b82d8', '#e9e4d8'][chairs.length]); ch.position.set(x, 0, z); S.add(ink(ch, .02)); chairs.push(ch); });
  S.add(ink(box(30, 2.4, .3, '#a89880', 0, 1.2, 10), .04)); const gate = box(4, 2.2, .2, '#3a4a6a', 0, 1.1, 10); S.add(ink(gate, .04));
  const anchors = { papa: V(-2, 0, 2.6), mama: V(0, 0, 3.2), kid: V(2, 0, 2.6), nb: V(4, 0, 5), gen: V(7, 0, -1), tv: V(-4, 2.2, -2.9) };
  function update(t, sh) { const k = sh.kw || {}, md = k.mode, e = sh.ev; const off = md === 'nepa' && t > (e[0] ?? 99) && t < (e[1] ?? 99); bulb.visible = !off; bulbL.intensity = off ? 0 : 40; const genOn = md === 'gen' || off; gen.position.x = 7 + (genOn ? .02 * Math.sin(t * 60) : 0); gsmoke(genOn ? t : -99); tvL.intensity = off ? 0 : 10 + 4 * Math.sin(t * 9); twin.visible = !off; }
  const CAMS = { wide: [[V(0, 4, 16), V(0, 2, -2)], [V(1, 3.6, 14), V(0, 2, -2)]], trio: [[V(0, 2.2, 9), V(0, 1.6, 2.8)], [V(0, 2.2, 8.4), V(0, 1.6, 2.8)]], papa: [[V(.4, 1.8, 6.6), V(-2, 1.5, 2.6)], [V(.3, 1.8, 6.2), V(-2, 1.5, 2.6)]],
    mama: [[V(-1.6, 1.8, 7), V(0, 1.5, 3.2)], [V(-1.5, 1.8, 6.6), V(0, 1.5, 3.2)]], kid: [[V(-.4, 1.6, 6.6), V(2, 1.3, 2.6)], [V(-.3, 1.6, 6.2), V(2, 1.3, 2.6)]], gen: [[V(3.6, 1.6, 3.6), V(7, .9, -1)], [V(4, 1.6, 3), V(7, .9, -1)]], tv: [[V(-2.6, 2.2, 1.4), V(-4, 2.2, -2.9)], [V(-2.8, 2.2, .6), V(-4, 2.2, -2.9)]] };
  return { S, update, CAMS, anchors, boards: { tv } };
})();

Object.assign(WORLDS, { site, delta, market, dock, office, hall, exchange, airport, compound });
