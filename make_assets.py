"""Optional development tool (Linux): regenerate synthetic offline audio with eSpeak and ffmpeg."""
from pathlib import Path
import subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from content import ROOT, load_lessons, audio_name

def generate(task):
    key,i,text=task
    out=ROOT/'assets'/'audio'/audio_name(key,i)
    if out.exists():return
    with tempfile.TemporaryDirectory() as tmp:
        wav=Path(tmp)/'speech.wav'
        subprocess.run(['espeak','-v','en-gb','-s','125','-w',str(wav),text],check=True)
        subprocess.run(['ffmpeg','-threads','1','-nostdin','-loglevel','error','-y','-i',str(wav),'-c:a','libvorbis','-q:a','3',str(out)],check=True)

if __name__=='__main__':
    (ROOT/'assets'/'audio').mkdir(parents=True,exist_ok=True)
    tasks=[]
    for key,l in load_lessons().items():
        tasks.extend((key,i,en) for i,(en,vi) in enumerate(l['words']))
        tasks.append((key,'read',l['passage']))
    with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(generate,tasks))
    print('Audio:',len(tasks))
