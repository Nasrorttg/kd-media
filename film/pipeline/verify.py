import json,sys,os,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
CL=sys.argv[1]; exp=json.load(open('/home/claude/kdf/el/expected.json'))
rep_f='/home/claude/kdf/el/report.json'
rep=json.load(open(rep_f)) if os.path.exists(rep_f) else {}
m=WhisperModel('small',compute_type='int8')
def norm(s): return re.sub(r'[^\wа-яё ]','',s.lower().replace('ё','е')).split()
def audio(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
for f in sorted(os.listdir(CL)):
    if not f.endswith('.mp4'): continue
    sid=f[:-4]
    if sid in rep and rep[sid].get('size')==os.path.getsize(f'{CL}/{f}'): continue
    a=audio(f'{CL}/{f}'); lines=exp.get(sid,[])
    langs={l['lang'] for l in lines}
    lang=None if len(langs)>1 or not langs else ('ru' if 'ru' in langs else ('fi' if 'fi' in langs else 'en'))
    segs,_=m.transcribe(a,language=lang,word_timestamps=False,vad_filter=True)
    segs=[(round(s.start,2),round(s.end,2),s.text.strip()) for s in segs]
    heard=' '.join(s[2] for s in segs)
    want=' '.join(l['text'] for l in lines)
    score=difflib.SequenceMatcher(None,norm(want),norm(heard)).ratio() if want else (1.0 if len(norm(heard))<4 else 0.5)
    rep[sid]={'size':os.path.getsize(f'{CL}/{f}'),'score':round(score,2),'heard':heard,'want':want,'segs':segs}
    print(sid,round(score,2),heard[:90],flush=True)
    json.dump(rep,open(rep_f,'w'),ensure_ascii=False,indent=0)
