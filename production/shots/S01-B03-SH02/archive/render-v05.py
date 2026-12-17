from PIL import Image,ImageFilter,ImageDraw,ImageChops
import random,math,subprocess,glob,shutil
random.seed(81)
src='hands-v02.png'
im=Image.open(src).convert('RGBA')
hands=[im.crop((6,y,1254,y+627)) for y in (0,627)]
W,H=1280,720
layers=[]
for i,(n,r,b) in enumerate([(130,75,43),(400,6,5),(1000,1,1),(57,12,10)]):
 a=Image.new('RGB',(1600,960))
 d=ImageDraw.Draw(a)
 for j in range(n):
  x=random.randrange(1600);y=random.randrange(960);s=random.uniform(.25,1)*r
  col=random.choice([(62,107,159),(132,77,142),(255,185,104)])
  d.ellipse((x-s,y-s,x+s,y+s),tuple(int(c*random.uniform(.45,1)*(0.18 if not i else 1)) for c in col))
 layers.append(a.filter(ImageFilter.GaussianBlur(b)))
proc=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart shared-glow-v05.mp4'.split(),stdin=subprocess.PIPE)
import numpy as np
# Clockwise contour in screen pixels, beginning at the pointed end.
p=np.array([(519,398),(518,409),(513,422),(503,440),(501,450),(503,458),(507,464),(501,466),(495,473),(495,481),(500,485),(490,497),(479,506),(464,514),(449,518),(436,517),(426,510),(421,498),(421,483),(426,467),(437,452),(452,439),(470,427),(498,413),(512,405),(519,398)])
arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
u=np.arange(360)/360
px,py=[np.interp(u*arc[-1],arc,c) for c in p.T]
Y,X=np.mgrid[260:660,270:670].astype('f')
D=np.full_like(X,1e6)
U=np.zeros_like(X)
for a,b,c in zip(px,py,u):
 dist=(X-float(a))**2+(Y-float(b))**2
 U[dist<D]=c
 D=np.minimum(D,dist)
def ease(x):
 x=min(1,max(0,x))
 return x*x*(3-2*x)
plates=[]
for k in range(2):
 plate=Image.new('RGBA',(W,H))
 plate.paste(hands[k],(-7,46+k))
 plates.append(plate)
import ctypes as ct, tempfile
tmp=tempfile.TemporaryDirectory()
lib=tmp.name+'/roll.so'
subprocess.run(['g++','-O3','-shared','-fPIC','-std=c++17','roll.cpp','-o',lib],check=True)
roll=ct.CDLL(lib).roll
roll.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_double,ct.c_void_p]
from scipy.ndimage import distance_transform_edt, gaussian_filter
# Smooth the volume through finger junctions using distance to the silhouette.
depths=[]
for plate in plates:
 dist=distance_transform_edt(np.asarray(plate)[:,:,3]>110)
 x=np.arange(W)
 radius=np.interp(x,[0,480,620,825,910,1280],[106,106,65,56,33,30])
 q=np.clip(dist/radius,0,1)
 z=radius*np.sqrt(q*(2-q))
 depths.append(gaussian_filter(z,4).astype('f'))
roll.restype=None
for f in range(96):
 t=f/24
 frame=Image.new('RGB',(W,H),(6,6,24))
 for i,a in enumerate(layers):
  x=int(160+(-1)**i*(t-2)*(9+i*12));y=int(50+t*(7+i*4)+12*math.sin(t+i))
  frame=ImageChops.add(frame,a.crop((x,y,x+W,y+H)))
 mix=sum((-1)**i*ease((f-start)/7) for i,start in enumerate([20,31,42,53,64]))
 h=Image.blend(*plates,mix)
 dust=frame
 alpha=h.getchannel('A')
 frame=h.convert('RGB')
 beat=sum(math.exp(-((f-b)/1.85)**2) for b in (24,35,46,57,68))
 frame=frame.point(lambda v:v*.84*ease((f-3)/19))
 box=(270,260,670,660)
 base=np.array(frame.crop(box),dtype='f')
 phase=(f-2)/31
 trail=(phase-U)%1
 light=np.exp(-trail*5)*np.clip((phase-U)*36+1,0,1)
 i=round(phase*360)%360
 radius=(X-float(px[i]))**2+(Y-float(py[i]))**2
 heat=light*(2*np.exp(-D/13)+.85*np.exp(-D/245))+.85*np.exp(-radius/1600)+2*np.exp(-radius/55)+.23*np.exp(-radius/9000)
 heat+=beat*(.88*np.exp(-D/75)+.48*np.exp(-((X-470)**2+(Y-460)**2)/4900))
 glow=heat[:,:,None]*np.array([2.6,1.25,.48],dtype='f')*ease((f-1)/5)
 frame.paste(Image.fromarray((255-(255-base)*np.exp(-glow)).astype('uint8')),box)
 frame.putalpha(alpha)
 pixels=np.array(frame)
 result=np.zeros_like(pixels)
 depth=depths[0]*(1-mix)+depths[1]*mix
 roll(pixels.ctypes.data,result.ctypes.data,math.radians(-35+70*f/95),depth.ctypes.data)
 hand=Image.fromarray(result)
 frame=dust.point(lambda v:v*.84*ease((f-3)/19))
 frame.paste(hand,(0,0),hand)
 proc.stdin.write(frame.tobytes())
proc.stdin.close()
assert proc.wait()==0
