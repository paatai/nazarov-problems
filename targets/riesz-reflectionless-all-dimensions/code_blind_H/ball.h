// Curated by Paata Ivanisvili
// Ball arithmetic (centre, radius) in double precision, scalar and 8 lanes; jets of order 2 in (u,theta,s).
// Every operation encloses the exact result: rounding errors are added to the radius (EPS > 2^-53), and radii
// are inflated by INFL to cover the rounding in the computation of the radius itself.
#pragma once
#include <immintrin.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
typedef __m512d vd;
static const double EPS=1.12e-16, INFL=1+1e-15, TINY=1e-300, FERR=1e-15;
static inline double vabs(double a){return std::fabs(a);} static inline vd vabs(vd a){return _mm512_abs_pd(a);}
static inline vd set1(double a){return _mm512_set1_pd(a);}
static inline double cond_inf(bool bad,double r){return bad?INFINITY:r;}
static inline vd cond_inf(__mmask8 bad,vd r){return _mm512_mask_mov_pd(r,bad,_mm512_set1_pd(INFINITY));}
static inline bool notgt(double a,double b){return !(a>b);} static inline __mmask8 notgt(vd a,vd b){return _mm512_cmp_pd_mask(a,b,_CMP_NGT_UQ);}
// ---- point functions (vector); relative or absolute error bounds are used in the ball versions below ----
static inline vd exp_pt(vd x){ // relative error < 1e-15 for |x|<=700
  vd k=_mm512_roundscale_pd(x*1.4426950408889634,_MM_FROUND_TO_NEAREST_INT|_MM_FROUND_NO_EXC);
  vd r=_mm512_fnmadd_pd(k,set1(0x1.62e42fefa39efp-1),x); r=_mm512_fnmadd_pd(k,set1(0x1.abc9e3b39803fp-56),r);
  vd p=set1(1.0/6227020800.0);
  static const double c[13]={1.0/479001600,1.0/39916800,1.0/3628800,1.0/362880,1.0/40320,1.0/5040,1.0/720,1.0/120,1.0/24,1.0/6,0.5,1,1};
  for(int i=0;i<13;i++) p=_mm512_fmadd_pd(p,r,set1(c[i]));
  return _mm512_scalef_pd(p,k);}
static inline vd atanh2(vd t){ // 2 atanh(t) for |t|<=0.177, relative error < 3u plus that of t
  vd z=t*t,p=set1(1.0/25); for(int j=23;j>=3;j-=2) p=_mm512_fmadd_pd(p,z,set1(1.0/j));
  return 2.0*t+2.0*t*z*p;}
static inline vd log_pt(vd x){ // absolute error < 1e-15(|L|+1), x>0 normal
  vd e=_mm512_getexp_pd(x),m=_mm512_getmant_pd(x,_MM_MANT_NORM_1_2,_MM_MANT_SIGN_src);
  __mmask8 b=_mm512_cmp_pd_mask(m,set1(1.4142135623730951),_CMP_GT_OQ);
  m=_mm512_mask_mul_pd(m,b,m,set1(0.5)); e=_mm512_mask_add_pd(e,b,e,set1(1.0));
  vd l=atanh2((m-1.0)/(m+1.0));
  return _mm512_fmadd_pd(e,set1(0x1.62e42fefa39efp-1),_mm512_fmadd_pd(e,set1(0x1.abc9e3b39803fp-56),l));}
static inline double exp_pt(double x){return _mm512_cvtsd_f64(exp_pt(set1(x)));}
static inline double log_pt(double x){return _mm512_cvtsd_f64(log_pt(set1(x)));}
template<class T> struct Ball{T c,r;};
typedef Ball<double> B1; typedef Ball<vd> B8;
static inline B1 pt(double x){return {x,0.0};}
static inline B1 dec(double x){return {x,EPS*std::fabs(x)};}   // decimal input rounded to double
static inline B8 bc(B1 a){return {set1(a.c),set1(a.r)};}
template<class T> static inline Ball<T> operator+(Ball<T>a,Ball<T>b){T c=a.c+b.c; return {c,(a.r+b.r+EPS*vabs(c))*INFL};}
template<class T> static inline Ball<T> operator-(Ball<T>a,Ball<T>b){T c=a.c-b.c; return {c,(a.r+b.r+EPS*vabs(c))*INFL};}
template<class T> static inline Ball<T> operator-(Ball<T>a){return {-a.c,a.r};}
template<class T> static inline Ball<T> operator*(Ball<T>a,Ball<T>b){T c=a.c*b.c; return {c,(vabs(a.c)*b.r+a.r*(vabs(b.c)+b.r)+EPS*vabs(c)+TINY)*INFL};}
template<class T> static inline Ball<T> operator*(double k,Ball<T>b){T c=k*b.c; return {c,(std::fabs(k)*b.r+EPS*vabs(c)+TINY)*INFL};}
template<class T> static inline Ball<T> addc(Ball<T>a,double k){T c=a.c+k; return {c,(a.r+EPS*vabs(c))*INFL};}
template<class T> static inline Ball<T> inv(Ball<T>b){T a=vabs(b.c),c=1.0/b.c; T r=(b.r/(a*(a-b.r))+EPS*vabs(c)+TINY)*INFL; return {c,cond_inf(notgt(a,b.r*INFL),r)};}
template<class T> static inline T one(T x){return x*0.0+1.0;}
template<class T> static inline Ball<T> bexp(Ball<T>a){T c=exp_pt(a.c); T r=c*(a.r+a.r*a.r+2.1*FERR)*INFL+TINY; return {c,cond_inf(notgt(one(a.r),a.r),r)};}
template<class T> static inline Ball<T> blog(Ball<T>a){T c=log_pt(a.c); T r=(a.r/(a.c-a.r)+FERR*(vabs(c)+1.0))*INFL; return {c,cond_inf(notgt(a.c,a.r*INFL),r)};}
static inline B8 blog1p(B8 a){ // a>-1
  __mmask8 s=_mm512_cmp_pd_mask(vabs(a.c),set1(0.3),_CMP_LE_OQ);
  vd c=_mm512_mask_blend_pd(s,log_pt(_mm512_mask_mov_pd(1.0+a.c,s,set1(1.0))),atanh2(_mm512_maskz_mov_pd(s,a.c)/(2.0+a.c)));
  vd e=FERR*(vabs(c)+_mm512_mask_mov_pd(set1(1.0),s,set1(0.0)))+TINY; vd q=1.0+a.c;
  vd r=(a.r/((q-a.r)*(1-1e-15))+e)*INFL; return {c,cond_inf(notgt(q*(1-1e-15),a.r*INFL),r)};}
static inline B8 bexpm1(B8 a){
  __mmask8 s=_mm512_cmp_pd_mask(vabs(a.c),set1(0.35),_CMP_LE_OQ);
  vd x=_mm512_maskz_mov_pd(s,a.c),p=set1(1.0/87178291200.0);
  static const double c[13]={1.0/6227020800.0,1.0/479001600,1.0/39916800,1.0/3628800,1.0/362880,1.0/40320,1.0/5040,1.0/720,1.0/120,1.0/24,1.0/6,0.5,1};
  for(int i=0;i<13;i++) p=_mm512_fmadd_pd(p,x,set1(c[i]));
  vd E=exp_pt(a.c),f=_mm512_mask_blend_pd(s,E-1.0,x*p);
  vd e=_mm512_mask_blend_pd(s,2.1*FERR*E+EPS*vabs(f),FERR*vabs(f)+TINY);
  vd r=(E*(1+1e-14)*(a.r+a.r*a.r)+e)*INFL; return {f,cond_inf(notgt(set1(1.0),a.r),r)};}
static inline B1 lane0(B8 a){return {_mm512_cvtsd_f64(a.c),_mm512_cvtsd_f64(a.r)};}
static inline B1 blog1p(B1 a){return lane0(blog1p(bc(a)));} static inline B1 bexpm1(B1 a){return lane0(bexpm1(bc(a)));}
static inline B1 hsum(B8 a){double c[8],r[8]; _mm512_storeu_pd(c,a.c); _mm512_storeu_pd(r,a.r); B1 s=pt(0); for(int i=0;i<8;i++) s=s+B1{c[i],r[i]}; return s;}
// sin, cos of a point in [0,3.2]: Taylor series, absolute error < 1e-14
static inline void sincos_pt(double t,double&s,double&c){bool f=t>1.6; double x=f?3.141592653589793-t:t,z=x*x,ps=0,pc=0;
  for(int k=13;k>=1;k--){ps=(1-ps)*z/((2*k)*(2*k+1)); pc=(1-pc)*z/((2*k-1)*(2*k));} s=x*(1-ps); c=(1-pc)*(f?-1:1);}
