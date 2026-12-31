// Curated by Paata Ivanisvili
// Rigorous upper bounds for the levels 2 max u_T on a block of T = union of n <= 5 intervals; INTERVAL arithmetic (rounding mode upward, an interval is stored as [-n,h]).
// P = monic polynomial with one zero xi_j in every block j (its place is given by an exact double psi_j and a side: distance L_j sin^2 psi_j from the left or the right end of block j).
// h(z) = Im int P/sqrt(R): |u_T-h| <= max |partial sums of r_j| (maximum principle), so level_i <= 2 max(I_i,|r_i|)+4 sum |r_j|, I_i = |int from the left end of block i to xi_i|, r_j = int over block j.
// Lengths L_j and gaps G_j are intervals; the bound holds for all values in these intervals. Quadrature: 16 nodes per panel, error (64/15) M rho^-32/(1-rho^-2), rho = 7/2, M = bound on the Bernstein ellipse
// (computed for every panel from |L t+D| <= L r2+D, |L t+D| >= L r1+D, |L(1-t)+D| >= L r3+D). Compile: gcc -O2 -frounding-math -fno-math-errno -ffp-contract=off -msse2 -mfpmath=sse
#ifndef IVLEVEL_H
#define IVLEVEL_H
#include <math.h>
#include <fenv.h>
#include <stdio.h>
#include <stdlib.h>
#include "tab.h"
#define NB 5
typedef struct {double n,h;} iv;
static inline iv ex(double x){iv r={-x,x};return r;}
static inline iv mk(const double*p){iv r={-p[0],p[1]};return r;}
static inline iv add(iv a,iv b){iv r={a.n+b.n,a.h+b.h};return r;}
static inline iv sub(iv a,iv b){iv r={a.n+b.h,a.h+b.n};return r;}
static inline iv mulp(iv a,iv b){iv r={a.n*(-b.n),a.h*b.h};return r;}                  // a, b >= 0
static inline iv divp(iv a,iv b){iv r={a.n/b.h,a.h/(-b.n)};return r;}                  // a >= 0, b > 0
static inline iv sqrtp(iv a){double lo=-a.n; iv r; r.h=__builtin_sqrt(a.h); r.n=lo>0?a.n/__builtin_sqrt(lo):0; return r;}   // lo/sqrt_up(lo) <= sqrt(lo)
static inline iv dbl(iv a){iv r={2*a.n,2*a.h};return r;}
static long NEV=0;
// sin^2(ph), 0 <= ph <= pi/4+: x = ph^2, sin ph = ph(1-x/6(1-x/20(1-...))) alternating, 11 terms, remainder in [0,1]
static iv sin2(iv ph){ iv x=mulp(ph,ph),one={-1,1},s={0,1}; for(int k=11;k>=1;k--){ iv q=divp(x,ex((double)((2*k)*(2*k+1)))); s=sub(one,mulp(q,s)); } iv r=mulp(ph,s); return mulp(r,r); }
typedef struct {int n; iv L[NB],G[NB]; int side[NB]; double psi[NB]; iv s[NB],c[NB]; int K[NB][2];} Cfg;     // s = sin^2 psi, c = 1-s
// distances of block j from block i (near end, zero, far end), as intervals
static void dist(const Cfg*g,int i,int j,iv*D){ iv e; if(j<i){ e=g->G[j]; for(int l=j+1;l<i;l++){ e=add(e,g->L[l]); e=add(e,g->G[l]); } D[0]=e; D[1]=add(e,mulp(g->L[j],g->side[j]?g->s[j]:g->c[j])); D[2]=add(e,g->L[j]); }
  else { e=g->G[i]; for(int l=i+1;l<j;l++){ e=add(e,g->L[l]); e=add(e,g->G[l]); } D[0]=e; D[1]=add(e,mulp(g->L[j],g->side[j]?g->c[j]:g->s[j])); D[2]=add(e,g->L[j]); } }
// value of prod_{j != i} |x-xi_j|/sqrt(|x-a_j||x-b_j|) at a point whose distances from the two ends of block i are xe (this side hh) and xo
static inline iv prodF(int n,int i,int hh,iv xe,iv xo,iv D[NB][3]){ iv p={-1,1},q={-1,1}; for(int j=0;j<n;j++) if(j!=i){ iv b=((j<i)==(hh==0))?xe:xo; p=mulp(p,add(b,D[j][1])); q=mulp(q,mulp(add(b,D[j][0]),add(b,D[j][2]))); } return divp(p,sqrtp(q)); }
static double bnd(int n,int i,int hh,iv Li,const double*B,double tz,iv D[NB][3]){     // upper bound of |f| on the ellipse; f = |t-t_zero| prod F
  double Lh=Li.h; double lo1=-(B[0]<0?(-B[0])*Lh:(-B[0])*(-Li.n)); double nlo3=(-B[2])*(-Li.n); double p=1; iv q={-1,1}; // lo1: lower bound of L r1; -nlo3: lower bound of L r3
  for(int j=0;j<n;j++) if(j!=i){ iv lb; if((j<i)==(hh==0)){ p*=(Lh*B[1]+D[j][1].h); lb.n=-lo1; lb.h=0; } else { p*=(Lh*B[3]+D[j][1].h); lb.n=nlo3; lb.h=0; } double a=lb.n+D[j][0].n,b=lb.n+D[j][2].n; if(!(a<0&&b<0)) return INFINITY; iv qq={-(1.0),1}; qq.n=a*(-b); q.n=q.n*(-qq.n); }
  double qlo=-q.n; double srt=__builtin_sqrt(qlo); double den=-(q.n/srt); return (B[1]+tz)*p/den; }
static double levelup(int n,const iv*L,const iv*G,int want){ NEV++; if(n==1) return L[0].h; Cfg g; g.n=n; double l[NB],e[NB]; for(int i=0;i<n;i++){ g.L[i]=L[i]; l[i]=.5*(L[i].h-L[i].n); if(i<n-1){ g.G[i]=G[i]; e[i]=.5*(G[i].h-G[i].n); if(!(G[i].n<0)) return INFINITY; } if(!(L[i].n<0)) return INFINITY; }
  // panels
  for(int i=0;i<n;i++) for(int hh=0;hh<2;hh++){ int k=0; int has=hh?i<n-1:i>0; if(has){ double d=hh?-G[i].n:-G[i-1].n; double z=.7*sqrt(d/L[i].h); while(k<KM&&Z[k][1]>z) k++; } g.K[i][hh]=k; }
  // approximate solution (no accuracy needed): P = prod (x-m_j)+sum q_j prod_{l!=j}(x-m_l)
  double A[NB][NB+1]; double near[NB][NB]; for(int i=0;i<n;i++){ double s=0; for(int j=i-1;j>=0;j--){ s+=e[j]; near[i][j]=s; s+=l[j]; } s=0; for(int j=i+1;j<n;j++){ s+=e[j-1]; near[i][j]=s; s+=l[j]; } }
  for(int i=0;i<n;i++){ for(int j=0;j<=n;j++)A[i][j]=0; for(int hh=0;hh<2;hh++) for(int k=g.K[i][hh];k>=-1;k--){ // k = K: type A panel K, then type B panels K-1..0 (index k)
      int kk; const double (*T)[2],(*W)[2]; if(k==g.K[i][hh]){kk=k;T=TA[kk];W=WA[kk];} else {kk=k;if(kk<0)break;T=TB[kk];W=WB[kk];}
      for(int q=0;q<NN;q++){ double t=T[q][0],xe=l[i]*t,xo=l[i]*(1-t),R=1,d[NB]; for(int j=0;j<n;j++){ if(j==i){ d[j]=hh?l[i]*(.5-t):l[i]*(t-.5); continue; } double b=((j<i)==(hh==0))?xe:xo; double u=b+near[i][j]; R*=u*(u+l[j]); d[j]=j<i?u+.5*l[j]:-(u+.5*l[j]); }
        double w=W[q][0]/sqrt(R),full=w; for(int j=0;j<n;j++)full*=d[j]; A[i][n]-=full; for(int j=0;j<n;j++){ double z=w; for(int m=0;m<n;m++) if(m!=j) z*=d[m]; A[i][j]+=z; } } } }
  for(int i=0;i<n;i++){ double mx=0; for(int j=0;j<n;j++) if(fabs(A[i][j])>mx)mx=fabs(A[i][j]); if(!(mx>0)) return INFINITY; for(int j=0;j<=n;j++)A[i][j]/=mx; }
  for(int i=0;i<n;i++){ int p=i; for(int r=i+1;r<n;r++) if(fabs(A[r][i])>fabs(A[p][i]))p=r; if(p!=i) for(int c=0;c<=n;c++){double t=A[i][c];A[i][c]=A[p][c];A[p][c]=t;} for(int r=0;r<n;r++) if(r!=i){ double f=A[r][i]/A[i][i]; for(int c=i;c<=n;c++) A[r][c]-=f*A[i][c]; } }
  double Q[NB]; for(int i=0;i<n;i++) Q[i]=A[i][n]/A[i][i];
  // zeros
  for(int i=0;i<n;i++){ double c=0; for(int side=0;side<2;side++){
#define PV(t) ({ double tt=(t),pr[NB],v=1; for(int j=0;j<n;j++){ if(j==i) pr[j]=side?l[i]*(.5-tt):l[i]*(tt-.5); else { double b=((j<i)==(side==0))?l[i]*tt:l[i]*(1-tt); double u=b+near[i][j]; pr[j]=j<i?u+.5*l[j]:-(u+.5*l[j]); } v*=pr[j]; } for(int j=0;j<n;j++){ double z=Q[j]; for(int m=0;m<n;m++) if(m!=j) z*=pr[m]; v+=z; } v; })
      double a=0,b=.5,fa=PV(0.),fb=PV(.5); (void)c; if(fa*fb<=0||side==1){ if(fa*fb>0){ g.side[i]=0; g.psi[i]=.7; break; } for(int it=0;it<80&&b-a>1e-17*b;it++){ double m=(it%3==2||fa==fb)?.5*(a+b):b-fb*(b-a)/(fb-fa); if(!(m>a&&m<b)) m=.5*(a+b); if(m==a||m==b)break; double fm=PV(m); if(fm==0){a=b=m;break;} if(fm*fa<0){b=m;fb=fm;} else {a=m;fa=fm;} } double tz=fabs(fa)<fabs(fb)?a:b; if(tz<1e-300)tz=1e-300; g.side[i]=side; g.psi[i]=asin(sqrt(tz)); break; } } }
  for(int i=0;i<n;i++){ iv p=ex(g.psi[i]),one={-1,1}; g.s[i]=sin2(p); g.c[i]=sub(one,g.s[i]); }
  // rigorous integrals; part[0]: from the left end to the zero, part[1]: from the zero to the right end (all in units with factor 2 L_i)
  double sumr=0,best=0; for(int i=0;i<n;i++){ iv D[NB][3]; for(int j=0;j<n;j++) if(j!=i) dist(&g,i,j,D[j]); iv one={-1,1}; iv part[2]={{0,0},{0,0}}; double err=0; iv tzl=g.side[i]?g.c[i]:g.s[i],tzr=g.side[i]?g.s[i]:g.c[i]; // distance of the zero from the left/right end, in units of L_i
      for(int hh=0;hh<2;hh++){ iv tz=hh?tzr:tzl; for(int k=g.K[i][hh];k>=0;k--) for(int ty=(k==g.K[i][hh]?0:1);ty<2;ty+=2){ // type A at k = K, type B for k < K
          const double *B=ty?BB[k]:BA[k]; double M=bnd(n,i,hh,L[i],B,tz.h,D); err+=M*B[4]; double zlo=ty?Z[k+1][0]:0,zhi=Z[k][1]; int split=(g.side[i]==hh)&&i==want&&g.psi[i]>zlo&&g.psi[i]<zhi;
          if(!split){ for(int q=0;q<NN;q++){ iv t=mk(ty?TB[k][q]:TA[k][q]),w=mk(ty?WB[k][q]:WA[k][q]); iv xe=mulp(L[i],t),xo=mulp(L[i],sub(one,t)); iv F=mulp(prodF(n,i,hh,xe,xo,D),w); iv u=sub(t,tz); // t-tz > 0: the point is farther from this end than the zero
              int far=1-hh; // part index of the points beyond the zero, seen from end hh: hh=0 -> right part 1; hh=1 -> left part 0
              if(u.n<=0) part[far]=add(part[far],mulp(u,F)); else if(u.h<=0){ iv v={u.h,u.n}; part[hh]=add(part[hh],mulp(v,F)); } else { iv v={0,u.h}; part[far]=add(part[far],mulp(v,F)); iv v2={0,u.n}; part[hh]=add(part[hh],mulp(v2,F)); } } }
          else { for(int half=0;half<2;half++){ iv a=half?ex(g.psi[i]):(ty?mk(Z[k+1]):ex(0)),b=half?mk(Z[k]):ex(g.psi[i]); iv len=sub(b,a); if(!(len.n<=0)) len.n=0; for(int q=0;q<NN;q++){ iv ph=add(a,mulp(len,mk(GN[q]))); iv t=sin2(ph); iv xe=mulp(L[i],t),xo=mulp(L[i],sub(one,t)); iv F=mulp(prodF(n,i,hh,xe,xo,D),mulp(len,mk(GV[q]))); iv u=half?sub(t,tz):sub(tz,t); if(u.n>0)u.n=0; if(u.h<0)u.h=0; int id=half?1-hh:hh; part[id]=add(part[id],mulp(u,F)); } } } } }
      double f2=2*L[i].h; double r1=part[0].h+part[1].n,r2=part[1].h+part[0].n; double r=(r1>r2?r1:r2); if(r<0)r=0; r=f2*(r+err)*1.0; sumr+=r; if(i==want){ double I=f2*(part[0].h+err); best=I>r?I:r; } }
  double res=2*best+4*sumr; return res==res?res:INFINITY; }
#endif
