// The presenter: Teng's approved Chavz sprite (Higgsfield kit + pose kits), real art — not pixelated.
// Placements are the approved chavz-showcase 9:16 values; the clip multiplies onto a cream box below the screens.
import { seg, eio } from '/core/lib.js';
import { T, W, DUR, WORDS } from './film.js';
import { viseme } from './chavz.js';

export const P = {
  hook:   { s: 1.0,  cx: 540, cy: 1060, clip: 'inset(590px 0px 0px 0px)', top: 590, cap: 1500 },
  split:  { s: 0.85, cx: 540, cy: 1300, clip: 'inset(900px 0px 0px 0px)', top: 900, cap: 1560 },
  bubble: { s: 0.45, cx: 538, cy: 1410, clip: 'circle(190px at 540px 1375px)', top: 1185, cap: 1560, full: true },
  pop:    { s: 0.95, cx: 860, cy: 1320, clip: 'inset(900px 0px 0px 0px)', top: 900, cap: 1560, rot: -7 },
  call:   { s: 0.5,  cx: 820, cy: 1040, clip: 'inset(850px 90px 690px 650px round 24px)', top: 850, cap: 1420, full: true },
  giant:  { s: 1.55, cx: 540, cy: 1330, clip: 'inset(790px 0px 0px 0px)', top: 790, cap: 1560 },
};
const POSES = ['default', 'point', 'cheer', 'shh', 'thumbs'];
export const IMAGES = [...POSES.flatMap(p => [`chavz/${p}/base.png`, `chavz/${p}/blink.png`]),
  ...['closed', 'small', 'open', 'wide', 'round'].map(m => `chavz/swaps/${m}.png`), 'chavz/profile.png'];

let SCHED = null;
function schedule() {
  if (SCHED) return SCHED;
  const k = T.k;
  SCHED = [
    [0, T.una, 'hook'], [T.una, T.secret, 'split'], [T.secret, T.lib, 'giant'], [T.lib, T.give, 'pop'],
    [T.give, T.chat, 'bubble'], [T.chat, k[0] - .3, 'call'], [k[0] - .3, T.at, 'split'], [T.at, DUR + 1, 'split'],
  ];
  return SCHED;
}
const POSE_AT = () => [
  [T.una - .05, T.una + 1.7, 'point'], [T.p2 - .05, T.p2 + 1.7, 'point'], [T.p3 - .05, T.p3 + 1.7, 'point'],
  [T.shh - .25, T.lib - .05, 'shh'],
  [T.c1 - .25, T.c1 + 1.6, 'cheer'],
  [T.k[0] - .1, T.k[2] + .9, 'cheer'],
  [T.loop - .2, T.push + .2, 'thumbs'],
];

// presenter state at time t
export function presenterAt(t) {
  const S = schedule();
  let i = S.findIndex(([a, b]) => t >= a && t < b); if (i < 0) i = S.length - 1;
  const [a, , name] = S[i], cur = P[name], prev = i > 0 ? P[S[i - 1][2]] : cur;
  // ease size/position from the previous placement for 0.35 s (the clip itself changes on the cut)
  const k = eio(seg(t, a, a + .35));
  const L = (x, y) => (prev === cur ? y : x + (y - x) * k);
  let s = L(prev.s, cur.s), cx = L(prev.cx, cur.cx), cy = L(prev.cy, cur.cy), rot = L(prev.rot || 0, cur.rot || 0);
  let pose = 'default'; for (const [p0, p1, p] of POSE_AT()) if (t >= p0 && t < p1) pose = p;
  // a pose switch pops slightly
  let pop = 1; for (const [p0] of POSE_AT()) if (t >= p0 && t < p0 + .16) pop = 1.035 - .035 * seg(t, p0, p0 + .16);
  // idle: tiny breathing bob
  const bob = Math.sin(t * 2.1) * 3;
  // exit for the loop push: slide down and out, so the preview (frame 0) fills the screen alone
  const exit = eio(seg(t, T.push, T.push + .8));
  const vis = name === 'hook' || name === 'split' || name === 'giant' || name === 'pop' ? cur.top : 1920;
  // centre of the visible screen area above the presenter (the world camera centres here)
  const top = P[name].full ? 960 : (cur.top + 230) / 2 + 40;
  const topPrev = prev.full ? 960 : (prev.top + 230) / 2 + 40;
  let yc = prev === cur ? top : topPrev + (top - topPrev) * eio(seg(t, a, a + .45));
  yc = yc + (960 - yc) * exit;
  // blink every ~3 s (not during the shh pose: eyes stay open, playful)
  const bl = Math.floor(t / 3.1), bt = t - bl * 3.1 - ((bl * 7) % 10) / 10 * 1.6;
  const blink = bt > 0 && bt < .11;
  // lip sync from the voice's word timings; the shh pose keeps the mouth closed under the finger
  let mouth = pose === 'shh' ? null : viseme(WORDS, t);
  if (mouth === 'smile') mouth = null;
  return { name, clip: cur.clip, s: s * pop, cx, cy: cy + bob + exit * 1100, rot, pose, blink, mouth, cap: cur.cap, yc,
    visBottom: exit > 0 ? 1920 : vis, op: 1 - seg(t, T.push + .5, T.push + .8) };
}
