// Curated by Paata Ivanisvili
// Check of the three pieces: main term, phase steps (jumps), holes, on dyadic ranges u ~ 2^{-i}, t = 1/2 - u.
// usage: pieces R K beta samples
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <omp.h>
static inline double A(double y){ if(y<1.0000001) return 0.5; return (1-1/sqrt(y))/log(y); }
int main(int argc,char**argv){
  int R=atoi(argv[1]); double K=atof(argv[2]), beta=atof(argv[3]); int ns=atoi(argv[4]);
  int x0=2; while(pow(2,x0)<8*K*x0) x0++;
  long M0=1L<<x0, M=1L<<R;
  // runs
  long *D=calloc(R+1,sizeof(long)),*L=calloc(R+1,sizeof(long)); long H=0;
  for(int x=x0;x<R;x++){ int e=(int)ceil(log2(K*x)-1e-12); D[x]=1L<<e; L[x]=(1L<<x)/D[x]; H+=D[x]; }
  double S=0,Sh2=0; // sum A(n)/n over kept n ; sum of A(p)^2 over holes ; true index sum
  long j=0; double Sj=0;
  for(int x=x0;x<R;x++) for(long r=0;r<D[x];r++){ long p=(1L<<x)+r*L[x]; Sh2+=A(p)*A(p);
     for(long n=p+1;n<p+L[x];n++){ j++; S+=A(n)/n; Sj+=A(n)/j; } }
  printf("R=%d K=%g beta=%g x0=%d holes=%ld N=%ld  sum A/n=%.4f  sum|a_j|/j=%.4f  sqrt(sum A(p)^2)=%.4f  log(R/x0)=%.4f\n",R,K,beta,x0,H,j,S,Sj,sqrt(Sh2),log((double)R/x0));
  double totM=0,totJ=0,totH=0,totF=0;
  for(int i=1;i<=R+2;i++){
    double a=pow(2,-i-1), b=pow(2,-i); double sM=0,sJ=0,sH=0,sF=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:sM,sJ,sH,sF)
    for(int s=0;s<ns;s++){
      double u=a+(b-a)*(s+0.5+0.8*(drand48()-0.5))/ns; double bu=beta*(1-2*u);
      double complex m=0,h=0,g=0;
      for(int x=x0;x<R;x++) for(long r=0;r<D[x];r++){ long p=(1L<<x)+r*L[x];
        double complex c=cexp(-I*bu*log((double)p)), run=0;
        for(long n=p;n<p+L[x];n++){ double an=A(n); double fr=fmod((double)n*u,1.0);
          double ph=2*M_PI*fr; double ph2=ph+bu*log((double)n);
          run+=an*(cos(ph)-I*sin(ph)); m+=an*(cos(ph2)-I*sin(ph2)); }
        g+=c*run; h+=A(p)*c*cexp(-2*I*M_PI*fmod((double)p*u,1.0)); }
      sM+=cabs(m); sJ+=cabs(g-m); sH+=cabs(h); sF+=cabs(g-h);
    }
    double w=(b-a)/ns; sM*=w;sJ*=w;sH*=w;sF*=w; totM+=sM;totJ+=sJ;totH+=sH;totF+=sF;
    printf("i=%2d  main %.5f  jump %.5f  hole %.5f  f %.5f   | jump*i*sqrt(K)/beta = %.3f\n",i,sM,sJ,sH,sF,sJ*i*sqrt(K)/beta); fflush(stdout);
  }
  printf("TOTAL (half interval): main %.4f jump %.4f hole %.4f f %.4f ;  2f/S = %.4f\n",totM,totJ,totH,totF,2*totF/Sj);
}
