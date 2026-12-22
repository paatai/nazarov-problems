/* Curated by Paata Ivanisvili
   N114, Lemma M (constructor_A4.md, Section 4): if per_K = 2 pi, then rho_K >= 0.63.
   For every mu' in [mu_lo,mu_hi] and every curve S of the class described there we prove
        (1/2) int_{-pi/2}^{pi/2} rho_S W(|r|) dr  >=  pi y0^2/4 + SL,     W(r) = sin r sqrt(y0^2-cos^2 r)_+ , y0=1/2 .
   Inscribed polygons with vertices on N rays per quadrant; for fixed rays the functional lam*length-(1/2)int rho W is convex in the radius of every
   vertex, so only polygons with vertices on the boundary of the admissible region occur (dynamic program). Branch and bound in (mu', a=rho(pi/2), kappa).
   Every computed quantity is a sum of at most 10^4 terms of size <= 10 with relative errors <= 10^-14 each: the total rounding error is < 10^-9 < SL/1000.
   compile without -ffast-math (sums may be reordered, which does not change the error bound):  gcc -O3 -march=native -fopenmp-simd -o lemma_m lemma_m.c -lm ;  usage: lemma_m N mu_lo mu_hi ncells */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define PI 3.14159265358979323846
#define NMAX 1500
#define NL 20
#define SL 1e-5
static const double Y0=0.5; static double MM, W0; static int N,C0; static double lam[NL], th[NMAX], sn[NMAX], cs[NMAX], wc[NMAX], crb[NMAX], srb[NMAX]; static long evals=0,maxev; static double dlen;
/* beta(v): lower bound; betainv(x): upper bound for the largest v with beta(v)<=x */
static double beta_lo(double v){ double t=PI*PI/4-v*v; if(t<=1) return t>1-1e-7?1-1e-9:1; double b=sqrt(t)*(1-1e-14),K=(PI/2)*(1-1/(b*(1+3e-14)))*(1+1e-13)+1e-15,lo=0,hi=2.5; for(int i=0;i<100;i++){ double m=(lo+hi)/2; if(m-sin(m)>K+1e-14) hi=m; else lo=m; } return b*cos(hi)*(1-1e-13)-1e-14; }
static double betainv_up(double x){ if(x>=1-2e-9) return MM; double lo=1.0,hi=MM; if(beta_lo(lo)>=x) return lo; for(int i=0;i<100;i++){ double t=(lo+hi)/2; if(beta_lo(t)>=x) hi=t; else lo=t; } return hi+1e-13; }
/* primitive functions for the weight dnu = sqrt(y0^2-y^2) dy, y=cos r : mass and first moment of r (moment by Gauss quadrature in t, y=y0 sin t) */
static double mass(double y1,double y2){ double a=asin(fmin(y1/Y0,1)),b=asin(fmin(y2/Y0,1)); return Y0*Y0/2*((b-a)+(sin(2*b)-sin(2*a))/2); }
static double moment(double y1,double y2){ static const double g[5]={-.9061798459386640,-.5384693101056831,0,.5384693101056831,.9061798459386640},w[5]={.2369268850561891,.4786286704993665,.5688888888888889,.4786286704993665,.2369268850561891}; double a=asin(fmin(y1/Y0,1)),b=asin(fmin(y2/Y0,1)),s=0; int M=8; for(int k=0;k<M;k++){ double l=a+(b-a)*k/M,h=(b-a)/M; for(int i=0;i<5;i++){ double t=l+h*(g[i]+1)/2,c=cos(t); s+=h/2*w[i]*Y0*Y0*c*c*acos(Y0*sin(t)); } } return s; }
static double *Im,*Dm;
#define IX(i,j) ((size_t)(i)*(N+1)+(j))
static double r0low(double mu){ /* smallest a for which a+mu' sqrt(1+k^2)>=pi/2 is possible with the corner in the disc: lower bound */ double D=sqrt(MM*MM-mu*mu),lo=.3,hi=1.6; for(int i=0;i<100;i++){ double a=(lo+hi)/2,k=fmax((D-a)/mu,0); if(a+mu*sqrt(1+k*k)<PI/2) lo=a; else hi=a; } return lo-1e-12; }
/* J: sup over chains of lam*len-(1/2)int rho W ; m: two radii of the top point, a: two radii at pi/2 */
static double Rlim[NMAX],Rlim_m=-1;
static void J(const double m[2],const double a[2],double te,double out[2][2][NL]){ static double R[NMAX],z[NMAX],s[NMAX],W[NMAX][NL]; evals++;
  if(m[1]!=Rlim_m){ for(int i=1;i<N;i++){ double r=MM,q=m[1]/sn[i]; if(q<1){ double t=betainv_up(q); if(t<r) r=t; } if(m[1]/cs[i]<r) r=m[1]/cs[i]; Rlim[i]=r; } Rlim_m=m[1]; }
  for(int i=1;i<N;i++){ double r=Rlim[i],b=sn[i]-te*cs[i]; if(b>1e-12&&a[1]/b<r) r=a[1]/b; R[i]=r; z[i]=r*sn[i]; s[i]=r*cs[i]; }
  #define EDGE(z1,s1,z2,s2,i,j,I,D) { double den=(s1)*(z2)-(s2)*(z1),A=((z2)-(z1))/den,B=((s1)-(s2))/den,v=0; int c1=(i)>C0?(i):C0; _Pragma("omp simd reduction(+:v)") for(int c=c1;c<(j);c++) v+=wc[c]/(A*crb[c]+B*srb[c]); I=.5*v; D=sqrt(((z2)-(z1))*((z2)-(z1))+((s2)-(s1))*((s2)-(s1))); }
  for(int e=0;e<2;e++) for(int i=N-1;i>=1;i--){ double I,D; EDGE(z[i],s[i],a[e],0.0,i,N,I,D); double *Wi=W[i]; for(int l=0;l<NL;l++) Wi[l]=lam[l]*D-I;
      if(e==0){ double *Ii=Im+IX(i,0),*Di=Dm+IX(i,0); for(int j=i+1;j<N;j++){ double I1,D1; EDGE(z[i],s[i],z[j],s[j],i,j,I1,D1); Ii[j]=I1; Di[j]=D1; } }
      double *Ii=Im+IX(i,0),*Di=Dm+IX(i,0); for(int j=i+1;j<N;j++){ double I1=Ii[j],D1=Di[j]; double *Wj=W[j]; for(int l=0;l<NL;l++){ double v=lam[l]*D1-I1+Wj[l]; if(v>Wi[l]) Wi[l]=v; } }
      if(i==1) for(int q=0;q<2;q++){ double I0,D0; EDGE(0.0,m[q],a[e],0.0,0,N,I0,D0); for(int l=0;l<NL;l++) out[q][e][l]=lam[l]*D0-I0; for(int j=1;j<N;j++){ EDGE(0.0,m[q],z[j],s[j],0,j,I0,D0); for(int l=0;l<NL;l++){ double v=lam[l]*D0-I0+W[j][l]; if(v>out[q][e][l]) out[q][e][l]=v; } } } } }
static double slack(double m1,double m2,double a1,double a2,double k1,double k2,int*bl){ double tm=fmin(sqrt(fmax(a2*a2/m1/m1-1,0)),a2/m1)*(1+1e-12)+1e-12; if(k1>tm||k2<-tm) return 9; if(k2>tm) k2=tm; if(k1<-tm) k1=-tm; double m[2]={m1,m2},a[2]={a1,a2},A[2][2][NL],C[2][2][NL]; J(m,a,k2,A); J(m,a,-k1,C); double best=-9;
  for(int l=0;l<NL;l++){ double w=9; for(int q=0;q<2;q++) for(int e=0;e<2;e++){ double v=lam[l]*(PI-dlen)-A[q][e][l]-C[q][e][l]-W0; if(v<w) w=v; } if(w>best){ best=w; *bl=l; } } return best; }
static int fail,lmin,lmax; static double ms; static long cells;
static void rec(double m1,double m2,double a1,double a2,double k1,double k2,int d){ if(fail) return; int bl=0; double g=slack(m1,m2,a1,a2,k1,k2,&bl); if(g>=SL){ if(g<8){ cells++; if(g<ms) ms=g; if(bl<lmin) lmin=bl; if(bl>lmax) lmax=bl; } return; }
  if(d>24||evals>maxev){ fail=1; printf("   not proved: slack %.6f mu' %.5f-%.5f a %.4f-%.4f kappa %.3f-%.3f lam %.3f\n",g,m1,m2,a1,a2,k1,k2,lam[bl]); return; }
  double q0=(m2-m1)/.004,q1=(a2-a1)/.02,q2=(k2-k1)/.15; if(q0>=q1&&q0>=q2){ double t=(m1+m2)/2; rec(m1,t,a1,a2,k1,k2,d+1); rec(t,m2,a1,a2,k1,k2,d+1);} else if(q1>=q2){ double t=(a1+a2)/2; rec(m1,m2,a1,t,k1,k2,d+1); rec(m1,m2,t,a2,k1,k2,d+1);} else { double t=(k1+k2)/2; rec(m1,m2,a1,a2,k1,t,d+1); rec(m1,m2,a1,a2,t,k2,d+1);} }
int main(int c,char**v){ N=atoi(v[1]); double l=atof(v[2]),h=atof(v[3]); int nc=atoi(v[4]); if(N%3||N>NMAX-1) return 1; C0=2*N/3; MM=sqrt(PI*PI/4-1)*(1+1e-15); W0=PI*Y0*Y0/4; for(int i=0;i<NL;i++) lam[i]=.05*pow(1.22,i); Im=malloc(sizeof(double)*(N+1)*(N+1)); Dm=malloc(sizeof(double)*(N+1)*(N+1));
  double De=PI/2/N; for(int i=0;i<=N;i++){ th[i]=i*De; sn[i]=sin(th[i]); cs[i]=cos(th[i]); } cs[N]=0; double tot=0;
  for(int i=C0;i<N;i++){ double y1=i+1==N?0:cs[i+1],y2=i==C0?Y0:cs[i]; wc[i]=mass(y1,y2); double rb=moment(y1,y2)/wc[i]; crb[i]=cos(rb); srb[i]=sin(rb); if(rb<th[i]-1e-12||rb>th[i+1]+1e-12){ printf("moment error\n"); return 1; } tot+=wc[i]; }
  if(fabs(tot-W0)>1e-13){ printf("mass error %g\n",tot-W0); return 1; }
  dlen=1.2965*(MM*MM/(.56*cos(De/2)))*sin(De)*(1+1e-9); printf("N %d, length of the inscribed polygon >= pi-%.5f, W0 %.6f\n",N,dlen,W0); int bad=0;
  for(int i=0;i<nc;i++){ double m1=l+(h-l)*i/nc,m2=l+(h-l)*(i+1)/nc; fail=0; ms=9; cells=0; lmin=NL; lmax=0; long e0=evals; maxev=evals+20000; rec(m1,m2,r0low(m2),betainv_up(m2),-1.96,1.96,0); if(fail) bad++; printf("mu' in [%.5f,%.5f], a in [%.4f,%.4f]: %s  cells %ld evals %ld min slack %.5f (relative %.4f) lambda %.2f-%.2f\n",m1,m2,r0low(m2),betainv_up(m2),fail?"NOT PROVED":"excluded",cells,evals-e0,ms,ms/W0,lam[lmin==NL?0:lmin],lam[lmax]); fflush(stdout); }
  printf(bad?"NOT PROVED\n":"PROVED: no mu' in [%.4f,%.4f]\n",l,h); return bad; }
