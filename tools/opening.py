"""Prepare the silent responsive homepage loop from the owner's 2560 x 1440, 24 fps master."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
out = root / 'dist' if (root/'dist'/'RASMY.svg').exists() else root
source = Path(sys.argv[1])
# Start and exclusive end in frames, followed by wide and portrait compositions.
# Keep the running horse in the lower third. The still figure at the end cuts back to motion.
shots = [
    (28, 73, (2048,1152,426,66), (756,1344,798,0)),
    (73, 98, (1936,1088,420,38), (684,1216,1004,0)),
    (98,116, (1824,1026,416,64), (684,1216,864,0)),
    (116,146,(2016,1134,416,158), (738,1312,966,72)),
    (222,246,(2080,1170,414,74), (774,1376,1034,24)),
    (287,329,(1760,990,420,156), (666,1184,816,30)),
    (546,608,(1712,962,422,88), (684,1216,938,4)),
]

def export(name, w, h, portrait):
    filters=[]
    inputs=[]
    for i,(start,end,wide,tall) in enumerate(shots):
        cw,ch,x,y = tall if portrait else wide
        inputs.extend(['-ss',f'{start/24:.7f}','-i',str(source)])
        filters.append(f'[{i}:v]trim=end_frame={end-start},setpts=PTS-STARTPTS,crop={cw}:{ch}:{x}:{y},scale={w}:{h}:flags=lanczos,setsar=1,format=yuv420p[v{i}]')
    filters.append(''.join(f'[v{i}]' for i in range(len(shots)))+f'concat=n={len(shots)}:v=1:a=0[hero]')
    video = out / (name+'.mp4')
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y',*inputs,
        '-filter_complex',';'.join(filters),'-map','[hero]','-map_metadata','-1','-an','-c:v','libx264',
        '-preset','fast','-crf','21','-g','48','-pix_fmt','yuv420p','-movflags','+faststart',str(video)],check=True)
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',str(video),'-frames:v','1',
        '-q:v','2',str(out/('opening-tall.jpg' if portrait else 'opening.jpg'))],check=True)

export('connection',1440,810,False)
export('portrait',720,1280,True)
