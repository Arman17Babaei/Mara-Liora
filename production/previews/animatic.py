# Run from production with OpenCV, numpy and FFmpeg.
import cv2 as cv, numpy as np, subprocess as sp
from pathlib import Path
from math import sin,cos,pi
cv.setNumThreads(3)
pics={p.stem:cv.imread(str(p)) for p in Path("previews/poses").glob("*.jpg")}
for i,n in enumerate(['city','greet','contact'],1):
 pics[n]=cv.imread(str(next(Path(f'shots/S01-B0{i}-SH01').glob('*.png'))))
def city(im,t):
 # Small figures cross the arched bridge in the middle distance.
 for i in range(2):
  x=1043+17*t-14*i
  a=10*t+i
  y=493+.0022*(x-1090)**2
  def pt(u,v):return round(x+u),round(y+v)
  cv.ellipse(im,pt(3,0),(6,1),0,0,360,(73,93,164),-1)
  for sign in (-1,1):
   cv.line(im,pt(0,-8),pt(sign*3*sin(a),-max(0,sign*cos(a))*2),(52,41,60),2,cv.LINE_AA)
  dy=abs(sin(a))
  cv.line(im,pt(0,-14+dy),pt(0,-7+dy),[(70,40,120),(91,65,41)][i],5,cv.LINE_AA)
  cv.circle(im,pt(0,-18+dy),2,(41,34,60),-1,cv.LINE_AA)
 for i in range(8):
  x=180*t-45*i+38*sin(i*8)
  y=112+21*sin(i*4)+19*sin(t*1.1+i*.7)-t*9
  a=sin(13*t+i*3)
  pts=np.int32([[x+u,y+v] for u,v in [(-11,-7*a),(-5,-3*a-2),(0,1),(5,-3*a-2),(10,-7*a)]])
  cv.polylines(im,[pts],False,(87,63,74),2,cv.LINE_AA)
def view(im,z,x,y):
 scale=1280/1672*z
 return cv.warpAffine(im,np.float32([[scale,0,-1280*(z-1)*x],[0,scale,-720*(z-1)*y]]),(1280,720),flags=cv.INTER_CUBIC)
cmd='ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i - -i shots/S01-B03-SH02/shared-glow-v06.mp4 -i previews/scene-01-v01.mp4'.split()
p=sp.Popen(cmd+['-filter_complex','[0:v]format=yuv420p,setsar=1[a];[a][1:v]concat=n=2:v=1:a=0[v]','-map','[v]','-map','2:a','-c:a','copy','-c:v','libx264','-preset','veryfast','-crf','19','-r','24','-movflags','+faststart','previews/scene-01-v02.mp4'],stdin=sp.PIPE)
for f in range(360):
 t=f/24
 if f<144:
  im=pics['city'].copy()
  city(im,t)
  out=view(im,1+.11*(1-cos(pi*max(0,t-2)/4))/2,.76,.32)
 elif f<264:
  k=f-144
  name='greet' if k<25 else 'welcome' if k<79 else 'bow'
  z=1+.12*k/120
  if 54<=k<79: z=1.86+.04*(k-54)/25
  out=view(pics[name],z,.99 if z>1.8 else .52,.97 if z>1.8 else .55)
 else:
  k=f-264
  if k<24: out=view(pics['lift'],1+.003*k,.5,.5)
  elif k<36: out=view(pics['lift'],1.78+.005*(k-24),.5,.96)
  elif k<51: out=view(pics['contact'],1.84,.5,.96)
  elif k<70: out=view(pics['contact'],1.05+.002*(k-51),.5,.42)
  else: out=view(pics['strain'],1.09+.004*(k-70),.5,.42)
 p.stdin.write(out.tobytes())
p.stdin.close()
assert p.wait()==0
