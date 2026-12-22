// Own interval arithmetic with outward rounding (IEEE double, round to nearest,
// every result moved one ulp outward).  No external interval library, and no
// library log/exp/erf is used inside an enclosure.
#pragma once
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <map>
#include <stdexcept>

static inline double dn(double x){ return std::nextafter(x,-INFINITY); }
static inline double up(double x){ return std::nextafter(x, INFINITY); }

struct Iv{
  double lo,hi;
  Iv():lo(0),hi(0){}
  Iv(double a):lo(a),hi(a){}
  Iv(double a,double b):lo(a),hi(b){ if(!(a<=b)) throw std::runtime_error("bad interval"); }
};
static inline Iv operator+(Iv a,Iv b){ return Iv(dn(a.lo+b.lo),up(a.hi+b.hi)); }
static inline Iv operator-(Iv a,Iv b){ return Iv(dn(a.lo-b.hi),up(a.hi-b.lo)); }
static inline Iv operator-(Iv a){ return Iv(-a.hi,-a.lo); }
static inline Iv operator*(Iv a,Iv b){
  double p=a.lo*b.lo,q=a.lo*b.hi,r=a.hi*b.lo,s=a.hi*b.hi;
  return Iv(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));
}
static inline Iv operator/(Iv a,Iv b){
  if(b.lo<=0 && b.hi>=0) throw std::runtime_error("division by interval containing 0");
  double p=a.lo/b.lo,q=a.lo/b.hi,r=a.hi/b.lo,s=a.hi/b.hi;
  return Iv(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));
}
static inline Iv sqr(Iv a){
  double m=std::max(std::fabs(a.lo),std::fabs(a.hi));
  double l=(a.lo<=0&&a.hi>=0)?0.0:std::min(std::fabs(a.lo),std::fabs(a.hi));
  double lo=l*l; return Iv(l==0?0.0:std::max(0.0,dn(lo)),up(m*m));
}
static inline Iv sqrt(Iv a){
  if(a.lo<0) throw std::runtime_error("sqrt of negative");
  double l=std::sqrt(a.lo); return Iv(a.lo==0?0.0:dn(l),up(std::sqrt(a.hi)));
}
static inline Iv hull(Iv a,Iv b){ return Iv(std::min(a.lo,b.lo),std::max(a.hi,b.hi)); }
static inline Iv imax(Iv a,Iv b){ return Iv(std::max(a.lo,b.lo),std::max(a.hi,b.hi)); }
static inline Iv imin(Iv a,Iv b){ return Iv(std::min(a.lo,b.lo),std::min(a.hi,b.hi)); }

// 2*atanh(z), |z|<=1/3, truncated series with remainder 2|z|^(2K+3)/((2K+3)(1-z^2))
static Iv two_atanh(Iv z,int K){
  Iv z2=sqr(z), p=z, s=z;
  for(int k=1;k<=K;k++){ p=p*z2; s=s+p/Iv(2.0*k+1); }
  p=p*z2;
  double az=std::max(std::fabs(p.lo),std::fabs(p.hi));
  Iv rem=Iv(az)/(Iv(2.0*K+3)*(Iv(1.0)-z2));
  double r=rem.hi; s=s+Iv(-r,r);
  return Iv(2.0)*s;
}
static Iv LN2(){ static Iv v=two_atanh(Iv(1.0)/Iv(3.0),40); return v; }
// natural logarithm of a positive double
static Iv log_pt(double a){
  if(!(a>0)) throw std::runtime_error("log of non-positive");
  int e; double m=std::frexp(a,&e);           // a=m*2^e exactly, m in [1/2,1)
  if(m<0.70710678){ m*=2; e-=1; }              // exact
  Iv M(m), z=(M-Iv(1.0))/(M+Iv(1.0));
  return Iv((double)e)*LN2()+two_atanh(z,16);
}
static Iv log(Iv a){ return Iv(log_pt(a.lo).lo,log_pt(a.hi).hi); }

// exp(-q) for a double q>=0: q=2^j r, r<=1/2, Taylor with Lagrange remainder r^(K+1)/(K+1)!
static Iv expm_pt(double q){
  if(q<0) throw std::runtime_error("expm: q<0");
  int j=0; double r=q; while(r>0.5){ r/=2; j++; } // exact halving
  Iv R(r), t(1.0), s(1.0); const int K=20;
  for(int k=1;k<=K;k++){ t=t*(-R)/Iv((double)k); s=s+t; }
  Iv rm=t*R/Iv((double)(K+1)); double m=std::max(std::fabs(rm.lo),std::fabs(rm.hi));
  s=s+Iv(-m,m);
  for(int i=0;i<j;i++) s=sqr(s);
  return s;
}
static Iv expm(Iv q){ return Iv(expm_pt(q.hi).lo,expm_pt(std::max(0.0,q.lo)).hi); }

// pi by Machin's formula pi=16 atan(1/5)-4 atan(1/239)
static Iv atan_inv(double n){
  Iv z=Iv(1.0)/Iv(n), z2=sqr(z), p=z, s=z; const int K=30;
  for(int k=1;k<=K;k++){ p=p*z2; Iv t=p/Iv(2.0*k+1); s=(k&1)? s-t : s+t; }
  p=p*z2; double r=(p/Iv(2.0*K+3)).hi; return s+Iv(-r,r);
}
static Iv PI(){ static Iv v=Iv(16.0)*atan_inv(5.0)-Iv(4.0)*atan_inv(239.0); return v; }

// standard Gaussian density and distribution function at a double s
static Iv phi_pt(double s){
  static Iv c=sqrt(Iv(2.0)*PI());
  return expm(sqr(Iv(s))/Iv(2.0))/c;
}
// Phi(s)=1/2+phi(s)*sum_{k>=0} s^(2k+1)/(2k+1)!!  (s>=0); all terms positive
static Iv Phi_pt(double s){
  if(s<0) return Iv(1.0)-Phi_pt(-s);
  Iv S(s), s2=sqr(S), t=S, sum=S; int k=0;
  for(k=1;k<400;k++){
    t=t*s2/Iv(2.0*k+1); sum=sum+t;
    double ratio=(s2/Iv(2.0*k+3)).hi;
    if(ratio<0.5 && t.hi<1e-22) { // tail <= t*ratio/(1-ratio) <= t
      sum=sum+Iv(0.0,t.hi); return Iv(0.5)+phi_pt(s)*sum; }
  }
  throw std::runtime_error("Phi: no convergence");
}
// quantile: verified bracket.  t is an interval inside (0,1)
static Iv Phi_inv(Iv t){
  double m=0.5*(t.lo+t.hi), s=0;
  for(int i=0;i<200;i++){ // plain Newton, not trusted
    double F=0.5*std::erfc(-s/std::sqrt(2.0)), f=std::exp(-s*s/2)/std::sqrt(2*M_PI);
    double d=(F-m)/f; if(d>1)d=1; if(d<-1)d=-1; s-=d; if(std::fabs(d)<1e-16) break; }
  double del=4e-16*std::max(1.0,std::fabs(s));
  double a=s-del,b=s+del;
  for(int i=0;i<60;i++){ if(Phi_pt(a).hi<=t.lo) break; del*=2; a=s-del; if(i==59) throw std::runtime_error("Phi_inv lower"); }
  del=4e-16*std::max(1.0,std::fabs(s));
  for(int i=0;i<60;i++){ if(Phi_pt(b).lo>=t.hi) break; del*=2; b=s+del; if(i==59) throw std::runtime_error("Phi_inv upper"); }
  return Iv(a,b);
}
static Iv phi(Iv s){ // enclosure for a (thin) interval
  double m=std::max(std::fabs(s.lo),std::fabs(s.hi));
  double l=(s.lo<=0&&s.hi>=0)?0.0:std::min(std::fabs(s.lo),std::fabs(s.hi));
  return Iv(phi_pt(m).lo,phi_pt(l).hi);
}

// ---------- the functions of the paper ----------
struct Fun{
  Iv w, I0, K, gamma; double x1; Iv r2, a0, a1, qstar;
  std::map<double,std::pair<Iv,Iv>> cache;
  Fun(double wn=29,double wd=32){
    w=Iv(wn)/Iv(wd);
    I0=phi(Phi_inv(Iv(1.0)/(Iv(2.0)*w)));
    K=Iv(1.0)/(Iv(2.0)*I0);
    gamma=Iv(1.0)/(Iv(4.0)*sqr(w)*sqr(I0));
    x1=1-wn/(2*wd);                 // exact for 29/32: 35/64
    r2=sqrt(Iv(2.0)); a0=Iv(4.0)*r2-Iv(5.0); a1=Iv(3.0)-Iv(2.0)*r2;
    // zero of Q'(x)=(2/3)(4 sqrt2-3)-4 a0 x-8 a1 x^2 in (0,1)
    Iv c=Iv(2.0)/Iv(3.0)*(Iv(4.0)*r2-Iv(3.0));
    qstar=(sqrt(Iv(16.0)*sqr(a0)+Iv(32.0)*a1*c)-Iv(4.0)*a0)/(Iv(16.0)*a1);
  }
  const std::pair<Iv,Iv>& ev(double x){
    auto it=cache.find(x); if(it!=cache.end()) return it->second;
    Iv t=(Iv(1.0)-Iv(x))/w, s=Phi_inv(t);
    return cache[x]=std::make_pair(K*phi(s),K/w*s);
  }
  Iv J(double x){ if(x==1.0) return Iv(0.0); return ev(x).first; }
  Iv dJ(double x){ return ev(x).second; }
  // enclosures of J over [a,b] by unimodality (max at x1)
  double Jlo(double a,double b){ return std::min(J(a).lo,J(b).lo); }
  double Jhi(double a,double b){ if(b<x1) return J(b).hi; if(a>x1) return J(a).hi; return J(x1).hi; }
  Iv Jr(double a,double b){ return Iv(Jlo(a,b),Jhi(a,b)); }
  Iv dJr(double a,double b){ return Iv(dJ(b).lo,dJ(a).hi); } // J' decreasing
  Iv L(double x){ if(x==0) return Iv(0.0); return Iv(x)*sqrt(-log_pt(x)/LN2()); }
  Iv dL(double x){ Iv l=-log_pt(x); return (l-Iv(0.5))/sqrt(l*LN2()); }
  Iv d2L(double x){ Iv l=-log_pt(x); return -(l+Iv(0.5))/(Iv(2.0)*Iv(x)*l*sqrt(l)*sqrt(LN2())); }
  Iv Q(Iv x){ return Iv(2.0)/Iv(3.0)*x*(Iv(1.0)-x)*(Iv(4.0)*r2-Iv(3.0)+Iv(4.0)*a1*x); }
  Iv dQ(Iv x){ return Iv(2.0)/Iv(3.0)*(Iv(4.0)*r2-Iv(3.0))-Iv(4.0)*a0*x-Iv(8.0)*a1*sqr(x); }
  Iv d2Q(Iv x){ return -Iv(4.0)*a0-Iv(16.0)*a1*x; }
  // upper bound of Q on [a,b] (Q increases up to qstar, decreases after it)
  double Qhi(double a,double b){ if(b<=qstar.lo) return Q(Iv(b)).hi; if(a>=qstar.hi) return Q(Iv(a)).hi; return Q(qstar).hi; }
  double Qlo(double a,double b){ return std::min(Q(Iv(a)).lo,Q(Iv(b)).lo); } // concave
};
