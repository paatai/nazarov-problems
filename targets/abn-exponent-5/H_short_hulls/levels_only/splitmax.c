// Curated by Paata Ivanisvili : where is the maximum over the splittings? 
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static double midl(double m1,double m2,double g,double S0){ double w[4]; if(m2<=1e-300){ double L[2]={S0-m1,m1},G[1]={g}; lev(2,L,G,w); return w[0]; } double L[3]={m2,S0-m1-m2,m1},G[2]={g,g}; lev(3,L,G,w); return w[1]; }
int main(){ srand48(3); int at0=0,N=4000; double ex=0; for(int t=0;t<N;t++){ double m=exp(log(1e-6)+drand48()*log(2.5e5)),g=m*exp(log(1e-4)+drand48()*log(1e4)); double b0=midl(m,0,g,1),b=0; for(int k=1;k<=20;k++){ double z=m*k/40.; double v=midl(m-z,z,g,1); if(v>b)b=v; } if(b<=b0)at0++; else if(b-b0>ex)ex=b-b0; } printf("maximum at the one-sided splitting in %d of %d cases, largest excess %.2e\n",at0,N,ex); return 0; }
