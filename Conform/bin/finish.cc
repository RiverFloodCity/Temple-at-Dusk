// Portable interleaved floating point kernels for the original scene-linear finish.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstddef>
static inline float clip(float a) {return std::min(1.f,std::max(0.f,a));}
static inline float sstep(float a) {float q=clip(a);return q*q*(3.f-2.f*q);}
static inline float luma(const float* c) {return c[0]*.219f+c[1]*.714f+c[2]*.067f;}
extern "C" void softgate(float* im, int w,int h, float ev,float v, float dr, float dg, float db) {
 const float r=std::exp2(dr+ev),g=std::exp2(dg+ev),b=std::exp2(db+ev);
 for(int y=0;y<h;++y) {
  const float dy=(y+.5f)*2.f/h-1.f;
  float* p=im+3*w*y;
  for(int x=0;x<w;++x,p+=3){
   float dx=(x+.5f)*2.f/w-1.f;
   float r2=dx*dx+.81f*dy*dy;
   float scale=std::exp2(-v*(.426f*r2+.285f*r2*r2));
   p[0]=std::max(0.f,p[0])*scale*r;
   p[1]=std::max(0.f,p[1])*scale*g;
   p[2]=std::max(0.f,p[2])*scale*b;
  }
 }
}
extern "C" void silver(float* pix,int n, const float* scattering,const float* gold,float level,float halo){
 for(int i=0;i<n;i++) {
  float* p=pix+i*3;const float* f=scattering+3*i;
  float red=std::max(0.f,gold[i]-luma(p)) * halo;
  p[0]+=f[0]*level+red;
  p[1]+=f[1]*level+red*.208f;
  p[2]+=f[2]*level+red*.038f;
 }
}
extern "C" void stock(float* pix,int n,float contrast,float sat, float toe, float cool,float warm,float redlimit,float sky,float noir) {
 for(int i=0;i<n;++i,pix+=3) {
  const float l=clip(luma(pix));
  const float mask=4.f*l*(1.f-l);
  const float low=sstep((.535f-l)*2.0f);
  const float high=sstep((l-.334f)*1.57f);
  const float y=clip(l+mask*(l-.372f)*contrast+toe*(1.f-l)*(1.f-l));
  const float span=std::max({pix[0],pix[1],pix[2]})-std::min({pix[0],pix[1],pix[2]});
  // Let the highly saturated emitters hold their colour. As the curves join at
  // paper white, soften chroma in very bright stained glass and practicals.
  const float amber=sstep((pix[0]-pix[2]-.065f)*3.5f);
  const float density=sat - redlimit*amber - .105f*sstep((span-.427f)*3.02f) - .04f*high;
  const float shadow=cool*low*(.158f+.895f*mask);
  const float glow=warm*mask*(.119f+.881f*high);
  const float steel=sky*mask*sstep((pix[2]-pix[0]) * 3.33f);
  float r=y+(pix[0]-l)*density-shadow*.83f+glow-steel*.12f;
  float g=y+(pix[1]-l)*density+shadow*.184f+glow*.193f+steel*.656f;
  float b=y+(pix[2]-l)*density+shadow*1.27f-glow*1.23f-steel*.236f;
  // Keep a shallow, coloured toe on the negative. No blanket black crush.
  float f=1.f-noir;
  r=f*r+noir*(.42f+.1f*l);g=f*g+noir*(.48f+.08f*l);b=f*b+noir*(.62f+.05f*l);
  pix[0]=r;pix[1]=g;pix[2]=b;
 }
}
extern "C" void contact(float* pix,const float* fine,const float* broad,const float* grain, int n, float micro,float scale, float seeds, float fade) {
 for(int i=0;i<n;++i,pix+=3) {
  const float l=clip(luma(pix));
  const float ed=std::min(.084f,std::max(-.084f,l-fine[i]));
  const float cl=std::min(.115f,std::max(-.115f,fine[i]-broad[i]));
  const float m=4.f*l*(1.f-l);
  const float t=(.56f+.44f*m)*(ed*micro+cl*scale);
  const float fiber=grain[i]*seeds*(.33f+.91f*m+.11f*l);
  for(int ch=0;ch<3;++ch)pix[ch]=clip(pix[ch]+t+fiber)*fade;
 }
}
extern "C" void to16(uint16_t* out,const float* src,int n) {
 for(int i=0;i<n;++i)out[i]=static_cast<uint16_t>(clip(src[i])*65535.f+.5f);
}

