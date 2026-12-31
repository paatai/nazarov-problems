// Curated by Paata Ivanisvili
// Jets of order 2 (value, gradient, Hessian) with ball coefficients. J: variables (u,theta,s); YJ: (u,theta); SJ: s.
#pragma once
#include "ball.h"
template<class T> struct SJ{Ball<T> v,d,e;};               // e = second derivative
template<class T> struct YJ{Ball<T> v,g[2],h[3];};         // h: uu,ut,tt
template<class T> struct J{Ball<T> v,g[3],h[6];};          // h: uu,ut,us,tt,ts,ss
#define IN static inline __attribute__((always_inline))
template<class T> IN SJ<T> operator*(const SJ<T>&a,const SJ<T>&b){return {a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+2.0*(a.d*b.d)+a.v*b.e};}
template<class T> IN SJ<T> operator+(const SJ<T>&a,const SJ<T>&b){return {a.v+b.v,a.d+b.d,a.e+b.e};}
template<class T> IN SJ<T> operator*(double k,const SJ<T>&a){return {k*a.v,k*a.d,k*a.e};}
IN SJ<double> sconst(B1 a){return {a,pt(0),pt(0)};}
IN SJ<double> sexp(const SJ<double>&a){B1 E=bexp(a.v); return {E,E*a.d,E*(a.e+a.d*a.d)};}
IN SJ<double> sinv(const SJ<double>&a){B1 i=inv(a.v),i2=i*i; return {i,-(i2*a.d),2.0*(i2*i*a.d*a.d)-i2*a.e};}
template<int O,class T> IN YJ<T> yadd(const YJ<T>&a,const YJ<T>&b){YJ<T> r; r.v=a.v+b.v; for(int i=0;i<2;i++) r.g[i]=a.g[i]+b.g[i]; if(O>1) for(int i=0;i<3;i++) r.h[i]=a.h[i]+b.h[i]; return r;}
template<int O,class T> IN YJ<T> ysub(const YJ<T>&a,const YJ<T>&b){YJ<T> r; r.v=a.v-b.v; for(int i=0;i<2;i++) r.g[i]=a.g[i]-b.g[i]; if(O>1) for(int i=0;i<3;i++) r.h[i]=a.h[i]-b.h[i]; return r;}
template<int O,class T> IN YJ<T> yscale(const YJ<T>&a,const Ball<T>&k){YJ<T> r; r.v=a.v*k; for(int i=0;i<2;i++) r.g[i]=a.g[i]*k; if(O>1) for(int i=0;i<3;i++) r.h[i]=a.h[i]*k; return r;}
template<int O,class T> IN YJ<T> yscale(const YJ<T>&a,double k){YJ<T> r; r.v=k*a.v; for(int i=0;i<2;i++) r.g[i]=k*a.g[i]; if(O>1) for(int i=0;i<3;i++) r.h[i]=k*a.h[i]; return r;}
template<int O,class T> IN YJ<T> ymul(const YJ<T>&a,const YJ<T>&b){YJ<T> r; r.v=a.v*b.v; for(int i=0;i<2;i++) r.g[i]=a.g[i]*b.v+a.v*b.g[i];
  if(O>1){r.h[0]=a.h[0]*b.v+2.0*(a.g[0]*b.g[0])+a.v*b.h[0]; r.h[1]=a.h[1]*b.v+a.g[0]*b.g[1]+a.g[1]*b.g[0]+a.v*b.h[1]; r.h[2]=a.h[2]*b.v+2.0*(a.g[1]*b.g[1])+a.v*b.h[2];} return r;}
template<int O,class T> IN YJ<T> ycomp(const YJ<T>&a,Ball<T> f,Ball<T> f1,Ball<T> f2){YJ<T> r; r.v=f; for(int i=0;i<2;i++) r.g[i]=f1*a.g[i];
  if(O>1){r.h[0]=f1*a.h[0]+f2*(a.g[0]*a.g[0]); r.h[1]=f1*a.h[1]+f2*(a.g[0]*a.g[1]); r.h[2]=f1*a.h[2]+f2*(a.g[1]*a.g[1]);} return r;}
template<int O,class T> IN YJ<T> yinv(const YJ<T>&a){Ball<T> i=inv(a.v),i2=i*i; return ycomp<O>(a,i,-i2,2.0*(i2*i));}
template<int O,class T> IN YJ<T> ylog(const YJ<T>&a){Ball<T> i=inv(a.v); return ycomp<O>(a,blog(a.v),i,-(i*i));}
template<int O,class T> IN YJ<T> ylog1p(const YJ<T>&a){Ball<T> i=inv(addc(a.v,1.0)); return ycomp<O>(a,blog1p(a.v),i,-(i*i));}
template<int O,class T> IN J<T> jadd(const J<T>&a,const J<T>&b){J<T> r; r.v=a.v+b.v; for(int i=0;i<3;i++) r.g[i]=a.g[i]+b.g[i]; if(O>1) for(int i=0;i<6;i++) r.h[i]=a.h[i]+b.h[i]; return r;}
template<int O,class T> IN J<T> jscale(const J<T>&a,double k){J<T> r; r.v=k*a.v; for(int i=0;i<3;i++) r.g[i]=k*a.g[i]; if(O>1) for(int i=0;i<6;i++) r.h[i]=k*a.h[i]; return r;}
template<int O,class T> IN J<T> jmul(const J<T>&a,const J<T>&b){J<T> r; r.v=a.v*b.v; for(int i=0;i<3;i++) r.g[i]=a.g[i]*b.v+a.v*b.g[i];
  if(O>1){int k=0; for(int i=0;i<3;i++) for(int j=i;j<3;j++,k++) r.h[k]=(i==j)?a.h[k]*b.v+2.0*(a.g[i]*b.g[i])+a.v*b.h[k]:a.h[k]*b.v+a.g[i]*b.g[j]+a.g[j]*b.g[i]+a.v*b.h[k];} return r;}
template<int O,class T> IN J<T> jmulS(const J<T>&a,const SJ<T>&b){J<T> r; r.v=a.v*b.v; r.g[0]=a.g[0]*b.v; r.g[1]=a.g[1]*b.v; r.g[2]=a.g[2]*b.v+a.v*b.d;
  if(O>1){r.h[0]=a.h[0]*b.v; r.h[1]=a.h[1]*b.v; r.h[2]=a.h[2]*b.v+a.g[0]*b.d; r.h[3]=a.h[3]*b.v; r.h[4]=a.h[4]*b.v+a.g[1]*b.d; r.h[5]=a.h[5]*b.v+2.0*(a.g[2]*b.d)+a.v*b.e;} return r;}
template<class T> IN Ball<T> zero(const Ball<T>&a){return {a.c*0.0,a.c*0.0};}
// product of a YJ and an SJ
template<int O,class T> IN J<T> ys(const YJ<T>&a,const SJ<T>&b){J<T> r; r.v=a.v*b.v; r.g[0]=a.g[0]*b.v; r.g[1]=a.g[1]*b.v; r.g[2]=a.v*b.d;
  if(O>1){r.h[0]=a.h[0]*b.v; r.h[1]=a.h[1]*b.v; r.h[2]=a.g[0]*b.d; r.h[3]=a.h[2]*b.v; r.h[4]=a.g[1]*b.d; r.h[5]=a.v*b.e;} return r;}
template<int O,class T> IN J<T> addS(J<T> a,const SJ<T>&b){a.v=a.v+b.v; a.g[2]=a.g[2]+b.d; if(O>1) a.h[5]=a.h[5]+b.e; return a;}
template<int O,class T> IN J<T> addY(J<T> a,const YJ<T>&b){a.v=a.v+b.v; a.g[0]=a.g[0]+b.g[0]; a.g[1]=a.g[1]+b.g[1]; if(O>1){a.h[0]=a.h[0]+b.h[0]; a.h[1]=a.h[1]+b.h[1]; a.h[3]=a.h[3]+b.h[2];} return a;}
// derivatives of F(a) when F'=F''=E (exp, expm1): value f given separately
template<int O,class T> IN J<T> jexplike(const J<T>&a,Ball<T> f,Ball<T> E){J<T> r; r.v=f; for(int i=0;i<3;i++) r.g[i]=E*a.g[i];
  if(O>1){int k=0; for(int i=0;i<3;i++) for(int j=i;j<3;j++,k++) r.h[k]=E*(a.h[k]+a.g[i]*a.g[j]);} return r;}
template<int O,class T> IN J<T> jexp(const J<T>&a){Ball<T> E=bexp(a.v); return jexplike<O>(a,E,E);}
template<int O,class T> IN J<T> jexpm1(const J<T>&a){Ball<T> f=bexpm1(a.v); return jexplike<O>(a,f,addc(f,1.0));}
IN YJ<vd> bcY(const YJ<double>&a){YJ<vd> r; r.v=bc(a.v); for(int i=0;i<2;i++) r.g[i]=bc(a.g[i]); for(int i=0;i<3;i++) r.h[i]=bc(a.h[i]); return r;}
IN J<vd> bcJ(const J<double>&a){J<vd> r; r.v=bc(a.v); for(int i=0;i<3;i++) r.g[i]=bc(a.g[i]); for(int i=0;i<6;i++) r.h[i]=bc(a.h[i]); return r;}
IN SJ<vd> bcS(const SJ<double>&a){return {bc(a.v),bc(a.d),bc(a.e)};}
IN J<double> hsumJ(const J<vd>&a,int O){J<double> r; r.v=hsum(a.v); for(int i=0;i<3;i++) r.g[i]=hsum(a.g[i]); for(int i=0;i<6;i++) r.h[i]=(O>1)?hsum(a.h[i]):pt(0); return r;}
template<class T> IN J<T> jzero(T z){J<T> r; Ball<T> b={z*0.0,z*0.0}; r.v=b; for(int i=0;i<3;i++) r.g[i]=b; for(int i=0;i<6;i++) r.h[i]=b; return r;}
