// Pose-space elastic rods for the Nautolan. All distances in millimetres.
// Only used by the model builder. No binary or callback is linked to the saved scenes.
#include <algorithm>
#include <cmath>
#include <vector>
#include <array>
#include <cstdint>
using namespace std;
namespace {
struct V {
 double x=0,y=0,z=0;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double w)const{return {x*w,y*w,z*w};}
 V &operator+=(V b){x+=b.x;y+=b.y;z+=b.z;return *this;}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 double l2()const{return dot(*this);}
 V norm()const{return (*this)*(1./sqrt(l2()+1.e-10));}
};
static_assert(sizeof(V)==3*sizeof(double));
inline double bell(double a){return exp(-a*a);}
inline double sm(double a,double b,double p){auto u=clamp((p-a)/(b-a),0.,1.);return u*u*(3.-2.*u);}
struct Point{V v;double kind;};
struct Grid {
 static constexpr int N=32,M=36,K=38;
 static constexpr double size=40.;
 vector<vector<int>> buckets;
 const Point *p;
 static inline int key(V v) {
  const int i=clamp(int((v.x+640.)/size),1,N-2),j=clamp(int((v.y+720.)/size),1,M-2),k=clamp(int((v.z+1200.)/size),1,K-2);
  return i+N*(j+M*k);
 }
 Grid(const Point*s,int n) : buckets(N*M*K),p(s){
  for(int i=0;i<n;++i)buckets[key(p[i].v)].push_back(i);
 }
 V contact(V v,double r,bool front,double side)const{
  const int id=key(v);
  double best[7];V slope[7];
  // Different surfaces can bear on opposite sides of the same rod.
  for(int t=0;t<7;++t)best[t]=(r+7.1)*(r+7.1);
  for(int k=-1;k<=1;++k)for(int j=-1;j<=1;++j)for(int i=-1;i<=1;++i){
   auto &b=buckets[id+i+N*(j+M*k)];
   for(int idx:b){
    int cat=int(p[idx].kind);
    V d=v-p[idx].v;
    double h=d.l2();
    if(h<best[cat]){best[cat]=h;slope[cat]=d;}
   }
  }
  V out;
  for(int j=0;j<7;++j){
   if(best[j]>(r+6.5)*(r+6.5))continue;
   V d=slope[j];double h=sqrt(best[j]);
   // Leave space for final Catmull-Clark, lining thickness and shutter interpolation.
   double margin=(j==5?2.4:j==2?4.8:j==3?3.71:4.43);
   double p=r+margin-h;
   if(p<=0.) continue;
   double top=sm(-242.,-116.,v.z);
   V normal={.12*side,front?-1.:1.,.2+1.7*top};
   if(j==1)normal={.13*side,front?-.6:.42,1.1};
   if(j==2)normal={-.31*side,-1.,.34};
   if(j==3)normal={-.76*side,front?-.64:.57,top};
   if(j==4)normal={.0,-.22,1.2};
   if(j==5)normal={.67*side,-.83,.19};
   if(j==6)normal={-.87*side,-.84,.34};
   normal=normal.norm();
   V n=d.norm();
   double dot=n.dot(normal);
   if(dot<-.23){n=normal;p=min(18.,p*1.52);}
   else if(dot<.15)n=(n+normal*(.2-dot)).norm();
   out+=n*p;
  }
  double len=out.l2();
  return len>144.?out*(12./sqrt(len)):out;
 }
};
}
extern "C" int settle(int n,int m,V* centres,const double* rad,const double* mobile,const double* dl,int count,const Point* obs,int steps){
 if(n!=14||m<8||m>158||steps<1||steps>300||count<0||count>500000)return 2;
 const int size=n*m;
 Grid grid(obs,count);
 vector<V> base(centres,centres+size),alt(size),disp(size),collide(size);
 vector<double> wt(size);
 // Cache a short nearest-neighbour list and the contact half-spaces.
 vector<array<int,2>> pairs;
 vector<V> obstacle(size),start(size);
 for(int it=0;it<steps;++it){
  double progress=double(it)/steps;
  double hard=sm(.54,.96,progress);
  for(int i=0;i<size;++i)disp[i]=centres[i]-base[i];
  // A discrete second derivative on offsets, preserving variation in the sculpted curve.
  for(int j=0;j<size;++j) {
   int k=j%m;
   V delta=disp[j]*(-.009*(1.-hard));
   if(k>=2&&k+2<m){
    V curv=(disp[j-1]+disp[j+1])*4.-disp[j]*6.-disp[j+2]-disp[j-2];
    delta+=curv*(.037-.022*hard);
   }
   if(k>0&&k+1<m)delta+=(disp[j-1]+disp[j+1]-disp[j]*2.)*(.211-.157*hard);
   if(k==m-1)delta+=(disp[j-1]-disp[j])*.178;
   alt[j]=centres[j]+delta*mobile[j];
  }
  copy(alt.begin(),alt.end(),centres);
  // Stretch, two sweeps in opposite directions. Dampen the attraction
  // at the end of the iteration so the contact takes priority.
  for(int side:{1,-1}){
   for(int j=side>0?1:size-1;j>0&&j<size;j+=side){
    if(j%m==0)continue;
    V d=centres[j]-centres[j-1];
    double length=sqrt(d.l2()+1.e-12);
    double u=mobile[j],v=mobile[j-1];
    if(length<1.e-4||u+v<1.e-9)continue;
    double h=dl[j];
    double diff=length-clamp(length,h*.913,h*1.08);
    V shift=d*((diff/length)*(.471-.304*hard)/(u+v+.1));
    centres[j-1]+=shift*v;centres[j]+=shift*(-u);
   }
  }
  if(it%6==0){
   pairs.clear();
   for(int a=0;a<n;++a)for(int b=0;b<a;++b){
    if((a%7==4)!=(b%7==4))continue;
    for(int i=m*a;i<m*(a+1);++i){
     V u=centres[i];
     if(mobile[i]==0.)continue;
     double threshold=rad[i]+58.;
     for(int j=m*b;j<m*(b+1);++j){
      if(abs(u.z-centres[j].z)>threshold)continue;
      double bound=rad[i]+rad[j]+21.;
      if((u-centres[j]).l2()<bound*bound)pairs.push_back({i,j});
     }
    }
   }
  }
  fill(collide.begin(),collide.end(),V{});fill(wt.begin(),wt.end(),.0);
  for(auto ij:pairs){
   int i=ij[0],j=ij[1];V d=centres[i]-centres[j];
   double r=rad[i]+rad[j]+3.611;
   double dist2=d.l2();
   if(dist2>=r*r||dist2<.0001)continue;
   double l=sqrt(dist2);
   double f=r-l;
   double u=mobile[i],v=mobile[j];
   V normal=d*(f/l/(u+v+.028));
   double w=min(1.,.32+.44*f);
   collide[i]+=normal*(u*w);collide[j]+=normal*(-v*w);
   wt[i]+=w;wt[j]+=w;
  }
  for(int i=0;i<size;++i){
   double active=mobile[i];
   if(active<.0001)continue;
   V d=centres[i];V correction=collide[i]*(.916/max(1.,wt[i]));
   bool front=i/m%7==4;
   // Recompute the nearest witnesses after root motion and near convergence.
   if(it%5==0||it>=steps-4||(d-start[i]).l2()>12.25){
    start[i]=d;obstacle[i]=grid.contact(d,rad[i],front,(i<7*m?-1.:1.));
   }
   V off=obstacle[i];
   if(off.l2()>.00001){
    V t=off.norm();
    off=t*max(0.,(off+start[i]-d).dot(t));
    correction+=off*(.828*active);
   }
   if(correction.l2()>64.)correction=correction.norm()*8.;
   centres[i]+=correction*min(1.,active*3.6);
  }
 }
 for(int i=0;i<size;++i)if(!std::isfinite(centres[i].l2()))return 3;
 return 0;
}
