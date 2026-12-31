// Curated by Paata Ivanisvili. N131, line E: error of the 9-point grid in y for the suprema of V_3(x,y;c,c'). Random test in the range used by verify_out.
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static double V3(double x,double y,double c,double d){ if(y<=0){double L[2]={1-x,x},G[1]={c},w[4];lev(2,L,G,w);return w[1];} double L[3]={1-x-y,x,y},G[2]={c,d},w[4]; lev(3,L,G,w); return w[1]; }
int main(){ srand48(5); double worst=0; int in=0,N=6000; for(int t=0;t<N;t++){ double mu=exp(log(1e-5)+drand48()*log(.7e5)),x=mu*exp(-6*drand48()),s=.65*pow(mu,2./3),c=s*exp(log(.004)*drand48()),d=s*drand48(); if(d<1e-9)continue; double b9=0,b=0; for(int k=0;k<=64;k++){ double v=V3(x,(mu-x)*k/64.,c,d); if(v>b)b=v; if(k%8==0&&v>b9)b9=v; } if(b>b9*(1+1e-12))in++; if(b/b9-1>worst)worst=b/b9-1; } printf("largest relative error of the 9-point grid: %.2e; interior maxima %d of %d\n",worst,in,N); return 0; }
