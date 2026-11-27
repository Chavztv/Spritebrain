// squarehead motion test (40 s, no voice): full sprite (0–9) → body sinks, a square closes around the head →
// square-head explainer hops through 4 scenes (10–29) → square grows back, body rises → full sprite (31–40).
// The last frame equals frame 0, so it loops. Deterministic: window.render(t) draws time t.
const DUR = 40;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, p) => a + (b - a) * p;
const ss = x => x * x * (3 - 2 * x);
const eo = x => 1 - (1 - x) ** 3;
const eio = x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2;
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

// ── the sprite (420×720 small set) and where its head sits
const SPW = 420, SPH = 720, HR = { x: 20, y: 15, s: 360 };        // head square inside the sprite (hair to chin)
const SC = 1.05, FEET_Y = 1560, CX = 540;
const BODY = { x: CX - SPW * SC * (387 / 840), y: FEET_Y - SPH * SC };
const HEAD = { x: BODY.x + HR.x * SC, y: BODY.y + HR.y * SC, s: HR.s * SC };   // head on screen, frame 0
const HC = { x: HEAD.x + HEAD.s / 2, y: HEAD.y + HEAD.s / 2 };
const TOK = 210;                                                   // token size while explaining

// ── timing
const OUT0 = 9.0, OUT1 = 10.6, IN0 = 29.4, IN1 = 31.0;
const SCENES = [
  { a: 10.4, b: 15.0, dark: false, cap: ['Tapos', 'may', 'isang', '[file]:', 'CLAUDE.md'] },
  { a: 15.0, b: 20.0, dark: true, cap: ['Binabasa', 'ni', 'Claude', '[agad]'] },
  { a: 20.0, b: 25.0, dark: false, cap: ['Character,', 'boses,', '[brand]'] },
  { a: 25.0, b: 29.6, dark: false, cap: ['Laging', '[HD]', 'ang', 'upload'] },
];
const STOPS = [   // where the square head lands: [arrive t, centre x, centre y]
  [OUT1, 830, 645], [12.7, 300, 645],
  [15.4, 540, 785], [17.8, 800, 785],
  [20.4, 830, 595], [22.6, 360, 595],
  [25.4, 300, 645], [27.4, 790, 645],
];
const HOP = .5;
const BLINKS = [2.7, 6.1, 12.4, 17.1, 23.3, 27.9, 33.6, 36.9];
const TALK = [[0.8, 8.6], [10.9, 29.0], [31.3, 38.8]];
const MOUTHS = ['small', 'open', 'wide', 'round', 'closed', 'open', 'small', 'wide'];

function mouthAt(t) {
  if (!TALK.some(([a, b]) => t >= a && t < b)) return null;
  const k = Math.floor(t / .11); return MOUTHS[Math.floor(hash(k) * MOUTHS.length)];
}
const blinkAt = t => BLINKS.some(b => t >= b && t < b + .12);
function poseAt(t) {
  if (t >= 3.0 && t < 5.0) return 'point';
  if (t >= 34.0 && t < 36.5) return 'thumbs';
  return 'default';
}

// sprite image stack (body + optional mouth swap) at a top-left, scale k
function sprite(x, y, k, pose, t, extra = '') {
  const img = blinkAt(t) ? 'blink' : 'base', m = mouthAt(t);
  const mo = m && pose !== 'shh' ? `<img src="chavz/swaps/${m}_s.png" style="position:absolute;left:0;top:${65 * k}px;width:${420 * k}px;height:${420 * k}px">` : '';
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${SPW * k}px;height:${SPH * k}px;${extra}"><img src="chavz/${pose}/${img}_s.png" style="position:absolute;left:0;top:0;width:100%;height:100%">${mo}</div>`;
}

// the square head: head cut to a rounded square, cream inside, white border, clay ring, soft shadow
function token(cx, cy, s, t, frameOp = 1, sq = 0) {
  const k = s / HR.s, pad = s * .07, r = s * .22, S = s + pad * 2;
  const sy = 1 - sq, sx = 1 + sq * .6;
  return `<div style="position:absolute;left:${cx - S / 2}px;top:${cy - S / 2}px;width:${S}px;height:${S}px;transform-origin:50% 100%;transform:scale(${sx},${sy})">
    <div style="position:absolute;inset:0;border-radius:${r + pad}px;background:#fff;opacity:${frameOp};box-shadow:0 ${s * .06}px ${s * .14}px rgba(0,0,0,${.22 * frameOp})"></div>
    <div style="position:absolute;inset:${pad * .35}px;border-radius:${r + pad * .7}px;border:${Math.max(3, s * .016)}px solid rgba(217,119,87,${frameOp})"></div>
    <div style="position:absolute;left:${pad}px;top:${pad}px;width:${s}px;height:${s}px;border-radius:${r}px;overflow:hidden;background:rgba(250,236,222,${frameOp})">
      ${sprite(-HR.x * k, -HR.y * k, k, 'default', t)}</div></div>`;
}

// where the square head is between stops (hops with an arc)
function tokenAt(t) {
  let i = 0; while (i + 1 < STOPS.length && t >= STOPS[i + 1][0] - HOP) i++;
  const [ta, xa, ya] = STOPS[i];
  if (i + 1 < STOPS.length && t >= STOPS[i + 1][0] - HOP) {
    const [tb, xb, yb] = STOPS[i + 1], p = seg(t, tb - HOP, tb), e = ss(p);
    return { x: lerp(xa, xb, e), y: lerp(ya, yb, e) - Math.sin(Math.PI * p) * 190, sq: p < .25 ? .12 * (p / .25) : -.08 * Math.sin(Math.PI * p) };
  }
  let sq = 0; for (const [tl] of STOPS) if (t >= tl && t < tl + .25) { const q = seg(t, tl, tl + .25); sq = .22 * (1 - q) * Math.cos(q * 7); }
  return { x: xa, y: ya, sq };
}

function capHTML(words, a, b, t, dark) {
  const n = words.length, step = Math.min(.55, (b - a - 1.2) / n);
  return `<div class="cap ${dark ? 'd' : ''}">` + words.map((w, i) => {
    const on = seg(t, a + .25 + i * step, a + .25 + i * step + .15), hi = w.startsWith('[');
    const txt = hi ? w.slice(1, -1).replace(']', '') : w;
    return `<span class="${hi ? 'hi' : (on > .99 ? 'b' : '')}" style="opacity:${.15 + .85 * on}">${hi || on > .99 ? `<b>${txt}</b>` : txt}</span>`;
  }).join(' ') + '</div>';
}

function sceneHTML(t) {
  let h = '';
  const darkOp = Math.max(...SCENES.map(s => s.dark ? Math.min(seg(t, s.a - .3, s.a), 1 - seg(t, s.b - .3, s.b)) : 0));
  h += `<div class="bg"></div><div class="bg dark" style="opacity:${darkOp}"></div>`;
  // title (frame 0 and the end are identical)
  const tOp = Math.min(1 - seg(t, OUT0, OUT0 + .4), 1) + seg(t, IN1 - .6, IN1);
  h += `<div class="title" style="opacity:${clamp(tOp)}">Bawat reel ko,<br>galing sa iisang <em>utak</em></div>`;
  SCENES.forEach((s, i) => {
    const op = Math.min(seg(t, s.a - .1, s.a + .3), 1 - seg(t, s.b - .25, s.b + .05));
    if (op <= 0) return;
    const rise = (1 - eo(seg(t, s.a - .1, s.a + .4))) * 60;
    let body = '';
    if (i === 0) body = `<div class="card" style="left:110px;top:${750 + rise}px;width:860px"><h3>CLAUDE.md</h3>
      <div class="rule no" style="opacity:${seg(t, 11.6, 11.9)}">✗ Walang pixelated</div><div class="rule yes" style="opacity:${seg(t, 13.4, 13.7)}">✓ Laging HD</div><div class="rule yes" style="opacity:${seg(t, 14.0, 14.3)}">✓ Save sa SPRITEBRAIN</div></div>`;
    if (i === 1) body = `<div class="pill" style="left:170px;top:${880 + rise}px;width:740px;height:150px">📁 SPRITEBRAIN</div>
      <div style="position:absolute;left:170px;top:${1090 + rise}px;width:740px;font:600 44px Mono;color:#9BE38F;opacity:${seg(t, 16.4, 16.7)}">✓ Reading CLAUDE.md</div>
      <div style="position:absolute;left:170px;top:${1160 + rise}px;width:740px;font:600 44px Mono;color:#9BE38F;opacity:${seg(t, 18.6, 18.9)}">✓ Rules loaded</div>`;
    if (i === 2) body = `<div class="card" style="left:110px;top:${700 + rise}px;width:860px">` +
      ['character', 'voice', 'brand', 'projects'].map((n, j) => `<div class="row" style="opacity:${.25 + .75 * seg(t, 20.6 + j * .9, 20.9 + j * .9)}"><span class="fico"></span>${n}</div>`).join('') + '</div>';
    if (i === 3) { const g = eo(seg(t, 25.4, 27.0));
      body = `<div class="card" style="left:110px;top:${750 + rise}px;width:860px;height:640px"><h3>HQ master</h3>
        <div style="position:absolute;left:52px;right:52px;bottom:120px;top:140px">${[.2, .25, .22, .3, .9, 1, .95].map((v, j) => `<div class="bar" style="left:${j * 108}px;height:${v * 100 * (j < 4 ? 1 : g)}%;background:${j < 4 ? '#E0DCD2' : '#2F9E4F'}"></div>`).join('')}</div>
        <div class="lbl" style="position:absolute;left:52px;bottom:46px">480p</div><div class="lbl" style="position:absolute;right:52px;bottom:46px;color:#2F9E4F">12 Mbps</div></div>`; }
    h += `<div style="position:absolute;inset:0;opacity:${op}">${capHTML(s.cap, s.a, s.b, t, s.dark)}${body}</div>`;
  });
  return h;
}

function spriteHTML(t) {
  let h = '';
  // body: present at the start and the end; sinks + fades during the morph-out, rises back during the morph-in
  // the body fades out before it has moved far (no second face under the square), and fades back in only once it
  // has risen almost home (its head is then hidden right behind the square)
  const sinkOut = eio(seg(t, OUT0 + .3, OUT0 + 1.0)), riseIn = 1 - eio(seg(t, IN0 + .6, IN0 + 1.3));
  const away = t < 20 ? sinkOut : riseIn;
  const bodyOp = t < 20 ? 1 - ss(seg(t, OUT0 + .3, OUT0 + .52)) : ss(seg(t, IN0 + 1.08, IN0 + 1.32));
  if (bodyOp > 0) {
    h += `<div style="position:absolute;left:${CX - 150}px;top:${FEET_Y - 14}px;width:300px;height:28px;border-radius:50%;background:rgba(0,0,0,${.14 * bodyOp})"></div>`;
    h += sprite(BODY.x, BODY.y + away * 260, SC, t < 20 ? poseAt(t) : (t < IN1 ? 'default' : poseAt(t)), t, `opacity:${bodyOp}`);
  }
  // the square head
  if (t >= OUT0 && t < IN1) {
    let x, y, s, op, sq = 0;
    if (t < OUT1) {                                     // morph out: frame closes on the head, then flies to stop 1
      op = ss(seg(t, OUT0, OUT0 + .6)); const m = eio(seg(t, OUT0 + .9, OUT1));
      x = lerp(HC.x, STOPS[0][1], m); y = lerp(HC.y, STOPS[0][2], m) - Math.sin(Math.PI * m) * 160; s = lerp(HEAD.s, TOK, m);
    } else if (t < IN0) { const p = tokenAt(t); x = p.x; y = p.y; s = TOK; op = 1; sq = p.sq; }
    else {                                              // morph in: back to the head, grows, body rises, frame opens
      const m = eio(seg(t, IN0, IN0 + .8)), last = STOPS[STOPS.length - 1];
      x = lerp(last[1], HC.x, m); y = lerp(last[2], HC.y, m) - Math.sin(Math.PI * m) * 160; s = lerp(TOK, HEAD.s, m);
      op = 1 - ss(seg(t, IN1 - .55, IN1));
    }
    const headOnly = op;                                 // while the frame fades in/out over the body, the inner head matches the body's head
    h += token(x, y, s, t, op, sq).replace('<div style="position:absolute;left', `<div data-o="${headOnly}" style="position:absolute;left`);
  }
  return h;
}

const sceneEl = document.getElementById('scene'), sprEl = document.getElementById('spr');
function render(t) { sceneEl.innerHTML = sceneHTML(t); sprEl.innerHTML = spriteHTML(t); }
window.DUR = DUR; window.EV = []; window.render = render;
await document.fonts.load('62px Inter'); await document.fonts.load('96px News'); await document.fonts.load('italic 96px News'); await document.fonts.load('44px Mono');
const IMGS = [...['default', 'point', 'thumbs'].flatMap(p => [`chavz/${p}/base_s.png`, `chavz/${p}/blink_s.png`]), ...['closed', 'small', 'open', 'wide', 'round'].map(m => `chavz/swaps/${m}_s.png`)];
await Promise.all(IMGS.map(src => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; })));
render(+(new URLSearchParams(location.search).get('t') || 0));
window.READY = true;
