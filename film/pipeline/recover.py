# re-download finished clips from Muse history after a sandbox reset: match each video to the job whose prompt precedes it
import asyncio,json,sys,os,re
sys.path.insert(0,'/home/user/film'); import runner2
from muse_ai.media import extract_video_refs
D='/home/user/film'; jobs=json.load(open(D+'/jobs.json'))
key={j['id']:(re.search(r'Action: (.{0,80})',j['prompt']).group(1) if 'Action: ' in j['prompt'] else j['prompt'][40:120]) for j in jobs}
async def run(acc,limit):
    c=await runner2.connect(f'/home/user/muse-state{acc}')
    try:
        h=await c.history(limit=limit); s=json.dumps(h,ensure_ascii=False)
        got=0
        for r in extract_video_refs(h):
            ident=r.identity; pos=s.find(ident.split('/')[-1][:60]) if ident else -1
            if pos<0: continue
            before=s[max(0,pos-30000):pos]
            best=None;bp=-1
            for jid,k in key.items():
                kk=json.dumps(k,ensure_ascii=False)[1:-1][:60]
                p=before.rfind(kk)
                if p>bp: bp,best=p,jid
            if best and bp>=0 and not os.path.exists(f'{D}/clips/{best}.mp4'):
                try: await c.download_video(r,f'{D}/clips/{best}.mp4'); got+=1; print(acc,best,flush=True)
                except Exception as e: print('dl fail',best,repr(e)[:100])
        return got
    finally: await runner2.safe_close(c)
for a in sys.argv[1].split(','):
    print(a,'recovered',asyncio.run(run(a,int(sys.argv[2]) if len(sys.argv)>2 else 200)))
