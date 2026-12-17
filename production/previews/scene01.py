"""Run from production with Python, Pillow, NumPy, SciPy and FFmpeg."""
from PIL import Image
import numpy as np, subprocess as sp, tempfile, pathlib
from scipy import signal
from scipy.io.wavfile import write
R=48000
T=np.arange(18*R)/R
rng=np.random.default_rng(42)
mix=np.zeros((len(T),2))
def add(at,w,pan=0):
 i=round(at*R)
 w=w[:len(T)-i]
 mix[i:i+len(w)]+=w[:,None]*[1-pan,1+pan]
def tone(at,f,g,decay=1,attack=.012,pan=0):
 t=T[:int(R*decay*6)]
 add(at,g*np.sin(2*np.pi*f*t)*np.exp(-t/decay)*(1-np.exp(-t/attack)),pan)
def noise(t,l,h):
 w=signal.sosfilt(signal.butter(3,[l,h],fs=R,btype='band',output='sos'),rng.normal(size=len(t)))
 return w/np.std(w)
for p in [-.54,.54]:
 add(0,noise(T,290,3800)*.009*np.interp(T,[0,5.6,6.6,10,12,15,18],[1,1,.48,.48,.13,.1,.2]),p)
 add(0,noise(T,95,390)*.005,p)
for i,ch in enumerate([[146.83,220,277.18,369.99],[123.47,185,220,293.66],[98,146.83,246.94,369.99],[110,164.81,246.94,293.66]]):
 for j,f in enumerate(ch):
  tone(.12+i*2.65+j*.17,f,.052,1.9,.34,(j-1.5)*.24)
for i,n in enumerate([74,76,78,81,76,73,71,74,78,83,81,76]):
 f=440*2**((n-69)/12)
 for h,g in [(1,.061),(2,.014),(3,.005)]:
  tone(.65+.83*i,h*f,g,.94/h,.019,.24*np.sin(i))
for i in range(8):
 for h,g in [(1,.09),(2.01,.047),(2.68,.026),(4.1,.013),(6.1,.008)]:
  tone(11+i*.84,220*h,g,1.25/h**.55,.004,.26)
t=T[:R]
add(13.55,noise(t,800,2300)*.018*np.sin(np.pi*t)**3)
for j,f in enumerate([146.83,220,293.66,440,587.33,880,1174.66]):
 tone(15.06,f,.12/(1+j*.35),3,.25,(-1)**j*.32)
for at in rng.uniform(15.6,18,170):
 t=T[:4800]
 add(at,noise(t,650,3600)*rng.uniform(.016,.052)*np.exp(-t/.017)*min(1,(at-15.6)*1.6),rng.uniform(-.85,.85))
for j in range(2):
 ir=noise(T[:R],150,4900)*np.exp(-T[:R]*5)
 mix[:,j]+=.22*signal.fftconvolve(mix[:,j],ir/np.linalg.norm(ir))[:len(T)]
mix*=np.interp(T,[0,.4,17.55,18],[0,1,1,0])[:,None]
with tempfile.TemporaryDirectory() as d:
 audio=d+'/temp.wav'
 write(audio,R,(mix*27000/abs(mix).max()).astype('int16'))
 glow='shots/S01-B03-SH02/shared-glow-v06.mp4'
 proc=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -i'.split()+[glow,'-i',audio,'-filter_complex','[0:v]format=yuv420p,setsar=1[a];[a][1:v]concat=n=2:v=1:a=0[v]','-map','[v]','-map','2:a']+'-c:v libx264 -crf 17 -r 24 -c:a aac -b:a 192k -movflags +faststart previews/scene-01-v01.mp4'.split(),stdin=sp.PIPE)
 for j,(count,hold,push,x,y) in enumerate([(144,48,.105,.76,.32),(120,8,.053,.54,.56),(96,0,.071,.5,.5)],1):
  im=Image.open(next(pathlib.Path(f'shots/S01-B0{j}-SH01').glob('*.png'))).convert('RGB')
  for k in range(count):
   t=max(0,(k-hold)/(count-1-hold))
   w=1672/(1+push*t*t*(3-2*t))
   h=w*9/16
   frame=im.transform((1280,720),Image.Transform.AFFINE,(w/1280,0,(1672-w)*x,0,h/720,(941-h)*y),Image.Resampling.BICUBIC)
   proc.stdin.write(frame.tobytes())
 proc.stdin.close()
 assert proc.wait()==0
