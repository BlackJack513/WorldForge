"""Make a 48 kHz mono master, chapter timings and matching subtitles."""
from pathlib import Path
import json,hashlib,subprocess,wave
import numpy as np
import imageio_ffmpeg
root=Path(__file__).resolve().parents[1]
folder=root/'renders'/'edit'
folder.mkdir(exist_ok=True,parents=True)
rows=json.loads((root/'source/narration.json').read_text('utf8'))
audio=[]
times=[]
captions=[]
start=1
def time(f):
    x=round(f/30*1000)
    return f'{x//3600000:02}:{x//60000%60:02}:{x//1000%60:02},{x%1000:03}'
def save(file,x):
    with wave.open(str(file),'wb') as f:
        f.setparams((1,2,48000,0,'NONE',''))
        f.writeframes((np.clip(x,-.97,.97)*32767).astype('<i2').tobytes())
for i,row in enumerate(rows):
    key=hashlib.sha256(row[-1].encode()).hexdigest()[:8]
    src=root/f'renders/voice/{i:02}-{key}.mp3'
    data=subprocess.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-i',str(src),'-ar','48000','-ac','1','-f','f32le','-'])
    x=np.frombuffer(data,dtype='<f4')
    signal=np.flatnonzero(abs(x)>.004)
    begin=max(0,signal[0]-3500)
    x=x[begin:signal[-1]+7750]
    rms=np.sqrt(np.mean(x*x))
    x=x*min(.90/max(abs(x)),.123/rms)
    gap=29 if i==0 else 12 if i in [4,7,10,13,15,18,21,26,27] else 5
    tail=65 if i==27 else 14 if i in [3,6,9,12,14,17,20,25] else 7
    dur=gap+(len(x)+1599)//1600+tail
    audio.append(np.pad(x,(gap*1600,(dur-gap)*1600-len(x))))
    print(i,round(start/30,1),round(dur/30,2),round(20*np.log10(rms),1))
    times.append([start,dur])
    line=row[1]
    words=json.loads(src.with_suffix('.json').read_text('utf8'))
    at=[0]
    if len(line)>16:
        cuts=[n+1 for n,v in enumerate(line) if v in '，。？！' and 4<n<len(line)-4]
        if cuts:at.append(min(cuts,key=lambda p:abs(p-len(line)/2)))
    at.append(len(line))
    markers=[start+gap]
    if len(at)>2:
        count=sum(1 for ch in row[-1][:at[1]] if ch.isalnum())
        n=0
        for t,d,word in words:
            if n>=count:break
            n+=sum(1 for ch in word if ch.isalnum())
        markers.append(start+gap+round(30*(t-begin/48000)) if words else start+dur//2)
    markers.append(start+dur-tail+min(6,tail))
    for a,b,p,q in zip(markers,markers[1:],at,at[1:]):
        assert b>a,(i,a,b)
        captions.append([a,b,line[p:q].strip('，。')])
    start+=dur
save(folder/'yunxi.wav',np.concatenate(audio))
save(folder/'review.wav',np.concatenate([audio[i] for i in (0,5,7,10,15,16,27)]))
(folder/'cuts.json').write_text(json.dumps(dict(times=times,captions=captions),ensure_ascii=False),'utf8')
(root/'showcase.srt').write_text(''.join(f'{j}\n{time(a-1)} --> {time(b-1)}\n{msg}\n\n' for j,(a,b,msg) in enumerate(captions,1)),'utf8')
print('Total',start-1,'frames')

