// worlds.js - the 3D worlds for "How a War in Iran Made a Nigerian Refinery Rich" (three.js, cartoon shading).
// renderAt(tg) draws film time tg using plan.json (written by video.py) and returns the frame plus anchors:
// anchors[name] = [screen x, screen y, pixels per metre, in front] so python can stand the 2D characters inside the world.
// lib.js = helpers and props, worlds_a.js = street, table, bridge, space, worlds_b.js = the other nine worlds.
import { THREE, WIDTH, HEIGHT, canvas, R, cam, smooth, paintBoard, WORLDS } from './lib.js';
import './worlds_a.js';
import './worlds_b.js';
// a screen with nothing to show for this shot gets a quiet default, so old numbers never linger
const BLANK = { wall: { type: 'text', title: 'DANGOTE REFINERY', lines: ['LEKKI'] }, banner: { type: 'text', title: 'PRESS BRIEFING', lines: ['LAGOS'] }, ticker: { type: 'ticker', sym: 'NGX', vals: [0], base: 0, pre: '', sub: 'MARKET OPEN' }, tv: { type: 'text', title: 'NEWS', lines: ['FUEL PRICES'] }, dep: { type: 'rows', title: 'DEPARTURES', rows: [['ABUJA', 'ON TIME'], ['LONDON', 'ON TIME']] }, cargo: { type: 'text', title: 'LEKKI JETTY', lines: ['LOADING'] }, chalk: { type: 'text', title: 'TODAY', lines: ['STEW AND RICE'] } };
window.__R = R; window.__W = WORLDS; window.__T = THREE;
let PLAN = null;
async function loadPlan() { PLAN = await (await fetch('plan.json?' + Date.now())).json(); }
function shotAt(tg) { const s = PLAN.shots; let lo = 0; for (let i = 0; i < s.length; i++) if (s[i].a <= tg) lo = i; return s[lo]; }
const shakeAt = (tg) => { let x = 0, y = 0; for (const [t0, amp] of PLAN.shakes || []) { const d = tg - t0; if (d >= 0 && d < .6) { const k = Math.exp(-d / .14); x += amp * k * Math.sin(d * 75); y += amp * k * Math.cos(d * 61); } } return [x, y]; };
window.renderAt = (tg) => {
  const sh = shotAt(tg); const w = WORLDS[sh.world]; const t = tg - sh.a; const T = Math.max(.1, sh.b - sh.a);
  w.update(t, sh);
  const bd = (sh.kw || {}).board || {}; for (const [n, tx] of Object.entries(w.boards || {})) paintBoard(tx, bd[n] || BLANK[n] || { type: 'text', title: '' }, t, sh.ev || []);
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
