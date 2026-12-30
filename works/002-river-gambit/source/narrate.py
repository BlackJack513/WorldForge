"""Synthesize only the public script, one take per shot. No project data is sent."""
import asyncio,json,hashlib,random
from pathlib import Path
import edge_tts
root=Path(__file__).resolve().parents[1]
script=json.loads((root/'source/narration.json').read_text('utf-8'))
out=root/'renders/voice'
out.mkdir(parents=True,exist_ok=True)
async def main():
    sem=asyncio.Semaphore(2)
    async def take(i,row):
        text=row[-1]
        key=hashlib.sha256(text.encode()).hexdigest()[:8]
        target=out/f'{i:02}-{key}.mp3'
        if target.exists() and target.stat().st_size>2048:return
        tmp=target.with_suffix('.part')
        async with sem:
            for n in range(7):
                try:
                    speech=edge_tts.Communicate(text,'zh-CN-YunxiNeural',rate='-5%',boundary='WordBoundary')
                    timing=[]
                    with tmp.open('wb') as f:
                        async for item in speech.stream():
                            if item['type']=='audio':f.write(item['data'])
                            if item['type']=='WordBoundary':timing.append([item['offset']/1e7,item['duration']/1e7,item['text']])
                    assert tmp.stat().st_size>2048
                    target.with_suffix('.json').write_text(json.dumps(timing,ensure_ascii=False),'utf8')
                    tmp.replace(target)
                    print('Yunxi',i,target.stat().st_size,flush=True)
                    return
                except Exception as e:
                    print(i,n,type(e).__name__,flush=True)
                    await asyncio.sleep(1+n+random.random())
            raise RuntimeError(i)
    await asyncio.gather(*(take(i,row) for i,row in enumerate(script)))
if __name__=='__main__':asyncio.run(main())
