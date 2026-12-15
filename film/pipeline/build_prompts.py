import json,re
D='/home/user/film'
rows=json.load(open(D+'/jobs_raw.json'))
LOCK={
'LENA':"Lena: 34-year-old woman, dark brown hair in a low tight bun, pale skin, grey wool turtleneck under a charcoal 1980s skirt suit, small gold stud earrings",
'HALE':"Hale: 63-year-old heavy-set American man, ruddy face, thin white hair combed back, navy three-piece suit, loosened red tie, reading glasses on a cord",
'VOLKOV':"Volkov: 58-year-old lean Russian man, silver crew cut, thin grey moustache, deep-set grey eyes, black double-breasted suit, small enamel lapel pin, very still posture",
'LEBEDEV':"Lebedev: 47-year-old Russian man, tired kind eyes, messy dark greying hair, five o'clock shadow, brown corduroy jacket, wide 1970s tie, cigarette in hand",
'REID':"Reid: 45-year-old American woman, short ash-blond hair, sharp face, camel trench coat over black turtleneck",
'LINDQVIST':"Lindqvist: 71-year-old Finnish man, tall and thin, short white beard, long grey wool coat or cardigan, round steel glasses",
'AINO':"Aino: 19-year-old Finnish girl, blond braid, black maid uniform with white apron, grey wool shawl",
'TOM':"Tom: 27-year-old American man, short dark hair, thin, bruised cheekbone, olive US Navy flight jacket"}
SETS=[('WINTER SALON',"a 1910s grand hotel salon: long oak table, two small desk flags at the head of the table: the American stars-and-stripes flag and the red Soviet flag with gold hammer and sickle (no British flag), crystal chandelier, tall frosted windows, oak panelling"),
('DINING',"a vast 1910s hotel dining hall, unused chairs covered in white sheets, one long table lit by candles and a fireplace"),
('LENA',"a small attic hotel room: iron bed, grey wool blanket, cast-iron radiator, frost on the inside of the window, one brass lamp"),
('ICEBREAKER',"a small black icebreaker boat crossing a frozen white lake in Finland toward an island with a huge yellow 1910s grand hotel"),
('LIBRARY',"a hotel library with floor-to-ceiling books, a fire, two leather armchairs"),
('STUDY',"a small old study with a shortwave radio, a samovar, a wall of framed summer photos"),
('KITCHEN',"an old hotel kitchen: glowing iron range, copper pans, butcher block"),
('BALCONY',"a narrow stone balcony on a grand hotel facade above an endless frozen lake"),
('SECRETARIAT',"an old billiard room used as an office: green baize table covered with files, a 1980s electric typewriter"),
('VOLKOV',"a large cold hotel suite, chessboard by a black window, one lamp"),
('STAIRCASE',"a grand dark-wood hotel staircase landing with a tall window"),
('DOCK',"a wooden dock on a frozen lake in front of a grand hotel, a small black icebreaker boat"),
('EXCHANGE',"a vast frozen lake at dawn, ice like glass, black cars on both shores"),
('ICE',"a vast frozen lake at dawn, ice like glass, black cars on both shores"),
('STORM',"a 1910s grand hotel on an island in a frozen lake during a violent snowstorm"),
('SIGNING',"the 1910s hotel salon with a long oak table, candles, two leather folders")]
LOOK="Shot on 35mm film, anamorphic lens look, fine film grain, muted steel-blue palette with warm tungsten practical lights, visible breath in cold rooms, December 1983 Finland, Cold War political drama, photorealistic, cinematic. No subtitles, no on-screen text, no logos."
def setdesc(s):
    u=s.upper()
    for k,v in SETS:
        if k in u: return v
    return ''
NAMES=list(LOCK)
jobs=[]
for r in rows:
    c=r['c']
    if 'no readable text' in c: c=re.sub(r'"[^"]*"','',c)
    found=[]
    for n in NAMES:
        m=re.search(r'\b'+n+r"\b",c)
        if not m and n=='TOM' and 'Polaroid' not in c: m=re.search(r"\bTom\b",c)
        if m: found.append((m.start(),n))
    refs=[n for _,n in sorted(found)][:3]
    lang=(" Characters speak ONLY the exact quoted lines aloud, with accurate lip sync; lines marked 'in RU' or written in Cyrillic are spoken in natural Russian, all other lines in natural English. Nobody else speaks.") if ('"' in c) else " No dialogue."
    head="Generate a 10-second 16:9 landscape video"
    if refs: head+=". The attached photos are identity references only for "+', '.join(n.title() for n in refs)+" (keep exactly the same face, hair and costume); do not copy the photo framing or background. Video"
    p=(f"{head}: {r['shot']} shot, {r['move']}. Setting: {setdesc(r['set'])} ({r['set']}). "
       + (" Characters: "+"; ".join(LOCK[n] for n in refs)+"." if refs else "")
       + f" Action: {c}{lang} Lighting: {r['light']}. {LOOK}")
    jobs.append({'id':r['id'],'prompt':p,'refs':refs})
OVR={'CO-15':"Generate a 10-second 16:9 landscape video: Extreme close-up, 100mm macro, top-down, locked camera. A woman's hand in a camel trench coat sleeve writes one short word with a ballpoint pen on a small paper notepad resting on an oak table; the handwriting is soft and unreadable. Cold grey window light. No dialogue. Shot on 35mm film, fine film grain, muted steel-blue palette, December 1983, photorealistic, cinematic. No subtitles, no logos."}
for j in jobs:
    if j['id'] in OVR: j['prompt']=OVR[j['id']]; j['refs']=[]
json.dump(jobs,open(D+'/jobs.json','w'),ensure_ascii=False)
print(len(jobs))
