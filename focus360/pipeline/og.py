import re,sys,subprocess,os
for line in open(sys.argv[1]):
    if not line.strip(): continue
    name,url=line.split()
    try:
        h=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36',url],capture_output=True).stdout.decode('utf8','ignore')
        m=re.search(r'<meta[^>]+(?:property|name)=["\']og:image["\'][^>]+content=["\']([^"\']+)',h) or re.search(r'content=["\']([^"\']+)["\'][^>]+property=["\']og:image',h)
        if not m: print(name,'NO OG',len(h)); continue
        img=m.group(1).replace('&amp;','&')
        subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0','-o','imgs/raw_'+name,img])
        print(name,img[:90],os.path.getsize('imgs/raw_'+name))
    except Exception as e: print(name,'ERR',e)
