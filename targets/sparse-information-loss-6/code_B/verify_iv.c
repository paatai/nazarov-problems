/* Curated by Paata Ivanisvili
   Interval arithmetic check of claim (C2) in the proof of Lemma 14 of constructor_B.md: W(y,q) >= 1/200 on [-1,1]x[0,1].
   All operations are rounded upwards (fesetround(FE_UPWARD)); an interval [lo,hi] is stored as (n,h) = (-lo,hi).
   W = sum_{n<=100} co_0[n][rho^n]F_0 + sum_{j=1}^4 sum_{n<=24} co_j[n][rho^n]F_j + F_0(9/10)-F_1(9/10) + (tail n > 100),
   F_j = L_j(1-rho^2)D^{-3/2}, D = (1-q)(1-rho y)+q L_j(1-rho^2) = P(1-rho x1-rho^2 x2), P = 1-q+q L_j, L = (1,2,5,13,37).
   [rho^n](1-rho x1-rho^2 x2)^{-s} = g_n: n g_n = (n-1+s)x1 g_{n-1}+(n-2+2s)x2 g_{n-2}.
   On a box: W >= W(centre)-max|W_y| hy-max|W_q| hq, with interval enclosures of W_y, W_q on the whole box.
   Compile: gcc -O2 -frounding-math -o /tmp/verify_iv verify_iv.c -lm ; usage: verify_iv table [part nparts] ; verify_iv table at y q (prints one value) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fenv.h>
#include <string.h>
#pragma STDC FENV_ACCESS ON
typedef struct {double n,h;} iv;
static inline double mx(double a,double b){return a>b?a:b;}
static inline iv I(double a){iv r={-a,a};return r;}
static inline iv mk(double lo,double hi){iv r={-lo,hi};return r;}
static inline iv add(iv x,iv y){iv r={x.n+y.n,x.h+y.h};return r;}
static inline iv neg(iv x){iv r={x.h,x.n};return r;}
static inline iv sub(iv x,iv y){return add(x,neg(y));}
static inline iv mul(iv x,iv y){iv r; double xn=x.n,xh=x.h,yn=y.n,yh=y.h; r.h=mx(mx(xn*yn,(-xn)*yh),mx(xh*(-yn),xh*yh)); r.n=mx(mx((-xn)*yn,xn*yh),mx(xh*yn,(-xh)*yh)); return r;}
static inline iv scal(double c,iv x){ /* c >= 0 exact */ iv r={c*x.n,c*x.h};return r;}
static inline iv dvi(iv x,double d){ /* d > 0 exact */ iv r={x.n/d,x.h/d};return r;}
static inline iv inv(iv x){ /* x > 0 */ iv r; r.h=1.0/(-x.n); r.n=(-1.0)/x.h; return r;}
static inline iv rt(iv x){ /* x > 0 */ iv r; r.h=sqrt(x.h); r.n=-nextafter(sqrt(-x.n),0.0); return r;}
static inline double mag(iv x){return mx(fabs(x.n),fabs(x.h));}
#define NE 100
#define NN 24
static iv co0[NE+1],co[5][NN+1]; static double tail; static const double L[5]={1,2,5,13,37}; static iv r9,r81;
/* sum_n c_n [rho^n] of (1-rho^2) D^{-3/2} */
static void Dcoef(iv y,iv q,double Lj,iv *P,iv *x1,iv *x2){iv p=sub(I(1),q); *P=add(p,scal(Lj,q)); iv ip=inv(*P); *x1=mul(mul(p,y),ip); *x2=mul(scal(Lj,q),ip); if(x2->h>1)x2->h=1; if(x1->h>1)x1->h=1; if(x1->n>1)x1->n=1;}
static void seq(iv x1,iv x2,double twos,int nm,iv *g){ /* s = twos/2 ; coefficients (2n-2+2s)/(2n), (2n-4+4s)/(2n) */
  g[0]=I(1); g[1]=scal(twos/2,x1); for(int n=2;n<=nm;n++) g[n]=dvi(add(mul(scal(2*n-2+twos,x1),g[n-1]),mul(scal(2*n-4+2*twos,x2),g[n-2])),2.0*n);}
static iv Wval(iv y,iv q){ iv W=I(0),g[NE+1]; for(int j=0;j<5;j++){int nm=j?NN:NE; iv P,x1,x2; Dcoef(y,q,L[j],&P,&x1,&x2); seq(x1,x2,3,nm,g); iv s=I(0); for(int n=0;n<=nm;n++){iv t=n>=2?sub(g[n],g[n-2]):g[n]; s=add(s,mul(j?co[j][n]:co0[n],t));} iv ip=inv(P); W=add(W,scal(L[j],mul(s,mul(ip,rt(ip)))));
    if(j<2){ iv D=add(mul(sub(I(1),q),sub(I(1),mul(r9,y))),mul(scal(L[j],q),sub(I(1),r81))); iv id=inv(D); iv F=mul(scal(L[j],sub(I(1),r81)),mul(id,rt(id))); W=j?sub(W,F):add(W,F);} }
  return add(W,mk(-tail,tail)); }
static void Wder(iv y,iv q,double *My,double *Mq){ iv Wy=I(0),Wq=I(0),f[NE+1]; for(int j=0;j<5;j++){int nm=j?NN:NE; iv P,x1,x2; Dcoef(y,q,L[j],&P,&x1,&x2); seq(x1,x2,5,nm,f); iv sy=I(0),sq=I(0),h[NE+1]; iv a0=I(L[j]-1),a2=I(-L[j]);
    for(int n=0;n<=nm;n++){ iv t=mul(a0,f[n]); if(n>=1)t=add(t,mul(y,f[n-1])); if(n>=2)t=add(t,mul(a2,f[n-2])); h[n]=t; iv c=j?co[j][n]:co0[n]; if(n>=1){iv u=n>=3?sub(f[n-1],f[n-3]):f[n-1]; sy=add(sy,mul(c,u));} iv w=n>=2?sub(h[n],h[n-2]):h[n]; sq=add(sq,mul(c,w)); }
    iv ip=inv(P); iv p5=mul(mul(ip,ip),rt(ip)); iv K=scal(1.5*L[j],p5); Wy=add(Wy,mul(mul(K,sub(I(1),q)),sy)); Wq=sub(Wq,mul(K,sq));
    if(j<2){ iv D=add(mul(sub(I(1),q),sub(I(1),mul(r9,y))),mul(scal(L[j],q),sub(I(1),r81))); iv id=inv(D); iv d5=mul(mul(id,id),rt(id)); iv K2=scal(1.5*L[j],mul(sub(I(1),r81),d5)); iv ty=mul(mul(K2,r9),sub(I(1),q)); iv dq=sub(scal(L[j],sub(I(1),r81)),sub(I(1),mul(r9,y))); iv tq=neg(mul(K2,dq)); if(j){ty=neg(ty);tq=neg(tq);} Wy=add(Wy,ty); Wq=add(Wq,tq);} }
  *My=mag(Wy); *Mq=mag(Wq); }
int main(int ac,char**av){ fesetround(FE_UPWARD); FILE*F=fopen(av[1],"r"); char bf[400]; if(!F||!fgets(bf,400,F))return 1; double lo,hi; if(fscanf(F,"%la",&tail)!=1)return 1; for(int n=0;n<=NE;n++){if(fscanf(F,"%la %la",&lo,&hi)!=2)return 1; co0[n]=mk(lo,hi);} for(int j=1;j<5;j++)for(int n=0;n<=NN;n++){if(fscanf(F,"%la %la",&lo,&hi)!=2)return 1; co[j][n]=mk(lo,hi);} fclose(F);
  r9=dvi(I(9),10); r81=dvi(I(81),100); if(ac>4&&!strcmp(av[2],"at")){double My,Mq,y=atof(av[3]),q=atof(av[4]); iv w=Wval(I(y),I(q)); Wder(I(y),I(q),&My,&Mq); printf("W(%g,%g) in [%.15f,%.15f], |W_y| <= %.8f, |W_q| <= %.8f\n",y,q,-w.n,w.h,My,Mq); return 0;}
  int part=ac>3?atoi(av[2]):0,np=ac>3?atoi(av[3]):1; const double thr=0.005; long cells=0; double low=1e9,ly=0,lq=0; int maxd=0;
  typedef struct{double y0,y1,q0,q1;int d;}box; static box st[4000]; int NY=64,NQ=64; double wmin=1e9;
  for(int a=0;a<NY;a++) for(int b=0;b<NQ;b++){ if((a*NQ+b)%np!=part)continue; int sp=0; box B0={-1+2.0*a/NY,-1+2.0*(a+1)/NY,(double)b/NQ,(double)(b+1)/NQ,0}; st[sp++]=B0;
    while(sp){ box B=st[--sp]; double yc=.5*(B.y0+B.y1),qc=.5*(B.q0+B.q1); double hy=B.y1-yc,hq=B.q1-qc,My,Mq; if(yc-B.y0>hy)hy=yc-B.y0; if(qc-B.q0>hq)hq=qc-B.q0; iv w=Wval(I(yc),I(qc)); double wl=-w.n; if(wl<wmin)wmin=wl; if(wl<thr){printf("W < 1/200 near (%g,%g): %g\n",yc,qc,wl);return 2;}
      Wder(mk(B.y0,B.y1),mk(B.q0,B.q1),&My,&Mq); double dv=My*hy+Mq*hq; double lb=-(w.n+dv); cells++; if(lb>=thr){ if(lb<low){low=lb;ly=yc;lq=qc;} if(B.d>maxd)maxd=B.d; continue; }
      if(B.d>60||sp>3990){printf("too deep at (%g,%g)\n",yc,qc);return 3;} box C1=B,C2=B; C1.d=C2.d=B.d+1; if(My*hy>=Mq*hq){C1.y1=yc;C2.y0=yc;}else{C1.q1=qc;C2.q0=qc;} st[sp++]=C1; st[sp++]=C2; } }
  printf("part %d/%d: W >= 1/200 VERIFIED; boxes %ld, max depth %d, smallest verified lower bound %.6f at (%.4f,%.6f), smallest centre value %.6f\n",part,np,cells,maxd,low,ly,lq,wmin); return 0; }
