// YT-002 "Who Killed the AI Apps of 2026?" — Case Drama style (how-we-make-it/YOUTUBE-HOOK-STYLE.md).
// a = narration phrase where the scene starts (matched in voice/words.json, in order).
// kinds: episode (Case Drama title card) · grave (drawn night graveyard) · board (case board) · title · case · ledger · photo · big
const G = '#FFD23F', R = '#E62D2D', V = '#9A8BF2';
// the victims, in the order they are "buried" on the board
export const VICTIMS = [
  { id: 'sora', name: 'SORA', who: 'OPENAI · VIDEO APP', died: 'MAR 2026', cause: 'COST' },
  { id: 'atlas', name: 'ATLAS', who: 'OPENAI · BROWSER', died: 'AUG 2026', cause: 'FAMILY' },
  { id: 'notion', name: 'NOTION MAIL', who: 'NOTION · EMAIL', died: 'SEP 2026', cause: 'FAMILY' },
  { id: 'relay', name: 'RELAY', who: 'STARTUP · WORKFLOWS', died: 'SEP 2026', cause: 'GIANTS' },
  { id: 'yupp', name: 'YUPP', who: 'STARTUP · AI VOTING', died: 'MAR 2026', cause: 'GIANTS' },
  { id: 'ollie', name: 'OLLIE', who: 'STARTUP · FAMILY HELPER', died: 'NOV 2026', cause: 'GIANTS' },
  { id: 'humane', name: 'AI PIN', who: 'HUMANE · GADGET', died: 'FEB 2025', cause: 'WARNING', old: true },
];
export const SCENES = [
  // ---------------------------------------------------------------- COLD OPEN — flash-forward
  { t: -2.5, kind: 'case', cards: [{ tab: 'NOVEMBER 6, 2026', lines: [{ s: 'OLLIE', big: 120 }, 'Families get a text.', 'The last one Ollie', 'will ever send.'], stamp: 'LAST TEXT' }], pose: 'thinking', pd: 2 },
  { a: 'Eight days later', kind: 'grave', stones: ['sora', 'atlas', 'yupp'], fog: 1, words: [{ s: 'THE AI' }, { s: 'GRAVEYARD', c: G }], sub: 'A RUNNING LIST · UPDATED NOV 14, 2026', noChavz: true },
  { a: 'On that list', kind: 'grave', stones: ['sora', 'atlas', 'yupp'], light: 'all', tags: ['#1 APP', 'OPENAI BROWSER', '$33M STARTUP'], words: [{ s: 'ALL DEAD.' }, { s: 'ALL THIS YEAR.', c: G }], pose: 'surprised' },
  { a: "Here's what nobody tells you", kind: 'big', bg: '#0B0710', words: [{ s: 'ONE WAS KILLED' }, { s: 'BY ITS OWN', size: 150 }, { s: 'FAMILY.', c: R }], pose: 'thinking', pd: 2 },
  { a: 'So who killed them', kind: 'big', bg: '#000000', words: [{ s: 'WHO', size: 260 }, { s: 'KILLED THEM?', c: G, size: 210 }], noChavz: true, stinger: true },
  { a: "I'm Chavz. This is", kind: 'title', label: 'CHAVZ · CASE FILES', lines: ['WHO KILLED THE', 'AI APPS OF 2026?'], pose: 'wave', pd: 1.6 },

  // ---------------------------------------------------------------- EPISODE 1 — THE STAR (Sora)
  { a: 'Our first body', kind: 'episode', ep: 1, name: 'THE STAR', victim: 'SORA' },
  { a: "Sora. OpenAI's video", kind: 'photo', img: 'ai/chats', words: [{ s: 'SORA' }, { s: 'TYPE IT. WATCH IT.', c: G, size: 120 }], sub: 'OPENAI · VIDEO APP · #1 ON THE US APP STORE, OCT 2025', pose: 'present-left' },
  { a: 'It also made people nervous', kind: 'big', bg: '#14060A', words: [{ s: 'DEEPFAKES' }, { s: 'STOP BEING', size: 140 }, { s: 'A THEORY.', c: R }], pose: 'thinking' },
  { a: 'Then, quietly, something changed', kind: 'case', cards: [{ tab: 'START OF 2026 · APPFIGURES', lines: [{ s: 'SORA', big: 120 }, { s: 'New installs: falling', c: R }, { s: 'Spending: falling', c: R }, 'Month after month.'], stamp: 'COOLING' }], pose: 'facepalm' },
  { a: 'And there was a second problem', kind: 'photo', img: 'ai/servers', words: [{ s: 'EVERY CLIP' }, { s: 'BURNS MONEY', c: G }], sub: 'VIDEO = THE MOST EXPENSIVE THING AN AI MAKES' },
  { a: 'On March 24, OpenAI', kind: 'case', cards: [{ tab: 'MARCH 24, 2026', lines: [{ s: 'DISCONTINUED', big: 110 }, 'Sora: app + API', '"trade-offs on products', 'with high compute costs"'], stamp: 'SHUT DOWN' }], pose: 'point-up' },
  { a: 'The research team stayed', kind: 'grave', stones: ['sora'], light: 'sora', words: [{ s: 'THE TEAM STAYED.' , size: 120 }, { s: 'THE APP WENT.', c: G, size: 120 }], sub: 'RESEARCH CONTINUES: WORLD SIMULATION FOR ROBOTS' },
  { a: "So the star didn't die", kind: 'big', words: [{ s: 'EVERY FAN' }, { s: 'COST MONEY.', c: G }], pose: 'shrug' },
  { a: 'Case closed? Not quite', kind: 'big', bg: '#000000', words: [{ s: 'CASE CLOSED?', size: 200 }, { s: 'NOT QUITE.', c: R, size: 200 }], stinger: true, pose: 'point-you' },

  // ---------------------------------------------------------------- EPISODE 2 — THE FAMILY (Atlas, Notion Mail)
  { a: 'October 2025. OpenAI launches', kind: 'episode', ep: 2, name: 'THE FAMILY', victim: 'ATLAS · NOTION MAIL' },
  { a: 'A full web browser with ChatGPT', kind: 'case', cards: [{ tab: 'OCTOBER 2025', lines: [{ s: 'CHATGPT ATLAS', big: 100 }, 'A web browser with', 'ChatGPT inside.', 'Reads, fills, clicks.'] }], pose: 'present-right' },
  { a: 'It looked like the future', kind: 'big', words: [{ s: 'IT LOOKED LIKE' , size: 150 }, { s: 'THE FUTURE.', c: G }], pose: 'surprised', pd: .8 },
  { a: 'Nine months later', kind: 'case', pin: true, cards: [
      { tab: 'JULY 9, 2026', lines: [{ s: 'ANNOUNCED', big: 100 }, 'Atlas will shut down.', '9 months after launch.'] },
      { tab: 'AUGUST 9, 2026', lines: [{ s: 'GONE', big: 120, c: R }, 'Not even', 'one birthday.'] }], pose: 'facepalm' },
  { a: 'No scandal. No rival', kind: 'big', words: [{ s: 'NO SCANDAL.', size: 170 }, { s: 'NO RIVAL.', size: 170 }, { s: 'NO FIGHT.', c: G, size: 170 }], pose: 'arms-crossed' },
  { a: 'OpenAI moved its best ideas', kind: 'case', pin: true, cards: [
      { tab: 'THE OLD CHILD', lines: [{ s: 'ATLAS', big: 120 }, 'separate browser', { s: 'shut down', c: R }] },
      { tab: 'THE NEW CHILD', lines: [{ s: 'ONE CHATGPT APP', big: 72 }, 'browser + agent', 'inside one app'] }], pose: 'explain' },
  { a: 'The goodbye page was blunt', kind: 'case', cards: [{ tab: 'OPENAI HELP PAGE', lines: [{ s: 'SECURITY', big: 110 }, 'Browsers need constant', 'updates. Chats: safe in', 'your account.'] }] },
  { a: 'But your bookmarks', kind: 'big', bg: '#0B0710', words: [{ s: 'YOUR BOOKMARKS?' , size: 170 }, { s: 'LEFT BEHIND.', c: R, size: 200 }], sub: 'REMEMBER THIS. IT COMES BACK.', pose: 'point-up', loop: 'bookmarks' },
  { a: "And OpenAI wasn't the only family", kind: 'case', cards: [{ tab: 'JUNE 2026', lines: [{ s: 'NOTION MAIL', big: 110 }, 'Closes: September 22', 'Money + people →', 'Notion\'s AI agent'], stamp: 'CLOSED' }], pose: 'present-left' },
  { a: 'Emails were safe in Gmail', kind: 'case', pin: true, cards: [
      { tab: 'SAFE', lines: [{ s: 'EMAILS', big: 110 }, 'still in Gmail'] },
      { tab: 'GONE', lines: [{ s: 'DELETED', big: 100, c: R }, 'drafts', 'snippets', 'scheduled emails'] }], pose: 'counting' },
  { a: 'So now we have two killers', kind: 'board', show: ['sora', 'atlas', 'notion'], head: 'KILLERS SO FAR', causes: ['COST', 'FAMILY'], pose: 'counting' },
  { a: 'But the next three graves', kind: 'grave', stones: ['relay', 'yupp', 'ollie'], fog: 1, words: [{ s: 'NO FAMILY' }, { s: 'TO FALL BACK ON.', c: G, size: 120 }], stinger: true },

  // ---------------------------------------------------------------- EPISODE 3 — THE SMALL ONES (Relay, Yupp, Ollie)
  { a: 'Relay was an automation tool', kind: 'episode', ep: 3, name: 'THE SMALL ONES', victim: 'RELAY · YUPP · OLLIE' },
  { a: 'Little AI workflows', kind: 'case', cards: [{ tab: 'RELAY', lines: [{ s: 'AI WORKFLOWS', big: 100 }, 'Email comes in →', 'AI sorts it, sums it up,', 'sends a message.', { s: 'Real paying customers', c: '#7C3AED' }] }], pose: 'present-right' },
  { a: 'On July 16, Relay announced', kind: 'case', pin: true, cards: [
      { tab: 'RELAY · WIND-DOWN', lines: [{ s: 'JULY 16', big: 110 }, 'Free accounts: AUG 15', 'Paid accounts: SEP 14', { s: 'Reason given: none', c: R }] },
      { tab: 'AFTER THE DEADLINE', lines: [{ s: 'DELETED', big: 100, c: R }, 'workspaces', 'saved logins'] }], pose: 'thinking' },
  { a: 'Watch where the people went', kind: 'photo', img: 'ai/leaving', logos: ['google'], words: [{ s: 'THE TEAM →' }, { s: 'GOOGLE CHROME', c: G }], sub: 'RELAY\'S FOUNDER + PART OF THE TEAM', pose: 'surprised' },
  { a: "Then there's Yupp", kind: 'case', cards: [{ tab: 'YUPP', lines: [{ s: 'VOTE ON AI', big: 100 }, 'Compare answers.', 'Pick the best one.', 'Earn credits.'] }], pose: 'present-right' },
  { a: 'It raised thirty-three million', kind: 'photo', img: 'ai/money', words: [{ s: 'RAISED' }, { s: '$33 MILLION', c: G }], sub: 'REMEMBER THIS NUMBER FROM THE START? THIS IS IT.', pose: 'point-up', loopClose: 'thirtythree' },
  { a: 'On March 31, less than a year', kind: 'case', cards: [{ tab: 'MARCH 31, 2026', lines: [{ s: 'SHUT DOWN', big: 110 }, 'Less than a year old.', 'The labs moved on to', 'expert testers + agents.'], stamp: 'NOT NEEDED' }] },
  { a: 'And Ollie. The family assistant', kind: 'photo', img: 'ai/chats', words: [{ s: 'OLLIE' }, { s: 'LIVED IN YOUR TEXTS', c: G, size: 110 }], sub: 'MEAL PLANNER → FAMILY HELPER · NO APP, JUST A NUMBER', pose: 'present-left' },
  { a: 'Three startups. Three different jobs', kind: 'big', words: [{ s: 'NOT OUT OF IDEAS.', size: 150 }, { s: 'OUT OF REASONS', c: G, size: 160 }, { s: 'TO EXIST.', c: G, size: 160 }], pose: 'shrug' },
  { a: 'So far: six apps', kind: 'board', show: ['sora', 'atlas', 'notion', 'relay', 'yupp', 'ollie'], head: '6 APPS · 3 KILLERS?', causes: ['COST', 'FAMILY', 'GIANTS'], pose: 'counting' },
  { a: 'Because if you line these graves up', kind: 'big', bg: '#000000', words: [{ s: 'THE SAME', size: 200 }, { s: 'FINGERPRINT.', c: R, size: 220 }], stinger: true, noChavz: true },

  // ---------------------------------------------------------------- EPISODE 4 — THE FINGERPRINT
  { a: 'Each of these products did one job', kind: 'episode', ep: 4, name: 'THE FINGERPRINT', victim: 'ONE JOB EACH' },
  { a: 'Make a video. Browse for you', kind: 'big', words: [{ s: 'MAKE A VIDEO.', size: 120 }, { s: 'BROWSE.', size: 120 }, { s: 'RUN A WORKFLOW.', size: 120 }, { s: 'RATE AN ANSWER.', size: 120 }, { s: 'PLAN DINNER.', c: G, size: 120 }], pose: 'counting' },
  { a: 'And each job became a button', kind: 'big', words: [{ s: 'ONE JOB' }, { s: '= ONE BUTTON', c: G }], sub: 'INSIDE SOMETHING BIGGER', pose: 'explain' },
  { a: 'Investors have a word', kind: 'case', cards: [{ tab: 'WHAT WAS MISSING', lines: [{ s: 'A MOAT', big: 150 }, 'Something hard', 'to copy.'] }, { tab: 'IN AI', lines: ['Brain: borrowed', 'Screen: easy to copy', { s: 'Giants: more money', c: R }] }], pin: true, pose: 'point-up' },
  { a: 'A lot of companies found out', kind: 'big', words: [{ s: 'A NICE SCREEN', size: 160 }, { s: "ON SOMEONE ELSE'S", size: 130 }, { s: 'BRAIN.', c: G, size: 200 }], pose: 'thinking' },
  { a: 'Now look at Relay again', kind: 'photo', img: 'ai/handshake', logos: ['google', 'characterai'], logoH: 70, words: [{ s: 'SEEN IT' }, { s: 'BEFORE.', c: G }], sub: 'CHARACTER.AI: ~$2.7B DEAL (2024) → BANKRUPT (OCT 2026)', pose: 'point-you' },
  { a: "The big company doesn't always buy", kind: 'case', pin: true, cards: [
      { tab: 'THE CUSTOMERS GET', lines: [{ s: 'A SHUTDOWN', big: 90 }, { s: 'EMAIL', big: 90, c: R }] },
      { tab: 'THE TALENT GETS', lines: [{ s: 'A NEW', big: 90 }, { s: 'BADGE', big: 90 }] }], pose: 'shrug' },
  { a: 'Which brings us to the twist', kind: 'big', bg: '#000000', words: [{ s: 'THE TWIST.', c: G, size: 260 }], stinger: true, noChavz: true },

  // ---------------------------------------------------------------- EPISODE 5 — THE TWIST (Humane, 2025)
  { a: "We've been calling 2026", kind: 'episode', ep: 5, name: 'THE TWIST', victim: '2025' },
  { a: 'It opened a year earlier', kind: 'grave', stones: ['humane'], light: 'humane', old: true, words: [{ s: 'IT OPENED' }, { s: 'IN 2025.', c: G }], sub: 'THE FIRST GRAVE' },
  { a: 'The Humane AI Pin', kind: 'case', cards: [{ tab: 'HUMANE AI PIN', lines: [{ s: '$699', big: 160 }, 'Clipped to your shirt.', 'No screen.', 'Just an AI you talk to.'] }], pose: 'surprised' },
  { a: 'In February 2025, Humane announced', kind: 'case', pin: true, cards: [
      { tab: 'FEBRUARY 28, 2025', lines: [{ s: 'SERVERS OFF', big: 96 }, 'Customer data:', { s: 'deleted', c: R }], stamp: 'DEAD' },
      { tab: 'HP BUYS WHAT IS LEFT', lines: [{ s: '~$116M', big: 120 }, 'the team', 'the patents'] }], pose: 'facepalm' },
  { a: 'The value walked out the door', kind: 'photo', img: 'ai/office', words: [{ s: 'A VERY EXPENSIVE' , size: 120 }, { s: 'PAPERWEIGHT.', c: G }], pose: 'shrug' },
  { a: 'That was the warning', kind: 'big', words: [{ s: 'THE WARNING.' }, { s: 'IGNORED.', c: R }], pose: 'arms-crossed' },
  { a: 'And remember those bookmarks', kind: 'big', bg: '#000000', words: [{ s: 'THE BOOKMARKS.', c: G, size: 200 }], sub: 'REMEMBER?', stinger: true, noChavz: true, loopClose: 'bookmarks' },

  // ---------------------------------------------------------------- EPISODE 6 — YOUR STUFF
  { a: 'Every one of these deaths came', kind: 'episode', ep: 6, name: 'YOUR STUFF', victim: 'WHAT YOU LEFT INSIDE' },
  { a: 'Atlas: export your bookmarks', kind: 'case', cards: [{ tab: 'THE DEADLINES', lines: [{ s: 'WHAT WAS LOST', big: 92 }, 'Atlas: bookmarks', 'Notion: drafts, snippets', 'Relay: workspaces, logins', 'Humane: customer data'], stamp: 'DELETED' }], pose: 'counting' },
  { a: 'Most companies gave a few weeks', kind: 'big', words: [{ s: 'MISSED THE EMAIL?', size: 160 }, { s: 'MISSED THE', size: 170 }, { s: 'WINDOW.', c: R, size: 200 }], pose: 'point-you' },
  { a: "The graveyard doesn't just take apps", kind: 'photo', img: 'ai/chats', words: [{ s: 'IT TAKES' }, { s: 'WHAT YOU LEFT', c: G, size: 130 }, { s: 'INSIDE.', c: G }], pose: 'thinking' },

  // ---------------------------------------------------------------- THE REVEAL
  { a: 'So. Who killed the apps', kind: 'episode', ep: 7, name: 'THE REVEAL', victim: 'WHO KILLED THEM?' },
  { a: "Let's look at the board one last time", kind: 'board', show: ['sora', 'atlas', 'notion', 'relay', 'yupp', 'ollie', 'humane'], head: 'THE BOARD', causes: ['COST', 'FAMILY', 'GIANTS'], pose: 'present-left',
    items: [{ at: 'Sora, the star' }, { at: 'Atlas, the browser' }, { at: 'Notion Mail, the inbox' }, { at: 'Relay, the workflow' }, { at: 'Yupp, the voting booth' }, { at: 'Ollie, the family helper' }, { at: 'And in the corner' },
      { at: 'Cost killed Sora' }, { at: 'Family killed Atlas' }, { at: 'Giants killed Relay' }] },
  { a: 'But look closer', kind: 'board', show: ['sora', 'atlas', 'notion', 'relay', 'yupp', 'ollie', 'humane'], head: 'ONE KILLER. THREE MASKS.', causes: ['COST', 'FAMILY', 'GIANTS'], merge: true, pose: 'point-up' },
  { a: 'Every one of these products depended', kind: 'case', cards: [{ tab: 'THE KILLER', lines: [{ s: 'DEPENDING ON', big: 100 }, { s: "WHAT YOU DON'T OWN", big: 70, c: R }, 'a rented model', 'a platform that copies', 'a parent that changes its mind'], stamp: 'CASE CLOSED' }], pose: 'explain' },
  { a: 'Every question you ask an AI costs', kind: 'photo', img: 'ai/servers', zoomOut: true, words: [{ s: 'EVERY QUESTION' }, { s: 'COSTS MONEY', c: G }], sub: 'MOST APPS GET CHEAPER AS THEY GROW · MANY AI APPS DON\'T', pose: 'explain' },
  { a: 'So the survivors are the ones', kind: 'big', words: [{ s: 'SURVIVORS OWN', size: 150 }, { s: 'SOMETHING', size: 150 }, { s: 'HARD TO COPY.', c: G, size: 170 }], pose: 'point-up' },
  { a: 'The AI boom is real', kind: 'grave', stones: ['sora', 'atlas', 'notion', 'relay', 'yupp', 'ollie'], light: 'all', fog: 1, words: [{ s: 'EVERY BOOM' }, { s: 'HAS A GRAVEYARD.', c: G, size: 130 }] },
  { a: '2026 is the year', kind: 'grave', stones: ['sora', 'atlas', 'notion', 'relay', 'yupp', 'ollie'], light: 'all', fog: 1, words: [{ s: '2026:' }, { s: 'COUNTING', size: 150 }, { s: 'TOMBSTONES.', c: G }], noChavz: true },
  { a: 'Case closed. I\'m Chavz', kind: 'title', label: 'CHAVZ · CASE FILES', lines: ['CASE', 'CLOSED.'], pose: 'wave', pd: 2 },
];
