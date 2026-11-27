import { seg, eo, hash, lerp, ss, clamp } from '/core/lib.js';
import * as UI from './ui.js';
import * as FM from './film.js';

const Q = new URLSearchParams(location.search), NOSUBS = Q.has('nosubs');
const wEl = document.getElementById('w'), spr = document.getElementById('spr'), hudEl = document.getElementById('hud');

const words = await (await fetch('voice/words.json')).json();
FM.build(words, Q.get('dur') ? +Q.get('dur') : undefined);
window.DUR = FM.DUR;
window.EV = FM.EV.slice().sort((a, b) => a.t - b.t);
window.SUBS = FM.SUBS.map(s => ({ t0: s.t0, t1: s.t1, text: s.text.replace(/[{}]/g, '') }));
window.T = FM.T;

const tf = ([cx, cy, z]) => `translate(540px,960px) scale(${z}) translate(${-cx}px,${-cy}px)`;
function render(t) {
  const S = FM.frame(t), cam = FM.camAt(t), [cx, cy, z] = cam;
  wEl.innerHTML = UI.world(S);
  wEl.style.transform = spr.style.transform = tf(cam);
  // motion blur only on whips (screen-recorder feel); slow pushes stay sharp
  const [px, py] = FM.camAt(t - 1 / 30), vx = (cx - px) * z, vy = (cy - py) * z;
  const bx = Math.min(30, Math.max(0, Math.abs(vx) - 30) * .25), by = Math.min(30, Math.max(0, Math.abs(vy) - 30) * .25);
  wEl.style.filter = bx > .6 || by > .6 ? `blur(${Math.max(bx, by) * .35}px)` : '';
  const cache = {};
  const A = (key, fx = .5, fy = 0) => {
    const el = cache[key] !== undefined ? cache[key] : (cache[key] = wEl.querySelector(`[data-a="${key}"]`));
    if (!el) return null; const r = el.getBoundingClientRect();
    return { x: (r.left + r.width * fx - 540) / z + cx, y: (r.top + r.height * fy - 960) / z + cy, w: r.width / z, h: r.height / z };
  };
  spr.innerHTML = sprites(t, A, z) + props(t, A);
  hud(t, A, z, cx, cy);
}

// Teng's real sprite Chavz (approved Higgsfield kit + pose kits), small like the old mascot — real art, not pixelated
const SWAP = { closed: 1, small: 1, open: 1, wide: 1, round: 1 };
function chavz(c, q = 0) {
  const H = 240 * (c.px / 5), W = H * 420 / 720;                       // 140 world px wide = the old mascot's width
  const pose = c.finger ? 'shh' : c.arms === 'up' ? 'cheer' : c.arms === 'thumbs' ? 'thumbs' : (c.arms === 'wave' || c.arms === 'point') ? 'point' : 'default';
  const img = (c.eyes === 'blink' || c.eyes === 'shut') ? 'blink' : 'base';
  const mouthImg = (k, x0, y0) => SWAP[c.mouth] ? `<img src="chavz/swaps/${c.mouth}_s.png" style="position:absolute;left:${x0}px;top:${y0 + 65 * k}px;width:${420 * k}px;height:${420 * k}px">` : '';
  const sy = 1 - c.sq, sx = 1 + c.sq * .7, bob = c.legs === 'walkA' ? -H * .015 : 0;
  const left = c.x - W * 387 / 840, top = c.y - H * 1416 / 1440 + bob;
  let h = '';
  const bodyOp = c.op * (1 - ss(clamp(q / .45))), sink = H * .35 * ss(clamp(q / .6));
  if (bodyOp > .001) {
    const m = pose !== 'shh' && SWAP[c.mouth] ? `<img src="chavz/swaps/${c.mouth}_s.png" style="position:absolute;left:0;top:${130 / 1440 * 100}%;width:100%;height:${840 / 1440 * 100}%">` : '';
    if (c.shadow > 0) h += `<div style="position:absolute;left:${c.x - W * .32}px;top:${c.y - H * .012}px;width:${W * .64}px;height:${H * .03}px;border-radius:50%;background:rgba(0,0,0,${.16 * bodyOp})"></div>`;
    h += `<div style="position:absolute;left:${left}px;top:${top + sink}px;width:${W}px;height:${H}px;opacity:${bodyOp};transform-origin:${387 / 840 * 100}% ${1416 / 1440 * 100}%;transform:scale(${(c.flip ? -1 : 1) * sx},${sy})">
      <img src="chavz/${pose}/${img}_s.png" style="position:absolute;left:0;top:0;width:100%;height:100%">${m}</div>`;
  }
  if (q > 0) {                                                          // the square head
    const hs = H / 2, hx = left + W * 200 / 420, hy = top + H * 195 / 720;   // head square (hair→chin) of the full sprite
    const e = ss(q), ts = hs * 1.25, s = lerp(hs, ts, e), pad = s * .07, S = s + pad * 2, r = s * .22;
    const x = lerp(hx, c.x, e), y = lerp(hy, c.y - S / 2 - 3, e), fo = ss(clamp(q * 1.7)), k = s / 360;
    if (c.shadow > 0 && e > .5) h += `<div style="position:absolute;left:${c.x - S * .38}px;top:${c.y - 4}px;width:${S * .76}px;height:${S * .08}px;border-radius:50%;background:rgba(0,0,0,${.18 * e})"></div>`;
    h += `<div style="position:absolute;left:${x - S / 2}px;top:${y - S / 2}px;width:${S}px;height:${S}px;opacity:${c.op};transform-origin:50% 100%;transform:scale(${sx},${sy})">
      <div style="position:absolute;inset:0;border-radius:${r + pad}px;background:#fff;opacity:${fo};box-shadow:0 ${s * .06}px ${s * .14}px rgba(0,0,0,${.22 * fo})"></div>
      <div style="position:absolute;inset:${pad * .35}px;border-radius:${r + pad * .7}px;border:${Math.max(2.5, s * .035)}px solid rgba(226,56,46,${fo})"></div>
      <div style="position:absolute;left:${pad}px;top:${pad}px;width:${s}px;height:${s}px;border-radius:${r}px;overflow:hidden;background:rgba(250,236,222,${fo})">
        <div style="position:absolute;left:${-20 * k}px;top:${-15 * k}px;width:${420 * k}px;height:${720 * k}px"><img src="chavz/default/${img}_s.png" style="position:absolute;left:0;top:0;width:100%;height:100%">${mouthImg(k, 0, 0)}</div></div></div>`;
  }
  return h;
}

function sprites(t, A, z) {
  const { M, CUR } = FM.actors(); let h = '';
  const c = M.eval(t, A);
  if (c) {
    const s = M.seg(t); if (s && s.fingerFn) c.finger = s.fingerFn(t);
    h += chavz(c, FM.sqAt(t));
    for (const j of M.jumps) if (t >= j.t1 && t < j.t1 + .4) { const L = M.eval(j.t1 + .001, A); if (L) h += dust(L.x, L.y, seg(t, j.t1, j.t1 + .4), L.px, j.t1 * 10); }
  }
  const cu = CUR.eval(t, A);
  if (cu) {
    if (cu.ring > 0) h += `<div class="ring" style="left:${cu.x - 22 * cu.ring - 4}px;top:${cu.y - 22 * cu.ring - 4}px;width:${44 * cu.ring + 8}px;height:${44 * cu.ring + 8}px;opacity:${(1 - cu.ring) * .8};border-width:${3 / z}px"></div>`;
    const s = 1.6 * cu.sc / z;
    h += `<svg style="position:absolute;left:${cu.x - 2 * s}px;top:${cu.y - 2 * s}px;opacity:${cu.op};filter:drop-shadow(0 ${2 / z}px ${3 / z}px rgba(0,0,0,.3))" width="${22 * s}" height="${30 * s}" viewBox="0 0 22 30"><path d="M2 2 L2 24 L7.5 18.5 L11 27 L15 25.2 L11.6 17 L19 17 Z" fill="#000" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
  }
  return h;
}
function dust(x, y, k, px, seed) {
  let s = ''; for (let i = 0; i < 6; i++) { const side = i % 2 ? 1 : -1, n = (i >> 1) + 1, e = 1 - (1 - k) ** 2;
    const dx = side * (16 + n * 14 + (seed * 7 + i * 13) % 9) * e, dy = -(7 + n * 4) * Math.sin(Math.PI * k * .9), sz = px * (1 - k * .7);
    s += `<div style="position:absolute;left:${x + dx - sz / 2}px;top:${y + dy - sz}px;width:${sz}px;height:${sz}px;background:#CFC7B6;opacity:${1 - k}"></div>`; }
  return s;
}
const pixart = (rows, x, y, px, pal, op = 1) => { let s = ''; rows.forEach((row, r) => [...row].forEach((ch, c) => { if (pal[ch]) s += `<rect x="${c}" y="${r}" width="1.04" height="1.04" fill="${pal[ch]}"/>`; }));
  return `<svg class="px" viewBox="0 0 ${rows[0].length} ${rows.length}" width="${rows[0].length * px}" height="${rows.length * px}" style="left:${x}px;top:${y}px;opacity:${op}" shape-rendering="crispEdges">${s}</svg>`; };
const XMARK = ['r...r', '.r.r.', '..r..', '.r.r.', 'r...r'], CHECK = ['.....g', '....gg', 'g..gg.', 'gggg..', '.gg...'], SPARK = ['..y..', '..y..', 'yy.yy', '..y..', '..y..'];
function props(t, A) {
  const T = FM.T; let h = '';
  if (t >= T.pix + .2 && t < T.pag) { const p = A('rl0', 1, .5); if (p) { const k = Math.min(1, seg(t, T.pix + .2, T.pix + .32)); h += pixart(XMARK, p.x + 18, p.y - 15, 6 * (0.6 + .4 * k), { r: '#E0543A' }, k); } }
  const pops = [[T.hd + .1, 'rl1', 1, .5], ...T.chk.map((c, i) => [c, `k${i}`, .9, 0]), [T.saved, 'saved', 1, .5], [T.md + .25, 'xmd', 1, .5]];
  for (const [tk, key, fx, fy] of pops) if (t >= tk && t < tk + .7) { const p = A(key, fx, fy); if (p) { const k = seg(t, tk, tk + .7); h += pixart(CHECK, p.x + 20, p.y - 30 - k * 20, 5, { g: '#2F9E4F' }, 1 - k * k); } }
  const spark = (x, y, k, col = '#F2C14E') => pixart(SPARK, x - 12, y - 12, 5, { y: col }, 1 - k);
  for (const tt of [T.nfEnter, T.saved, T.loop + .06]) if (t >= tt && t < tt + .6) { const k = seg(t, tt, tt + .6), c = FM.actors().M.eval(t, A); if (c) for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + .3; h += spark(c.x + Math.cos(a) * (40 + k * 70), c.y - 110 + Math.sin(a) * (30 + k * 50), k, i % 2 ? '#F2C14E' : '#D97757'); } }
  return h;
}

function hud(t, A, z, cx, cy) {
  const H = FM.hudAt(t); let h = '';
  const scr = p => ({ x: (p.x - cx) * z + 540, y: (p.y - cy) * z + 960 });
  if (H.spot) { const p = A(H.spot.key, .5, -.6); if (p) { const s = scr(p);
    h += `<div class="spot" style="opacity:${H.spot.op};background:radial-gradient(ellipse 520px 640px at ${s.x}px ${s.y}px, transparent 55%, rgba(25,22,18,.6) 100%)"></div>`; } }
  if (H.chap) h += `<div class="chap" style="opacity:${H.chap.op}"><b>${H.chap.no}</b>${H.chap.nm}</div>`;
  if (H.ramp) h += `<div class="ramp" style="opacity:${H.ramp.op}">${H.ramp.blink ? '▶▶' : '▷▷'} 4×</div>`;
  if (H.keys) h += `<div class="keys" style="opacity:${H.keys.op}">${H.keys.keys.map(k => `<i class="${H.keys.dn ? 'dn' : ''}">${k}</i>`).join('<span style="font:700 30px Inter;color:#fff;text-shadow:0 2px 6px #0008">+</span>')}</div>`;
  if (H.match) h += `<div style="position:absolute;left:50%;top:990px;transform:translateX(-50%);opacity:${H.match.op};display:flex;align-items:center;gap:18px;padding:14px 18px;border-radius:22px;background:rgba(250,249,245,.9);box-shadow:0 10px 30px rgba(0,0,0,.15)">
    <div style="text-align:center;font:700 22px Inter;color:#3D3B37"><img src="frame0.jpg" style="width:112px;height:199px;border-radius:8px;display:block;margin-bottom:8px">Unang frame</div>
    <div style="font:800 56px Inter;color:#BD5D3A">=</div>
    <div style="text-align:center;font:700 22px Inter;color:#3D3B37"><img src="frame0.jpg" style="width:112px;height:199px;border-radius:8px;display:block;margin-bottom:8px">Huling frame</div></div>`;
  if (H.toast) h += `<div class="toast" style="opacity:${H.toast.op};transform:translate(-50%,${H.toast.y}px)"><span class="fb">f</span>Follow para sa Part 3</div>`;
  if (H.cap && !NOSUBS) h += `<div class="cap" style="opacity:${H.cap.op};transform:translate(-50%,${H.cap.y}px)">${H.cap.text.replace(/\{([^}]*)\}/g, '<em>$1</em>')}</div>`;
  hudEl.innerHTML = h;
}

window.render = render;
await document.fonts.load('16px Inter'); await document.fonts.load('40px News'); await document.fonts.load('italic 40px News'); await document.fonts.load('14px Mono');
// frame0.jpg (the loop) and every sprite image must be loaded before the first frame
const IMGS = ['frame0.jpg', ...['default', 'point', 'cheer', 'shh', 'thumbs'].flatMap(p => [`chavz/${p}/base_s.png`, `chavz/${p}/blink_s.png`]), ...Object.keys(SWAP).map(m => `chavz/swaps/${m}_s.png`)];
await Promise.all(IMGS.map(src => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; })));
render(+(Q.get('t') || 0));
window.READY = true;
