import subprocess,time,json,os
D='/home/user/film'; ACCS=('1','2','3')
def running(a): return subprocess.run(f"pgrep -f '[f]ilmq.py {a}'",shell=True,capture_output=True).returncode==0
def last_stop(a):
    r=None
    if not os.path.exists(D+'/status.jsonl'): return None
    for l in open(D+'/status.jsonl'):
        s=json.loads(l)
        if s.get('acc')==a and s.get('ev')=='worker_stop': r=(s.get('reason'),s['t'])
    return r
nextok={a:time.time() for a in ACCS}; seen={a:None for a in ACCS}
while not os.path.exists(D+'/ALLSTOP'):
    jobs=json.load(open(D+'/jobs.json'))
    if all(os.path.exists(f"{D}/clips/{j['id']}.mp4") or os.path.exists(f"{D}/fetched/{j['id']}") for j in jobs): break
    for a in ACCS:
        st=last_stop(a)
        if st and st!=seen[a]:
            seen[a]=st; nextok[a]=time.time()+900   # wait 15 min after any stop
        if running(a) or time.time()<nextok[a]: continue
        subprocess.run(f'cd /tmp && env -i HOME=/home/user PATH=/usr/local/bin:/usr/bin:/bin nohup python3 -I {D}/filmq.py {a} >> {D}/worker{a}.log 2>&1 &',shell=True)
        time.sleep(20)
    time.sleep(60)
open(D+'/SUPERVISOR_DONE','w').write(time.ctime())
