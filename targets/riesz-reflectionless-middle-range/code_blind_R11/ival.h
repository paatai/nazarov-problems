// Curated by Paata Ivanisvili
// Interval arithmetic with outward rounding (rounding mode upward, interval [-n,h]) and own elementary functions.
#pragma once
#include <cmath>
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
struct I{double n,h;};
static inline I mk(double lo,double hi){I r;r.n=-lo;r.h=hi;return r;}
static inline I pt(double x){return mk(x,x);}
static inline I operator+(I a,I b){return I{a.n+b.n,a.h+b.h};}
static inline I operator-(I a){return I{a.h,a.n};}
static inline I operator-(I a,I b){return I{a.n+b.h,a.h+b.n};}
static inline I operator*(I a,I b){
  double an=-a.n,ah=-a.h;
  double h=std::max(std::max(a.h*b.h,a.n*b.n),std::max(an*b.h,ah*b.n));
  double n=std::max(std::max(a.n*b.h,a.h*b.n),std::max(ah*b.h,an*b.n));
  return I{n,h};}
static inline double lo(I a){return -a.n;}
static inline double hi(I a){return a.h;}
static inline double mag(I a){return std::max(a.n,a.h);}            // sup |a|  (valid because n>=-lo, h>=hi)
static inline I hull(I a,I b){return I{std::max(a.n,b.n),std::max(a.h,b.h)};}
static inline I inv(I a){ // 0 not in a
  if(-a.n>0){return I{(-1.0)/a.h, 1.0/(-a.n)};}                     // upper bound of -1/h ; upper bound of 1/lo
  if(a.h<0){I b=inv(-a);return -b;}
  std::fprintf(stderr,"division by zero interval\n");std::abort();}
static inline I operator/(I a,I b){return a*inv(b);}
static inline I rat(long p,long q){return pt((double)p)/pt((double)q);}
static inline I pm(double e){return I{e,e};}
// ln 2 : LN2A has few bits (k*LN2A exact for |k|<2^10), LN2B = ln2-LN2A enclosed
static const double LN2A=0x1.62e42fefa0000p-1;
static inline I ln2b(){return mk(0x1.cf79abc9e3b39p-40,0x1.cf79abc9e3b3ap-40);}
static inline I expd(double x){
  if(x<-700) return mk(0,0x1p-1000);
  double k=std::nearbyint(x*1.4426950408889634); // any integer near x/ln2 is admissible
  while(k*LN2A-x>0.36) k-=1; while(x-k*LN2A>0.36) k+=1;
  I r=(pt(x)-pt(k*LN2A))-pt(k)*ln2b();            // k*LN2A is exact
  I s=pt(1);
  for(int i=20;i>=1;--i) s=pt(1)+s*r*inv(pt(i));
  s=s+pm(1e-24);
  return I{std::ldexp(s.n,(int)k),std::ldexp(s.h,(int)k)};}
static inline I iexp(I x){return I{expd(-x.n).n,expd(x.h).h};}
static inline I logd(double x){
  int k; double f=std::frexp(x,&k); if(f<0.70710678){f*=2;k-=1;}
  I z=(pt(f)-pt(1))/(pt(f)+pt(1)), z2=z*z, s=pt(0);
  for(int i=16;i>=0;--i) s=s*z2+inv(pt(2*i+1));
  s=(s*z)*pt(2)+pm(1e-25);
  return s+pt(k*LN2A)+pt(k)*ln2b();}
static inline I ilog(I x){ if(!(-x.n>0)){std::fprintf(stderr,"log of nonpositive\n");std::abort();} return I{logd(-x.n).n,logd(x.h).h};}
static inline I cosd(double x){I X=pt(x)*pt(x),s=pt(1);for(int i=22;i>=1;--i)s=pt(1)-s*X*inv(pt((2.0*i-1)*(2.0*i)));return s+pm(1e-24);}
static inline I sind(double x){I X=pt(x)*pt(x),s=pt(1);for(int i=22;i>=1;--i)s=pt(1)-s*X*inv(pt((2.0*i)*(2.0*i+1)));return s*pt(x)+pm(1e-24);}
// cos, sin on [a,b] contained in [0,3.2]
static inline I icos(I x){double a=-x.n,b=x.h;I r=hull(cosd(a),cosd(b));if(b>3.1415926)r=hull(r,pt(-1));return r;}
static inline I isin(I x){double a=-x.n,b=x.h;I r=hull(sind(a),sind(b));if(a<1.5707964&&b>1.5707963)r=hull(r,pt(1));return r;}
