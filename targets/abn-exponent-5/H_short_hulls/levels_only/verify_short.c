// Curated by Paata Ivanisvili. N131, line E: condition (Q4) of SHORT_HULLS_E.md: Psi(e) >= min(dh, Xi(e)) for all e in (0,h-1]. argv: table h dh
// cells [e, e*q]: Psi at the left end, Xi at the right end (both nondecreasing). safety factors: Psi*.999, Xi*1.001
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static double mu[5000],Ph[5000]; static int K;
static double Phi(double m){ if(m<=0) return 0; int k=0; while(k<K&&mu[k]<m*(1-1e-12)) k++; return Ph[k]; }
static double W1(double m,double g){ double L[2]={1-m,m},G[1]={g},w[4]; lev(2,L,G,w); return w[0]; }
static double loss(double m,double g,double S0){ return S0*(1-W1(m/S0,g/S0)); }
static double Xi(double e,double m0,double*bm,double*bg){ double best=9; for(double m=1e-6;m<=m0;m*=1.1){ if(loss(m,3,1+e)<e*1.0001) continue; double lo=1e-15,hi=3,g; for(int t=0;t<60;t++){ double z=sqrt(lo*hi); if(loss(m,z,1+e)>=e*1.0001)hi=z; else lo=z; } g=hi; double x=e+2*g+Phi(2*m); if(x<best){best=x;*bm=m;*bg=g;} } return best; }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); double lam; if(fscanf(f,"%d %lf",&K,&lam)!=2)return 1; for(int k=0;k<=K;k++) if(fscanf(f,"%lf %lf",mu+k,Ph+k)!=2)return 1; double h=atof(v[2]),dh=atof(v[3]),ms=.2-.8*(h-1),q=1.15; double wr=9,we=0; int bad=0;
  for(double e=1e-14;e<h-1;e*=q){ double e2=e*q>h-1?h-1:e*q; double psi=.999*(1-W1(ms,e/2)); double bm=0,bg=0; double xi=1.001*Xi(e2,ms,&bm,&bg); double r=psi/(xi<dh?xi:dh); if(r<wr){wr=r;we=e;} if(r<1){ if(!bad)printf("first failure at e=%.3e: Psi=%.4f Xi=%.4f dh=%.3f (m'=%.2e G*=%.2e)\n",e,psi,xi,dh,bm,bg); bad++; } }
  printf("h=%.3f lambda table %.4f m#=%.4f dh=%.3f: %s, smallest ratio Psi/min(dh,Xi) = %.4f at e=%.3e\n",h,lam,ms,dh,bad?"FAILS":"holds on [1e-14,h-1]",wr,we); return 0; }
