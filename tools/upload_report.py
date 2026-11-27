"""SPRITEBRAIN upload tracker.

Folders:
  I:\\SPRITEBRAIN\\FOR UPLOAD\\<video>\\            HQ video + cover + upload pack + status.json (waiting)
  I:\\SPRITEBRAIN\\UPLOADED VIDEOS\\<ACCOUNT>\\<PLATFORM>\\<video>\\   a copy of what was posted + POSTED.md

Commands (run with any Python 3):
  upload_report.py                      print the report
  upload_report.py hook                 same, wrapped for the session-start hook
  upload_report.py add <folder> --name N [--title T] [--account CHAVZ]
                                        copy <folder>'s *-HQ.mp4, cover.png, upload-pack.md into FOR UPLOAD\\N
  upload_report.py approve <video> [--when today|YYYY-MM-DD]
  upload_report.py mark <video> <PLATFORM> uploaded [--link URL]
  upload_report.py mark <video> <PLATFORM> skipped
A video leaves FOR UPLOAD only when every platform is uploaded or skipped.
"""
import argparse, datetime, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOR_UPLOAD = ROOT / 'FOR UPLOAD'
UPLOADED = ROOT / 'UPLOADED VIDEOS'
PLATFORMS = ['FBPAGE', 'INSTAGRAM', 'TIKTOK', 'YOUTUBE']
NICE = {'FBPAGE': 'FACEBOOK PAGE', 'INSTAGRAM': 'INSTAGRAM', 'TIKTOK': 'TIKTOK', 'YOUTUBE': 'YOUTUBE'}
ACCOUNTS = ['CHAVZ']
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass


def today():
    return datetime.date.today().isoformat()


def load(folder):
    f = folder / 'status.json'
    if f.exists():
        s = json.loads(f.read_text(encoding='utf-8'))
    else:   # a video someone dropped in by hand
        vids = [p.name for p in folder.glob('*.mp4')]
        s = {'video': folder.name, 'title': '', 'account': 'CHAVZ', 'file': vids[0] if vids else '',
             'review': 'needs review', 'post_plan': '', 'added': today()}
    s.setdefault('platforms', {})
    for p in PLATFORMS:
        s['platforms'].setdefault(p, {'status': 'pending'})
    return s


def save(folder, s):
    (folder / 'status.json').write_text(json.dumps(s, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def ensure_dirs():
    FOR_UPLOAD.mkdir(exist_ok=True)
    for a in ACCOUNTS:
        for p in PLATFORMS:
            (UPLOADED / a / p).mkdir(parents=True, exist_ok=True)


def waiting():
    out = []
    if FOR_UPLOAD.exists():
        for d in sorted(FOR_UPLOAD.iterdir()):
            if d.is_dir():
                out.append((d, load(d)))
        loose = [p.name for p in FOR_UPLOAD.glob('*.mp4')]
    else:
        loose = []
    return out, loose


def report():
    items, loose = waiting()
    L = [f'SPRITEBRAIN UPLOAD REPORT — {today()}', '']
    if not items and not loose:
        L.append('FOR UPLOAD is empty: no videos are waiting for review or upload.')
        return '\n'.join(L), 0
    need, part = [], []
    for d, s in items:
        done = [p for p in PLATFORMS if s['platforms'][p]['status'] == 'uploaded']
        (part if done else need).append((d, s))
    n = len(items) + len(loose)
    L.append(f'📥 FOR UPLOAD: {n} video(s) waiting')
    if need or loose:
        L += ['', '🟡 NEED YOUR REVIEW / APPROVAL (post today, or schedule):']
        for d, s in need:
            t = f' — "{s["title"]}"' if s.get('title') else ''
            L.append(f'  • {s["video"]}{t}  [file: {s.get("file") or "no video file found"}]')
            if s['review'] == 'approved':
                L.append(f'      approved by Teng — plan: {s.get("post_plan") or "post when ready"}')
            else:
                L.append('      not approved yet')
            L.append(f'      account {s["account"]}: ' + '  '.join('❌ ' + NICE[p] for p in PLATFORMS
                                                                 if s['platforms'][p]['status'] == 'pending'))
        for name in loose:
            L.append(f'  • {name}  (loose file in FOR UPLOAD — needs a folder and review)')
    if part:
        L += ['', '🟠 NOT FINISHED — uploaded to some platforms only:']
        for d, s in part:
            t = f' — "{s["title"]}"' if s.get('title') else ''
            L.append(f'  • {s["video"]}{t}  [file: {s.get("file")}]')
            L.append(f'    account {s["account"]}')
            for p in PLATFORMS:
                st = s['platforms'][p]
                if st['status'] == 'uploaded':
                    L.append(f'    ✅ {NICE[p]}  ({st.get("date", "")}) {st.get("link", "")}'.rstrip())
                elif st['status'] == 'skipped':
                    L.append(f'    ➖ {NICE[p]}  (skipped by Teng)')
                else:
                    L.append(f'    ❌ {NICE[p]}')
            left = [NICE[p] for p in PLATFORMS if s['platforms'][p]['status'] == 'pending']
            L.append('    → still to upload: ' + ', '.join(left))
    return '\n'.join(L), n


def find(video):
    d = FOR_UPLOAD / video
    if not d.is_dir():
        sys.exit(f'No such video in FOR UPLOAD: {video}')
    return d


def cmd_add(a):
    ensure_dirs()
    src = Path(a.folder)
    dst = FOR_UPLOAD / a.name
    dst.mkdir(parents=True, exist_ok=True)
    hq = sorted(src.glob('*-HQ.mp4')) or sorted(src.glob('*.mp4'))
    if not hq:
        sys.exit(f'No .mp4 in {src}')
    for f in [hq[0], src / 'cover.png', src / 'upload-pack.md']:
        if f.exists():
            shutil.copy2(f, dst / f.name)
    s = load(dst)
    s.update(video=a.name, title=a.title or s.get('title', ''), account=a.account, file=hq[0].name)
    s.setdefault('added', today())
    save(dst, s)
    print(f'Added to FOR UPLOAD: {a.name} ({hq[0].name})')


def cmd_approve(a):
    d = find(a.video)
    s = load(d)
    s['review'], s['post_plan'], s['approved_on'] = 'approved', a.when, today()
    save(d, s)
    print(f'{a.video}: approved, plan = {a.when}')


def cmd_mark(a):
    ensure_dirs()
    d = find(a.video)
    s = load(d)
    p = a.platform.upper()
    if p not in PLATFORMS:
        sys.exit(f'Platform must be one of {PLATFORMS}')
    if a.state == 'uploaded':
        s['platforms'][p] = {'status': 'uploaded', 'date': today(), 'link': a.link or ''}
        dst = UPLOADED / s['account'] / p / s['video']
        dst.mkdir(parents=True, exist_ok=True)
        for f in d.iterdir():
            if f.is_file() and f.name != 'status.json':
                shutil.copy2(f, dst / f.name)
        (dst / 'POSTED.md').write_text(
            f'# {s["video"]}\n\nAccount: {s["account"]}\nPlatform: {NICE[p]}\nPosted: {today()}\n'
            f'Link: {a.link or "(not recorded)"}\nFile: {s.get("file", "")}\n', encoding='utf-8')
    else:
        s['platforms'][p] = {'status': 'skipped', 'date': today()}
    save(d, s)
    left = [x for x in PLATFORMS if s['platforms'][x]['status'] == 'pending']
    got = [x for x in PLATFORMS if s['platforms'][x]['status'] == 'uploaded']
    if not left and got:      # finished everywhere it is going: the copies in UPLOADED VIDEOS are the record
        for x in got:
            shutil.copy2(d / 'status.json', UPLOADED / s['account'] / x / s['video'] / 'status.json')
        shutil.rmtree(d)
        print(f'{a.video}: done on every platform — moved out of FOR UPLOAD.')
    else:
        print(f'{a.video}: {p} = {a.state}. Still to upload: {", ".join(NICE[x] for x in left) or "none"}')


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd')
    sub.add_parser('report'); sub.add_parser('hook')
    x = sub.add_parser('add'); x.add_argument('folder'); x.add_argument('--name', required=True)
    x.add_argument('--title', default=''); x.add_argument('--account', default='CHAVZ')
    x = sub.add_parser('approve'); x.add_argument('video'); x.add_argument('--when', default='today')
    x = sub.add_parser('mark'); x.add_argument('video'); x.add_argument('platform')
    x.add_argument('state', choices=['uploaded', 'skipped']); x.add_argument('--link', default='')
    a = ap.parse_args()
    if a.cmd == 'add':
        cmd_add(a)
    elif a.cmd == 'approve':
        cmd_approve(a)
    elif a.cmd == 'mark':
        cmd_mark(a)
    elif a.cmd == 'hook':
        text, n = report()
        if n:
            print('[Upload manager check, run automatically at session start. In your FIRST reply this session, '
                  'before anything else, show Teng this report in plain words (keep the ✅/❌ lines), say which '
                  'videos need his approval for posting today or scheduling, and ask what he wants to do. '
                  'Use the chavzmanager skill. Do not post anything without his OK.]\n')
            print(text)
        else:
            print('[Upload manager check: FOR UPLOAD is empty — nothing is waiting. No need to mention it '
                  'unless Teng asks.]')
        if not Path(r'C:\Users\owner\yt-uploader\whatsapp.json').exists():   # Teng 2026-11-25: remind until set up
            print('\n[WhatsApp alert reminder (Teng asked): the CallMeBot WhatsApp alert is NOT set up yet (bot was full). '
                  'Whenever this session works on a video or posting (FB, IG, TikTok, YouTube), remind Teng once and check '
                  'https://www.callmebot.com/blog/free-api-whatsapp-messages/ for a free spot (bot number visible). '
                  'Stops automatically when C:\\Users\\owner\\yt-uploader\\whatsapp.json exists.]')
    else:
        ensure_dirs()
        print(report()[0])


if __name__ == '__main__':
    main()
