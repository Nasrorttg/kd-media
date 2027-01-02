import json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/usr/share/fonts/opentype/inter/Inter-'
f=lambda w,s:ImageFont.truetype(F+w+'.otf',s)
G=json.load(open('/home/claude/ne50.geojson'))
W,H=1920,1080
HL=[]
def mk(name,lon0,lon1,lat0,lat1,cities,route,dashed,labels,scale_lbl=None,anim=True):
    im=Image.new('RGB',(W,H),(14,20,30)); d=ImageDraw.Draw(im)
    sx=W/(lon1-lon0); sy=H/(lat1-lat0); s=min(sx,sy)
    cx=(lon0+lon1)/2; cy=(lat0+lat1)/2
    P=lambda lo,la:(W/2+(lo-cx)*s, H/2-(la-cy)*s*1.0)
    for ft in G['features']:
        nm=ft['properties'].get('ADMIN') or ft['properties'].get('NAME')
        g=ft['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for poly in polys:
            pts=[P(x,y) for x,y in poly[0]]
            fill=(196,150,96) if nm=='Algeria' else ((120,140,90) if nm in HL else (44,52,66))
            d.polygon(pts,fill=fill,outline=(90,100,120))
    # route glow
    rp=[P(*c) for c in route]
    if anim:
        import json as _j; _j.dump({'pts':rp,'pulse':[P(lo,la) for nm,lo,la,big in cities if big]},open(f'imgs/route_{name}.json','w'))
    if not anim:
        glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.line(rp,fill=(255,60,40,255),width=22,joint='curve')
        glow=glow.filter(ImageFilter.GaussianBlur(10)); im.paste(glow,(0,0),glow); d=ImageDraw.Draw(im)
        d.line(rp,fill=(255,70,50),width=9,joint='curve')
    if dashed:
        dp=[P(*c) for c in dashed]
        for (x0,y0),(x1,y1) in zip(dp,dp[1:]):
            n=int(((x1-x0)**2+(y1-y0)**2)**.5/18)
            for i in range(0,n,2):
                a=i/n;b=min(1,(i+1)/n); d.line([(x0+(x1-x0)*a,y0+(y1-y0)*a),(x0+(x1-x0)*b,y0+(y1-y0)*b)],fill=(250,250,250),width=6)
    for nm,lo,la,big in cities:
        x,y=P(lo,la); r=16 if big else 11
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,215,0) if big else (255,255,255),outline=(20,20,20),width=3)
        fs=f('Black',46 if big else 38); d.text((x+r+12,y-28),nm,font=fs,fill=(255,255,255),stroke_width=5,stroke_fill=(10,10,10))
    for txt,lo,la,sz in labels:
        x,y=P(lo,la); d.text((x,y),txt,font=f('Bold',sz),fill=(170,180,200),anchor='mm')
    if scale_lbl:
        d.rectangle((60,H-150,int(d.textlength(scale_lbl,font=f('Black',52)))+130,H-60),fill=(10,10,14)); d.text((90,H-138),scale_lbl,font=f('Black',52),fill=(255,215,0))
    im.save(f'imgs/raw_{name}','JPEG',quality=92)






HL[:]=['Iran']
mk('mapi',28,62,18,42,[("Téhéran",51.39,35.69,True),("Ispahan",51.67,32.65,False),("Machhad",59.6,36.3,False),("Tel-Aviv",34.78,32.08,False),("Doha",51.53,25.29,False),("Riyad",46.72,24.71,False)],[(51.39,35.69),(51.39,35.69)],None,[("IRAN",55,31.5,50),("GOLFE",51.2,27.6,34),("ARABIE SAOUDITE",44,22,34)],None,anim=False)
HL[:]=['Switzerland','France']
mk("mapg",-3,15,33,50,[("Genève",6.14,46.2,True),("Sétif",5.41,36.19,True),("Alger",3.06,36.75,False),("Paris",2.35,48.86,False)],[(6.14,46.2),(6.6,43.5),(6.0,39.5),(5.41,36.19)],None,[("FRANCE",2.5,47,42),("SUISSE",8.6,47.1,34),("MÉDITERRANÉE",6.5,39.8,36)],"Aucun vol direct aujourd'hui")
