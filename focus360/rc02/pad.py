import json,soundfile as sf,numpy as np
W=json.load(open('words.json'))
for w in W['partA']:
    if w[0]=='Maintenant,' and 13<w[1]<14: w[1]=12.9
for w in W['partG']:
    if w[0]=='1575' and 75<w[1]<76.5: w[1]=75.0
PAD=0.38; tot=0
for p,ws in W.items():
    x,sr=sf.read(f'vo/c_{p}.wav',dtype='float32')
    cuts=[]
    for i in range(len(ws)-1):
        if ws[i][0].rstrip().endswith(('.','?','!')):
            a,b=ws[i][2],ws[i+1][1]
            cuts.append((i,(a+b)/2 if b>a else a))
    out=[];prev=0;shift=0;nw=[]
    ci=0; k=0
    cutmap={i:t for i,t in cuts}
    for i,w in enumerate(ws):
        nw.append([w[0],w[1]+shift,w[2]+shift])
        if i in cutmap:
            t=cutmap[i]; ti=int(t*sr)
            out.append(x[prev:ti]); out.append(np.zeros(int(PAD*sr),dtype='float32')); prev=ti; shift+=PAD
    out.append(x[prev:])
    y=np.concatenate(out); sf.write(f'vo/c_{p}.wav',y,sr)
    W[p]=nw; tot+=len(y)/sr
    print(p,len(cuts),round(len(y)/sr,1))
json.dump(W,open('words.json','w'),ensure_ascii=False)
print('total',round(tot,1),round(tot/60,2))
