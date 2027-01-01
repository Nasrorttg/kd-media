import json,numpy as np,soundfile as sf
d=json.load(open('words.json'))
cuts={}
for p,ws in d.items():
    i=[]  # PRE vide: plus de coupe 'pos' (bug 01/01: coupait « posent »)
    cuts[p]=(ws[i[0]][2],ws[i[0]+1][1]) if i and i[0]<20 else (0,0.01)
for p,(a,b) in cuts.items():
    x,sr=sf.read(f'vo/{p}.wav',dtype='float32')
    seg=x[int(a*sr):int(b*sr)]; win=int(0.02*sr)
    e=[np.sqrt((seg[i:i+win]**2).mean()) for i in range(0,len(seg)-win,win//2)]
    c=int(a*sr)+int(np.argmin(e))*(win//2) if len(e) else 0
    # find first sound after c
    y=x[c:]; env=np.convolve(np.abs(y),np.ones(240)/240,'same'); th=0.02*env.max()
    s=max(0,np.argmax(env>th)-int(0.12*sr)); y=y[s:]
    last=d[p][-1][2]-(c+s)/sr
    y=y[:int((last+0.35)*sr)]; f=int(0.25*sr); y[-f:]*=np.linspace(1,0,f)
    y=np.concatenate([np.zeros(int(0.2*sr),'float32'),y,np.zeros(int(0.5*sr),'float32')])
    sf.write(f'vo/c_{p}.wav',y,sr); print(p,len(y)/sr)
