"""Upload one approved video to the Chavz YouTube channel and schedule it — no browser, no 10 MB pieces.

    C:\\Users\\owner\\yt-uploader\\.venv\\Scripts\\python.exe I:\\SPRITEBRAIN\\tools\\yt_upload.py <video folder> [--dry-run]

The folder holds a `youtube.json` (see FIELDS below; template: tools/youtube.example.json) next to the files it names.
After the upload YouTube publishes at `publish_at` by itself — the PC can be off from then on.

Secrets live OUTSIDE SPRITEBRAIN (never commit them): C:\\Users\\owner\\yt-uploader\\client_secret.json (from Google Cloud)
and token.json (made at the first login; Teng signs in himself in the browser window that opens).
Google rule: until the Cloud project passes YouTube's API audit, API uploads are locked to private — the script
then reports it, and Teng sets Public/Schedule in Studio (2 clicks). Guide: how-we-make-it/YOUTUBE-AUTO-UPLOAD.md
"""
import json, os, sys
from datetime import datetime, timezone

HOME = r'C:\Users\owner\yt-uploader'
SECRET, TOKEN = os.path.join(HOME, 'client_secret.json'), os.path.join(HOME, 'token.json')
WHATSAPP = os.path.join(HOME, 'whatsapp.json')   # optional {"phone": "+1...", "apikey": "..."} from CallMeBot (free, personal use)
SCOPES = ['https://www.googleapis.com/auth/youtube.upload', 'https://www.googleapis.com/auth/youtube.force-ssl']
CATEGORY = {'education': '27', 'news': '25', 'science': '28', 'entertainment': '24', 'people': '22'}
FIELDS = {'file': str, 'title': str, 'description': str}          # required; optional: tags, category, publish_at,
                                                                     # thumbnail, captions, captions_lang, made_for_kids, ai_used


def load_job(folder):
    """Read and check youtube.json. Raises ValueError with a plain message on any problem (nothing is uploaded)."""
    p = os.path.join(folder, 'youtube.json')
    job = json.load(open(p, encoding='utf-8'))
    for k, t in FIELDS.items():
        if not isinstance(job.get(k), t) or not job[k].strip(): raise ValueError(f'youtube.json: "{k}" is missing')
    if len(job['title']) > 100: raise ValueError('title is over 100 characters')
    if '<' in job['title'] or '>' in job['title']: raise ValueError('title cannot contain < or >')
    if len(job['description'].encode('utf-8')) > 5000: raise ValueError('description is over 5000 bytes')
    if len(','.join(job.get('tags', []))) > 500: raise ValueError('tags are over 500 characters in total')
    for k in ('file', 'thumbnail', 'captions'):
        if job.get(k):
            job[k] = os.path.join(folder, job[k])
            if not os.path.isfile(job[k]): raise ValueError(f'{k} not found: {job[k]}')
    if job.get('thumbnail') and os.path.getsize(job['thumbnail']) > 2 * 1024 * 1024: raise ValueError('thumbnail is over 2 MB')
    if job.get('publish_at'):   # local time with offset, e.g. "2026-11-27T19:00:00-05:00" (7 pm Eastern)
        t = datetime.fromisoformat(job['publish_at'])
        if t.tzinfo is None: raise ValueError('publish_at needs a time zone, e.g. 2026-11-27T19:00:00-05:00')
        if t <= datetime.now(timezone.utc): raise ValueError('publish_at is in the past')
        job['publish_at_utc'] = t.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    cat = str(job.get('category', 'education')).lower()
    job['category_id'] = CATEGORY.get(cat, cat if cat.isdigit() else None)
    if not job['category_id']: raise ValueError(f'unknown category "{cat}"')
    return job


def body(job):
    status = {'privacyStatus': 'private' if job.get('publish_at_utc') else job.get('privacy', 'private'),
              'selfDeclaredMadeForKids': bool(job.get('made_for_kids', False)),
              'containsSyntheticMedia': bool(job.get('ai_used', True)),       # house rule: AI label ON
              'embeddable': True, 'publicStatsViewable': True, 'license': 'youtube'}  # sent explicitly: a status update resets missing fields
    if job.get('publish_at_utc'): status['publishAt'] = job['publish_at_utc']
    return {'snippet': {'title': job['title'], 'description': job['description'], 'tags': job.get('tags', []),
                        'categoryId': job['category_id'], 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
            'status': status}


def youtube():
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    creds = Credentials.from_authorized_user_file(TOKEN, SCOPES) if os.path.exists(TOKEN) else None
    if creds and creds.expired and creds.refresh_token: creds.refresh(Request())
    if not creds or not creds.valid:
        if not os.path.exists(SECRET): sys.exit(f'Missing {SECRET} — do the one-time Google setup first (how-we-make-it/YOUTUBE-AUTO-UPLOAD.md).')
        creds = InstalledAppFlow.from_client_secrets_file(SECRET, SCOPES).run_local_server(port=0, prompt='consent')
    open(TOKEN, 'w').write(creds.to_json())
    return build('youtube', 'v3', credentials=creds)


def whatsapp_url(cfg, text):
    from urllib.parse import urlencode
    return 'https://api.callmebot.com/whatsapp.php?' + urlencode({'phone': cfg['phone'], 'text': text, 'apikey': cfg['apikey']})


def whatsapp(text):
    """Alert Teng's WhatsApp if whatsapp.json exists. A failed alert never fails the upload."""
    if not os.path.exists(WHATSAPP): return
    try:
        from urllib.request import urlopen
        urlopen(whatsapp_url(json.load(open(WHATSAPP)), text), timeout=30).read(); print('WhatsApp alert sent')
    except Exception as e: print('WhatsApp alert failed (upload is fine):', e)


def upload(job):
    from googleapiclient.http import MediaFileUpload
    yt = youtube()
    req = yt.videos().insert(part='snippet,status', body=body(job),
                             media_body=MediaFileUpload(job['file'], chunksize=16 * 1024 * 1024, resumable=True, mimetype='video/mp4'))
    res = None
    while res is None:   # resumable: a dropped connection retries the chunk, the file size has no limit
        st, res = req.next_chunk()
        if st: print(f'  uploading {st.progress() * 100:5.1f}%', flush=True)
    vid = res['id']; print(f'uploaded: https://youtu.be/{vid}')
    if job.get('thumbnail'):
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(job['thumbnail'])).execute(); print('thumbnail set')
    if job.get('captions'):
        yt.captions().insert(part='snippet', body={'snippet': {'videoId': vid, 'language': job.get('captions_lang', 'en'), 'name': 'English', 'isDraft': False}},
                             media_body=MediaFileUpload(job['captions'], mimetype='application/octet-stream')).execute(); print('captions added')
    got = yt.videos().list(part='status', id=vid).execute()['items'][0]['status']
    print('status:', got.get('privacyStatus'), '| publishAt:', got.get('publishAt', '-'), '| upload:', got.get('uploadStatus'))
    if job.get('publish_at_utc') and not got.get('publishAt'):
        print('NOTE: YouTube kept it private without the schedule (API audit not passed yet). Set Public/Schedule in Studio.')
        whatsapp(f"Uploaded (private, set the schedule in Studio): {job['title']} https://youtu.be/{vid} - safe to turn off the PC")
    else:
        when = job.get('publish_at', got.get('privacyStatus'))
        whatsapp(f"Uploaded: {job['title']} - goes live {when} - https://youtu.be/{vid} - safe to turn off the PC")
    return vid


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    open(os.path.join(d, 'v.mp4'), 'wb').write(b'0')
    good = {'file': 'v.mp4', 'title': 'T', 'description': 'D', 'tags': ['a'], 'publish_at': '2099-01-01T19:00:00-05:00'}
    json.dump(good, open(os.path.join(d, 'youtube.json'), 'w'))
    j = load_job(d); b = body(j)
    assert b['status'] == {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True, 'embeddable': True,
                           'publicStatsViewable': True, 'license': 'youtube', 'publishAt': '2099-01-02T00:00:00Z'}, b
    assert b['snippet']['categoryId'] == '27'
    for bad, msg in [({'title': ''}, 'title'), ({'publish_at': '2000-01-01T00:00:00+00:00'}, 'past'), ({'publish_at': '2099-01-01T19:00:00'}, 'time zone'),
                     ({'file': 'nope.mp4'}, 'not found'), ({'title': 'x' * 101}, '100')]:
        json.dump({**good, **bad}, open(os.path.join(d, 'youtube.json'), 'w'))
        try: load_job(d); raise AssertionError(f'should fail: {bad}')
        except ValueError as e: assert msg in str(e), (bad, e)
    u = whatsapp_url({'phone': '+15550001111', 'apikey': 'K1'}, 'Done & safe: a/b')
    assert u == 'https://api.callmebot.com/whatsapp.php?phone=%2B15550001111&text=Done+%26+safe%3A+a%2Fb&apikey=K1', u
    print('selftest ok')


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']: selftest(); sys.exit()
    if len(sys.argv) < 2: sys.exit(__doc__)
    try: job = load_job(sys.argv[1])
    except ValueError as e: sys.exit(f'Not uploaded: {e}')
    b = body(job)
    print(json.dumps({'file': job['file'], 'size_mb': round(os.path.getsize(job['file']) / 1e6, 1), **b,
                      'thumbnail': job.get('thumbnail'), 'captions': job.get('captions')}, indent=1, ensure_ascii=False))
    if '--dry-run' in sys.argv: print('dry run: nothing uploaded'); sys.exit()
    upload(job)
