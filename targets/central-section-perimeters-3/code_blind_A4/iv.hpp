// Interval arithmetic with doubles. IEEE operations are rounded to nearest, so one step outward with nextafter gives an enclosure.
// Elementary functions: own series with remainder bounds, no use of the mathematical library except sqrt (correctly rounded by IEEE 754), ldexp, frexp, nextafter, floor (exact).
#pragma once
#include <cmath>
#include <cstdio>
#include <algorithm>
struct I{double lo,hi; I(double a=0):lo(a),hi(a){} I(double a,double b):lo(a),hi(b){} };
static inline double dn(double x){return std::nextafter(x,-INFINITY);} static inline double up(double x){return std::nextafter(x,INFINITY);}
static inline I operator+(const I&a,const I&b){return I(dn(a.lo+b.lo),up(a.hi+b.hi));}
static inline I operator-(const I&a,const I&b){return I(dn(a.lo-b.hi),up(a.hi-b.lo));}
static inline I operator-(const I&a){return I(-a.hi,-a.lo);}
static inline I operator*(const I&a,const I&b){double p=a.lo*b.lo,q=a.lo*b.hi,r=a.hi*b.lo,s=a.hi*b.hi;return I(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));}
static inline I inv(const I&a){if(a.lo<=0&&a.hi>=0)return I(-INFINITY,INFINITY);return I(dn(1/a.hi),up(1/a.lo));}
static inline I operator/(const I&a,const I&b){return a*inv(b);}
static inline I sqr(const I&a){double p=a.lo*a.lo,q=a.hi*a.hi;double m=(a.lo<=0&&a.hi>=0)?0:std::min(p,q);return I(m==0?0:std::max(0.,dn(m)),up(std::max(p,q)));}
static inline I isqrt(const I&a){return I(a.lo<=0?0:std::max(0.,dn(std::sqrt(a.lo))),up(std::sqrt(std::max(0.,a.hi))));}
static inline I hull(const I&a,const I&b){return I(std::min(a.lo,b.lo),std::max(a.hi,b.hi));}
static inline I imin(const I&a,const I&b){return I(std::min(a.lo,b.lo),std::min(a.hi,b.hi));}
static inline I imax(const I&a,const I&b){return I(std::max(a.lo,b.lo),std::max(a.hi,b.hi));}
static inline I rat(double p,double q){return I(p)/I(q);}      // p,q exact doubles
static inline double mid(const I&a){return .5*(a.lo+a.hi);} static inline double wid(const I&a){return a.hi-a.lo;}
// log 2 = 2 atanh(1/3): partial sum up to 1/3^61, remainder < 3^-60
static inline I mkln2(){I s(0),t=rat(1,3),q=rat(1,9);for(int k=1;k<62;k+=2){s=s+t/I(k);t=t*q;}s=s+I(0,1e-28);return I(2)*s;}
static const I LN2=mkln2();
static inline I atan_ser(const I&x){ // |x|<=0.21; alternating series, remainder <= |x|^{33}/33 < 1e-24
  I q=sqr(x),s(0);for(int k=31;k>=1;k-=2){s=rat((k/2)%2?-1:1,k)+q*s;}return x*s+I(-1e-23,1e-23);}
static inline I mkpi(){return I(16)*atan_ser(rat(1,5))-I(4)*atan_ser(rat(1,239));}
static const I PI=mkpi();
static inline I exp_pt(double x){if(x<-700)return I(0,1e-300);if(x>700)return I(1e300,INFINITY);double k=std::floor(x/0.6931471805599453+.5);I r=I(x)-I(k)*LN2; // |r|<0.3467
  I s(1);for(int j=18;j>=1;j--)s=I(1)+r*s/I(j);s=s+I(-1e-25,1e-25);return I(std::ldexp(s.lo,(int)k),std::ldexp(s.hi,(int)k));} // remainder < 2*0.3467^19/19! < 1e-25
static inline I iexp(const I&a){return I(exp_pt(a.lo).lo,exp_pt(a.hi).hi);}
static inline I log_pt(double x){int e;double m=std::frexp(x,&e);if(m<0.7071067811865476){m*=2;e--;}I s=(I(m)-I(1))/(I(m)+I(1)),q=sqr(s),t(0);for(int k=33;k>=1;k-=2)t=rat(1,k)+q*t; // |s|<0.1716, remainder < |s|^35/35/(1-s^2) < 1e-27
  return I(2)*(s*t+I(-1e-26,1e-26))+I(e)*LN2;}
static inline I ilog(const I&a){return I(a.lo<=0?-INFINITY:log_pt(a.lo).lo,log_pt(a.hi).hi);}
static inline I atan_pt(double x){I y(x);for(int j=0;j<4;j++)y=y/(I(1)+isqrt(I(1)+sqr(y)));return I(16)*atan_ser(y);} // four halvings: |y|<=tan(pi/32)<0.1
static inline I iatan(const I&a){return I(atan_pt(a.lo).lo,atan_pt(a.hi).hi);}
static inline I sin_small(const I&x){I q=sqr(x),s(0);for(int k=21;k>=3;k-=2)s=(I(1)+s)*(-q)/I(k*(k-1.));return x*(I(1)+s)+I(-1e-19,1e-19);} // |x|<=0.8: remainder <0.8^23/23!<1e-24
static inline I cos_small(const I&x){I q=sqr(x),s(0);for(int k=22;k>=2;k-=2)s=(I(1)+s)*(-q)/I(k*(k-1.));return I(1)+s+I(-1e-19,1e-19);}
static inline void sincos_pt(double x,I&s,I&c){double k=std::floor(x/1.5707963267948966+.5);I r=I(x)-I(k)*(PI*I(.5));I S=sin_small(r),C=cos_small(r);int m=((long long)k%4+4)%4;if(m==0){s=S;c=C;}else if(m==1){s=C;c=-S;}else if(m==2){s=-S;c=-C;}else{s=-C;c=S;}}
static inline I icos(const I&a){I s,c,s2,c2;sincos_pt(a.lo,s,c);sincos_pt(a.hi,s2,c2);I r=hull(c,c2);double k1=std::floor(a.lo/PI.lo)-1;for(double k=k1;k*PI.lo<=a.hi+1e-9;k++){double p=k*3.141592653589793;if(p>=a.lo-1e-9&&p<=a.hi+1e-9){if(((long long)k%2+2)%2==0)r.hi=1;else r.lo=-1;}}return I(std::max(-1.,r.lo),std::min(1.,r.hi));}
static inline I isin(const I&a){return icos(a-PI*I(.5));}
static inline I iasin(const I&a){auto f=[](double x){if(x>=1)return PI*I(.5);if(x<=-1)return -(PI*I(.5));return iatan(I(x)/isqrt((I(1)-I(x))*(I(1)+I(x))));};return I(f(a.lo).lo,f(a.hi).hi);}
