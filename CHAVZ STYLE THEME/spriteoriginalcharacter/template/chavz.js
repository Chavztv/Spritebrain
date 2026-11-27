// Pixel Chavz: the chavz-bighead sprite, pixelated to a 22×31 square-pixel grid (tools/pixelate.py →
// chavz-pixels.json: silhouette, hair, skin shading, jacket), with the face features redrawn crisply so
// they read at reel size: glasses frames, eyes, brows and mouth, plus pixel legs and arms.
const D = await (await fetch('chavz-pixels.json')).json();
export const COLS = D.cols, ROWS = D.rows, PAL = D.palette;
const BASE = D.frames.neutral.map(r => [...r]);
const W = COLS + 6, H = ROWS + 3;            // room for arms (3 cols each side) and legs (3 rows)

// flatten the blurred feature area to clean skin, keeping the edge shading
const SKIN = ['c', 'd', 'b'];
function cleanFace() {
  const g = BASE.map(r => r.slice());
  for (let y = 12; y <= 22; y++) for (let x = 5; x <= 16; x++) {
    const ch = g[y][x]; if (ch === '.') continue;
    if ('ghijlmnop'.includes(ch)) g[y][x] = y < 16 ? 'c' : 'd';
  }
  return g;
}
const CLEAN = cleanFace();

const EYES = {                                    // [col,row] pixels inside each lens (left lens cols 5-8, right 13-16; rows 14-15)
  n: [[7, 14], [7, 15], [14, 14], [14, 15]],
  r: [[8, 14], [8, 15], [15, 14], [15, 15]],
  l: [[6, 14], [6, 15], [13, 14], [13, 15]],
  u: [[7, 14], [14, 14]],
  d: [[7, 15], [14, 15]],
  happy: [[6, 15], [7, 14], [8, 15], [13, 15], [14, 14], [15, 15]],
  wide: [[6, 14], [7, 14], [6, 15], [7, 15], [14, 14], [15, 14], [14, 15], [15, 15]],
  blink: [[6, 15], [7, 15], [8, 15], [13, 15], [14, 15], [15, 15]],
  wink: [[7, 14], [7, 15], [13, 15], [14, 15], [15, 15]],
};
const BROWS = {
  n: [[5, 12], [6, 12], [7, 12], [8, 12], [13, 12], [14, 12], [15, 12], [16, 12]],
  up: [[5, 11], [6, 11], [7, 11], [8, 11], [13, 11], [14, 11], [15, 11], [16, 11]],
  think: [[5, 12], [6, 12], [7, 12], [8, 12], [13, 11], [14, 11], [15, 11], [16, 12]],
  sly: [[5, 12], [6, 12], [7, 11], [8, 11], [13, 11], [14, 11], [15, 12], [16, 12]],
};
const MOUTH = {                                   // dark 'o', teeth 'w', lip shade 'h'
  closed: [[9, 20, 'h'], [10, 20, 'h'], [11, 20, 'h'], [12, 20, 'h']],
  smile: [[8, 19, 'h'], [9, 20, 'h'], [10, 20, 'h'], [11, 20, 'h'], [12, 20, 'h'], [13, 19, 'h']],
  small: [[10, 20, 'o'], [11, 20, 'o'], [10, 21, 'h'], [11, 21, 'h']],
  open: [[9, 20, 'o'], [10, 20, 'w'], [11, 20, 'w'], [12, 20, 'o'], [9, 21, 'o'], [10, 21, 'o'], [11, 21, 'o'], [12, 21, 'o'], [10, 22, 'h'], [11, 22, 'h']],
  wide: [[8, 20, 'o'], [9, 20, 'w'], [10, 20, 'w'], [11, 20, 'w'], [12, 20, 'w'], [13, 20, 'o'], [9, 21, 'o'], [10, 21, 'o'], [11, 21, 'o'], [12, 21, 'o']],
  round: [[10, 20, 'o'], [11, 20, 'o'], [10, 21, 'o'], [11, 21, 'o'], [9, 20, 'h'], [12, 20, 'h'], [9, 21, 'h'], [12, 21, 'h']],
  shh: [[10, 20, 'h'], [11, 20, 'h']],
};
const FRAME = 'n', EYE = 'p', COL = { w: '#F6F1EA', o: '#2A1512', ...PAL };

// grid → [[x, y, colour]] for a pose
export function grid({ eyes = 'n', brows = 'n', mouth = 'closed', legs = 'stand', arms = 'down', finger = false } = {}) {
  const P = new Map(), put = (x, y, c) => P.set(x + ',' + y, c);
  CLEAN.forEach((row, y) => row.forEach((ch, x) => { if (ch !== '.') put(x + 3, y, ch); }));
  // glasses: two rings and a bridge (cols 4-9 and 12-17, rows 13-16)
  for (const [a, b] of [[4, 9], [12, 17]]) for (let x = a; x <= b; x++) for (let y = 13; y <= 16; y++)
    if (x === a || x === b || y === 13 || y === 16) put(x + 3, y, FRAME);
  put(10 + 3, 14, FRAME); put(11 + 3, 14, FRAME);
  for (const [x, y] of BROWS[brows] || BROWS.n) put(x + 3, y, 'l');
  for (const [x, y] of EYES[eyes] || EYES.n) put(x + 3, y, EYE);
  put(10 + 3, 18, 'f'); put(11 + 3, 18, 'f');                       // nose shadow
  for (const [x, y, c] of MOUTH[mouth] || MOUTH.closed) put(x + 3, y, c);
  // legs under the jacket
  const L = { stand: [[8, 2], [9, 2], [16, 2], [17, 2]], walkA: [[8, 2], [9, 1], [16, 2], [17, 1]], walkB: [[8, 1], [9, 2], [16, 1], [17, 2]], tuck: [[8, 1], [9, 1], [16, 1], [17, 1]] }[legs] || [];
  for (const [x, h] of L) for (let y = ROWS; y < ROWS + h; y++) put(x, y, 'n');
  // arms: down (by the jacket), up (cheer), wave (right up), point (right out)
  const arm = (side, kind) => {
    const xs = side < 0 ? [1, 2] : [W - 3, W - 2];
    const rows = { down: [27, 28, 29, 30], up: [20, 21, 22, 23, 24, 25, 26], point: [24, 25] }[kind];
    if (kind === 'point') { for (let x = W - 4; x <= W - 1; x++) for (const y of rows) put(x, y, 'n'); put(W - 1, 23, 'c'); return; }
    for (const x of xs) for (const y of rows) put(x, y, 'n');
    if (kind === 'up') for (const x of xs) put(x, rows[0] - 1, 'c');
  };
  arm(-1, arms === 'up' ? 'up' : 'down');
  arm(1, arms === 'up' || arms === 'wave' ? 'up' : arms === 'point' ? 'point' : 'down');
  if (finger) { put(14, 18, 'c'); put(14, 19, 'c'); put(14, 20, 'c'); put(14, 21, 'c'); }   // finger to lips: "shh"
  return [...P].map(([k, c]) => { const [x, y] = k.split(',').map(Number); return [x, y, COL[c] || c]; });
}

// x,y = point under the feet (world px); px = pixel size; sq>0 squash, <0 stretch
export function sprite({ x, y, px = 6, flip = false, sq = 0, rot = 0, op = 1, shadow = 1, ...pose }) {
  let s = '';
  for (let [c, r, col] of grid(pose)) { if (flip) c = W - 1 - c; s += `<rect x="${c}" y="${r}" width="1.04" height="1.04" fill="${col}"/>`; }
  const sy = 1 - sq, sx = 1 + sq * .7, w = W * px * sx, h = H * px * sy;
  const sh = shadow > 0 ? `<div style="position:absolute;left:${x - 9 * px}px;top:${y - px * .45}px;width:${18 * px}px;height:${px * .9}px;border-radius:50%;background:rgba(0,0,0,${.15 * shadow})"></div>` : '';
  return sh + `<svg class="px" viewBox="0 0 ${W} ${H}" width="${w}" height="${h}" style="left:${x - w / 2}px;top:${y - h}px;opacity:${op};transform:rotate(${rot}rad);transform-origin:50% 60%" shape-rendering="crispEdges">${s}</svg>`;
}
export const SIZE = { W, H };

// mouth shape for a word being spoken at time t (lip sync from whisper word timings)
export function viseme(words, t) {
  for (const w of words) {
    if (t < w.start - .02 || t > w.end + .02) continue;
    const k = (t - w.start) / Math.max(.08, w.end - w.start), txt = w.word.toLowerCase().replace(/[^a-z]/g, '');
    if (!txt) return 'small';
    const ch = txt[Math.min(txt.length - 1, Math.floor(k * txt.length))];
    if ('mbp'.includes(ch)) return 'closed';
    if ('ou'.includes(ch)) return 'round';
    if ('ie'.includes(ch)) return 'wide';
    if (ch === 'a') return 'open';
    return k % .25 < .12 ? 'small' : 'open';
  }
  return null;
}
