import json,os,subprocess,sys,re
W='/home/claude/kdf/el'; CL=W+'/clips'; NM=W+'/norm'; os.makedirs(NM,exist_ok=True)
edl=json.load(open(W+'/edl.json')); exp=json.load(open(W+'/expected.json'))
rep=json.load(open(W+'/report.json')) if os.path.exists(W+'/report.json') else {}
FONT='DejaVu Serif'
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
def ass_for(sid,path):
    lines=[l for l in exp.get(sid,[]) if l['lang']!='en' and l.get('sub')]
    if not lines: return None
    segs=rep.get(sid,{}).get('segs') or []
    if exp[sid] and any(l['lang']=='en' for l in exp[sid]) and segs:
        segs=[s for s in segs if re.search('[а-яА-ЯёЁ]',s[2]) or 'venet' in s[2].lower()] or segs
    if not segs: segs=[(0.6,9.4,'')]
    ev=[]
    if len(segs)==len(lines):
        for l,s in zip(lines,segs): ev.append((s[0],s[1]+0.4,l['sub']))
    else:
        st,en=segs[0][0],segs[-1][1]+0.4
        if len(lines)==1: ev.append((st,en,lines[0]['sub']))
        else:
            d=(en-st)/len(lines)
            for i,l in enumerate(lines): ev.append((st+i*d,st+(i+1)*d,l['sub']))
    hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: S,{FONT},52,&H00F0F0F0,&H00000000,&H64000000,0,0,1,2.5,1,2,160,160,70

[Events]
Format: Layer, Start, End, Style, Text
"""
    body=''.join(f"Dialogue: 0,{ts(max(0,a))},{ts(min(9.95,b))},S,{t}\n" for a,b,t in ev)
    open(path,'w').write(hdr+body); return path
def norm(e,i):
    if 'card' in e:
        out=f"{NM}/card_{re.sub('[^A-Z]','',e['card'])}.mp4"
        if not os.path.exists(out):
            subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f"color=black:s=1920x1080:r=24:d={e['dur']}",'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(e['dur']),
              '-vf',f"drawtext=font='{FONT}':text='{e['card']}':fontcolor=0xEDE6D6:fontsize=96:x=(w-text_w)/2:y=(h-text_h)/2:alpha='if(lt(t,0.8),t/0.8,if(gt(t,{e['dur']-0.8}),({e['dur']}-t)/0.8,1))'",
              '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out],check=True)
        return out
    sid=e['id']; src=f"{CL}/{sid}.mp4"
    tag='s' if e.get('sub') else 'n'
    out=f"{NM}/{sid}_{tag}.mp4"
    if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(src): return out
    vf="scale=1920:1080:flags=lanczos,fps=24,setsar=1"
    if e.get('sub'):
        a=ass_for(sid,f"{NM}/{sid}.ass")
        if a: vf+=f",subtitles={a}"
    if e.get('overlay'):
        vf+=f",drawtext=font='{FONT}':text='{e['overlay']}':fontcolor=0xEDE6D6:fontsize=64:x=(w-text_w)/2:y=h*0.78:alpha='if(lt(t,1),0,if(lt(t,2),t-1,if(gt(t,8),max(0,9-t),1)))'"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-t','10','-vf',vf,'-af','aresample=48000,loudnorm=I=-20:TP=-2:LRA=11,afade=t=in:d=0.03,areverse,afade=t=in:d=0.05,areverse','-ac','2',
        '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out],check=True)
    return out
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'norm'
    missing=[e['id'] for e in edl if 'id' in e and not os.path.exists(f"{CL}/{e['id']}.mp4")]
    if mode=='norm':
        for i,e in enumerate(edl):
            if 'id' in e and e['id'] in missing: continue
            norm(e,i)
        print('missing',len(missing),missing[:20])
