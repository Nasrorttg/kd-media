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
mk('mapl',-3.5,12.5,19.5,38.2,[("Alger",3.06,36.75,True),("Laghouat",2.87,33.80,True),("Ghardaïa",3.67,32.49,False),("El Ménéa",2.88,30.58,False),("In Salah",2.47,27.19,False),("Tamanrasset",5.52,22.79,True)],
 [(2.87,33.80),(3.2,33.2),(3.67,32.49),(3.3,31.5),(2.88,30.58),(2.7,28.9),(2.47,27.19),(3.75,25.28),(4.6,24.0),(5.52,22.79)],[(3.06,36.75),(2.85,35.70),(3.26,34.67),(2.87,33.80)],[("MER MÉDITERRANÉE",3.5,37.6,36),("1 575 km de voie nouvelle",6.5,29.5,40)],None)
HL[:]=['Niger']
mk('maps',-3,15,12,38,[("Alger",3.06,36.75,False),("Tamanrasset",5.52,22.79,True),("In Guezzam",5.77,19.57,False),("Arlit",7.38,18.74,False),("Niamey",2.11,13.51,True)],
 [(5.52,22.79),(5.77,19.57),(5.8,19.37),(7.38,18.74)],[(3.06,36.75),(2.87,33.80),(2.88,30.58),(2.47,27.19),(5.52,22.79)],[("ALGÉRIE",1.0,30,44),("NIGER",10.5,16.5,42)],None)
HL[:]=['France']
mk('mapf',-6,11,41,52,[("Lille",3.06,50.63,True),("Paris",2.35,48.86,False),("Lyon",4.84,45.76,False),("Marseille",5.37,43.30,True)],
 [(3.06,50.63),(2.35,48.86),(4.84,45.76),(5.37,43.30)],None,[("FRANCE",0.5,46.5,44)],None)
HL[:]=[]
mk('mapw',-11,12,19,38,[("Alger",3.06,36.75,False),("Béchar",-2.22,31.62,True),("Tindouf",-8.15,27.67,False),("Gara Djebilet",-7.2,26.75,True),("Laghouat",2.87,33.80,False),("Tamanrasset",5.52,22.79,True)],
 [(2.87,33.80),(3.67,32.49),(2.88,30.58),(2.47,27.19),(5.52,22.79)],[(-2.22,31.62),(-5.0,29.6),(-8.15,27.67),(-7.2,26.75)],[("950 km : réalisée",-6.2,28.9,36),("1 575 km : en chantier",5.5,29.5,38)],None)
