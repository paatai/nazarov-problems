// Curated by Paata Ivanisvili
// Interval arithmetic in double precision with outward rounding: every result is widened by 2.3e-16 relative (more than one unit in the
// last place of the correctly rounded result), values of cbrt, sqrt, atan by 1e-14 relative.
#pragma once
#include <cmath>
#include <algorithm>
struct Iv{double a,b; Iv(double x=0):a(x),b(x){} Iv(double x,double y):a(x),b(y){} };
static inline double dn(double x){return x-std::fabs(x)*2.3e-16-1e-300;} static inline double up(double x){return x+std::fabs(x)*2.3e-16+1e-300;}
static inline Iv operator+(Iv x,Iv y){return Iv(dn(x.a+y.a),up(x.b+y.b));} static inline Iv operator-(Iv x,Iv y){return Iv(dn(x.a-y.b),up(x.b-y.a));}
static inline Iv operator*(Iv x,Iv y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b; return Iv(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));}
static inline Iv operator/(Iv x,Iv y){double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b; return Iv(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));} // y>0 only
static inline Iv imax(Iv x,Iv y){return Iv(std::max(x.a,y.a),std::max(x.b,y.b));} static inline Iv imin(Iv x,Iv y){return Iv(std::min(x.a,y.a),std::min(x.b,y.b));}
static inline Iv wid(double l,double h){return Iv(l-std::fabs(l)*1e-14-1e-300,h+std::fabs(h)*1e-14+1e-300);}
static inline Iv icbrt(Iv x){return wid(std::cbrt(x.a),std::cbrt(x.b));} static inline Iv isqrt(Iv x){return wid(std::sqrt(std::max(x.a,0.0)),std::sqrt(std::max(x.b,0.0)));} static inline Iv iatan(Iv x){return wid(std::atan(x.a),std::atan(x.b));}
static const Iv PIv(3.141592653589793,3.1415926535897936);
#include "nu_table.h"
// T(alpha) with A=sqrt(1+alpha^2); increasing in A
static inline Iv Tiv(Iv A){Iv al=isqrt(A*A-Iv(1)); return (al-iatan(al)+Iv(KP_LO)*isqrt(PIv/Iv(2))*(A-Iv(1)))/(Iv(2)*PIv);}
static inline double Td(double A){double al=std::sqrt(std::max(A*A-1,0.0));return (al-std::atan(al)+KP_LO*std::sqrt(1.5707963267948966)*(A-1))/6.283185307179586;}
// a number A>=1 with T(A)>=v, verified; v is an upper bound
static inline double Aupper(double v){ if(v<=0) return 1; double lo=1,hi=2; while(Td(hi)<v) hi*=2; for(int i=0;i<50;i++){double m=(lo+hi)/2; if(Td(m)<=v) lo=m; else hi=m;} hi+=1e-9; while(Tiv(Iv(hi)).a<v) hi=hi*(1+1e-8)+1e-9; return hi;}
static inline Iv I2(Iv a,Iv b){return (a*a+a*b+b*b)/Iv(3);} static inline Iv I3(Iv a,Iv b){return (a+b)*(a*a+b*b)/Iv(4);}
static inline Iv lin(Iv a,Iv b,double t){return a+(b-a)*Iv(t);}
