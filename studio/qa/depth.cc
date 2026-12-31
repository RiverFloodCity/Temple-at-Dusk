#include <cmath>
#include <algorithm>
// Raster the highest point of a textile surface. Same winding on both sides of the hem.
extern "C" void surface(float* image,int w,int h,float* xyz,int *index,int count) {
 for(int t=0;t<count;t++,index+=3) {
  const float *a=xyz+3*index[0], *b=xyz+3*index[1], *c=xyz+3*index[2];
  const int x0=std::max(0,(int)ceilf(std::min({a[0],b[0],c[0]})-.5f)),
            x1=std::min(w-1,(int)floorf(std::max({a[0],b[0],c[0]})-.5f));
  if(x0>x1)continue;
  const int y0=std::max(0,(int)ceilf(std::min({a[1],b[1],c[1]})-.5f)),
            y1=std::min(h-1,(int)floorf(std::max({a[1],b[1],c[1]})-.5f));
  if(y0>y1)continue;
  const float dx=b[0]-a[0],dy=b[1]-a[1],ex=c[0]-a[0],ey=c[1]-a[1];
  const float det=dx*ey-dy*ex;
  if(std::abs(det)<1e-8)continue;
  const float fac=1.f/det;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++) {
   const float s=x+.5f-a[0], r=y+.5f-a[1];
   const float u=(ey*s-ex*r)*fac,v=(dx*r-dy*s)*fac;
   if(u>=0 && v>=0 && u+v<=1.f) {
    const int i=y*w+x;
    image[i]=std::max(image[i],a[2]+(b[2]-a[2])*u+(c[2]-a[2])*v);
   }
  }
 }
}
