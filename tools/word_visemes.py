"""Mouth shape per video frame from the spoken words, not from loudness alone.
Taglish is close to phonetic, so letters map to mouth shapes. English tech words use a spoken spelling in PRON.
Add a word to PRON when a new script uses an English word that is not said the way it is written."""
import json, re

PRON = {
    'posthog': 'posthog', 'playwrite': 'pleyrayt', 'firecrawl': 'fayerkrol', 'kumposyo': 'komposyo', 'perplexity': 'perpleksiti', 'signups': 'saynaps', 'signup': 'saynap', 'analytics': 'analitiks', 'errors': 'erors', 'directory': 'dayrektori', 'connector': 'konektor', 'mcp': 'emsipi', 'microsoft': 'maykrosoft', 'computer': 'kompyuter', 'competitor': 'kompetitor', 'pages': 'peyjes', 'page': 'peyj', 'data': 'deyta', 'web': 'web', 'search': 'serts', 'verified': 'berifayd', 'audit': 'odit', 'gmail': 'jimeyl', 'slack': 'slak', 'webpage': 'webpeyj', 'accounts': 'akawnts', 'test': 'test', 'apps': 'aps', 'setup': 'setap', 'click': 'klik', 'local': 'lokal', 'mode': 'mod', 'read': 'rid', 'only': 'onli', 'direct': 'dayrek',
    'api': 'eypiay', 'claude': 'klod', 'key': 'ki', 'server': 'server', 'browser': 'brawser', 'supabase': 'supabeys',
    'security': 'sekyuriti', 'advisor': 'adbayzor', 'row': 'ro', 'level': 'lebel', 'table': 'teybol', 'three': 'tri',
    'checks': 'tseks', 'check': 'tsek', 'launch': 'lonts', 'number': 'namber', 'one': 'wan', 'two': 'tu', 'user': 'yuser',
    'record': 'rekord', 'run': 'ran', 'slash': 'slas', 'review': 'ribyu', 'branch': 'brants', 'changes': 'tseynjes',
    'live': 'layb', 'app': 'ap', 'happy': 'hapi', 'coding': 'koding', 'safe': 'seyf', 'on': 'on', 'file': 'fayl',
    'code': 'kod', 'coder': 'koder', 'kakoder': 'kakoder', 'claude.md': 'klodemdi', 'project': 'proyekt', 'brief': 'brif',
    'anthropic': 'antropik', 'catch': 'kats', 'cloud': 'klawd', 'community': 'komyuniti', 'cuts': 'kats', 'export': 'eksport',
    'filler': 'piler', 'image': 'imeyj', 'package': 'pakeyj', 'retention': 'retensyon', 'script': 'skript', 'score': 'skor',
    'thumbnail': 'tambneyl', 'title': 'taytol', 'transcript': 'transkript', 'video': 'bidyo', 'viewers': 'byuwers', 'youtube': 'yutub',
    'studio': 'istudyo', 'python': 'payton', 'tools': 'tuls', 'text': 'teks', 'install': 'instol', 'edit': 'edit', 'hook': 'huk', 'idea': 'aydiya',
    'small': 'smol', 'steps': 'steps', 'version': 'bersyon', 'control': 'kontrol', 'conventions': 'kombensyons',
    'wait': 'weyt', 'welcome': 'welkam', 'chavs': 'tsabs', 'chavz': 'tsabs', 'exciting': 'eksayting', 'technology': 'teknoloji', 'digital': 'dijital', 'creativity': 'kriyeytibiti', 'amazing': 'ameyzing', 'practical': 'praktikal', 'tutorials': 'tutoryals', 'tips': 'tips', 'innovations': 'inobeysyons', 'everyday': 'evridey', 'life': 'layf', 'beginner': 'biginer', 'tech': 'tek', 'enthusiast': 'entusyast', 'dont': 'dont', 'worry': 'wori', 'follow': 'polo', 'button': 'baton', 'lets': 'lets', 'learn': 'lern', 'create': 'kriyeyt', 'innovate': 'inobeyt', 'together': 'tugeder', 'future': 'pyutyur', 'from': 'from', 'scroll': 'skrol', 'im': 'aym', 'ai': 'eyay', 'hit': 'hit', 'that': 'dat', 'the': 'da', 'to': 'tu', 'or': 'or', 'so': 'so', 'and': 'an',
    'phone': 'fown', 'desktop': 'desktap', 'session': 'sesyon', 'remote': 'rimowt', 'permission': 'permisyon', 'manual': 'manwal', 'vertical': 'bertikal', 'type': 'tayp', 'allow': 'alaw', 'once': 'wans', 'deny': 'dinay', 'ffmpeg': 'efefempeg', 'natest': 'natest', 'nagplay': 'nagpley', 'paid': 'peyd', 'plan': 'plan',
}
SHAPE = {'a': 'open', 'e': 'small', 'i': 'wide', 'y': 'wide', 'o': 'round', 'u': 'round', 'w': 'round', 'm': 'closed', 'b': 'closed', 'p': 'closed'}
WEIGHT = {'open': 2.4, 'wide': 2.0, 'round': 2.2, 'closed': 1.0}


def letters(text):
    t = re.sub(r"[^a-z.]", '', text.lower()).strip('.')
    return PRON.get(t, t).replace('ng', 'n').replace('.', '')


def frames(words_path, total, fps, level, lead=0.0):
    """Returns a shape name per frame. level(frame) is the voice level from 0 to 1."""
    words = json.load(open(words_path, encoding='utf8'))['words']
    out = [None] * total
    for w in words:
        s = letters(w['text'])
        if not s:
            continue
        seq = []
        for ch in s:
            shape = SHAPE.get(ch, 'small')
            seq.append((shape, WEIGHT.get(shape, 1.0) if ch in SHAPE else 0.8))
        size = sum(x[1] for x in seq); t = w['start'] - lead; span = max(w['end'] - w['start'], 0.05)
        for shape, wt in seq:
            d = span * wt / size
            a, b = int(round(t * fps)), int(round((t + d) * fps))
            for f in range(max(0, a), min(total, max(b, a + 1))):
                out[f] = shape
            t += d
    for f in range(total):                                # the voice decides how open the mouth is
        if out[f] is None:
            continue
        v = level(f)
        if v < 0.05:
            out[f] = None
        elif v < 0.16 and out[f] != 'closed':
            out[f] = 'small'
        elif v > 0.45 and out[f] == 'small':
            out[f] = 'open'
    f = 0
    while f < total:                                      # short gaps close the lips, long ones rest
        if out[f] is None:
            g = f
            while g < total and out[g] is None:
                g += 1
            fill = 'rest' if g - f >= 8 or f == 0 or g == total else 'closed'
            for k in range(f, g):
                out[k] = fill
            f = g
        else:
            f += 1
    for f in range(1, total - 1):                         # one-frame shapes read as flicker, except lip closures
        if out[f - 1] == out[f + 1] != out[f] and out[f] != 'closed':
            out[f] = out[f - 1]
    return out
