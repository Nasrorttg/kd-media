import cv2, numpy as np, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,30
B='/home/claude/news51/'
F='/usr/share/fonts/opentype/inter/Inter-'
def font(w,s): return ImageFont.truetype(F+w+'.otf',s)
RED=(214,40,40); WHITE=(255,255,255)
CRED={'mappa': 'Carte : Focus 360 / Natural Earth', 'asl1': 'Photo : AeroWeb', 'asl2': 'Photo : Air Journal', 'asl3': "Photo : Le Journal de l'Aviation", 'alaj': "Photo : L'Algérie Aujourd'hui", 'enn': 'Photo : Ennahar', 'aht': 'Photo : TSA', 'aht2': 'Photo : TSA', 'tsa8': 'Photo : TSA', 'vvm': 'Photo : Visas & Voyages Algérie', 'ew': 'Photo : El Watan', 'cer': 'Photo : Dzair Tube', 'vz1': 'Photo : Voyager DZ', 'vz2': 'Photo : Voyager DZ', 'ah': 'Photo : Air Algérie via Air Journal'}

def cover(name, ay=0.5, blur=False):
    im=Image.open(B+'imgs/raw_'+name).convert('RGB')
    s=max(W*1.25/im.width, H*1.25/im.height); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    x=(im.width-int(W*1.25))//2; y=int((im.height-int(H*1.25))*ay)
    im=im.crop((x,y,x+int(W*1.25),y+int(H*1.25)))
    if blur: im=im.filter(ImageFilter.GaussianBlur(12)); im=Image.eval(im,lambda v:int(v*0.68))
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)

RCACHE={}
def drawroute(img,name,u):
    if name not in RCACHE: RCACHE[name]=json.load(open(B+'imgs/route_'+name+'.json'))
    R=RCACHE[name]; pts=np.array(R['pts'],np.float32)*1.25
    seg=np.sqrt(((pts[1:]-pts[:-1])**2).sum(1)); L=seg.sum(); p=min(1,u/0.6)*L
    out=[pts[0]]; acc=0
    for a,b,l in zip(pts[:-1],pts[1:],seg):
        if acc+l<=p: out.append(b); acc+=l
        else: out.append(a+(b-a)*((p-acc)/max(l,1e-6))); break
    out=np.array(out,np.int32); im=img.copy()
    if len(out)>1:
        gl=im.copy(); cv2.polylines(gl,[out],False,(40,60,255),34,cv2.LINE_AA); gl=cv2.GaussianBlur(gl,(0,0),12)
        im=cv2.addWeighted(im,0.55,gl,0.45,0); cv2.polylines(im,[out],False,(50,70,255),11,cv2.LINE_AA)
        hx,hy=out[-1]; cv2.circle(im,(int(hx),int(hy)),16,(255,255,255),-1,cv2.LINE_AA); cv2.circle(im,(int(hx),int(hy)),16,(50,70,255),4,cv2.LINE_AA)
    for (x,y) in R.get('pulse',[]):
        x*=1.25;y*=1.25; ph=(u*3)%1; r=int(18+40*ph)
        ov=im.copy(); cv2.circle(ov,(int(x),int(y)),r,(0,215,255),5,cv2.LINE_AA); im=cv2.addWeighted(im,ph,ov,1-ph,0)
    return im

def wrap(d,text,f,maxw):
    lines=[];cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines

def layer(): return Image.new('RGBA',(W,H),(0,0,0,0))
def brand(credit):
    L=layer(); d=ImageDraw.Draw(L)
    d.rectangle((60,50,60+250,50+60),fill=RED); d.text((80,58),'FOCUS 360',font=font('Black',38),fill=WHITE)
    d.rectangle((310,50,310+265,110),fill=(15,15,20,220)); d.text((328,64),'GRAND FORMAT',font=font('SemiBold',30),fill=WHITE)
    if credit:
        f=font('Medium',22); tw=d.textlength(credit,font=f)
        d.rectangle((W-tw-50,H-52,W-20,H-18),fill=(0,0,0,150)); d.text((W-tw-35,H-49),credit,font=f,fill=(230,230,230))
    return L
def lt(text,sub=None):
    L=layer(); d=ImageDraw.Draw(L); f=font('Black',58); fs=font('SemiBold',34)
    lines=wrap(d,text,f,1500); h=len(lines)*70+(56 if sub else 0)+40
    y0=H-120-h; tw=max([d.textlength(l,font=f) for l in lines]+([d.textlength(sub,font=fs)] if sub else []))
    d.rectangle((60,y0,60+tw+80,y0+h),fill=(12,12,18,225)); d.rectangle((60,y0,72,y0+h),fill=RED)
    y=y0+20
    for l in lines: d.text((100,y),l,font=f,fill=WHITE); y+=70
    if sub: d.text((100,y+6),sub,font=fs,fill=(255,200,200))
    return L
def big(text,sub=None,quote=False):
    L=layer(); d=ImageDraw.Draw(L); f=font('Black',78 if not quote else 66); fs=font('SemiBold',38)
    lines=wrap(d,text,f,1400); lh=int(f.size*1.22); h=len(lines)*lh+(80 if sub else 0)+90
    y0=(H-h)//2; d.rectangle((200,y0,W-200,y0+h),fill=(10,10,16,215)); d.rectangle((200,y0,W-200,y0+10),fill=RED)
    y=y0+50
    for l in lines:
        tw=d.textlength(l,font=f); d.text(((W-tw)/2,y),l,font=f,fill=WHITE); y+=lh
    if sub:
        tw=d.textlength(sub,font=fs); d.text(((W-tw)/2,y+18),sub,font=fs,fill=(255,190,190))
    return L
def stat(title,rows,sub):
    L=layer(); d=ImageDraw.Draw(L); ft=font('Black',54); fr=font('Bold',62); fs=font('Medium',30)
    h=110+len(rows)*100+70; bw=max([d.textlength(r,font=fr) for r in rows]+[d.textlength(title,font=ft)])+140; x0=W-80-max(780,int(bw)); y0=(H-h)//2
    d.rectangle((x0,y0,W-80,y0+h),fill=(10,10,16,225)); d.rectangle((x0,y0,W-80,y0+90),fill=RED)
    d.text((x0+40,y0+14),title,font=ft,fill=WHITE); y=y0+120
    for r in rows: d.rectangle((x0+40,y+22,x0+56,y+38),fill=RED); d.text((x0+80,y),r,font=fr,fill=WHITE); y+=100
    d.text((x0+40,y+10),sub,font=fs,fill=(200,200,200)); return L
def timeline(title,items,sub):
    L=layer(); d=ImageDraw.Draw(L); ft=font('Black',52); fy=font('Black',50); fx=font('SemiBold',38); fs=font('Medium',28)
    d.rectangle((120,160,W-120,H-150),fill=(10,10,16,230)); d.rectangle((120,160,W-120,250),fill=RED)
    d.text((160,176),title,font=ft,fill=WHITE)
    x0,x1=280,W-280; y=500; d.line((x0,y,x1,y),fill=(255,255,255),width=6)
    n=len(items)
    for i,(yr,txt) in enumerate(items):
        x=x0+(x1-x0)*i/(n-1); d.ellipse((x-18,y-18,x+18,y+18),fill=RED,outline=WHITE,width=4)
        tw=d.textlength(yr,font=fy); d.text((x-tw/2,y-90),yr,font=fy,fill=(255,215,0))
        ly=y+50
        for l in wrap(d,txt,fx,(x1-x0)/(n-1)-20):
            tw=d.textlength(l,font=fx); d.text((x-tw/2,ly),l,font=fx,fill=WHITE); ly+=48
    d.text((160,H-200),sub,font=fs,fill=(200,200,200)); return L
def endcard():
    L=layer(); d=ImageDraw.Draw(L)
    d.rectangle((W//2-330,330,W//2+330,450),fill=RED); f=font('Black',84); t='FOCUS 360'
    d.text(((W-d.textlength(t,font=f))/2,340),t,font=f,fill=WHITE)
    f2=font('Bold',60); t='Abonnez-vous à Focus 360'; d.text(((W-d.textlength(t,font=f2))/2,520),t,font=f2,fill=WHITE)
    f3=font('Medium',36); t='Le journal France, Algérie, Maroc, chaque jour'; d.text(((W-d.textlength(t,font=f3))/2,620),t,font=f3,fill=(220,220,220))
    return L

def toarr(L):
    a=np.array(L); return cv2.cvtColor(a[:,:,:3],cv2.COLOR_RGB2BGR).astype(np.float32), a[:,:,3:4].astype(np.float32)/255

PLAN=json.load(open(B+'plan.json'))
def render(part, out):
    P=PLAN[part]; dur=P['dur']; n=int(round(dur*FPS))
    shots=[]
    for s in P['shots']:
        img=cover(s['img'],s.get('ay',0.5),s.get('blur',False))
        shots.append((s['t'],img,s.get('z','in'),toarr(brand(None if s.get('blur') else CRED[s['img']])),s))
    ovs=[]
    for o in P['ovs']:
        k=o['k']
        L={'lt':lambda:lt(o['text'],o.get('sub')),'big':lambda:big(o['text'],o.get('sub'),o.get('q',False)),
           'stat':lambda:stat(o['text'],o['rows'],o['sub']),'tl':lambda:timeline(o['text'],o['rows'],o['sub']),'end':endcard}[k]()
        ovs.append((o['a'],o['b'],toarr(L)))
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    def shotframe(k,t):
        t0=shots[k][0]; t1=shots[k+1][0] if k+1<len(shots) else dur
        u=min(1,max(0,(t-t0)/max(t1-t0,0.1))); img=shots[k][1]; z=shots[k][2]; sd=shots[k][4]
        if sd.get('route'):
            img=drawroute(img,sd['route'],u)
        sc=1.0+0.08*u if z=='in' else (1.08-0.08*u if z=='out' else 1.06)
        ih,iw=img.shape[:2]; base=max(W/iw,H/ih)*sc
        fx,fy=sd.get('focus',(iw/2,ih/2))
        if sd.get('focus'):  # drift the zoom toward the focus point
            cx=iw/2+(fx-iw/2)*u*0.5; cy=ih/2+(fy-ih/2)*u*0.5
        else: cx,cy=iw/2,ih/2
        if z in('pl','pr'):
            span=(iw*base-W)/2; cx=iw/2+((-1 if z=='pl' else 1)*(u-0.5)*2*span/base)
        tx=W/2-cx*base; ty=H/2-cy*base
        tx=min(0,max(W-iw*base,tx)); ty=min(0,max(H-ih*base,ty))
        M=np.float32([[base,0,tx],[0,base,ty]])
        fr=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR).astype(np.float32)
        c,a=shots[k][3]; return fr*(1-a)+c*a
    XF=0.3
    for i in range(n):
        t=i/FPS
        k=max(j for j,s in enumerate(shots) if s[0]<=t+1e-6)
        fr=shotframe(k,t)
        if k+1<len(shots) and shots[k+1][0]-t<XF:
            w=1-(shots[k+1][0]-t)/XF; fr=fr*(1-w)+shotframe(k+1,shots[k+1][0])*w
        for (oa,ob,(c,a)) in ovs:
            if oa<=t<ob:
                al=min(1,(t-oa)/0.25,(ob-t)/0.25); fr=fr*(1-a*al)+c*a*al
        if t<0.2 and P.get('fadein'): fr*=t/0.2
        if dur-t<0.3: fr*=max(0,(dur-t)/0.3)
        p.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); r=p.wait()
    if r==0: import os; os.replace(out+'.tmp.mp4',out+'.mp4')
    print(part,'done',r)

if __name__=='__main__':
    if sys.argv[1]=='frame':
        part=sys.argv[2]; t=float(sys.argv[3]); PLAN[part]['dur_save']=PLAN[part]['dur']
        P=PLAN[part]; P2=dict(P);
        global_t=t
        k=max(j for j,s in enumerate(P['shots']) if s['t']<=t)
        s=P['shots'][k]; img=cover(s['img'],s.get('ay',0.5),s.get('blur',False))
        ih,iw=img.shape[:2]; base=max(W/iw,H/ih)
        fr=cv2.resize(img,(int(iw*base),int(ih*base)))[:H,:W].astype(np.float32)
        c,a=toarr(brand(None if s.get('blur') else CRED[s['img']])); fr=fr*(1-a)+c*a
        for o in P['ovs']:
            if o['a']<=t<o['b']:
                k2=o['k']; L={'lt':lambda:lt(o['text'],o.get('sub')),'big':lambda:big(o['text'],o.get('sub'),o.get('q',False)),'stat':lambda:stat(o['text'],o['rows'],o['sub']),'tl':lambda:timeline(o['text'],o['rows'],o['sub']),'end':endcard}[k2]()
                c,a=toarr(L); fr=fr*(1-a)+c*a
        cv2.imwrite(sys.argv[4],np.clip(fr,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,85])
    else:
        render(sys.argv[1],B+'scenes/'+sys.argv[1])
