// Curated by Paata Ivanisvili. N131, line E: random test of the monotonicities (M1)-(M4) used for the suprema in LEVELS_ONLY_E.md.
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static double L2(double a,double x,double c,int i){ double L[2]={a,x},G[1]={c},w[4]; lev(2,L,G,w); return w[i]; }
static double L3(double a,double x,double y,double c,double d,int i){ double L[3]={a,x,y},G[2]={c,d},w[4]; lev(3,L,G,w); return w[i]; }
int main(){ srand48(11); double w1=1,w2=1,w3=1,w4=1; int N=60000; for(int t=0;t<N;t++){ double mu=exp(log(1e-5)+drand48()*log(.6e5)); double s=pow(mu,2./3); double c=s*exp(log(1e-3)+drand48()*log(4e3)),d=s*exp(log(1e-3)+drand48()*log(4e3));
    double x1=mu*drand48(),x2=x1+(mu-x1)*drand48(); double r=L2(1-x2,x2,c,1)/L2(1-x1,x1,c,1); if(r<w1)w1=r;
    r=L3(1-mu,x2,mu-x2+1e-15,c,d,1)/L3(1-mu,x1,mu-x1,c,d,1); if(r<w2)w2=r;
    double y1=(mu-x1)*drand48(),y2=y1+(mu-x1-y1)*drand48(); r=L3(1-x1-y2,x1,y2,c,d,1)/L3(1-x1-y1,x1,y1,c,d,1); if(r<w3)w3=r;
    double z1=.6*drand48(),z2=(.95-z1)*drand48(),z3=z1+(.97-z1-z2)*drand48(); double l=exp(log(1e-5)+drand48()*log(1e5)),q=exp(log(1e-5)+drand48()*log(1e5)); r=L3(z2,1-z1-z2,z1,l,q,1)/L3(z2,1-z3-z2,z3,l,q,1); if(r<w4)w4=r; }
  printf("smallest ratios (>= 1 means monotone): M1 %.6f M2 %.6f M3 %.6f M4 %.6f (%d samples each)\n",w1,w2,w3,w4,N); return 0; }
