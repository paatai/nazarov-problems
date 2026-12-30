// Curated by Paata Ivanisvili
// Interval arithmetic with outward rounding: every result is widened by 4 eps relative + tiny (basic operations are correctly rounded, library functions have errors < 2 ulp).
#pragma once
#include <cmath>
#include <algorithm>
#include <cfloat>
struct I{ double a,b; I(double x=0):a(x),b(x){} I(double x,double y):a(x),b(y){} };
static inline double dn(double x){ return x-(std::fabs(x)*4*DBL_EPSILON+1e-300); }
static inline double up(double x){ return x+(std::fabs(x)*4*DBL_EPSILON+1e-300); }
static inline I operator+(I x,I y){ return I(dn(x.a+y.a),up(x.b+y.b)); }
static inline I operator-(I x,I y){ return I(dn(x.a-y.b),up(x.b-y.a)); }
static inline I operator-(I x){ return I(-x.b,-x.a); }
static inline I operator*(I x,I y){ double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b; return I(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s)))); }
static inline I inv(I y){ if(y.a<=0&&y.b>=0) return I(-INFINITY,INFINITY); return I(dn(1/y.b),up(1/y.a)); }
static inline I operator/(I x,I y){ return x*inv(y); }
static inline I sqrtI(I x){ return I(x.a<=0?0:dn(std::sqrt(x.a)),up(std::sqrt(std::max(0.,x.b)))); }
static inline I logI(I x){ return I(dn(std::log(x.a)),up(std::log(x.b))); }
static inline I asinI(I x){ return I(dn(std::asin(std::max(-1.,x.a))),up(std::asin(std::min(1.,x.b)))); }
static inline I acosI(I x){ return I(dn(std::acos(std::min(1.,x.b))),up(std::acos(std::max(-1.,x.a)))); }
static inline I atanI(I x){ return I(dn(std::atan(x.a)),up(std::atan(x.b))); }
static inline I sqr(I x){ I p=x*x; if(x.a<=0&&x.b>=0) return I(0,p.b); return I(std::max(0.,p.a),p.b); }
static inline I maxI(I x,I y){ return I(std::max(x.a,y.a),std::max(x.b,y.b)); }
static inline I minI(I x,I y){ return I(std::min(x.a,y.a),std::min(x.b,y.b)); }
static inline I powI(I x,int n){ I r(1.); for(int i=0;i<n;i++) r=r*x; return r; }     // for x>=0
static const I PII(3.141592653589793,3.1415926535897936);
