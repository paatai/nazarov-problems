// Curated by Paata Ivanisvili
// Heuristic test: weight W=|2 sin(pi (n-p)/L)|^{-kappa}, pi kappa = beta log(p+/p), against W=1. Smooth cut-off at the top.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <omp.h>
int main(int argc,char**argv){ int R=atoi(argv[1]); double K=atof(argv[2]),beta=atof(argv[3]); int ns=atoi(argv[4]); int x0=8; long M=1L<<R;
  double*A0=malloc(M*sizeof(double)),*W=malloc(M*sizeof(double)); double*lp=malloc(M*sizeof(double)),*ln=malloc(M*sizeof(double));
  #pragma omp parallel for schedule(dynamic,1)
  for(int x=x0;x<R;x++){ int e=(int)ceil(log2(K*x)-1e-12); if(e<0)e=0; long D=1L<<e,L=(1L<<x)/D;
    for(long r=0;r<D;r++){ long p=(1L<<x)+r*L; double kap=beta/M_PI*log((double)(p+L)/p), l=log((double)p);
      for(long n=p;n<p+L;n++){ double y=n; ln[n]=log(y); A0[n]=(1-1/sqrt(y))/ln[n]*exp(-8.0*y/M)*(1-exp(-y*y/(1L<<20))); lp[n]=l; W[n]= n==p?0:pow(2*fabs(sin(M_PI*(n-p)/(double)L)),-kap); } } }
  printf("R=%d K=%g beta=%g   i: main | i*steps(W=1) | i*steps(W) | hole size\n",R,K,beta);
  for(int i=6;i<=R-7;i++){ double s0=0,s1=0,s2=0,sh=0;
    #pragma omp parallel for reduction(+:s0,s1,s2,sh) schedule(dynamic,1)
    for(int s=0;s<ns;s++){ double u=pow(2,-i-1)*(1+(s+0.5)/ns), bu=beta*(1-2*u); double complex m=0,g=0,w=0,h=0;
      for(long n=1L<<x0;n<M;n++){ double t=2*M_PI*fmod((double)n*u,1.0); double a=A0[n]; double complex E=a*cexp(-I*(t+bu*ln[n])), F=a*cexp(-I*(t+bu*lp[n]));
        m+=E; g+=F; if(W[n]==0){h+=F;} else w+=W[n]*F; }
      s0+=cabs(m); s1+=cabs(g-m); s2+=cabs(w+h-m); sh+=cabs(h); }
    double c=pow(2,-i-1)/ns; printf("  %2d  %.5f | %.5f | %.5f | %.5f\n",i,i*s0*c,i*s1*c,i*s2*c,i*sh*c); fflush(stdout); } }
