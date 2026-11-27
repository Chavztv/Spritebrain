// YT-001 scene list. a = the narration phrase where the scene starts (matched in voice/words.json, in order).
// kinds: title (C Night Desk) · case (A Case File) · ledger / score (B Ledger) · photo (AI image / illustration) · big (punch words) · noam
const G = '#FFD23F', R = '#E62D2D', V = '#9A8BF2';
export const SCENES = [
  // ---------------------------------------------------------------- COLD OPEN
  { t: 0, kind: 'photo', img: 'ai/money', logos: ['google'], words: [{ s: 'PAID' }, { s: '$2.7 BILLION', c: G }], sub: 'AUGUST 2024', pose: 'surprised', pd: 2 },
  { a: 'In October 2026, that company', kind: 'photo', img: 'ai/courthouse', words: [{ s: 'BANKRUPT', c: R, size: 220 }], sub: 'OCTOBER 2026 · CHAPTER 11', pose: 'facepalm' },
  { a: 'And the best offer', kind: 'ledger', head: 'SAME COMPANY. TWO YEARS APART.', bars: [{ v: 2700, label: '$2.7B', cap: 'GOOGLE, 2024' }, { v: 20, label: '$20M', cap: 'DISNEY BID, 2026', c: R }],
    note: [{ s: 'NOT THE COMPANY.' }, { s: 'NOT THE APP.' }, { s: 'A LICENSE.', c: '#7C3AED' }], pose: 'shrug' },
  { a: 'So where did', kind: 'big', words: [{ s: 'WHERE DID' }, { s: '$2.7 BILLION', c: G }, { s: 'GO?' }], pose: 'thinking', pd: 2 },
  { a: "Here's the strange part", kind: 'case', cards: [{ tab: 'FILE 00', lines: [{ s: 'NOBODY STOLE IT.', big: 110 }, 'Every step was legal.', 'That is why it matters.'], stamp: 'LEGAL' }], pose: 'point-up' },
  { a: "I'm Chavz. Let's open", kind: 'title', label: 'CHAVZ · CASE FILES', lines: ['CASE FILE:', 'CHARACTER.AI'], logos: ['characterai'], pose: 'wave', pd: 1.6 },

  // ---------------------------------------------------------------- 1 · the man who wrote the future
  { a: 'To understand Character.AI', kind: 'title', ch: 1, lines: ['THE MAN WHO', 'WROTE THE FUTURE'] },
  { a: 'In 2017, Noam', kind: 'noam', img: 'ai/leaving', photo: 'noam-talk.jpg', crop: [411, 0, 878, 1080], words: [{ s: 'NOAM' }, { s: 'SHAZEER', c: G }],
    sub: 'CO-WROTE THE TRANSFORMER PAPER, 2017', pose: 'present-left' },
  { a: 'It introduced the Transformer', kind: 'big', words: [{ s: 'THE "T"' }, { s: 'IN CHATGPT', c: G }], sub: 'T = TRANSFORMER', pose: 'point-up' },
  { a: 'A few years later', kind: 'case', pin: true, cards: [
      { tab: 'GOOGLE · INSIDE', lines: [{ s: 'A CHATBOT', big: 96 }, 'later known as LaMDA', 'It could hold a real', 'conversation.'] },
      { tab: 'THE TEAM', lines: ['Noam Shazeer', 'Daniel De Freitas', { s: 'Ready to launch?', c: '#7C3AED' }] }], pose: 'explain' },
  { a: 'Google said no', kind: 'big', bg: '#1A0606', words: [{ s: 'GOOGLE:', size: 170 }, { s: 'NO.', c: R, size: 300 }], sub: 'TOO RISKY. NOT READY.', pose: 'arms-crossed' },
  { a: 'So in 2021, they left', kind: 'photo', img: 'illus/noam-leaving', dark: .15, words: [{ s: 'THEY LEFT' }, { s: '2021', c: G }], sub: 'AND STARTED CHARACTER.AI' },

  // ---------------------------------------------------------------- 2 · the app people couldn't put down
  { a: 'The idea was simple', kind: 'title', ch: 2, lines: ["THE APP PEOPLE", "COULDN'T PUT DOWN"] },
  { a: 'You could talk to a fake Napoleon', kind: 'photo', img: 'ai/characters', words: [{ s: 'MILLIONS OF' }, { s: 'CHARACTERS', c: G }], sub: 'OPEN TO THE PUBLIC: SEPT 2022', pose: 'present-right' },
  { a: 'And people loved it', kind: 'photo', img: 'ai/characters', zoomOut: true, fx: .35, words: [{ s: 'NOT A TOOL.' }, { s: 'COMPANY.', c: G }], pose: 'heart', pd: 1 },
  { a: 'By 2025, about twenty million', kind: 'ledger', head: 'CHARACTER.AI IN 2025', bars: [{ v: 20, label: '20M', cap: 'USERS A MONTH' }, { v: 13.3, label: '80 MIN', cap: 'A DAY, AVERAGE', c: '#7C3AED' }],
    note: [{ s: 'ABOUT 20 MILLION' }, { s: 'PEOPLE', c: '#7C3AED' }, { s: 'EVERY MONTH' }], pose: 'counting' },
  { a: 'Investors had noticed early', kind: 'case', cards: [{ tab: 'MARCH 2023', logo: 'a16z', lines: [{ s: '$150M ROUND', big: 100 }, 'Valuation: $1 BILLION', 'Company age: ~2 years'], stamp: 'ALMOST NO REVENUE' }], pose: 'surprised' },

  // ---------------------------------------------------------------- 3 · the deal that wasn't a purchase
  { a: "Here's the problem with building AI", kind: 'title', ch: 3, lines: ['THE DEAL THAT', "WASN'T A PURCHASE"] },
  { a: 'Every message costs computing power', kind: 'photo', img: 'ai/servers', words: [{ s: 'EVERY MESSAGE' }, { s: 'COSTS MONEY', c: G }], sub: 'MILLIONS OF USERS × HOURS A DAY' },
  { a: 'To keep up with OpenAI', kind: 'big', img: 'ai/servers', words: [{ s: 'NEEDED:' }, { s: 'BILLIONS MORE', c: G }], sub: 'AND IN 2024, MONEY WAS HARD TO FIND', pose: 'shrug' },
  { a: 'Then Google came back', kind: 'photo', img: 'ai/handshake', logos: ['google'], words: [{ s: 'GOOGLE' }, { s: 'CAME BACK', c: G }], pose: 'surprised' },
  { a: 'In August 2024, Google signed', kind: 'case', cards: [{ tab: 'AUGUST 2024', logo: 'google', lines: [{ s: '~$2.7B', big: 170 }, 'reported deal value'], stamp: 'NOT A PURCHASE' }], pose: 'point-up' },
  { a: 'Google got two things', kind: 'case', pin: true, cards: [
      { tab: 'WHAT GOOGLE GOT', lines: ['1. A license', '   (non-exclusive)', '2. Noam, Daniel', '   + researchers'] },
      { tab: 'WHAT GOOGLE DID NOT GET', lines: [{ s: 'THE COMPANY', big: 90, c: R }] }], pose: 'counting' },
  { a: 'Investors got paid out', kind: 'photo', img: 'ai/leaving', words: [{ s: 'THE FOUNDERS' }, { s: 'WENT HOME', c: G }], sub: 'THE LAWYER BECAME INTERIM CEO', pose: 'wave' },
  { a: 'This kind of deal has a nickname', kind: 'photo', img: 'ai/handshake', logos: ['google', 'microsoft', 'amazon'], logoH: 60, words: [{ s: '"REVERSE' }, { s: 'ACQUI-HIRE"', c: G }],
    sub: 'MICROSOFT → INFLECTION · AMAZON → ADEPT', pose: 'point-up' },
  { a: 'Hire the talent', kind: 'big', words: [{ s: 'HIRE THE TEAM.', size: 150 }, { s: 'LICENSE THE TECH.', size: 150 }, { s: 'SKIP THE PURCHASE.', c: R, size: 150 }] },
  { a: 'Totally legal', kind: 'big', bg: '#0E081E', words: [{ s: 'TOTALLY' }, { s: 'LEGAL.', c: G }], sub: 'AND VERY EFFICIENT', pose: 'shrug' },

  // ---------------------------------------------------------------- 4 · a company without its brain
  { a: 'After the deal', kind: 'title', ch: 4, lines: ['A COMPANY', 'WITHOUT ITS BRAIN'] },
  { a: 'It stopped trying', kind: 'case', cards: [{ tab: 'AFTER THE DEAL', lines: [{ s: 'NO MORE OWN', big: 92 }, { s: 'TOP MODELS', big: 92 }, 'Uses other companies’', 'models. Focus: the app.'], stamp: 'RENTING' }], pose: 'thinking' },
  { a: 'Think of a restaurant', kind: 'photo', img: 'ai/kitchen', words: [{ s: 'NO CHEF.' }, { s: 'FROZEN MEALS.', c: G }], sub: 'ANYONE CAN BUY THE SAME ONES', pose: 'explain' },
  { a: 'In June 2025', kind: 'case', cards: [{ tab: 'JUNE 2025', lines: [{ s: 'NEW CEO', big: 120 }, 'Karandeep Anand', 'ex-VP at Meta', 'Job: make it a business'] }] },
  { a: 'Meanwhile, the costs', kind: 'photo', img: 'ai/servers', zoomOut: true, words: [{ s: 'THE BILLS' }, { s: 'KEPT COMING', c: G }], pose: 'facepalm' },

  // ---------------------------------------------------------------- 5 · the problem nobody could fix
  { a: 'When people spend hours', kind: 'title', ch: 5, lines: ['THE PROBLEM', 'NOBODY COULD FIX'] },
  { a: 'Starting in 2024, families', kind: 'photo', img: 'ai/gavel', words: [{ s: 'LAWSUITS', c: R, size: 230 }], sub: 'FAMILIES SAID THE APP HARMED TEENS', pose: 'thinking' },
  { a: 'Regulators started asking', kind: 'case', cards: [{ tab: 'FEDERAL TRADE COMMISSION', lines: [{ s: 'FTC INQUIRY', big: 110 }, 'How do AI chatbots', 'affect kids?', 'Character.AI: on the list'] }] },
  { a: 'In late 2025', kind: 'case', cards: [{ tab: 'NOV 2025', lines: [{ s: 'UNDER 18:', big: 110 }, 'no more open-ended chats'] }, { tab: 'JAN 2026', lines: [{ s: 'SETTLED', big: 110 }, 'Character.AI + Google', 'lawsuits by families'] }] },
  { a: "I'm not going to go into", kind: 'big', words: [{ s: 'THE BUSINESS SIDE:' , size: 120 }, { s: 'LAWSUITS COST MONEY', c: G, size: 140 }], sub: 'STRUGGLING? CALL OR TEXT 988 (US)', pose: 'explain' },
  { a: 'And the company’s own bankruptcy filing', kind: 'case', cards: [{ tab: 'COURT FILING · OCT 2026', lines: [{ s: 'WHY IT RAN', big: 90 }, { s: 'OUT OF MONEY', big: 90 }, '1. Operating costs', '2. Lawsuits + investigations'] }] },

  // ---------------------------------------------------------------- 6 · the $20 million ending
  { a: 'Then Disney showed up', kind: 'title', ch: 6, lines: ['THE $20 MILLION', 'ENDING'], logos: ['disney'] },
  { a: 'Which is funny', kind: 'case', cards: [{ tab: '2025', logo: 'disney', lines: [{ s: 'CEASE &', big: 100 }, { s: 'DESIST', big: 100 }, 'over chatbots of', 'Disney characters'] }], pose: 'laugh', pd: .1 },
  { a: 'In September 2026, Disney hired', kind: 'case', pin: true, cards: [
      { tab: 'SEPT 2026', logo: 'disney', lines: [{ s: 'NEW CTO', big: 100 }, 'Karandeep Anand', '(Character.AI’s CEO)'] },
      { tab: 'OCT 2026', lines: [{ s: 'JOB OFFERS', big: 90 }, 'to most of the', 'remaining staff'] }], pose: 'surprised' },
  { a: 'On October 12, 2026', kind: 'photo', img: 'ai/courthouse', words: [{ s: 'CHAPTER 11', c: G }], sub: 'DELAWARE · OCT 12, 2026 · $50–100M ASSETS / DEBTS' },
  { a: 'The opening bid', kind: 'photo', img: 'ai/courthouse', zoomOut: true, logos: ['disney'], words: [{ s: 'BID' }, { s: '$20 MILLION', c: G }], sub: '"STALKING HORSE" = THE OPENING BID', pose: 'shrug' },
  { a: 'Not the whole company', kind: 'case', pin: true, cards: [
      { tab: 'NOT INCLUDED', lines: [{ s: '✕ the app', c: R }, { s: '✕ the brand', c: R }, { s: '✕ the user data', c: R }, { s: '✕ the AI models', c: R }] },
      { tab: 'WHAT DISNEY GETS', lines: ['✓ code: training,', '  safety, serving', '✓ 9 patents', '(license, not ownership)'] }], pose: 'counting' },
  { a: 'Then the states stepped in', kind: 'big', words: [{ s: '39 STATES', c: G }, { s: '+ DC' }], sub: 'PROTECT KIDS AND PRIVATE CHATS', pose: 'arms-crossed' },
  { a: 'In November, they asked', kind: 'case', cards: [{ tab: 'NOVEMBER 2026', lines: [{ s: 'REJECT THE', big: 100 }, { s: 'DISNEY DEAL', big: 100 }, 'States: the bidding rules', 'are tilted toward Disney'] }] },
  { a: "Because here's a question", kind: 'photo', img: 'ai/chats', words: [{ s: 'WHO GETS' }, { s: 'YOUR CHATS?', c: G }], sub: 'THE SALE IS STILL OPEN', pose: 'thinking', pd: 2 },

  // ---------------------------------------------------------------- 7 · who actually won?
  { a: "So let's count", kind: 'title', ch: 7, lines: ['WHO', 'ACTUALLY WON?'] },
  { a: 'The founders got a huge deal', kind: 'score', head: 'THE SCORE', items: [{ at: 'Google got the technology' }, { at: 'Disney may get a license' }, { at: 'And Character.AI, the company' }],
    rows: [{ who: 'INVESTORS', what: 'paid out in 2024' }, { who: 'FOUNDERS', what: 'big deal, back to Google' },
      { who: 'GOOGLE', what: 'the tech + the people', at: 'Google got the technology' }, { who: 'DISNEY', what: 'license + team, cheap', at: 'Disney may get a license' },
      { who: 'CHARACTER.AI', what: 'left holding the bill', lose: true, at: 'And Character.AI, the company' }], pose: 'counting' },
  { a: 'And in June 2026, Noam left Google again', kind: 'photo', img: 'illus/noam-desk', dark: .2, words: [{ s: 'NOAM →' }, { s: 'OPENAI', c: G }], sub: 'JUNE 2026', pose: 'surprised' },
  { a: 'Google got the technology', kind: 'score', head: 'THE SCORE', items: [{ at: 'Disney may get a license' }, { at: 'And Character.AI, the company' }],
    rows: [{ who: 'INVESTORS', what: 'paid out in 2024' }, { who: 'FOUNDERS', what: 'big deal, back to Google' }, { who: 'GOOGLE', what: 'the tech + the people' },
      { who: 'DISNEY', what: 'license + team, cheap', at: 'Disney may get a license' }, { who: 'CHARACTER.AI', what: 'left holding the bill', lose: true, at: 'And Character.AI, the company' }] },
  { a: "Character.AI isn't the only one", kind: 'case', cards: [{ tab: 'BLOOMBERG', lines: [{ s: 'NOT THE ONLY ONE', big: 90 }, 'Founders jump to Big Tech.', 'The colleagues they', 'leave behind: stranded.'] }], pose: 'explain' },
  { a: "That's the real lesson", kind: 'big', words: [{ s: 'THE VALUE IS IN', size: 150 }, { s: 'THE PEOPLE', c: G, size: 190 }, { s: '+ THE MODELS', size: 150 }], pose: 'point-up' },
  { a: 'Two point seven billion dollars didn’t disappear', kind: 'photo', img: 'ai/money', zoomOut: true, words: [{ s: 'IT NEVER' }, { s: 'STAYED.', c: G }], sub: '$2.7 BILLION · CHARACTER.AI · 2024–2026', pose: 'shrug' },
  { a: "I'm Chavz. If you want more", kind: 'title', label: 'CHAVZ', lines: ['HOW TECH MONEY', 'REALLY MOVES'], pose: 'wave', pd: 2 },
  { a: 'Next time', kind: 'big', bg: '#0E081E', words: [{ s: 'SUBSCRIBE', c: G, size: 240 }], sub: 'NEXT FILE SOON', pose: 'point-you', pd: 3 },
];
