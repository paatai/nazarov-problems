// Curated by Paata Ivanisvili : rigorous upper bounds for the levels 2 max u_T on a block of a union of n<=3 intervals.
// interval arithmetic with outward rounding (rounding mode UPWARD, lower ends stored with opposite sign), Gauss-Legendre with 10 nodes on graded
// panels, remainder <= len*M*2.0e-12, M = bound of the integrand on the Bernstein ellipse rho=4 (|I-I_N| <= h*4.02*M*rho^{-2N}/(1-rho^{-2})).
// level = int_block |u'| dx; u' = Q/sqrt|prod|, Q monic of degree n with exactly one zero in every block.
#pragma once
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include "itab.h"
struct I{double n,h;};                       // [-n,h]
static inline I mk(double x){return {-x,x};}
static inline I fromT(const double t[2]){return {-t[0],t[1]};}
static inline double lo(I a){return -a.n;}
static inline I operator+(I a,I b){return {a.n+b.n,a.h+b.h};}
static inline I operator-(I a,I b){return {a.n+b.h,a.h+b.n};}
static inline I neg(I a){return {a.h,a.n};}
static inline I pmul(I a,I b){return {a.n*(-b.n),a.h*b.h};}   // both >= 0
static inline I operator*(I a,I b){ double al=-a.n,ah=a.h,bl=-b.n,bh=b.h; if(al>=0&&bl>=0) return pmul(a,b);
  double h=std::max(std::max(al*bl,al*bh),std::max(ah*bl,ah*bh)); double n=std::max(std::max((-al)*bl,(-al)*bh),std::max((-ah)*bl,(-ah)*bh)); return {n,h}; }
static inline I pinv(I a){ return {(-1.0)/a.h,1.0/(-a.n)}; }                 // a>0 : -(1/h) rounded up, 1/lo rounded up
static inline I inv(I a){ if(-a.n>0) return pinv(a); if(a.h<0) return neg(pinv(neg(a))); return {INFINITY,INFINITY}; }
static inline I psqrt(I a){ double l=-a.n; if(l<0)l=0; double s=std::sqrt(l); return {-(std::nextafter(s,0.0)),std::sqrt(a.h)}; }
static inline double mag(I a){return std::max(a.n,a.h);}
struct Geo{ int n; I L[3]; I e[3][3]; };     // e[b][l]: distance between the near ends of the blocks b and l
static long g_ev=0;
static inline void factors(const Geo&g,int b,I s2,I c2,I*d,I&R){ I xl=pmul(g.L[b],s2),xr=pmul(g.L[b],c2); R=mk(1); for(int l=0;l<g.n;l++){ I hl={g.L[l].n*.5,g.L[l].h*.5};
    if(l<b){ I z=xl+g.e[b][l]; R=pmul(R,pmul(z,z+g.L[l])); d[l]=z+hl; } else if(l>b){ I z=xr+g.e[b][l]; R=pmul(R,pmul(z,z+g.L[l])); d[l]=neg(z+hl); } else { I t=s2-c2; I hL={g.L[b].n*.5,g.L[b].h*.5}; d[l]=hL*t; } } }
struct Pan{ int p; bool right; };            // table index p, right: lies at the right end (sin^2 and cos^2 exchanged)
static int panlist(const Geo&g,int b,Pan*out){ int c=0; for(int side=0;side<2;side++){ int nb=side==0?b-1:b+1; bool has=nb>=0&&nb<g.n; int k=0; if(has){ double r=(-g.e[b][nb].n)/g.L[b].h; r=r*(1-1e-12); // lower bound of gap/L
        while(k<KM-1){ double z=0.7853981633974484/std::ldexp(1.0,k); if(z*z<=.49*r) break; k++; } }
      if(side==0){ out[c++]={2*k+1,false}; for(int j=k-1;j>=0;j--) out[c++]={2*j,false}; } else { for(int j=0;j<k;j++) out[c++]={2*j,true}; out[c++]={2*k+1,true}; } } return c; }
// bounds on the ellipse: D[l] >= |d_l|, fac >= 1/sqrt|R|
static void ellb(const Geo&g,int b,Pan q,double*D,double&fac){ const double*K=KP[q.p]; bool t1=q.p&1; double Lh=g.L[b].h; double sS=q.right?K[3]:K[2], sC=q.right?K[2]:K[3]; // sup|sin^2 phi|, sup|cos^2 phi|
  I sm=t1?mk(0):fromT(tSE[2*q.p]), cm=fromT(tCE[2*q.p+1]); double den=1; // lower bound product (keep as lower bound via -n)
  I P=mk(1); double kap=1; for(int l=0;l<g.n;l++){ double hl=g.L[l].h*.5; if(l==b){ D[l]=Lh*(std::min(sS,sC)+.5); continue; } bool leftn=l<b; D[l]=Lh*(leftn?sS:sC)+g.e[b][l].h+hl;
    bool stype=(leftn!=q.right); I base=pmul(g.L[b],stype?sm:cm)+g.e[b][l]; P=pmul(P,pmul(base,base+g.L[l])); kap*=stype?(t1?.55:K[0]*.999999):K[1]*.999999; }
  (void)den; I s=psqrt(P); fac=1.0/((-s.n)*(kap*(1-1e-14))); }
static const double CR=2.0e-12;
static double lev_up(int n,const double*Ld,const double*Gd,int ib){ int old=fegetround(); fesetround(FE_UPWARD); asm volatile("":::"memory"); { volatile double t1=1.0,t2=1e-30; volatile double t3=t1+t2; if(!(t3>1.0)) return INFINITY; } g_ev++; Geo g; g.n=n; for(int i=0;i<n;i++) g.L[i]=mk(Ld[i]);
  for(int b=0;b<n;b++) for(int l=b+1;l<n;l++){ I s=mk(Gd[b]); for(int k=b+1;k<l;k++) s=s+g.L[k]+mk(Gd[k]); g.e[b][l]=g.e[l][b]=s; }
  I A[3][3],B[3]; Pan pl[3][100]; int np[3];
  for(int b=0;b<n;b++){ np[b]=panlist(g,b,pl[b]); for(int j=0;j<n;j++)A[b][j]=mk(0); B[b]=mk(0);
    for(int q=0;q<np[b];q++){ Pan P=pl[b][q]; for(int k=0;k<NG;k++){ int t=P.p*NG+k; I s2=fromT(P.right?tC[t]:tS[t]),c2=fromT(P.right?tS[t]:tC[t]); I d[3],R; factors(g,b,s2,c2,d,R); I w=pmul(fromT(tW[t]),pinv(psqrt(R))); w={2*w.n,2*w.h};
        if(n==1){A[b][0]=A[b][0]+w;B[b]=B[b]-w*d[0];} else if(n==2){ A[b][0]=A[b][0]+w*d[1];A[b][1]=A[b][1]+w*d[0];B[b]=B[b]-w*(d[0]*d[1]); }
        else { I a=d[0]*d[1]; A[b][2]=A[b][2]+w*a; A[b][1]=A[b][1]+w*(d[0]*d[2]); A[b][0]=A[b][0]+w*(d[1]*d[2]); B[b]=B[b]-w*(a*d[2]); } }
      double D[3],f; ellb(g,b,P,D,f); double len=KP[P.p][4]; double pr=2*f*len*CR; for(int j=0;j<n;j++){ double z=pr; for(int l=0;l<n;l++) if(l!=j) z*=D[l]; A[b][j]=A[b][j]+I{z,z}; } double z=pr; for(int l=0;l<n;l++) z*=D[l]; B[b]=B[b]+I{z,z}; } }
  I q[3]; if(n==1) q[0]=B[0]*inv(A[0][0]); else if(n==2){ I id=inv(A[0][0]*A[1][1]-A[0][1]*A[1][0]); q[0]=(B[0]*A[1][1]-A[0][1]*B[1])*id; q[1]=(A[0][0]*B[1]-B[0]*A[1][0])*id; }
  else { auto det=[&](I*a,I*b,I*c){ return a[0]*(b[1]*c[2]-b[2]*c[1])-b[0]*(a[1]*c[2]-a[2]*c[1])+c[0]*(a[1]*b[2]-a[2]*b[1]); }; I c0[3],c1[3],c2[3]; for(int i=0;i<3;i++){c0[i]=A[i][0];c1[i]=A[i][1];c2[i]=A[i][2];} I id=inv(det(c0,c1,c2)); q[0]=det(B,c1,c2)*id; q[1]=det(c0,B,c2)*id; q[2]=det(c0,c1,B)*id; }
  auto V=[&](I s2,I c2){ I d[3],R; factors(g,ib,s2,c2,d,R); I Q; if(n==1) Q=d[0]+q[0]; else if(n==2) Q=d[0]*d[1]+q[0]*d[1]+q[1]*d[0]; else Q=d[0]*d[1]*d[2]+q[0]*(d[1]*d[2])+q[1]*(d[0]*d[2])+q[2]*(d[0]*d[1]); I r=Q*pinv(psqrt(R)); return I{2*r.n,2*r.h}; };
  auto sgn=[](I v){ return -v.n>0?1:(v.h<0?-1:0); };
  double tot=0; for(int qn=0;qn<np[ib];qn++){ Pan P=pl[ib][qn]; int a=2*P.p,b=2*P.p+1; I va=V(fromT(P.right?tCE[a]:tSE[a]),fromT(P.right?tSE[a]:tCE[a])),vb=V(fromT(P.right?tCE[b]:tSE[b]),fromT(P.right?tSE[b]:tCE[b])); int sa=sgn(va),sb=sgn(vb);
    double D[3],f; ellb(g,ib,P,D,f); double Mv=1; for(int l=0;l<n;l++)Mv*=D[l]; for(int j=0;j<n;j++){ double z=mag(q[j]); for(int l=0;l<n;l++) if(l!=j) z*=D[l]; Mv+=z; } Mv*=2*f; double len=KP[P.p][4];
    if(sa!=0&&sa==sb){ I S=mk(0); for(int k=0;k<NG;k++){ int t=P.p*NG+k; S=S+fromT(tW[t])*V(fromT(P.right?tC[t]:tS[t]),fromT(P.right?tS[t]:tC[t])); } tot+=(sa>0?S.h:S.n)+len*Mv*CR; }
    else { int sg[SUB+1]; for(int k=0;k<=SUB;k++){ int t=P.p*(SUB+1)+k; sg[k]=sgn(V(fromT(P.right?uCE[t]:uSE[t]),fromT(P.right?uSE[t]:uCE[t]))); } double l2=len/SUB; for(int u=0;u<SUB;u++){ I S=mk(0),S2=mk(0); for(int k=0;k<NG;k++){ int t=(P.p*SUB+u)*NG+k; I v=V(fromT(P.right?uC[t]:uS[t]),fromT(P.right?uS[t]:uC[t])); I w=fromT(uW[t]); S=S+w*v; double m=mag(v); S2=S2+I{0,w.h*(m*m)}; }
        if(sg[u]!=0&&sg[u]==sg[u+1]) tot+=(sg[u]>0?S.h:S.n)+l2*Mv*CR; else tot+=std::sqrt(l2*(S2.h+l2*(Mv*Mv)*CR)); } } }
  volatile double out=tot; { volatile double t1=1.0,t2=1e-30; volatile double t3=t1+t2; if(!(t3>1.0)) out=INFINITY; } asm volatile("":::"memory"); fesetround(old); asm volatile("":::"memory"); return out; }
