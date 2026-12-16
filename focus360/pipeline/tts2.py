import json,sys,base64,time,urllib.request,urllib.error,wave
KEYS=[l.strip() for l in open('/home/claude/.sec/keys.txt') if l.strip()]
voice=sys.argv[1]; segs=json.load(open(sys.argv[2]))
PRE="Lis ce texte comme un présentateur de journal télévisé français, clair et posé : "
for name,text in segs.items():
    body=json.dumps({"contents":[{"parts":[{"text":PRE+text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}).encode()
    done=False
    for att in range(8):
        k=KEYS[att%len(KEYS)]
        req=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",data=body,headers={"Content-Type":"application/json","x-goog-api-key":k})
        try:
            d=json.load(urllib.request.urlopen(req,timeout=300))
            pcm=base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data'])
            w=wave.open(f'vo/{name}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(pcm);w.close()
            print(name,'ok',len(pcm)/48000,flush=True);done=True;break
        except urllib.error.HTTPError as e:
            print(name,'HTTP',e.code,e.read()[:150],flush=True);time.sleep(20*(att+1))
        except Exception as e:
            print(name,'ERR',e,flush=True);time.sleep(15)
    if not done: print(name,'FAILED')
