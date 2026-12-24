from faster_whisper import WhisperModel
import json
m=WhisperModel('small',device='cpu',compute_type='int8')
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
def load(p):
    a,sr=sf.read(f'vo/c_{p}.wav',dtype='float32'); return resample_poly(a,2,3).astype('float32')
out={}
for p in ['partA','partB','partC','partD','partE','partF','partG']:
    segs,_=m.transcribe(__import__('soundfile').read(f'vo/c_{p}.wav',dtype='float32')[0] if False else load(p),language='fr',word_timestamps=True)
    ws=[(w.word.strip(),round(w.start,2),round(w.end,2)) for s in segs for w in s.words]
    out[p]=ws
    print(p,' '.join(f"{w}@{s}" for w,s,e in ws[:12]),'...',ws[-1])
json.dump(out,open('words.json','w'),ensure_ascii=False)
