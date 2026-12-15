import re,glob,json
pairs={}
for f in sorted(glob.glob('/home/claude/kd-media/film/script/0[1357]_*SCREENPLAY.md')):
    L=[l.strip() for l in open(f)]
    for i,l in enumerate(L):
        m=re.match(r'\[SUB: (.*)\]$',l)
        if m and i>0:
            j=i-1
            while j>=0 and not L[j]: j-=1
            ru=L[j]
            if re.search('[А-Яа-яЁё]|ä|ö',ru): pairs[ru]=m.group(1)
json.dump(pairs,open('subs_pairs.json','w'),ensure_ascii=False,indent=0)
rows=json.load(open('jobs.json'))
import difflib
exp={}
for r in rows:
    q=re.findall(r'"([^"]+)"',r['c'])
    lines=[]
    for s in q:
        if re.search('[А-Яа-яЁё]',s) or 'venettä' in s:
            best=max(pairs,key=lambda k:difflib.SequenceMatcher(None,k,s).ratio()) if pairs else None
            sc=difflib.SequenceMatcher(None,best,s).ratio()
            # partial lines: if spoken text is a substring of a longer RU line, sub only matching portion -> keep full sub of best
            lines.append({'lang':'ru' if 'venettä' not in s else 'fi','text':s,'sub':pairs[best] if sc>0.5 else None,'score':round(sc,2)})
        else:
            lines.append({'lang':'en','text':s})
    exp[r['id']]=lines
json.dump(exp,open('expected.json','w'),ensure_ascii=False)
bad=[(k,l['text'][:40],l['score']) for k,v in exp.items() for l in v if l['lang']!='en' and (l['sub'] is None or l['score']<0.8)]
print(len(pairs),'pairs; weak:',bad)
