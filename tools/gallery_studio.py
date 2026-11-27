"""Build the Chavz Gallery "studio/board" document from next-videos/LINEUP.md + each idea's SCRIPT.md.

Usage: python gallery_studio.py <out.json>
Writes {next, lineup:[{num,title,style,status,script}], updatedAt}; send it with
ArtifactData set studio/board (file_path=<out.json>). Also: python gallery_studio.py --script <SCRIPT.md> <out.json>
writes {"script": text} for a video doc.
"""
import datetime, io, json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def script_text(path):
    """SCRIPT.md -> plain text: table rows become 'N. spoken line' + '📺 on screen'."""
    out = []
    for ln in io.open(path, encoding='utf-8').read().splitlines():
        s = ln.strip()
        if s.startswith('|'):
            cells = [c.strip() for c in s.strip('|').split('|')]
            if not cells[0] or set(cells[0]) <= set('-: ') or cells[0] == '#':
                continue
            out.append('%s. %s' % (cells[0], cells[1] if len(cells) > 1 else ''))
            rest = [c for c in cells[2:] if c]
            if rest:
                out.append('    📺 ' + ' · '.join(rest))
            out.append('')
        else:
            out.append(re.sub(r'^#+\s*', '', s))
    t = re.sub(r'\*\*|`|\*', '', '\n'.join(out))
    return re.sub(r'\n{3,}', '\n\n', t).strip()


def board():
    nv = os.path.join(ROOT, 'next-videos')
    text = io.open(os.path.join(nv, 'LINEUP.md'), encoding='utf-8').read()
    part = text.split('## Lineup', 1)[1].split('## Done', 1)[0]
    rows = []
    for ln in part.splitlines():
        m = re.match(r'\|\s*(\d{3})\s*\|(.*?)\|(.*?)\|(.*?)\|(.*)\|\s*$', ln.strip())
        if not m:
            continue
        num, video, typ, status, notes = (x.strip() for x in m.groups())
        t = re.search(r'\*\*"?(.+?)"?\*\*', video)
        title = (t.group(1) if t else video).strip('"“” ')
        st = re.search(r'`([^`]+)`', typ)
        style = (st.group(1) if st else typ).replace('chavzsquare', 'square head')
        status = re.sub(r'^[^\w]+', '', status).strip()
        row = {'num': num, 'title': title, 'style': style, 'status': status}
        folder = re.search(r'`(\d{3}-[^`/]+)/?`', notes)
        sp = os.path.join(nv, folder.group(1), 'SCRIPT.md') if folder else None
        if sp and os.path.exists(sp):
            row['script'] = script_text(sp)
        rows.append(row)
    nxt = next((r for r in rows if 'approved' in r['status']), rows[0] if rows else None)
    return {'next': {k: nxt[k] for k in ('num', 'title', 'style', 'status')} if nxt else None,
            'lineup': rows,
            'updatedAt': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}


if __name__ == '__main__':
    if sys.argv[1] == '--script':
        data = {'script': script_text(sys.argv[2])}
        out = sys.argv[3]
    else:
        data = board()
        out = sys.argv[1]
        assert data['lineup'], 'no lineup rows parsed from LINEUP.md'
    json.dump(data, io.open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print('wrote', out, len(data.get('lineup', [])) if 'lineup' in data else 'script')
