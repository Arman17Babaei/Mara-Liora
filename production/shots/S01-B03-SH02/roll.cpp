#include <cmath>
#include <algorithm>
#include <cstdint>
using namespace std;
struct Pixel { uint8_t c[4]; };
// Orthographic renderer. At each longitudinal station build closed elliptical
// sections for the wrist, palm and disconnected digit spans. Resolve by depth.
extern "C" void roll(Pixel* src, Pixel* out, double angle,float* depth){
 constexpr int W=1280,H=720;
 for(int x=0;x<W;x++){
  double weight=clamp((x-280.)/160.,0.,1.);
  double t=angle*weight*weight*(3-2*weight),s=sin(t),c=cos(t);
  double axis=448-.185*(x-470);
  double zbuf[H]; fill_n(zbuf,H,-1000.);
  if(!weight){for(int y=0;y<H;y++)out[y*W+x]=src[y*W+x];continue;}
  for(int j=0;j<H;){
   while(j<H && src[j*W+x].c[3]<100)j++;
   int lo=j;
   while(j<H && src[j*W+x].c[3]>=100)j++;
   if(j-lo<2)continue;
   double curl=clamp((x-880.)/280.,0.,1.);
   double z0=65*curl*curl;
   for(int side : {-1,1}){
    double prev=0;
    for(int a=lo;a<j;a++){
     double d=(a==lo || a==j-1)?0:depth[a*W+x]*side;
     double y1=axis+(a-axis)*c+(z0+d)*s;
     if(a>lo){
      int first=max(0,int(ceil(min(prev,y1))));
      int end=min(H,int(ceil(max(prev,y1))));
      double slope=d-(a==lo+1?0:depth[(a-1)*W+x]*side);
      double shade=clamp(1-.24*(1-c)+.34*s*clamp(slope,-1.,1.)-(side<0?.29:0),.5,1.12);
      for(int y=first;y<end;y++){
       double f=(y-prev)/(y1-prev);
       double z=(z0+d-(1-f)*slope)*c-(a-1+f-axis)*s;
       if(z<zbuf[y]) continue;
       zbuf[y]=z;
       auto &p=out[y*W+x];
       for(int k=0;k<3;k++)p.c[k]=min(255.,shade*((1-f)*src[(a-1)*W+x].c[k]+f*src[a*W+x].c[k]));
       p.c[3]=255;
      }
     }
     prev=y1;
    }
   }
  }
 }
}
