// State → HTML for the desktop: Claude window, File Explorer, the Lemo-Opuscar gallery, taskbar.
// Every element the mascot or cursor touches carries data-a="<key>" so main.js can measure it live.
export const CW = { x: 80, y: 40, w: 820, h: 1080 };       // Claude window (world px)
export const EX = { x: 1320, y: 160, w: 880, h: 760 };      // File Explorer
export const BR = { x: 2330, y: 150, w: 920, h: 1000 };      // browser with the style gallery
export const MAIN_X = CW.x + 230;                           // left edge of Claude's main pane
export const PREV = { w: 270, h: 480 };                     // render preview, 9:16

export const STYLES = ['Caption News', '1920s Newsreel', 'Live Countdown Split-screen', 'Time-lapse Symphony', 'Visual Investigation', 'Constructivist Montage', 'Sports Telestrator', 'Broadcast News Package',
  'Satellite Briefing', 'Engineering Briefing Board', 'LiDAR Survey', 'Projection on White Model', 'Data Physicalization', 'Exploded Teardown', 'Microscope Story', 'Archive Light Table',
  'Crayon Picture Book', 'Watercolor Brush', 'Chinese Ink Wash', 'Impasto Oil Painting', 'One-line Drawing', 'Whiteboard Explainer', 'Urban Sketch', 'Chalkboard',
  'Shadow Puppetry', 'Ukiyo-e', 'Red Paper-cut', 'Paper-cut Lightbox', 'Risograph Print', 'Halftone Dossier', 'Woodcut Print', 'Copperplate Engraving', 'Silkscreen Travel Poster', 'Printed Long Take',
  'Swiss Motion Graphics', '60s Spy Title Sequence', 'Art Deco', 'Blueprint', 'Stained Glass', 'Pictogram Motion', 'ASCII / CRT Terminal',
  'Data Storytelling', 'Isometric Infographic', 'Dark Tech Keynote', 'Living Screencast', 'Sci-fi Hologram HUD', 'Transit Map', 'Isometric Picture Book', 'Circuit Board',
  '1930s Rubber Hose', '80s Cel Anime', 'Sci-Fi Sitcom Toon', 'Mid-century Cartoon', '16-bit Pixel RPG', 'HD-2D', 'Microgame Frenzy', 'Game Show Flat',
  '1920s Silent Film', 'Liminal Found Footage', 'Brick Toy', 'Paper Pop-up Book', 'Tilt-Shift Miniature', 'Low-poly Island', 'Glass Product Render', 'Memphis Diorama', 'Desktop Flythrough'];
export const PICK = { wc: STYLES.indexOf('Watercolor Brush'), px: STYLES.indexOf('16-bit Pixel RPG'), hud: STYLES.indexOf('Sci-fi Hologram HUD') };
const hue = i => (i * 47 + 12) % 360;
const sw = i => `linear-gradient(135deg,hsl(${hue(i)} 55% 62%),hsl(${(hue(i) + 40) % 360} 50% 38%))`;

const CHAT_INPUT = `<div class="input" style="top:${1080 - 40 - 150}px"><div class="ph">Reply to Claude…</div><div class="bar"><span class="chip set">📁 Chavz Reels</span><span class="send">↑</span></div></div>`;
const ctl = '<span class="ctl"><i>—</i><i>▢</i><i>✕</i></span>';

function claude(S) {
  const top = (y, h) => `top:${y}px` + (h ? `;height:${h}px` : '');
  let m = '';
  if (S.mode === 'empty') {
    m += `<div class="hero" style="opacity:${S.heroOp}"><span data-a="hero">Lahat ng reel ko,<br>gawa ni <em>Claude</em></span></div>`;
    const iy = 470;
    m += `<div class="input" style="${top(iy)}" data-a="input"><div class="ph ${S.typed ? 'typed' : ''}" data-a="caret">${S.typed || 'How can I help you today?'}${S.caret ? '<span class="caret"></span>' : ''}</div>
      <div class="bar"><span class="chip ${S.folder ? 'set' : ''}" data-a="chip">📁 ${S.folder ? 'Chavz Reels' : 'Choose folder'}</span><span class="send" data-a="send">↑</span></div></div>`;
    if (S.dd) m += `<div class="dd" style="left:36px;top:${iy + 128}px;opacity:${S.dd}"><div>Documents</div><div class="${S.ddHl ? 'hl' : ''}" data-a="ddf">📁 Chavz Reels</div><div>Desktop</div></div>`;
    if (S.files) {
      const rows = [['source.mp4', 'r'], ['transcript.txt', 'r'], ['SCRIPT.md', 'r'], ['voice.mp3', 'r']];
      m += `<div class="files" style="${top(640)};opacity:${S.files}"><div class="hd">CHAVZ REELS</div>` +
        rows.map(([n, k], i) => `<div class="frow" data-a="f${i}">📄 ${n}${S.read > i ? `<span class="tag r">READ</span>` : ''}</div>`).join('') +
        (S.wrote ? `<div class="frow new" data-a="f4">🎬 reel-001.mp4<span class="tag w">WRITE</span></div>` : '') + `</div>`;
    }
  } else {
    m += `<div class="bub" style="top:100px" data-a="bub">Gawan mo ako ng reel mula dito: <code>facebook.com/share/r/19rcBAjyu4</code></div>`;
    const row = (y, key, on, done, label) => on ? `<div class="tool" style="top:${y}px" data-a="${key}">${done ? '✓' : '<span class="spin"></span>'} ${label}</div>` : '';
    m += row(330, 'r0', S.r0, S.r0 > 1, 'Reading <code>transcript.txt</code> — <b>229 words</b>');
    m += row(368, 'r1', S.r1, S.r1 > 1, 'Writing <code>SCRIPT.md</code> — <b>sariling bersyon</b>');
    if (S.style) m += `<div class="card ${S.style > 1 ? 'picked' : ''}" style="top:414px;opacity:${Math.min(1, S.style)}" data-a="style"><div class="sw"></div><div><div class="t1">Living Screencast</div><div class="t2">Style picked from the script</div></div></div>`;
    ['Voice', 'Animation', 'Captions'].forEach((n, i) => {
      if (S.tasks > i) m += `<div class="task ${S.done > i ? 'done' : ''}" style="top:${516 + i * 56}px" data-a="k${i}">${['🎙️', '🎞️', '💬'][i]} ${n}<span class="st">${S.done > i ? '✓ Done' : 'Working…'}</span></div>`;
    });
    if (S.prev) {
      const px = (CW.w - 230 - PREV.w) / 2, py = 730;
      m += `<div class="pvl" style="left:${px}px;top:${py - 30}px;opacity:${S.prev}">🎬 reel-001.mp4 ${S.loop ? '<span class="badge" data-a="loop">∞ loop</span>' : ''}</div>`;
      m += `<div class="prev" style="left:${px}px;top:${py}px;width:${PREV.w}px;height:${PREV.h}px;opacity:${S.prev}" data-a="prev"><img src="frame0.jpg"></div>`;
    }

  }
  return `<div class="win" style="left:${CW.x}px;top:${CW.y}px;width:${CW.w}px;height:${CW.h}px" data-a="cw">
    <div class="tbar"><span class="logo">C</span>Claude${ctl}</div>
    <div class="side"><div class="newbtn"><span class="plus">+</span>New chat</div><div class="sect">Recents</div>
      <div class="sess on">Chavz reel 001</div><div class="sess">Taglish script ideas</div><div class="sess">TOBY voice setup</div><div class="sess">FB page plan</div>
      <div class="me"><span class="av">T</span>Teng</div></div>
    <div class="main"><div style="position:absolute;inset:0;transform:translateY(${-(S.scroll || 0)}px)">${m}</div>${S.mode === "chat" && !S.prev ? CHAT_INPUT : ""}</div></div>`;
}

function explorer(S) {
  const rows = ['Downloads', 'Music', 'Pictures', 'Videos'];
  let list = rows.map(n => `<div class="row"><span class="fico"></span>${n}</div>`).join('');
  if (S.nf) list += `<div class="row ${S.nfSel ? 'sel' : ''}"><span class="fico"></span><span data-a="nf" class="${S.renaming ? 'ren' : ''}">${S.nfName}${S.renaming ? '<span class="caret"></span>' : ''}</span></div>`;
  const menu = S.menu ? `<div class="dd" style="left:14px;top:96px;width:200px;opacity:${S.menu}"><div class="${S.menuHl ? 'hl' : ''}" data-a="mf">📁 Folder</div><div>Shortcut</div><div>Text Document</div></div>` : '';
  return `<div class="win ex" style="left:${EX.x}px;top:${EX.y}px;width:${EX.w}px;height:${EX.h}px">
    <div class="tbar">📁 Documents${ctl}</div>
    <div class="tools"><span class="b ${S.menu ? 'hot' : ''}" data-a="new">⊕ New ▾</span><span class="b">✂</span><span class="b">⧉</span><span class="b">🗑</span><span class="b">↑↓ Sort</span></div>
    <div class="addr">This PC › Documents</div>${list}${menu}</div>`;
}

function gallery(S) {
  const tiles = STYLES.map((n, i) => `<div class="tile ${S.on === i ? 'on' : ''}" style="background:${sw(i)}" ${Object.values(PICK).includes(i) ? `data-a="g${i}"` : ''}><span>${n}</span></div>`).join('');
  return `<div class="win br" style="left:${BR.x}px;top:${BR.y}px;width:${BR.w}px;height:${BR.h}px">
    <div class="tabs"><span class="tab">Lemo-Opuscar · styles</span></div><div class="url"><span>lemomo-ai.github.io/lemo-opuscar</span></div>
    <div class="gh"><span class="n">Lemo-Opuscar</span><span class="c" data-a="count">${S.count} styles</span></div>
    <div class="grid">${tiles}</div></div>`;
}

function taskbar(S) {
  return `<div class="task-b"><span class="tb">⊞</span><span class="tb">🔍</span><span class="tb ${S.hotEx ? 'hot' : ''}" data-a="tbEx">📁</span>
    <span class="tb" data-a="tbBr">🌐${S.xBr ? '' : ''}</span><span class="tb hot" data-a="tbCl"><span class="logo" style="width:28px;height:28px;font-size:18px;border-radius:7px">C</span><span class="ul"></span></span></div>`;
}

export function world(S) {
  return `<div id="wall"></div>${explorer(S.ex)}${gallery(S.gal)}${claude(S.cl)}${taskbar(S.tb)}`;
}
