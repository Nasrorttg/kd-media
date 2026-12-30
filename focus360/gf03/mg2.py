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




HL[:]=[]
mk('mapj',4.55,7.25,35.85,37.1,[("Port de Djen Djen",5.90,36.82,True),("El Eulma",5.69,36.15,True),("Texenna",5.79,36.66,False),("Mila",6.26,36.45,False),("Sétif",5.41,36.19,False),("Grarem Gouga",6.33,36.52,False),("Constantine",6.61,36.36,False)],
 [(5.90,36.81),(5.84,36.76),(5.79,36.66),(5.86,36.57),(5.80,36.45),(5.73,36.30),(5.69,36.15)],[(5.90,36.81),(6.27,36.75),(6.33,36.52)],[("MER MÉDITERRANÉE",5.6,37.0,44)],None)
HL[:]=['Germany']
mk('maph',-14,18,29.5,57,[("Djen Djen",5.90,36.82,True),("Hambourg",9.99,53.55,True)],
 [(5.9,36.86),(2,37.4),(-2,36.4),(-5.6,35.95),(-9.6,37.5),(-9.8,43),(-5.5,48.3),(-1,50),(2,51.2),(4.5,52.6),(8.3,54),(9.95,53.6)],None,[("ALGÉRIE",3,32.6,46),("ALLEMAGNE",11,51,40),("FRANCE",2.5,46.8,40)],None)
