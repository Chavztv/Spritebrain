// chavzloop 001 timeline: every beat hangs on a word of the Chavz voice take (voice/words.json).
import { clamp, lerp, seg, ss, eio, eo, hash } from '/core/lib.js';
import { CW, MAIN_X, PREV, PICK } from './ui.js';
import * as C from './chavz.js';

export let DUR = 57.05, WORDS = [];
// 24 bars of 4/4 across the whole film, so the score loops on the bar line too
export const BEAT = DUR / 96;
const SCROLL = 260;            // the chat scrolls up this far when the render preview arrives
const nrm = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
export const W = (word, n = 0) => { let k = 0; for (const w of WORDS) if (nrm(w.word) === nrm(word) && k++ === n) return w.start; throw new Error(`word ${word} #${n} not found`); };
export const WE = (word, n = 0) => { let k = 0; for (const w of WORDS) if (nrm(w.word) === nrm(word) && k++ === n) return w.end; throw new Error(`word ${word} #${n} not found`); };

export const EV = [];
const ev = (t, type, o = {}) => EV.push({ t: +t.toFixed(3), type, ...o });

// ───── camera (one take; moves chain from the current value). View 1080×1920 over a 3300×1200 monitor.
const EASE = { eio, ss, eo, whip: x => { x = clamp(x); return x < .5 ? 16 * x ** 5 : 1 - (-2 * x + 2) ** 5 / 2; } };
export const CAM0 = [605, 560, 1.9];
const MOVES = [];
const cam = (t0, d, to, e = 'eio', whip = false) => { MOVES.push({ t0, d, to, e }); if (whip) ev(t0 + d * .2, 'whip', { d }); };
export function camAt(t, yc = 960, visB = 1920) {
  let v = CAM0.slice(); v[2] = Math.log(v[2]);
  for (const m of MOVES) { if (t <= m.t0) break; const p = EASE[m.e]((t - m.t0) / m.d);
    v = [lerp(v[0], m.to[0], p), lerp(v[1], m.to[1], p), lerp(v[2], Math.log(m.to[2]), p)]; }
  let [x, y, z] = [v[0], v[1], Math.exp(v[2])];
  // tiny trackpad drift; zero at the very start and end so the loop frames match exactly
  const dr = Math.min(seg(t, 0, 1.5), 1 - seg(t, DUR - 4, DUR - 2.5));
  x += Math.sin(t * .7) * 1.2 * dr; y += Math.sin(t * .53 + 1) * .9 * dr;
  // never show beyond the monitor
  const hw = 540 / z; x = clamp(x, hw, 3300 - hw); y = clamp(y, yc / z, 1200 - (visB - yc) / z);
  return [x, y, z];
}

// ───── mascot
class Actor {
  constructor(px = 5) { this.px = px; this.segs = []; this.jumps = []; }
  add(s) { this.segs.push(s); return this; }
  stand(t0, t1, at, o = {}) { return this.add({ k: 'stand', t0, t1, at, ...o }); }
  walk(t0, t1, from, to, o = {}) { for (let t = t0 + .05; t < t1; t += .11) ev(t, 'step'); return this.add({ k: 'walk', t0, t1, from, to, ...o }); }
  jump(t0, t1, from, to, h = 110, o = {}) { this.jumps.push({ t0, t1, soft: o.soft ? .2 : 1 }); ev(t0 - .02, 'jump', { d: t1 - t0 }); ev(t1, 'land', { v: o.big ? 1 : .6 }); return this.add({ k: 'jump', t0, t1, from, to, h, ...o }); }
  hide(t0, t1) { return this.add({ k: 'hide', t0, t1 }); }
  seg(t) { let s = null; for (const x of this.segs) { if (x.t0 <= t && t < x.t1) return x; if (x.t0 <= t) s = x; } return s; }
  eval(t, A) {
    const s = this.seg(t); if (!s || s.k === 'hide') return null;
    let px = s.px ? (typeof s.px === 'function' ? s.px(t) : s.px) : this.px, pos, legs = 'stand', flip = s.flip || false, sq = 0, rot = 0;
    const P = f => typeof f === 'function' ? f(A, t) : f;
    if (s.k === 'stand') pos = P(s.at);
    if (s.k === 'walk') { const a = P(s.from), b = P(s.to); if (!a || !b) return null; const p = ss(seg(t, s.t0, s.t1));
      pos = { x: lerp(a.x, b.x, p), y: lerp(a.y, b.y, p) }; legs = Math.floor(t * 9) % 2 ? 'walkA' : 'walkB'; flip = b.x < a.x; }
    if (s.k === 'jump') { const a = P(s.from), b = P(s.to); if (!a || !b) return null; const p = seg(t, s.t0, s.t1);
      const ap = Math.min(a.y, b.y) - s.h, cy = 2 * ap - (a.y + b.y) / 2;
      pos = { x: lerp(a.x, b.x, p), y: (1 - p) ** 2 * a.y + 2 * (1 - p) * p * cy + p * p * b.y }; legs = 'tuck';
      flip = b.x < a.x - 2; sq = p < .5 ? -.2 * (1 - p * 2) : -.1 * (p * 2 - 1); }
    if (!pos) return null;
    for (const j of this.jumps) {
      if (t >= j.t0 - .13 && t < j.t0) sq = Math.max(sq, .26 * ss(seg(t, j.t0 - .13, j.t0)));
      if (t >= j.t1 && t < j.t1 + .22) { const k = seg(t, j.t1, j.t1 + .22); sq = .32 * j.soft * (1 - k) * Math.cos(k * 7); }
    }
    // (no idle bob: Teng asked for him to stand still between moves)
    let eyes = s.eyes ? (typeof s.eyes === 'function' ? s.eyes(t) : s.eyes) : 'n';
    const bl = Math.floor(t / 2.7), bt = t - bl * 2.7 - hash(bl * 3.7) * 1.8;
    if (bt > 0 && bt < .1 && (eyes === 'n' || eyes === 'r' || eyes === 'l')) eyes = 'blink';
    const arms = s.arms ? (typeof s.arms === 'function' ? s.arms(t) : s.arms) : (s.k === 'jump' ? 'up' : 'down');
    // lip sync while the voice speaks, unless the beat fixes the mouth
    const vis = C.viseme(WORDS, t);
    const mouth = s.mouth ? (typeof s.mouth === 'function' ? s.mouth(t) : s.mouth) : (vis || 'smile');
    const x = pos.x;   // real sprite: no pixel-grid snapping
    return { x, y: pos.y, px, flip, sq, rot, legs, arms, eyes, mouth, brows: s.brows || 'n', finger: s.finger || false,
      op: s.op ? s.op(t) : 1, shadow: s.k === 'jump' || s.noShadow ? 0 : 1 };
  }
}

// ───── cursor
class Cursor {
  constructor() { this.moves = []; this.clicks = []; this.vis = []; }
  show(t0, t1) { this.vis.push([t0, t1]); return this; }
  move(t0, t1, to, arc = 30) { this.moves.push({ t0, t1, to, arc }); return this; }
  click(t) { this.clicks.push(t); ev(t, 'click'); return this; }
  eval(t, A) {
    let op = 0; for (const [a, b] of this.vis) op = Math.max(op, Math.min(seg(t, a, a + .15), 1 - seg(t, b - .2, b)));
    if (op <= 0) return null;
    let p = null, prev = null;
    for (const m of this.moves) { const to = m.to(A, t); if (!to) continue;
      if (t < m.t0) break;
      if (!prev) { p = to; prev = to; continue; }
      const k = seg(t, m.t0, m.t1), e = eio(k), from = prev, dx = to.x - from.x, dy = to.y - from.y, L = Math.hypot(dx, dy) || 1;
      p = { x: lerp(from.x, to.x, e) - dy / L * m.arc * Math.sin(Math.PI * e), y: lerp(from.y, to.y, e) + dx / L * m.arc * Math.sin(Math.PI * e) };
      prev = k >= 1 ? to : from; if (k < 1) break; }
    if (!p) return null;
    let sc = 1, ring = 0; for (const c of this.clicks) { if (t >= c && t < c + .1) sc = .82; if (t >= c && t < c + .45) ring = seg(t, c, c + .45); }
    return { ...p, op, sc, ring };
  }
}

// anchors: last good position is reused while an element is briefly absent
const at = (key, fx = .5, fy = 0, dx = 0, dy = 0) => { let last = null; return A => { const p = A(key, fx, fy); if (p) last = { x: p.x + dx, y: p.y + dy }; return last; }; };

// typing
function typing(t0, text, cps = 13, seed = 1) {
  const T = []; let t = t0;
  for (let i = 0; i < text.length; i++) { const r = hash(seed * 31 + i * 7.3); t += (1 / cps) * (.55 + r * .9); T.push(t); ev(t, 'key', { v: .6 + r * .4 }); }
  return T;
}
const typed = (T, text, t) => { let n = 0; while (n < T.length && T[n] <= t) n++; return text.slice(0, n); };

export const SUBS = [], T = {};
let M, CUR, TY = {};
export function build(words, dur) {
  WORDS = words; if (dur) DUR = dur; EV.length = 0; MOVES.length = 0; SUBS.length = 0;
  M = new Actor(5); CUR = new Cursor();
  for (const w of words) ev(w.start, 'word');

  // captions ({} = accent); line 1 is the diegetic title, so it has no caption
  const LN = [
    ['Ipatakita', 0, 'Ipapakita ko sa\'yo kung paano, {step by step}.'],
    ['Una', 0, 'Una: i-download mo ang {Claude desktop app}.'],
    ['hindi', 0, 'Hindi yung {browser}.'],
    ['Pangalawa', 0, 'Pangalawa: gumawa ka ng {folder}.'],
    ['Dito', 0, 'Dito titira lahat ng {reels} mo.'],
    ['Pangatlo', 0, 'Pangatlo: buksan si Claude, piliin ang {folder}…'],
    ['kaya', 0, '…kaya na niyang {magbasa} at {magsulat} ng files mo.'],
    ['Pero', 0, 'Pero eto ang {sikreto}.'],
    ['may', 0, 'May library na {Lemo-Opuscar},'],
    ['66', 0, '{66} na video styles.'],
    ['Watercolor', 0, 'Watercolor, pixel game, hologram… {kahit ano}.'],
    ['Ibibigay', 0, 'Ibibigay ko lang ang {link} ng video na gusto kong pag-aralan.'],
    ['Babasahin', 0, 'Babasahin ni Claude ang {buong script},'],
    ['gagawa', 0, 'gagawa kami ng {sariling bersyon},'],
    ['siya', 0, 'at siya na ang {pipili} ng bagay na style.'],
    ['Siya', 1, 'Siya na rin ang {boses}, {animation} at {captions}, sabay sa bawat salita.'],
    ['at', 4, 'At ang huling trick: ginagawa niyang {loop}.'],
    ['yung', 1, 'Yung huling frame, {kapareho} ng unang frame.'],
    ['kaya', 1, 'Kaya hindi mo napapansin na umulit na pala… {kasi}—'],
  ];
  // whisper words are case-sensitive here only via nrm (lower-cased), so "siya"/"Siya" are counted together
  const starts = LN.map(([w, n]) => W(w, n));
  LN.forEach((l, i) => SUBS.push({ t0: starts[i] - .05, t1: i + 1 < LN.length ? starts[i + 1] - .08 : DUR - .25, text: l[2] }));

  // ═ 1. hook: the title in Claude's empty state; Chavz stands on it (0–6)
  const hero = at('hero', .5, 0, 0, 2);
  M.stand(0, W('Una') - .05, hero, { arms: t => t > W('step') - .1 && t < W('step', 1) + .4 ? 'wave' : 'down', eyes: t => t > 1.3 && t < 2.6 ? 'happy' : 'n' });

  // ═ 2. desktop app, not the browser (6–10.6)
  T.una = W('Una'); cam(T.una - .1, .9, [590, 840, 2.2]);
  M.jump(T.una + .05, T.una + .65, hero, at('tbBr', .5, 0), 90, { big: true });
  T.brX = W('browser') + .05; ev(T.brX, 'stamp');
  M.stand(T.una + .65, W('Pangalawa') - .2, at('tbBr', .5, 0), { eyes: t => t > W('Claude') - .1 && t < T.brX - .2 ? 'r' : 'n', brows: 'n',
    arms: t => t > T.brX - .25 && t < T.brX + .4 ? 'up' : 'down', sq: t => (t > T.brX && t < T.brX + .2) ? .25 * (1 - seg(t, T.brX, T.brX + .2)) : 0 });
  CUR.show(W('Claude') - .9, T.brX + .7).move(W('Claude') - .9, W('Claude') - .8, at('tbEx', .5, -.8)).move(W('Claude') - .5, W('Claude') + .05, at('tbCl', .5, .5)).click(W('Desktop'));

  // ═ 3. make a folder (10.6–16.1)
  T.p2 = W('Pangalawa'); cam(T.p2 - .2, .55, [1580, 560, 1.8], 'whip', true);
  M.jump(T.p2 - .2, T.p2 + .4, at('tbBr', .5, 0), at('new', .5, 0), 260);
  T.newClick = W('gumawa') + .05; T.mfClick = W('folder') + .02; T.nf = T.mfClick + .1;
  CUR.show(T.p2 + .45, W('Dito') + .5).move(T.p2 + .45, T.p2 + .5, at('new', .9, 1.6)).move(T.p2 + .55, T.newClick - .05, at('new', .7, .5)).click(T.newClick)
    .move(T.newClick + .15, T.mfClick - .05, at('mf', .4, .5)).click(T.mfClick).move(T.mfClick + .3, T.mfClick + .8, at('nf', 1.6, 2.2));
  TY.nf = typing(T.nf + .25, 'Chavz Reels', 14, 4); T.nfEnter = TY.nf[TY.nf.length - 1] + .15; ev(T.nfEnter, 'enter');
  M.stand(T.p2 + .4, W('Dito') - .02, at('new', .5, 0), { eyes: t => t > T.newClick ? 'l' : 'n' });
  M.jump(W('Dito') - .02, W('Dito') + .42, at('new', .5, 0), at('nf', .5, 0), 90);
  M.stand(W('Dito') + .42, W('Pangatlo') - .2, at('nf', .5, 0), { eyes: 'happy', arms: t => t < W('reels') + .5 ? 'up' : 'down' });

  // ═ 4. open it in Claude: read & write (16.1–22.8)
  T.p3 = W('Pangatlo'); cam(T.p3 - .2, .55, [605, 690, 1.9], 'whip', true);
  M.jump(T.p3 - .2, T.p3 + .45, at('nf', .5, 0), at('chip', .5, 0), 260);
  T.chipClick = W('piliin'); T.ddClick = W('folder', 1) + .05;
  CUR.show(W('Claude', 2) - .3, T.ddClick + .6).move(W('Claude', 2) - .3, W('Claude', 2) - .2, at('send', .5, 2)).move(W('Claude', 2), T.chipClick - .05, at('chip', .75, .6)).click(T.chipClick)
    .move(T.chipClick + .1, T.ddClick - .05, at('ddf', .3, .5)).click(T.ddClick);
  M.stand(T.p3 + .45, W('magbasa') - .25, at('chip', .5, 0), { eyes: t => t > T.chipClick ? 'd' : 'n' });
  T.read0 = W('magbasa') - .25; T.read1 = W('magsulat') - .05;
  M.jump(T.read0, T.read0 + .3, at('chip', .5, 0), at('f0', .12, 0), 60);
  M.walk(T.read0 + .3, T.read1 - .05, at('f0', .12, 0), at('f0', .8, 0), { eyes: 'd' });
  for (let i = 0; i < 4; i++) ev(T.read0 + .4 + i * (T.read1 - T.read0 - .5) / 4, 'tick', { n: i });
  M.jump(T.read1 - .05, T.read1 + .35, at('f0', .8, 0), at('f4', .5, 0), 70, { big: true }); ev(T.read1 + .38, 'stamp');
  M.stand(T.read1 + .35, W('library') - .1, at('f4', .5, 0), {
    eyes: t => t < W('Pero') ? 'happy' : 'n', brows: 'sly',
    finger: false, mouth: null });

  // ═ 5. the secret: push in, vignette, music drops (22.8–24.7)
  T.secret = W('Pero'); T.shh = W('sekreto'); ev(T.secret - .05, 'drop'); ev(T.shh, 'shh');
  cam(T.secret - .05, 1.0, [605, 700, 3.0]);
  M.segs[M.segs.length - 1].t1 = T.secret;
  M.stand(T.secret, W('library') - .1, at('f4', .5, 0), { eyes: t => t > T.shh ? 'wink' : 'n', brows: 'sly', finger: t => t > T.shh, mouth: t => t > T.shh + .05 ? 'shh' : null, still: true });
  // finger is a function here; resolve it in eval via a wrapper
  const shhSeg = M.segs[M.segs.length - 1]; const fin = shhSeg.finger; shhSeg.finger = false; shhSeg.fingerFn = fin;

  // ═ 6. 66 styles: whip to the gallery, hop across tiles (24.7–33)
  T.lib = W('library'); cam(T.lib - .1, .6, [2690, 560, 1.7], 'whip', true);
  M.jump(T.lib - .1, T.lib + .5, at('f4', .5, 0), at('count', .5, 0), 300, { big: true });
  T.c0 = W('66'); T.c1 = T.c0 + .9; ev(T.c0, 'count'); ev(T.c1, 'ding');
  M.stand(T.lib + .5, W('Watercolor') - .3, at('count', .5, 0), { eyes: t => t > T.c1 ? 'wide' : 'n', arms: t => t > T.c1 && t < T.c1 + .8 ? 'up' : 'down', brows: 'up' });
  cam(W('Watercolor') - .9, 1.0, [2990, 660, 1.7]);
  const hops = [['Watercolor', `g${PICK.wc}`], ['pixel', `g${PICK.px}`], ['hologram', `g${PICK.hud}`]];
  let prev = at('count', .5, 0);
  T.tiles = [];
  hops.forEach(([w, key], i) => { const t0 = W(w) - .3, to = at(key, .5, 0); T.tiles.push([W(w) + .1, i]);
    M.jump(t0, t0 + .42, prev, to, 90); ev(t0 + .44, 'pop', { n: i });
    M.stand(t0 + .42, i < 2 ? W(hops[i + 1][0]) - .3 : W('Ibibigay') - .1, to, { eyes: 'happy' }); prev = to; });

  // ═ 7. one link (33–36.3)
  T.give = W('Ibibigay'); cam(T.give - .1, .6, [605, 640, 2.2], 'whip', true);
  M.jump(T.give - .1, T.give + .5, prev, at('input', .82, 0), 320, { big: true });
  T.paste = W('link') - .05; T.send = WE('aralan') - .05;
  CUR.show(T.give + .4, T.send + .5).move(T.give + .4, T.give + .45, at('input', .5, 1.4)).move(T.give + .5, T.paste - .25, at('caret', .1, .5)).click(T.paste - .2)
    .move(T.paste + .3, T.send - .1, at('send', .5, .5)).click(T.send);
  ev(T.paste, 'key', { v: 1 }); ev(T.paste + .08, 'key', { v: .9 }); ev(T.send + .02, 'send');
  M.stand(T.give + .5, W('Babasahin') - .1, at('input', .82, 0), { eyes: 'l' });

  // ═ 8. Claude does the work, time-lapse (36.3–43)
  T.chat = W('Babasahin') - .15; cam(T.chat - .1, .8, [605, 560, 1.75]);
  T.r0 = W('buong'); T.r0d = W('gagawa') - .1; T.r1 = W('sariling'); T.r1d = W('siya') - .1; T.style = W('pipili');
  M.jump(T.chat, T.chat + .5, at('input', .82, 0), at('r0', .02, 0), 260);
  M.walk(T.chat + .5, T.r0d, at('r0', .02, 0), at('r0', .95, 0), { eyes: 'd' });
  M.jump(T.r0d, T.r0d + .35, at('r0', .95, 0), at('r1', .02, 0), 50);
  M.walk(T.r0d + .35, T.r1d, at('r1', .02, 0), at('r1', .95, 0), { eyes: 'd' });
  M.jump(T.r1d, T.r1d + .4, at('r1', .95, 0), at('style', .82, 0), 80); ev(T.style, 'stamp');
  M.stand(T.r1d + .4, W('boses') - .35, at('style', .82, 0), { eyes: t => t > T.style ? 'happy' : 'n', sq: t => (t > T.style && t < T.style + .2) ? .25 * (1 - seg(t, T.style, T.style + .2)) : 0 });
  for (let t = T.chat + .3; t < T.style; t += .09) ev(t, 'tick', { v: .35 });

  // ═ 9. voice, animation, captions ✓ (43–47.7)
  cam(W('Siya', 1) - .3, 1.0, [605, 600, 1.6]);
  const ks = [['boses', 'k0'], ['animation', 'k1'], ['captions', 'k2']];
  let kp = at('style', .82, 0); T.k = [];
  ks.forEach(([w, key], i) => { const t0 = W(w) - .35, to = at(key, .6, 0); T.k.push(W(w));
    M.jump(t0, t0 + .35, kp, to, 60); ev(W(w) + .02, 'check', { n: i });
    M.stand(t0 + .35, i < 2 ? W(ks[i + 1][0]) - .35 : W('at', 4) - .1, to, { eyes: 'happy', arms: t => t > W(w) && t < W(w) + .35 ? 'up' : 'down' }); kp = to; });

  // ═ 10. the loop (47.7–53.5)
  T.at = W('at', 4); T.loop = W('loop'); T.yung = W('yung', 1); cam(T.at - .1, 1.1, [605, 800, 2.4]);
  M.jump(T.at, T.at + .45, kp, at('prev', .92, 0), 140);
  M.stand(T.at + .45, T.loop - .35, at('prev', .92, 0), { eyes: 'l' });
  M.jump(T.loop - .35, T.loop + .05, at('prev', .92, 0), at('loop', .5, 0), 50); ev(T.loop + .06, 'ding');
  M.stand(T.loop + .05, W('kaya', 1) - .05, at('loop', .5, 0), { eyes: t => t > T.yung ? 'wide' : 'happy', brows: 'up' });
  T.toast0 = WE('frame') + .1; T.toast1 = W('kaya', 1) - .2; ev(T.toast0, 'toast');

  // ═ 11. push into the preview until it IS frame 0 (53.5–DUR)
  T.push = W('kaya', 1); ev(T.push, 'rise', { d: DUR - T.push });
  const pv = { x: MAIN_X + (CW.w - 230 - PREV.w) / 2 + PREV.w / 2, y: CW.y + 40 + 730 - SCROLL + PREV.h / 2 };
  cam(T.push, DUR - T.push, [pv.x, pv.y, 1080 / PREV.w], 'eio');
  // The last jump: Chavz jumps back into his own body — the small Chavz standing on the title inside the
  // preview (which shows frame 0). He shrinks to that body's exact size and lands on its exact spot with the
  // same pose and mouth, so the two become one; then the preview becomes frame 0 and the loop starts again.
  const c0 = camAt(0), z0 = c0[2];
  const HERO = { x: MAIN_X + (CW.w - 230) / 2, y: CW.y + 40 + 300 + 2 + 3.2 };      // where he stands in frame 0 (world; +3.2 measured from the rendered title)
  const S0 = { x: (HERO.x - c0[0]) * z0 + 540, y: (HERO.y - c0[1]) * z0 + 960 };   // …and on the frame-0 screen
  const body = A => { const p = A('prev', 0, 0); return p ? { x: p.x + S0.x / 1080 * p.w, y: p.y + S0.y / 1920 * p.h } : null; };
  const PX0 = 5 * z0 * (PREV.w / 1080) * .99;                                       // the body's size inside the preview (measured)
  const m0 = C.viseme(WORDS, 0) || 'smile';                                          // his mouth in frame 0
  T.dive = T.push + .25; T.home = T.dive + .8;
  M.jump(T.dive, T.home, at('loop', .5, 0), body, 90, { px: t => lerp(5, PX0, ss(seg(t, T.dive, T.home))), arms: t => t < T.home - .14 ? 'up' : 'down', eyes: 'open', mouth: t => t < T.home - .14 ? null : m0, soft: true });
  M.stand(T.home, DUR + 1, body, { px: PX0, arms: 'down', eyes: 'open', mouth: m0, still: true, noShadow: true });   // he stays in his body to the end: that IS frame 0
}

// state for the UI at time t
export function frame(t) {
  const on = (a, b, f = .2) => Math.min(seg(t, a, a + f), 1 - seg(t, b - f, b));
  const S = { cl: {}, ex: {}, gal: {}, tb: {} };
  // Claude
  if (t < T.chat) {
    S.cl.mode = 'empty'; S.cl.heroOp = 1 - seg(t, T.r0 - 2, T.r0 - 1.6) * 0;
    S.cl.folder = t >= T.ddClick;
    S.cl.dd = t >= T.chipClick && t < T.ddClick + .35 ? on(T.chipClick, T.ddClick + .35, .12) : 0; S.cl.ddHl = t >= T.ddClick - .25;
    S.cl.files = t >= T.read0 - .5 && t < T.give ? Math.min(seg(t, T.read0 - .5, T.read0 - .2), 1 - seg(t, T.give - .3, T.give)) : 0;
    S.cl.read = t < T.read0 ? 0 : 1 + Math.floor((t - T.read0 - .4) / ((T.read1 - T.read0 - .5) / 4));
    S.cl.wrote = t >= T.read1 + .3;
    if (t >= T.paste) { S.cl.typed = 'https://www.facebook.com/share/r/19rcBAjyu4/'; }
    S.cl.caret = t >= T.paste - .2 && t < T.send && Math.floor(t * 2.5) % 2 === 0;
    if (t >= T.send) S.cl.typed = '';
  } else {
    S.cl.mode = 'chat';
    S.cl.r0 = t >= T.chat + .3 ? (t >= T.r0d ? 2 : 1) : 0;
    S.cl.r1 = t >= T.r0d + .2 ? (t >= T.r1d ? 2 : 1) : 0;
    S.cl.style = t >= T.r1d + .1 ? (t >= T.style ? 2 : seg(t, T.r1d + .1, T.r1d + .35)) : 0;
    S.cl.tasks = t >= T.k[0] - 1.2 ? 3 : 0; S.cl.done = T.k.filter(k => t >= k).length;
    S.cl.prev = t >= T.k[2] + .6 ? seg(t, T.k[2] + .6, T.k[2] + 1.0) : 0;
    S.cl.loop = t >= T.loop;
    S.cl.scroll = SCROLL * eio(seg(t, T.k[2] + .3, T.k[2] + 1.0));
  }
  // Explorer
  S.ex.menu = t >= T.newClick && t < T.mfClick + .3 ? on(T.newClick, T.mfClick + .3, .1) : 0; S.ex.menuHl = t >= T.mfClick - .3;
  S.ex.nf = t >= T.nf; S.ex.renaming = t >= T.nf && t < T.nfEnter; S.ex.nfSel = t >= T.nf;
  S.ex.nfName = t < T.nf + .25 ? 'New folder' : typed(TY.nf, 'Chavz Reels', t) || 'New folder';
  if (t >= T.nfEnter) S.ex.nfName = 'Chavz Reels';
  // gallery
  S.gal.count = t < T.c0 ? '—' : Math.round(66 * eo(seg(t, T.c0, T.c1)));
  S.gal.on = null; for (const [tt, i] of T.tiles) if (t >= tt) S.gal.on = [PICK.wc, PICK.px, PICK.hud][i];
  if (t >= T.give) S.gal.on = PICK.hud;
  S.tb.hotEx = t > T.p2 && t < T.p3;
  return S;
}

export function hudAt(t) {
  const H = {};
  const sub = SUBS.find(s => t >= s.t0 && t < s.t1);
  if (sub) { const k = Math.min(seg(t, sub.t0, sub.t0 + .12), 1 - seg(t, sub.t1 - .1, sub.t1)); H.cap = { text: sub.text, op: k, y: (1 - k) * 14 }; }
  const CH = [[T.una, T.p2, '01', 'Desktop app'], [T.p2, T.p3, '02', 'Folder'], [T.p3, T.secret, '03', 'Read & Write'], [T.secret, T.give, '★', 'Sikreto'], [T.give, T.chat, '⚡', 'Isang link'], [T.at, T.push - .1, '∞', 'Loop']];
  for (const [a, b, no, nm] of CH) if (t >= a && t < b) H.chap = { no, nm, op: Math.min(seg(t, a, a + .25), 1 - seg(t, b - .25, b)) };
  if (t >= T.paste - .1 && t < T.paste + .7) H.keys = { keys: ['Ctrl', 'V'], dn: t < T.paste + .15, op: 1 - seg(t, T.paste + .5, T.paste + .7) };
  if (t >= T.chat + .2 && t < T.style) H.ramp = { blink: Math.floor(t * 3) % 2 === 0, op: Math.min(seg(t, T.chat + .2, T.chat + .4), 1 - seg(t, T.style - .2, T.style)) };
  if (t >= T.secret && t < T.lib) H.spot = { key: 'f4', op: Math.min(seg(t, T.secret, T.secret + .4), 1 - seg(t, T.lib - .3, T.lib)) };
  if (t >= T.toast0 && t < T.toast1) H.toast = { op: Math.min(seg(t, T.toast0, T.toast0 + .25), 1 - seg(t, T.toast1 - .25, T.toast1)), y: (1 - eo(seg(t, T.toast0, T.toast0 + .3))) * 40 };
  if (t >= T.yung && t < T.toast1) H.match = { op: Math.min(seg(t, T.yung, T.yung + .25), 1 - seg(t, T.toast1 - .25, T.toast1)) };
  return H;
}
export const actors = () => ({ M, CUR });
