"""Same light. 25fps master, dual reframing and original score. Source masters remain local."""
import os,subprocess as sp,tempfile,sys
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
T=Path(tempfile.mkdtemp(prefix="group-"))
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
hold=350-sum(k[2] for k in plan)
def run(*args):
 sp.run(['ffmpeg','-nostdin','-loglevel','error','-y',*map(str,args)],check=True)
def sound():
 sr=48000
 x=np.zeros((sr*14,2))
 rng=np.random.default_rng(221)
 def add(at,dur,pan,wave):
  begin=round(at*sr); end=min(len(x),begin+int(dur*sr)); t=np.arange(end-begin)/sr
  snd=wave(t)*np.minimum(1,(t[-1]-t)*80)
  x[begin:end]+=snd[:,None]*np.sqrt([1-pan,pan])
 def noise(t,f=1000):
  return signal.sosfilt(signal.butter(2,f,fs=sr,output='sos'),rng.normal(size=len(t)))
 def note(t,f,d):
  return (1-np.exp(-t*95))*np.exp(-t/d)*sum(v*np.sin(2*np.pi*f*j*t+0.21*j) for j,v in [(1,1),(2.002,.23),(3.017,.09),(4.13,.035)])
 for at,fs in [(0,[55,110,164.81,246.94]),(2.72,[73.42,110,220,329.63]),(6.28,[65.4,130.81,196,293.66]),(9.36,[82.41,123.47,185]),(11.6,[55,110,164.81,246.94])]:
  for i,f in enumerate(fs):
   add(at,4,.22+i*.14,lambda t:.116*(np.sin(t*f*6.283)+.6*np.sin(t*(f+.38)*6.283))*(1-np.exp(-t*9))*np.exp(-t*.95))
 cuts=np.cumsum([0]+[k[2] for k in plan])/25
 for j,at in enumerate(cuts):
  big=j in [0,2,4,7,9,11]
  add(at,1.1,.5,lambda t:(.49 if big else .18)*np.exp(-t*(6 if big else 12))*np.sin(6.283*(t*53+3.1*(1-np.exp(-t*30)))))
  add(at,.25,.42 if j%2 else .6,lambda t:.14*noise(t,6700)*np.exp(-t*84))
  if j in (2,5,7,9,11):
   add(at-.62,1.45,.37 if j%2 else .66,lambda t:.54*noise(t,1800)*np.exp(-np.abs(t-.62)*6.8))
   add(at,1,.52,lambda t:.13*noise(t,450)*np.exp(-t*3))
 for at,f in [(0,220),(1.32,329.63),(2.72,493.88),(4.4,440),(5.2,293.66),(6.32,329.63),(7.16,392),(7.92,440),(8.76,659.26),(9.4,493.88),(10.6,329.63),(11.6,220),(11.88,329.63),(12.16,493.88)]:
  for r in range(3):
   add(at+r*.23,2.35,[.5,.27,.66][r],lambda t:.2*(.26**r)*note(t,f,.54))
 x=np.tanh(x*1.42)
 x[-24000:]*=np.linspace(1,0,24000)[:,None]
 wavfile.write(T/'score.wav',sr,(x*30700).astype('int16'))
def crop(shot,w,h):
 s,start,n,cx,cy,l,p=shot
 a,b=(1080,1920) if s==H else (1920,1080)
 cw,ch=(l,round(l*h/w)) if w>h else (round(p*w/h),p)
 cw,ch=min(a,cw)//2*2,min(b,ch)//2*2
 left=max(0,min(a-cw,cx-cw//2))//2*2
 top=max(0,min(b-ch,cy-ch//2))//2*2
 return f'crop={cw}:{ch}:{left}:{top},scale={w}:{h}:flags=lanczos,setsar=1,fps=25,format=yuv420p'
def mp(crf): return ['-c:v','libx264','-preset','fast','-crf',str(crf),'-pix_fmt','yuv420p','-movflags','+faststart']
def cut(shots,w,h,path,end=False):
 inputs=[];filters=[]
 for j,s in enumerate(shots):
  inputs+=['-ss',s[1]/25,'-t',s[2]/25,'-i',s[0]]
  filters.append(f'[{j}:v]'+crop(s,w,h)+f',trim=end_frame={s[2]},setpts=PTS-STARTPTS[v{j}]')
 n=len(shots)
 if end:
  # A split at S, the centre of the wordmark, resolves into a single signature.
  j=n;n+=1
  inputs+=['-loop','1','-framerate','25','-t',hold/25,'-i',T/'lock.png','-i',T/'score.wav']
  filters.append(f"[{j}:v]scale={w}:{h},pad=iw:ih+160:0:80:color=0x09090a,split[aa][bb];[aa]crop=iw/2:ih-160:0:'80+72*pow(max(0,1-n/11),3)'[left];[bb]crop=iw/2:ih-160:iw/2:'80-72*pow(max(0,1-n/11),3)'[right];[left][right]hstack,format=yuv420p,setsar=1,fade=t=in:s=0:n=4,fade=t=out:s={hold-9}:n=9[v{j}]")
 filters.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[final]')
 run(*inputs,'-filter_complex',';'.join(filters),'-map','[final]',*(['-map',f'{n}:a:0','-c:a','aac','-b:a','128k'] if end else ['-an']),*mp(24 if end else 25),D/path)
def title(w,h):
 word=(D/'RASMY.svg').read_text().split('<g ',1)[1].split('</svg>')[0].replace('#151619','#ffffff')
 z=w*(.36 if w>h else .69)/529
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#09090a"/><g transform="translate({w/2} {h/2}) scale({z}) translate(-257 -84)"><g '+word+'<text x="264" y="187" font-family="Helvetica" font-weight="500" font-size="32" text-anchor="middle" fill="white" letter-spacing="15">GROUP</text></g></svg>'
 sp.run(['rsvg-convert','-o',str(T/'lock.png')],input=svg.encode(),check=True)
def still(s,t,w,h,file):
 run('-ss',t,'-i',s[0],'-vf',crop(s,w,h),'-frames:v',1,'-q:v',2,D/(file+'.jpg'))
sound()
for w,h,f in [(1280,720,'connection'),(608,1080,'portrait')]:
 title(w,h)
 cut(plan,w,h,f+'.mp4',True)
run('-ss',1.36,'-i',H,'-vf','crop=672:378:0:421,scale=1280:720','-frames:v',1,'-q:v',2,D/'beam.jpg')
still(plan[2],35.08,1280,720,'rig')
still(plan[2],35.84,1280,720,'opening')
still(plan[0],.66,1120,630,'blue')
still(plan[8],49.6,1120,630,'guest')
still(plan[9],12.88,928,522,'red')
still(plan[-1],4.24,1120,630,'gold')
cut([plan[0],plan[1],plan[4],plan[9],(H,335,34,540,932,1080,1920)],832,468,'haval.mp4')
cut([plan[-1],plan[6],plan[7],plan[2],plan[8],(M,1105,13,940,510,1860,1080)],832,468,'morshedy.mp4')
run('-i',K,'-t',6.9,'-vf','scale=832:468','-an',*mp(23),D/'king.mp4')
run('-ss',1.36,'-t',3,'-i',D/'connection.mp4','-vf','scale=960:540,setsar=1','-an',*mp(20),D/'match.mp4')
print(T)



