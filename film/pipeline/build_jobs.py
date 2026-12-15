import re, json, sys, glob, gzip, base64
rows=[]
for f in sorted(glob.glob('/home/claude/kd-media/film/script/0[2468]_*SHOTLIST.md')):
    hdr=''
    for line in open(f):
        if line.startswith('## '):
            hdr=re.sub(r'^##\s*(SC [^—]*—|COLD OPEN —)\s*','',line.strip()); continue
        if not line.startswith('| ') or line.startswith('| #') or line.startswith('|---'): continue
        c=[x.strip() for x in line.strip().strip('|').split('|')]
        if len(c)<5: continue
        sid,shot,move,light,content=c[:5]
        if sid.startswith('(') or 'REUSE' in move or 'reuse' in sid.lower() or 'title card' in move or '…' in sid: continue
        sid=sid.replace('★MUSE TEST','').strip()
        content=re.sub(r'\((NO SUB[^)]*|reveal[^)]*)\)','',content)
        content=re.sub(r'\(NO SUB; reveal:[^)]*\)\)?','',content)
        content=re.sub(r'\(text in post\)|\(text allowed in this shot only\)','(no readable text; text added in post)',content)
        content=re.sub(r'Card \(post\):.*','',content)
        rows.append(dict(id=sid,shot=shot,move=move,light=light,c=content.strip(),set=hdr))
print(len(rows), file=sys.stderr)
json.dump(rows,open('/home/claude/kdf/el/jobs.json','w'),ensure_ascii=False)
b=base64.b64encode(gzip.compress(json.dumps(rows,ensure_ascii=False).encode())).decode()
open('/home/claude/kdf/el/jobs.b64','w').write(b); print(len(b),file=sys.stderr)
