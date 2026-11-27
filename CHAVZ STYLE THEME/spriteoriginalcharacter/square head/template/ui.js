// chavzloop 002 "Iisang utak" — state → HTML for the desktop: Claude window, File Explorer (SPRITEBRAIN),
// the CLAUDE.md editor, a small sync window, taskbar. Every element the sprite or cursor touches carries
// data-a="<key>" so main.js can measure it live. Geometry of the Claude window = 001 (the loop ending depends on it).
export const CW = { x: 80, y: 40, w: 820, h: 1080 };       // Claude window (world px)
export const EX = { x: 1320, y: 160, w: 880, h: 760 };      // File Explorer
export const BR = { x: 2330, y: 150, w: 920, h: 1000 };     // CLAUDE.md editor (same spot as 001's browser)
export const MAIN_X = CW.x + 230;                           // left edge of Claude's main pane
export const PREV = { w: 270, h: 480 };                     // render preview, 9:16
export const PICK = {};

const ctl = '<span class="ctl"><i>—</i><i>▢</i><i>✕</i></span>';
const CHAT_INPUT = `<div class="input" style="top:${1080 - 40 - 150}px"><div class="ph">Reply to Claude…</div><div class="bar"><span class="chip set">📁 SPRITEBRAIN</span><span class="send">↑</span></div></div>`;

function claude(S) {
  const top = (y, h) => `top:${y}px` + (h ? `;height:${h}px` : '');
  let m = '';
  if (S.mode === 'empty') {
    m += `<div class="hero"><span data-a="hero">Bawat reel ko,<br>galing sa iisang <em>utak</em></span></div>`;
    const iy = 470;
    m += `<div class="input" style="${top(iy)}" data-a="input"><div class="ph">How can I help you today?</div>
      <div class="bar"><span class="chip ${S.folder ? 'set' : ''}" data-a="chip">📁 ${S.folder ? 'SPRITEBRAIN' : 'Choose folder'}</span><span class="send" data-a="send">↑</span></div></div>`;
    if (S.dd) m += `<div class="dd" style="left:36px;top:${iy + 128}px;opacity:${S.dd}"><div>Documents</div><div class="${S.ddHl ? 'hl' : ''}" data-a="ddf">📁 SPRITEBRAIN</div><div>Desktop</div></div>`;
  } else {
    const row = (y, key, on, done, label) => on ? `<div class="tool" style="top:${y}px" data-a="${key}">${done ? '✓' : '<span class="spin"></span>'} ${label}</div>` : '';
    m += `<div class="tool" style="top:96px;color:var(--faint)">📁 SPRITEBRAIN · new session</div>`;
    m += row(150, 'r0', S.r0, S.r0 > 1, 'Reading <code>CLAUDE.md</code> — <b>rules</b>');
    m += row(188, 'r1', S.r1, S.r1 > 1, 'Reading <code>SPRITEBRAIN.md</code> — <b>character, voice, brand</b>');
    if (S.rules) m += `<div class="card picked" style="top:240px;opacity:${Math.min(1, S.rules)}" data-a="rules"><div class="sw"></div><div><div class="t1">Rules loaded</div><div class="t2">Hindi na kailangang ulitin</div></div></div>`;
    ['Real sprite, hindi pixelated', 'HD upload', 'Save sa SPRITEBRAIN'].forEach((n, i) => {
      if (S.checks > i) m += `<div class="task done" style="top:${336 + i * 56}px" data-a="k${i}">✓ ${n}<span class="st">OK</span></div>`;
    });
    if (S.prev) {
      const px = (CW.w - 230 - PREV.w) / 2, py = 730;
      m += `<div class="pvl" style="left:${px}px;top:${py - 30}px;opacity:${S.prev}">🎬 chavzloop-002.mp4 ${S.loop ? '<span class="badge" data-a="loop">∞ loop</span>' : ''}</div>`;
      m += `<div class="prev" style="left:${px}px;top:${py}px;width:${PREV.w}px;height:${PREV.h}px;opacity:${S.prev}" data-a="prev"><img src="frame0.jpg"></div>`;
    }
  }
  return `<div class="win" style="left:${CW.x}px;top:${CW.y}px;width:${CW.w}px;height:${CW.h}px" data-a="cw">
    <div class="tbar"><span class="logo">C</span>Claude${ctl}</div>
    <div class="side"><div class="newbtn"><span class="plus">+</span>New chat</div><div class="sect">Recents</div>
      <div class="sess ${S.s2 ? 'on' : ''}" data-a="s2">Chavz reel 002 · Part 2</div><div class="sess ${S.s1 ? 'on' : ''}" data-a="s1">Chavz reel 001 · Part 1</div><div class="sess">Taglish script ideas</div><div class="sess">FB page plan</div>
      <div class="me"><span class="av">T</span>Teng</div></div>
    <div class="main"><div style="position:absolute;inset:0;transform:translateY(${-(S.scroll || 0)}px)">${m}</div>${S.mode === 'chat' && !S.prev ? CHAT_INPUT : ''}</div></div>`;
}

const ICON = { dir: '<span class="fico"></span>', md: '<span class="doc">MD</span>', cmd: '<span class="doc cmd">▶</span>' };
function explorer(S) {
  let list = '';
  if (!S.inside) {
    list = ['Downloads', 'Music', 'Pictures', 'Videos'].map(n => `<div class="row">${ICON.dir}<span ${n === 'Videos' ? 'data-a="xv"' : ''}>${n}</span></div>`).join('');
    if (S.nf) list += `<div class="row ${S.nfSel ? 'sel' : ''}">${ICON.dir}<span data-a="nf" class="${S.renaming ? 'ren' : ''}">${S.nfName}${S.renaming ? '<span class="caret"></span>' : ''}</span></div>`;
  } else {
    const rows = [['dir', 'character', 'x0'], ['dir', 'voice', 'x1'], ['dir', 'brand', 'x2'], ['dir', 'projects', 'x3'], ['md', 'CLAUDE.md', 'xmd'], ['md', 'SPRITEBRAIN.md', 'xsb'], ['cmd', 'sync.cmd', 'xsy']];
    list = rows.map(([ic, n, key], i) => i < S.rows ? `<div class="row ${S.hl === key ? 'sel' : ''} ${S.pop === key ? 'pop' : ''}">${ICON[ic]}<span data-a="${key}">${n}</span></div>` : '').join('');
  }
  const menu = S.menu ? `<div class="dd" style="left:14px;top:96px;width:200px;opacity:${S.menu}"><div class="${S.menuHl ? 'hl' : ''}" data-a="mf">📁 Folder</div><div>Shortcut</div><div>Text Document</div></div>` : '';
  const cmdw = S.cmd ? `<div class="cmdw" style="opacity:${S.cmd}" data-a="cmd"><div class="ct">▶ sync.cmd</div><div class="cl">== character ==</div><div class="cl">== skills ==</div><div class="cl">== loop reels ==</div>${S.saved ? '<div class="cl ok" data-a="saved">Saved snapshot.</div>' : '<div class="cl">…</div>'}</div>` : '';
  return `<div class="win ex" style="left:${EX.x}px;top:${EX.y}px;width:${EX.w}px;height:${EX.h}px">
    <div class="tbar">📁 ${S.inside ? 'SPRITEBRAIN' : 'Documents'}${ctl}</div>
    <div class="tools"><span class="b ${S.menu ? 'hot' : ''}" data-a="new">⊕ New ▾</span><span class="b">✂</span><span class="b">⧉</span><span class="b">🗑</span><span class="b">↑↓ Sort</span></div>
    <div class="addr">This PC › ${S.inside ? 'I: › SPRITEBRAIN' : 'Documents'}</div>${list}${menu}${cmdw}</div>`;
}

function editor(S) {
  const L = [];
  L.push(`<div class="el h">CLAUDE.md</div>`);
  L.push(`<div class="el">Basahin ang <b>SPRITEBRAIN.md</b>.</div>`);
  L.push(`<div class="el h2"><span data-a="rh">## Rules</span></div>`);
  if (S.r > 0) L.push(`<div class="el rule no" data-a="rl0">✗ Walang pixelated na character</div>`);
  if (S.r > 1) L.push(`<div class="el rule yes" data-a="rl1">✓ Laging HD ang upload</div>`);
  if (S.r > 2) L.push(`<div class="el rule yes" data-a="rl2">✓ Save lahat sa SPRITEBRAIN</div>`);
  L.push(`<div class="el h2"><span data-a="clh">## Change log</span></div>`);
  L.push(`<div class="el log">- 001: HQ master, hindi na 480p</div>`);
  L.push(`<div class="el log">- 001: boses pantay sa dulo ng loop</div>`);
  if (S.lesson !== undefined) L.push(`<div class="el log new" data-a="cl0">${S.lesson}${S.lcaret ? '<span class="caret"></span>' : ''}</div>`);
  return `<div class="win ed" style="left:${BR.x}px;top:${BR.y}px;width:${BR.w}px;height:${BR.h}px">
    <div class="tbar"><span class="doc" style="width:22px;height:22px;font-size:9px">MD</span>CLAUDE.md — SPRITEBRAIN${ctl}</div>
    <div class="ebody" data-a="ed">${L.join('')}</div></div>`;
}

function taskbar(S) {
  return `<div class="task-b"><span class="tb">⊞</span><span class="tb">🔍</span><span class="tb ${S.hotEx ? 'hot' : ''}" data-a="tbEx">📁</span>
    <span class="tb ${S.hotEd ? 'hot' : ''}" data-a="tbEd">📝</span><span class="tb hot" data-a="tbCl"><span class="logo" style="width:28px;height:28px;font-size:18px;border-radius:7px">C</span><span class="ul"></span></span></div>`;
}

export function world(S) {
  return `<div id="wall"></div>${explorer(S.ex)}${editor(S.ed)}${claude(S.cl)}${taskbar(S.tb)}`;
}
