// Curated by Paata Ivanisvili
// Interval arithmetic with outward rounding.  Every operation in round-to-nearest has relative error <= 2^-53; the result is
// widened by 4e-16 |x| + 1e-300.  sin, cos of the C library are used at machine numbers and widened by 4e-15 (their error is below 1 ulp).
#pragma once
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using std::max; using std::min;
inline double dn(double x){return x-(std::fabs(x)*4e-16+1e-300);} inline double up(double x){return x+(std::fabs(x)*4e-16+1e-300);}
struct I{double lo,hi; I(double a=0):lo(a),hi(a){} I(double a,double b):lo(a),hi(b){}};
inline I operator+(I a,I b){return I(dn(a.lo+b.lo),up(a.hi+b.hi));} inline I operator-(I a,I b){return I(dn(a.lo-b.hi),up(a.hi-b.lo));} inline I operator-(I a){return I(-a.hi,-a.lo);}
inline I operator*(I a,I b){double p=a.lo*b.lo,q=a.lo*b.hi,r=a.hi*b.lo,s=a.hi*b.hi; return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
inline I operator/(I a,I b){ if(b.lo<=0&&b.hi>=0){printf("division by zero interval\n");exit(1);} double p=a.lo/b.lo,q=a.lo/b.hi,r=a.hi/b.lo,s=a.hi/b.hi; return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
inline I sq(I a){double l=std::fabs(a.lo),h=std::fabs(a.hi); if(l>h)std::swap(l,h); if(a.lo<=0&&a.hi>=0)l=0; return I(max(0.0,dn(l*l)),up(h*h));}
inline I isqrt(I a){return I(a.lo<=0?0:max(0.0,dn(std::sqrt(a.lo))),a.hi<=0?0:up(std::sqrt(a.hi)));}
inline I isin(double x){double s=std::sin(x); return I(max(-1.0,s-4e-15),min(1.0,s+4e-15));} inline I icos(double x){double s=std::cos(x); return I(max(-1.0,s-4e-15),min(1.0,s+4e-15));}
inline I pos(I a){return I(max(0.0,a.lo),max(0.0,a.hi));} inline I imax(I a,I b){return I(max(a.lo,b.lo),max(a.hi,b.hi));}
inline I hull(I a,I b){return I(min(a.lo,b.lo),max(a.hi,b.hi));}
// c_3 = (3/4) cos t0, 3(t-sin t cos t) = cos^3 t : enclosure checked by a change of sign of an increasing function
inline I c3(){ static bool done=false; static I c; if(done) return c; double a=0.6,b=0.7; auto f=[](double t){I s=isin(t),k=icos(t); return I(3)*(I(t)-s*k)-k*k*k;};
  for(int i=0;i<60;i++){double m=0.5*(a+b); if(f(m).hi<0)a=m; else if(f(m).lo>0)b=m; else break;} double A=a-1e-12,B=b+1e-12; if(!(f(A).hi<0&&f(B).lo>0)){printf("c3 failed\n");exit(1);}
  c=I(0.75)*I(icos(B).lo,icos(A).hi); done=true; return c;}
