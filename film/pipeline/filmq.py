import json, os, sys, time, asyncio
sys.path.insert(0,'/home/user/film')
import runner2
acc=sys.argv[1]; state=f'/home/user/muse-state{acc}'
D='/home/user/film'; os.makedirs(D+'/claims',exist_ok=True); os.makedirs(D+'/clips',exist_ok=True)
jobs=json.load(open(D+'/jobs.json'))
fails=0
def log(**k):
    k['t']=time.strftime('%Y-%m-%d %H:%M:%S'); k['acc']=acc
    open(D+'/status.jsonl','a').write(json.dumps(k,ensure_ascii=False)+'\n')
for j in jobs:
    if os.path.exists(D+'/STOP'): break
    out=f"{D}/clips/{j['id']}.mp4"
    if os.path.exists(out) or os.path.exists(f"{D}/fetched/{j['id']}"): continue
    try: fd=os.open(f"{D}/claims/{j['id']}",os.O_CREAT|os.O_EXCL); os.close(fd)
    except FileExistsError: continue
    imgs=[f'{D}/refs/{n}.jpg' for n in j.get('refs',[]) if os.path.exists(f'{D}/refs/{n}.jpg')]
    ok=False; rc=None
    for attempt in (1,2):
        t0=time.time()
        try: rc=asyncio.run(runner2.gen(state, j['prompt'], out, timeout=600, images=imgs))
        except Exception as e: rc=9; log(id=j['id'],ev='error',err=repr(e)[:200])
        if rc==0 and os.path.exists(out) and os.path.getsize(out)>100000:
            ok=True; log(id=j['id'],ev='done',sec=int(time.time()-t0),attempt=attempt,refs=len(imgs)); break
        log(id=j['id'],ev='fail',rc=rc,attempt=attempt)
        if rc==3: break
    if ok: fails=0
    else:
        fails+=1; os.remove(f"{D}/claims/{j['id']}")
        if rc==3: log(ev='worker_stop',reason='daily_limit'); break
        if fails>=3: log(ev='worker_stop',reason='3 consecutive failures'); break
log(ev='worker_exit')
