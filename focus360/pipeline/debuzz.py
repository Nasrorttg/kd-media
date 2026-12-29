"""Remove the Gemini TTS 'walkie-talkie' buzz (short broadband static burst).
Usage: python3 debuzz.py words.json partA partB ...   (edits vo/c_<part>.wav in place)
Signature (measured 29/12): 20 ms frames with spectral flatness > 0.65 AND rms > 0.06,
outside the ASR word intervals (always right after the last word of a block, sometimes in pauses)."""
import sys,json,numpy as np,soundfile as sf
W=json.load(open(sys.argv[1]))
def flat(s):
    m=np.abs(np.fft.rfft(s*np.hanning(len(s))))+1e-9
    return float(np.exp(np.mean(np.log(m)))/np.mean(m))
for p in sys.argv[2:]:
    fn=f'vo/c_{p}.wav'; x,sr=sf.read(fn,dtype='float32'); mono=x.mean(1) if x.ndim>1 else x
    hop=int(0.01*sr); win=int(0.02*sr); ws=W[p]
    inword=np.zeros(len(mono),bool)
    for w in ws[:-1]: inword[int((w[1]-0.02)*sr):int((w[2]+0.02)*sr)]=True
    w=ws[-1]; inword[int((w[1]-0.02)*sr):int((w[2]+0.01)*sr)]=True
    bad=np.zeros(len(mono),bool); n=0
    for i in range(0,len(mono)-win,hop):
        s=mono[i:i+win]; r=float(np.sqrt((s**2).mean()))
        if r>0.06 and not inword[i+win//2] and flat(s)>0.65:
            bad[max(0,i-hop):i+win+hop]=True; n+=1
    # also hard-cut anything after the last word + 0.05 s
    bad[int((ws[-1][2]+0.05)*sr):]=True
    g=np.ones(len(mono),'float32'); g[bad]=0
    k=int(0.008*sr); g=np.convolve(g,np.ones(k)/k,'same')  # short fades
    x=(x*g[:,None]) if x.ndim>1 else x*g
    sf.write(fn,x,sr); print(p,'buzz frames removed:',n)
