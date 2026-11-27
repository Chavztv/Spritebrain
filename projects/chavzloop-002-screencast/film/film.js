// chavzloop 002 "Iisang utak" timeline: every beat hangs on a word of the Chavz voice take (voice/words.json).
import { clamp, lerp, seg, ss, eio, eo, hash } from '/core/lib.js';
import { CW, MAIN_X, PREV } from './ui.js';
import * as C from './chavz.js';

export let DUR = 51.6, WORDS = [];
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
const LESSON = '- 002: numbers sa script = English words';
export function build(words, dur) {
  WORDS = words; if (dur) DUR = dur; EV.length = 0; MOVES.length = 0; SUBS.length = 0;
  M = new Actor(5); CUR = new Cursor();
  for (const w of words) ev(w.start, 'word');

  // captions ({} = accent); line 1 is the diegetic title, so it has no caption
  const LN = [
    ['Part', 0, '{Part 2} \'to.'],
    ['Sa', 1, 'Sa Part 1, si Claude ang gumawa ng {video}.'],
    ['Ngayon', 0, 'Ngayon, kung paano niya {naaalala} lahat.'],
    ['Gumawa', 1, 'Gumawa ako ng isang {folder}.'],
    ['Tinawag', 0, 'Tinawag ko siyang {Sprite Brain}.'],
    ['Nandito', 0, 'Nandito ang {character} ko, ang {boses} ko, ang {brand} ko,'],
    ['at', 0, 'at bawat {video} na natapos namin.'],
    ['Tapos', 0, 'Tapos may isang file sa loob: {CLAUDE.md}'],
    ['Dito', 0, 'Dito nakasulat ang {rules} ko.'],
    ['Walang', 0, '{Walang} pixelated na character.'],
    ['Laging', 0, 'Laging {HD} ang upload.'],
    ['Pag', 0, 'Pag binuksan ko si Claude sa folder na \'yan,'],
    ['binabasa', 0, 'binabasa niya {agad} \'yan.'],
    ['Kaya', 0, 'Kaya hindi ko na {inuulit} ang instructions ko.'],
    ['Pag', 1, 'Pag may binago kami, isang {double-click} lang,'],
    ['nakasave', 0, 'naka-save na ulit {lahat}.'],
    ['Bawat', 2, 'Bawat bagong video, may bagong {lesson} na nase-save dito.'],
    ['Kaya', 1, 'Kaya kahit ilang reels pa ang gawin namin,'],
    ['pareho', 0, 'pareho pa rin ang {quality}, kasi—'],
  ];
  const starts = LN.map(([w, n]) => W(w, n));
  LN.forEach((l, i) => SUBS.push({ t0: starts[i] - .05, t1: i + 1 < LN.length ? starts[i + 1] - .08 : DUR - .25, text: l[2] }));

  // ═ 1. hook: the title in Claude's empty state; Chavz stands on it (0–3.4)
  const hero = at('hero', .5, 0, 0, 2);
  T.part = W('Part'); T.sa = W('Sa', 1); T.ngayon = W('Ngayon');
  M.stand(0, T.part - .05, hero, { arms: t => t > W('utak') - .1 && t < W('utak') + .6 ? 'wave' : 'down', eyes: t => t > 1.0 && t < 2.2 ? 'happy' : 'n' });

  // ═ 2. Part 2 / Part 1 in the sidebar (3.4–10.9)
  cam(T.part - .15, .7, [380, 560, 1.6]);   // phone crops the sides: keep sidebar text past x≈100 on screen
  M.stand(T.part - .05, T.ngayon - .05, hero, { arms: t => (t > T.part && t < T.part + 1.2) || (t > W('Claude') - .1 && t < W('video') + .5) ? 'point' : 'down', eyes: t => t > T.sa ? 'l' : 'happy' });
  cam(T.ngayon - .1, .8, [605, 560, 1.9]);
  M.stand(T.ngayon - .05, W('Gumawa', 1) - .2, hero, { eyes: t => t > W('lahat') ? 'happy' : 'n' });
  T.g = W('Gumawa', 1);

  // ═ 3. make the folder, name it SPRITEBRAIN (10.96–15.2)
  cam(T.g - .2, .55, [1580, 560, 1.8], 'whip', true);
  M.jump(T.g - .2, T.g + .4, hero, at('xv', 1, 0, 260), 260);
  T.newClick = W('ako') + .05; T.mfClick = W('folder') + .02; T.nf = T.mfClick + .1;
  CUR.show(T.g + .45, W('Tinawag') + .6).move(T.g + .45, T.g + .5, at('new', .9, 1.6)).move(T.g + .55, T.newClick - .05, at('new', .7, .5)).click(T.newClick)
    .move(T.newClick + .15, T.mfClick - .05, at('mf', .4, .5)).click(T.mfClick).move(T.mfClick + .3, T.mfClick + .8, at('nf', 1.6, 2.2));
  TY.nf = typing(W('sprite') - .15, 'SPRITEBRAIN', 16, 4); T.nfEnter = TY.nf[TY.nf.length - 1] + .15; ev(T.nfEnter, 'enter');
  M.stand(T.g + .4, W('Tinawag') - .02, at('xv', 1, 0, 260), { eyes: t => t > T.newClick ? 'l' : 'n' });
  M.jump(W('Tinawag') - .02, W('Tinawag') + .42, at('xv', 1, 0, 260), at('nf', 1, 0, 75), 50);
  M.stand(W('Tinawag') + .42, W('Nandito') - .3, at('nf', 1, 0, 75), { eyes: 'happy', arms: t => t > T.nfEnter && t < T.nfEnter + .6 ? 'up' : 'down' });

  // ═ 4. inside SPRITEBRAIN: character, voice, brand, projects (15.24–21.6)
  T.in = W('Nandito') - .15; ev(T.in, 'pop');
  cam(T.in - .1, .7, [1600, 560, 1.8]);
  const xs = [['character', 0, 'x0'], ['bosses', 0, 'x1'], ['brand', 0, 'x2'], ['video', 1, 'x3']];
  let pv = at('nf', 1, 0, 75); T.rows = []; T.hop = [];
  xs.forEach(([w, n, key], i) => { const t0 = W(w, n) - .3, to = at(key, 1, 0, 75); T.rows.push(t0 - .05); T.hop.push([t0, key]);
    M.jump(t0, t0 + .36, i ? pv : at('nf', 1, 0, 75), to, 70); ev(t0 + .38, 'pop', { n: i });
    M.stand(t0 + .36, i < 3 ? W(xs[i + 1][0], xs[i + 1][1]) - .3 : W('Tapos') + .05, to, { eyes: 'happy' }); pv = to; });
  M.segs.find(s => s.k === 'jump' && s.t0 === T.hop[0][0]).from = at('nf', 1, 0, 75);

  // ═ 5. CLAUDE.md (21.68–25.5)
  T.tapos = W('Tapos'); T.md = W('Claude', 1) - .25; ev(T.md + .25, 'stamp');
  // ═ square-head section (Teng 2026-11-11): from 'Tapos' to 'Pag', Chavz is the square head; both changes on a beat
  const snap = x => Math.round(x / BEAT) * BEAT;
  T.sq0 = snap(T.tapos - .15); T.sq1 = snap(W('Pag') - .55);
  ev(T.sq0, 'ding'); ev(T.sq0 + .02, 'pop'); ev(T.sq1, 'ding'); ev(T.sq1 + .02, 'pop');
  cam(T.tapos - .1, .8, [1600, 600, 1.8]);
  M.jump(T.tapos + .05, T.tapos + .45, pv, at('xmd', 1, 0, 75), 80);
  M.stand(T.tapos + .45, W('Dito') - .2, at('xmd', 1, 0, 75), { arms: t => t > T.md && t < T.md + 1.4 ? 'point' : 'down', eyes: 'd' });

  // ═ 6. the rules in CLAUDE.md (25.56–31.9)
  T.dito = W('Dito'); T.pix = W('Walang'); T.hd = W('HD'); T.save3 = WE('upload');
  cam(T.dito - .2, .6, [2700, 480, 1.6], 'whip', true);
  M.jump(T.dito - .2, T.dito + .45, at('xmd', 1, 0, 75), at('rh', 1, 0, 380), 260, { big: true });
  ev(T.pix + .2, 'stamp'); ev(T.hd + .1, 'ding'); ev(T.pix - .05, 'drop'); ev(T.pix + .15, 'shh'); ev(T.hd, 'back');
  M.stand(T.dito + .45, W('Pag') - .25, at('rh', 1, 0, 380), { arms: t => t > T.hd && t < T.hd + .8 ? 'up' : 'down', eyes: t => t > T.pix && t < T.hd ? 'd' : 'n' });
  { const s = M.segs[M.segs.length - 1]; s.fingerFn = t => t > T.pix + .1 && t < T.hd - .15; }

  // ═ 7. open Claude in that folder: it reads CLAUDE.md by itself (31.98–35.6)
  T.pag = W('Pag'); T.chipClick = W('folder', 1) - .25; T.ddClick = W('yan') - .1; T.chat = W('binabasa') - .1;
  cam(T.pag - .2, .6, [605, 600, 1.9], 'whip', true);
  M.jump(T.pag - .2, T.pag + .45, at('rh', 1, 0, 380), at('chip', .5, 0), 300, { big: true });
  CUR.show(W('Claude', 2) - .4, T.ddClick + .5).move(W('Claude', 2) - .4, W('Claude', 2) - .3, at('send', .5, 2)).move(W('Claude', 2) - .25, T.chipClick - .05, at('chip', .75, .6)).click(T.chipClick)
    .move(T.chipClick + .1, T.ddClick - .05, at('ddf', .3, .5)).click(T.ddClick);
  M.stand(T.pag + .45, T.chat, at('chip', .5, 0), { eyes: t => t > T.chipClick ? 'd' : 'n' });
  cam(T.chat - .05, .7, [605, 470, 1.75]);
  M.jump(T.chat, T.chat + .45, at('chip', .5, 0), at('r0', .95, 0), 140);
  T.r0d = W('agad'); T.r1 = T.chat + .35; T.r1d = WE('yan', 1);
  for (let t = T.chat + .1; t < T.r1d; t += .09) ev(t, 'tick', { v: .35 });

  // ═ 8. rules loaded, no need to repeat them (35.72–38.3)
  T.kaya = W('Kaya'); T.rules = T.kaya + .05; ev(T.rules, 'stamp');
  T.chk = [W('inuulit'), W('instructions'), W('instructions') + .55];
  T.chk.forEach((c, i) => ev(c + .02, 'check', { n: i }));
  M.stand(T.chat + .45, T.kaya - .1, at('r0', .95, 0), { eyes: 'd' });
  M.jump(T.kaya - .1, T.kaya + .35, at('r0', .95, 0), at('rules', .85, 0), 60);
  T.pag1 = W('Pag', 1);
  M.stand(T.kaya + .35, T.pag1 - .25, at('rules', .85, 0), { arms: t => t > T.chk[2] + .1 ? 'thumbs' : 'down', eyes: t => t > T.chk[0] ? 'happy' : 'n' });

  // ═ 9. one double-click saves everything (38.42–42.8)
  cam(T.pag1 - .2, .6, [1680, 600, 1.6], 'whip', true);
  M.jump(T.pag1 - .2, T.pag1 + .45, at('rules', .85, 0), at('xsy', 1, 0, 75), 280, { big: true });
  T.dbl = W('click'); T.cmd = T.dbl + .15; T.saved = W('nakasave') + .1; ev(T.saved, 'ding');
  CUR.show(W('binago') - .3, T.saved + .6).move(W('binago') - .3, W('binago') - .25, at('xsy', 2.2, 2.5)).move(W('binago') - .2, T.dbl - .2, at('xsy', .9, .5)).click(T.dbl - .14).click(T.dbl);
  T.bawat = W('Bawat', 2);
  M.stand(T.pag1 + .45, T.bawat - .25, at('xsy', 1, 0, 75), { arms: t => t > T.saved && t < T.saved + .8 ? 'up' : 'down', eyes: t => t > T.cmd ? 'r' : 'n' });

  // ═ 10. a new lesson saved in the change log (42.88–46.5)
  cam(T.bawat - .2, .6, [2700, 600, 1.6], 'whip', true);
  M.jump(T.bawat - .2, T.bawat + .45, at('xsy', 1, 0, 75), at('clh', 1, 0, 380), 300, { big: true });
  TY.les = typing(W('may', 2) - .2, LESSON, 22, 7); T.les0 = TY.les[0];
  T.kaya1 = W('Kaya', 1);
  M.stand(T.bawat + .45, T.kaya1 - .25, at('clh', 1, 0, 380), { arms: t => t > W('lesson') - .1 && t < W('lesson') + .9 ? 'point' : 'down', eyes: 'd' });
  T.toast0 = W('lesson') + .3; T.toast1 = T.kaya1 + .9; ev(T.toast0, 'toast');

  // ═ 11. back to Claude: the render preview, then push into it until it IS frame 0 (46.62–DUR)
  T.prev = T.kaya1 - .3; T.loop = W('reels');
  cam(T.kaya1 - .2, .7, [605, 800, 2.2], 'whip', true);
  M.jump(T.kaya1 - .2, T.kaya1 + .45, at('clh', 1, 0, 380), at('prev', .92, 0), 300, { big: true });
  M.stand(T.kaya1 + .45, T.loop - .35, at('prev', .92, 0), { eyes: 'l' });
  M.jump(T.loop - .35, T.loop + .05, at('prev', .92, 0), at('loop', .5, 0), 50); ev(T.loop + .06, 'ding');
  T.push = W('pareho') - .3; ev(T.push, 'rise', { d: DUR - T.push });
  const pvc = { x: MAIN_X + (CW.w - 230 - PREV.w) / 2 + PREV.w / 2, y: CW.y + 40 + 730 - SCROLL + PREV.h / 2 };
  cam(T.push, DUR - T.push, [pvc.x, pvc.y, 1080 / PREV.w], 'eio');
  // The last jump: Chavz jumps back into his own body — the small Chavz standing on the title inside the
  // preview (which shows frame 0). Same size, spot, pose and mouth, so the two become one: the loop seam.
  const c0 = camAt(0), z0 = c0[2];
  const HERO = { x: MAIN_X + (CW.w - 230) / 2, y: CW.y + 40 + 300 + 2 + 3.2 };      // where he stands in frame 0 (world)
  const S0 = { x: (HERO.x - c0[0]) * z0 + 540, y: (HERO.y - c0[1]) * z0 + 960 };   // …and on the frame-0 screen
  const body = A => { const p = A('prev', 0, 0); return p ? { x: p.x + S0.x / 1080 * p.w, y: p.y + S0.y / 1920 * p.h } : null; };
  const PX0 = 5 * z0 * (PREV.w / 1080) * .99;
  const m0 = C.viseme(WORDS, 0) || 'smile';
  T.dive = T.push + .25; T.home = T.dive + .8;
  M.stand(T.loop + .05, T.dive, at('loop', .5, 0), { eyes: 'happy', arms: t => t < T.loop + .6 ? 'up' : 'down' });
  M.jump(T.dive, T.home, at('loop', .5, 0), body, 90, { px: t => lerp(5, PX0, ss(seg(t, T.dive, T.home))), arms: t => t < T.home - .14 ? 'up' : 'down', eyes: 'open', mouth: t => t < T.home - .14 ? null : m0, soft: true });
  M.stand(T.home, DUR + 1, body, { px: PX0, arms: 'down', eyes: 'open', mouth: m0, still: true, noShadow: true });
}

// state for the UI at time t
export function frame(t) {
  const on = (a, b, f = .2) => Math.min(seg(t, a, a + f), 1 - seg(t, b - f, b));
  const S = { cl: {}, ex: {}, ed: {}, tb: {} };
  // Claude
  S.cl.s2 = !(t >= T.sa + .3 && t < T.ngayon); S.cl.s1 = !S.cl.s2;
  if (t < T.chat) {
    S.cl.mode = 'empty';
    S.cl.folder = t >= T.ddClick;
    S.cl.dd = t >= T.chipClick && t < T.ddClick + .35 ? on(T.chipClick, T.ddClick + .35, .12) : 0; S.cl.ddHl = t >= T.ddClick - .25;
  } else {
    S.cl.mode = 'chat';
    S.cl.r0 = t >= T.r0d ? 2 : 1;
    S.cl.r1 = t >= T.r1 ? (t >= T.r1d ? 2 : 1) : 0;
    S.cl.rules = t >= T.rules ? seg(t, T.rules, T.rules + .3) : 0;
    S.cl.checks = T.chk.filter(c => t >= c).length;
    S.cl.prev = t >= T.prev ? seg(t, T.prev, T.prev + .35) : 0;
    S.cl.loop = t >= T.loop - .4;
    S.cl.scroll = SCROLL * eio(seg(t, T.prev, T.prev + .7));
  }
  // Explorer
  S.ex.menu = t >= T.newClick && t < T.mfClick + .3 ? on(T.newClick, T.mfClick + .3, .1) : 0; S.ex.menuHl = t >= T.mfClick - .3;
  S.ex.nf = t >= T.nf; S.ex.renaming = t >= T.nf && t < T.nfEnter; S.ex.nfSel = t >= T.nf;
  S.ex.nfName = t < TY.nf[0] ? 'New folder' : typed(TY.nf, 'SPRITEBRAIN', t) || 'New folder';
  if (t >= T.nfEnter) S.ex.nfName = 'SPRITEBRAIN';
  S.ex.inside = t >= T.in;
  S.ex.rows = t < T.tapos - .1 ? 1 + T.rows.slice(1).filter(x => t >= x).length : t < T.md + .4 ? 5 : 7;
  for (const [t0, key] of T.hop) if (t >= t0 + .3) S.ex.hl = key;
  if (t >= T.tapos) S.ex.hl = 'xmd';
  S.ex.pop = t >= T.md && t < T.md + 1.4 ? 'xmd' : null;
  if (t >= T.dbl - .14) S.ex.hl = 'xsy';
  S.ex.cmd = t >= T.cmd ? seg(t, T.cmd, T.cmd + .2) : 0; S.ex.saved = t >= T.saved;
  // editor
  S.ed.r = t < T.pix ? 0 : t < T.hd ? 1 : t < T.save3 + .1 ? 2 : 3;
  if (t >= T.les0 - .3) { S.ed.lesson = typed(TY.les, LESSON, t); S.ed.lcaret = t < TY.les[TY.les.length - 1] + .3 && Math.floor(t * 2.5) % 2 === 0; }
  S.tb.hotEx = (t > T.g && t < T.dito) || (t > T.pag1 && t < T.bawat);
  S.tb.hotEd = (t > T.dito && t < T.pag) || (t > T.bawat && t < T.kaya1);
  return S;
}

export function hudAt(t) {
  const H = {};
  const sub = SUBS.find(s => t >= s.t0 && t < s.t1);
  if (sub) { const k = Math.min(seg(t, sub.t0, sub.t0 + .12), 1 - seg(t, sub.t1 - .1, sub.t1)); H.cap = { text: sub.text, op: k, y: (1 - k) * 14 }; }
  const CH = [[T.g, T.dito, '01', 'Sprite Brain'], [T.dito, T.pag, '02', 'CLAUDE.md'], [T.pag, T.pag1, '03', 'Binabasa agad'],
    [T.pag1, T.bawat, '04', 'Isang click'], [T.bawat, T.kaya1, '05', 'Bagong lesson'], [T.kaya1, T.push - .1, '∞', 'Pareho ang quality']];
  for (const [a, b, no, nm] of CH) if (t >= a && t < b) H.chap = { no, nm, op: Math.min(seg(t, a, a + .25), 1 - seg(t, Math.min(b, a + 1.6) - .3, Math.min(b, a + 1.6))) };   // flash the label ~1.6 s, then get out of the way
  if (t >= T.toast0 && t < T.toast1) H.toast = { op: Math.min(seg(t, T.toast0, T.toast0 + .25), 1 - seg(t, T.toast1 - .25, T.toast1)), y: (1 - eo(seg(t, T.toast0, T.toast0 + .3))) * 40 };
  return H;
}
export const actors = () => ({ M, CUR });
// 0 = full sprite, 1 = square head (0.6 s morphs, starting on a beat)
export const sqAt = t => !T.sq0 ? 0 : ss(seg(t, T.sq0, T.sq0 + .6)) * (1 - ss(seg(t, T.sq1, T.sq1 + .6)));
