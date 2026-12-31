// Curated by Paata Ivanisvili. N131, line E: condition (Q5) of SHORT_HULLS_E.md, refined: Psi2(e) = 1-W(m#;e) >= min(dh, Xi2(e)), Xi2(e) = inf_m [ e + 2 G2(m,e) + Phi(m) ],
// G2(m,e) = smallest g such that for all splittings m = m1+m2 the middle block of [m2|g|1+e-m|g|m1] has level <= 1. argv: table h dh
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static double mu[5000],Ph[5000]; static int K;
static double Phi(double m){ if(m<=0) return 0; int k=0; while(k<K&&mu[k]<m*(1-1e-12)) k++; return Ph[k]; }
static double W1(double m,double g){ double L[2]={1-m,m},G[1]={g},w[4]; lev(2,L,G,w); return w[0]; }
static double midl(double m1,double m2,double g,double S0){ double w[4]; if(m2<=1e-300){ double L[2]={S0-m1,m1},G[1]={g}; lev(2,L,G,w); return w[0]; } double L[3]={m2,S0-m1-m2,m1},G[2]={g,g}; lev(3,L,G,w); return w[1]; }
static double worst(double m,double g,double e){ double b=0; const double t[4]={0,.03,.2,.5}; for(int i=0;i<4;i++){ double v=midl(m*(1-t[i]),m*t[i],g,1+e); if(v>b)b=v; } return b; }
static double Xi(double e,double m0,double*bm,double*bg){ double best=9; double ms=e*1.02; for(double m=ms<1e-6?1e-6:ms;m<=m0;m*=1.07){ if(worst(m,3,e)>1-1e-4*e) continue; double lo=1e-15,hi=3,g; for(int t=0;t<45;t++){ double z=sqrt(lo*hi); if(worst(m,z,e)<=1-1e-4*e)hi=z; else lo=z; } g=hi; double x=e+2*g+Phi(m); if(x<best){best=x;*bm=m;*bg=g;} else if(x>1.6*best)break; } return best; }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); double lam; if(fscanf(f,"%d %lf",&K,&lam)!=2)return 1; for(int k=0;k<=K;k++) if(fscanf(f,"%lf %lf",mu+k,Ph+k)!=2)return 1; double h=atof(v[2]),dh=atof(v[3]),ms=.2-.8*(h-1),q=c>4?atof(v[4]):1.15; double wr=9,we=0; int bad=0;
  for(double e=c>5?atof(v[5]):1e-14;e<h-1;e*=q){ double e2=e*q>h-1?h-1:e*q; double psi=.999*(1-W1(ms,e)); double bm=0,bg=0; double xi=psi>=dh?9:1.001*Xi(e2,ms,&bm,&bg); double r=psi/(xi<dh?xi:dh); if(r<wr){wr=r;we=e;} if(r<1){ if(!bad)printf("first failure at e=%.3e: Psi=%.4f Xi=%.4f dh=%.3f (m=%.2e G2=%.2e)\n",e,psi,xi,dh,bm,bg); bad++; } }
  printf("h=%.3f lambda table %.4f m#=%.4f dh=%.3f: %s, smallest ratio %.4f at e=%.3e\n",h,lam,ms,dh,bad?"FAILS":"holds",wr,we); return 0; }
