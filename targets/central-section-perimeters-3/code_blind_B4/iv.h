// Minimal interval arithmetic in double precision.  An interval [lo,hi] is stored as (n,h) with n=-lo; the rounding mode must be FE_UPWARD.
// +,-,*,/ and sqrt are IEEE operations, so the enclosures are rigorous.  log, exp, sin, cos, atan2, asin come from the C library (documented error < 1 ulp in
// rounding to nearest) and are widened by 4 ulp.
#pragma once
#include <cmath>
#include <cfenv>
#include <cfloat>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#pragma STDC FENV_ACCESS ON
struct I{ double n,h; I():n(0),h(0){} I(double a):n(-a),h(a){} I(double lo,double hi):n(-lo),h(hi){} double lo()const{return -n;} double hi()const{return h;} };
inline I mk(double n,double h){ I r; r.n=n; r.h=h; return r; }
inline I operator+(const I&a,const I&b){ return mk(a.n+b.n,a.h+b.h); }
inline I operator-(const I&a){ return mk(a.h,a.n); }
inline I operator-(const I&a,const I&b){ return mk(a.n+b.h,a.h+b.n); }
inline double mx4(double a,double b,double c,double d){ return std::max(std::max(a,b),std::max(c,d)); }
inline I operator*(const I&a,const I&b){
  // a=[-a.n,a.h], b=[-b.n,b.h]
  double an=a.n,ah=a.h,bn=b.n,bh=b.h;
  if(an<=0&&bn<=0) return mk((-an)*bn, ah*bh);             // both >=0
  double up=mx4(an*bn,ah*bh,(-an)*bh,ah*(-bn));
  double dn=mx4((-an)*bn,(-ah)*bh,an*bh,ah*bn);
  return mk(dn,up);
}
inline I operator*(double c,const I&b){ return c>=0? mk(c*b.n,c*b.h):mk((-c)*b.h,(-c)*b.n); }
inline I& operator+=(I&a,const I&b){ a=a+b; return a; }
inline I& operator-=(I&a,const I&b){ a=a-b; return a; }
inline I inv(const I&b){ if(b.n>=0&&b.h>=0){ fprintf(stderr,"division by an interval containing 0\n"); abort(); }
  // b of one sign: 1/b = [1/hi,1/lo]
  double lo=-b.n; return mk((-1.0)/b.h,1.0/lo); }
inline I operator/(const I&a,const I&b){ return a*inv(b); }
inline I sqr(const I&a){ double m=std::max(a.n,a.h); if(a.n>0&&a.h>0) return mk(0,m*m); double l=std::min(std::fabs(a.n),std::fabs(a.h)); return mk((-l)*l,m*m); }
inline I sqrti(const I&a){ double lo=-a.n; if(lo<0) lo=0; double s=std::sqrt(lo); s = s>0? std::nextafter(s,0.0):0; return mk(-s,std::sqrt(a.h)); }
inline I hull(const I&a,const I&b){ return mk(std::max(a.n,b.n),std::max(a.h,b.h)); }
inline double mag(const I&a){ return std::max(std::fabs(a.n),std::fabs(a.h)); }
inline I pmi(double h){ return mk(h,h); }
// library functions evaluated in rounding to nearest and widened
template<class F> inline double nearest(F f,double x){ std::fesetround(FE_TONEAREST); volatile double y=f(x); std::fesetround(FE_UPWARD); return y; }
inline double upw(double y){ for(int i=0;i<4;i++) y=std::nextafter(y,DBL_MAX); return y; }
inline double dnw(double y){ for(int i=0;i<4;i++) y=std::nextafter(y,-DBL_MAX); return y; }
inline double d_log(double x){return std::log(x);} inline double d_exp(double x){return std::exp(x);} inline double d_sin(double x){return std::sin(x);} inline double d_cos(double x){return std::cos(x);}
inline double logU(double x){ return upw(nearest(d_log,x)); }
inline double logD(double x){ return x>0? dnw(nearest(d_log,x)) : -INFINITY; }
inline I logi(const I&a){ return I(logD(a.lo()),logU(a.hi())); }
inline I expi(const I&a){ return I(std::max(0.0,dnw(nearest(d_exp,a.lo()))),upw(nearest(d_exp,a.hi()))); }
// sin on [0,pi] and cos on [0,pi] (arguments must lie in [0,3.1415926])
inline I cosi(const I&a){ if(a.lo()<0||a.hi()>3.1415926) abort(); return I(std::max(-1.0,dnw(nearest(d_cos,a.hi()))),std::min(1.0,upw(nearest(d_cos,a.lo())))); }
inline I sini(const I&a){ if(a.lo()<0||a.hi()>3.1415926) abort(); double l=std::min(nearest(d_sin,a.lo()),nearest(d_sin,a.hi())),u=std::max(nearest(d_sin,a.lo()),nearest(d_sin,a.hi()));
  if(a.lo()<1.5707964&&a.hi()>1.5707963) u=1.0; return I(std::max(0.0,dnw(l)),std::min(1.0,upw(u))); }
const I PI(3.141592653589793115998,3.141592653589793560088);
