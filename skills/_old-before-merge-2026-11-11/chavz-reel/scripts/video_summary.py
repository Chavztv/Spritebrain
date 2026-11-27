"""Final summary for an approved video. Run from the project folder.
usage: python video_summary.py <draft.mp4> --start <ISO time> --end <ISO time> [--transcripts <folder>]
Reads PRODUCTION.json for paid steps, and sums Claude tokens from the session logs between the two times.
Tokens are counted from local logs, so treat them as a close measure rather than a bill."""
import argparse, glob, json, os, subprocess
from datetime import datetime, timezone
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('draft'); ap.add_argument('--start', required=True); ap.add_argument('--end', required=True)
ap.add_argument('--transcripts', default=os.path.expanduser('~/.claude/projects/F--dante-CLAUDE-herk-edit-kit'))
a = ap.parse_args()
def when(s):
    d = datetime.fromisoformat(s.replace('Z', '+00:00'))
    return d if d.tzinfo else d.astimezone()
start, end = when(a.start), when(a.end)
length = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.draft], capture_output=True, text=True).stdout)
seen, tok, files = set(), dict(input=0, output=0, cache_read=0, cache_write=0), 0
for f in glob.glob(a.transcripts + '/**/*.jsonl', recursive=True):
    if datetime.fromtimestamp(os.path.getmtime(f), timezone.utc) < start:
        continue
    used = False
    for line in open(f, encoding='utf8', errors='ignore'):
        if '"usage"' not in line:
            continue
        try:
            r = json.loads(line)
            t = when(r['timestamp']); m = r['message']; u = m['usage']; mid = m.get('id') or r.get('uuid')
        except (ValueError, KeyError, TypeError):
            continue
        if not start <= t <= end or mid in seen:
            continue
        seen.add(mid); used = True
        tok['input'] += u.get('input_tokens', 0); tok['output'] += u.get('output_tokens', 0)
        tok['cache_read'] += u.get('cache_read_input_tokens', 0); tok['cache_write'] += u.get('cache_creation_input_tokens', 0)
    files += used
prod = json.load(open('PRODUCTION.json', encoding='utf8')) if Path('PRODUCTION.json').exists() else {}
paid = prod.get('paid', []); el = prod.get('elevenlabs_credits', {})
mins = (end - start).total_seconds() / 60
print(f'Time span: {int(mins // 60)} h {int(mins % 60)} min')
print(f'Video length: {int(length // 60)}:{length % 60:04.1f}')
print('Money:')
for p in paid:
    print(f"  {p['step']}: {p['amount']}")
print(f"  Total: US${sum(p.get('usd', 0) for p in paid):.2f}" if paid else '  No paid steps recorded')
print(f"ElevenLabs credits left: before {el.get('before', 'not read')}, after {el.get('after', 'not read')}")
print(f"Claude tokens: {tok['input'] + tok['output'] + tok['cache_write']:,} new ({tok['output']:,} written), {tok['cache_read']:,} re-read from cache, {len(seen)} replies, {files} log files")
