import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/Inter-'
W,H=2400,1350
lon0,lon1,lat0,lat1=-12,16,17.5,38
def P(lo,la): return ((lo-lon0)/(lon1-lon0)*W, (lat1-la)/(lat1-lat0)*H)
g=json.load(open('ne.geojson'))
im=Image.new('RGB',(W,H),(18,34,52)); d=ImageDraw.Draw(im)
dz=None
for f in g['features']:
    geom=f['geometry']; name=f['properties']['ADMIN']
    polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    for poly in polys:
        pts=[P(*c) for c in poly[0]]
        if name=='Algeria': d.polygon(pts,fill=(196,52,48),outline=(255,255,255)); 
        else: d.polygon(pts,fill=(58,64,72),outline=(110,116,124))
# glow labels
def mark(lo,la,label,dx=30,dy=-30):
    x,y=P(lo,la); d.ellipse((x-22,y-22,x+22,y+22),fill=(255,215,0),outline='black',width=4)
    f=ImageFont.truetype(F+'Black.otf',58); d.text((x+dx,y+dy),label,font=f,fill='white',stroke_width=6,stroke_fill='black')
mark(0.17,26.72,'Reggane')
mark(5.06,24.0,'In Ekker',dx=34,dy=-10)
x,y=P(3.06,36.75); d.ellipse((x-12,y-12,x+12,y+12),fill='white'); d.text((x+18,y-30),'Alger',font=ImageFont.truetype(F+'Bold.otf',44),fill='white',stroke_width=4,stroke_fill='black')
x,y=P(2.6,30.5); d.text((x-120,y),'ALGÉRIE',font=ImageFont.truetype(F+'Black.otf',80),fill=(255,235,235),stroke_width=5,stroke_fill=(80,10,10))
im.save('imgs/raw_map',format='JPEG',quality=92); print('ok')
