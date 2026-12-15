
import asyncio, sys, json, time, os
from pathlib import Path
from muse_ai import MuseAuth
from muse_ai.client import MuseClient
from muse_ai.media import extract_video_refs

async def connect(state):
    c = MuseClient(MuseAuth(state_dir=state), state_dir=state); await c.connect(); return c

async def safe_close(c):
    try: await c.close()
    except Exception: pass

async def fetch(state, key, out):
    c = await connect(state)
    try:
        h = await c.history(limit=80)
        refs = [r for r in extract_video_refs(h) if key in (r.identity or '') or key in (r.url or '')]
        if not refs: print('NOREF'); return 1
        p = await c.download_video(refs[0], out); print('downloaded', p); return 0
    finally: await safe_close(c)

async def gen(state, prompt, out, timeout=900, images=None):
    c = await connect(state)
    base = {r.identity for r in extract_video_refs(await c.history(limit=80))}
    try:
        await c.chat_stream(prompt=prompt, images=images or [], session_id=None)
    except Exception as e:
        print('stream err (continuing to poll):', repr(e)[:200])
    t0 = time.time(); first=None
    while time.time()-t0 < timeout:
        await asyncio.sleep(6)
        try:
            h = await c.history(limit=80)
        except Exception as e:
            print('poll err, reconnect:', repr(e)[:120]); await safe_close(c)
            try: c = await connect(state)
            except Exception as e2: print('reconnect fail', repr(e2)[:120])
            continue
        txt=json.dumps(h,ensure_ascii=False)[-3000:]
        if 'giới hạn' in txt or 'usage limit' in txt.lower() or 'daily video' in txt.lower() or 'reached your daily' in txt.lower():
            print('DAILY_LIMIT'); await safe_close(c); return 3
        new = [r for r in extract_video_refs(h) if r.identity not in base]
        if new:
            first = first or time.time()
            if time.time()-first > 6:
                p = await c.download_video(new[0], out); print('downloaded', p, new[0].identity); await safe_close(c); return 0
    print('TIMEOUT'); await safe_close(c); return 2

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'fetch': sys.exit(asyncio.run(fetch(sys.argv[2], sys.argv[3], sys.argv[4])))
    if mode == 'gen': sys.exit(asyncio.run(gen(sys.argv[2], open(sys.argv[3]).read(), sys.argv[4])))
