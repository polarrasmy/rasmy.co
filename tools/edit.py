"""Build project excerpts and the interactive light cut. For the homepage use opening.py."""
import subprocess as sp,sys
from pathlib import Path
D=Path("dist") if (Path("dist")/"RASMY.svg").exists() else Path(".")
H,M,K=sys.argv[1:]
# source, first frame, length, optical focus (x,y), landscape width or ratio, portrait height
plan=[(H,0,33,540,913,1080,1920),
(H,34,34,321,591,696,1236),
(M,873,42,844,382,1356,778),
(M,947,20,916,495,1760,1030),
(H,203,28,592,866,1080,1760),
(M,282,21,1060,561,1920,1080),
(M,503,19,990,415,1810,1080),
(M,578,21,860,492,1884,1080),
(M,1236,16,1270,440,1752,960),
(H,304,30,530,820,1080,1830),
(M,92,26,870,484,1630,1040)]
def run(*args):
 sp.run(['ffmpeg','-nostdin','-loglevel','error','-y',*map(str,args)],check=True)
def crop(shot,w,h):
 s,start,n,cx,cy,l,p=shot
 a,b=(1080,1920) if s==H else (1920,1080)
 cw,ch=(l,round(l*h/w)) if w>h else (round(p*w/h),p)
 cw,ch=min(a,cw)//2*2,min(b,ch)//2*2
 left=max(0,min(a-cw,cx-cw//2))//2*2
 top=max(0,min(b-ch,cy-ch//2))//2*2
 return f'crop={cw}:{ch}:{left}:{top},scale={w}:{h}:flags=lanczos,setsar=1,fps=25,format=yuv420p'
def mp(crf): return ['-c:v','libx264','-preset','fast','-crf',str(crf),'-pix_fmt','yuv420p','-movflags','+faststart']
def cut(shots,w,h,path):
 inputs=[];filters=[]
 for j,s in enumerate(shots):
  inputs+=['-ss',s[1]/25,'-t',s[2]/25,'-i',s[0]]
  filters.append(f'[{j}:v]'+crop(s,w,h)+f',trim=end_frame={s[2]},setpts=PTS-STARTPTS[v{j}]')
 n=len(shots)
 filters.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[final]')
 run(*inputs,'-filter_complex',';'.join(filters),'-map','[final]','-an',*mp(25),D/path)
def still(s,t,w,h,file):
 run('-ss',t,'-i',s[0],'-vf',crop(s,w,h),'-frames:v',1,'-q:v',2,D/(file+'.jpg'))
run('-ss',1.36,'-i',H,'-vf','crop=672:378:0:421,scale=1280:720','-frames:v',1,'-q:v',2,D/'beam.jpg')
still(plan[2],35.08,1280,720,'rig')
still(plan[0],.66,1120,630,'blue')
still(plan[8],49.6,1120,630,'guest')
still(plan[9],12.88,928,522,'red')
still(plan[-1],4.24,1120,630,'gold')
cut([plan[0],plan[1],plan[4],plan[9],(H,335,34,540,932,1080,1920)],832,468,'haval.mp4')
cut([plan[-1],plan[6],plan[7],plan[2],plan[8],(M,1105,13,940,510,1860,1080)],832,468,'morshedy.mp4')
run('-i',K,'-t',6.9,'-vf','scale=832:468','-an',*mp(23),D/'king.mp4')
cut([plan[1],(M,873,41,844,382,1356,778)],960,540,'match.mp4')
