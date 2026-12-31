// Curated by Paata Ivanisvili
// checkX.c : the six single levels (X1)-(X6) of the blind proof for hulls 1.2, upper bounds in interval arithmetic (ivlevel.h of the hostile auditor)
#include "ivlevel.h"
static iv q(double a,double b){ return divp(ex(a),ex(b)); }
static double two(iv a,iv g,iv b,int w){ iv L[2]={a,b},G[1]={g}; return levelup(2,L,G,w); }
int main(void){ fesetround(FE_UPWARD); double v[6]={two(q(3,5),q(1,1001),q(2,5),0),two(q(2,5),q(1,1001),q(7,10),0),two(q(3,10),q(1,1001),ex(1),0),two(q(1,5),q(1,10000001),ex(1),0),two(q(22,25),q(49,1e8),q(3,25),0),two(q(3,25),q(49,1e8),ex(1),0)};
  double lim[6]={5./6,5./6,5./6,5./6,1/1.03,1/1.03}; int bad=0; for(int i=0;i<6;i++){ int ok=v[i]<lim[i]-1e-9; bad+=!ok; printf("(X%d) %.5f < %.5f %s\n",i+1,v[i],lim[i],ok?"ok":"FAILS"); } printf(bad?"FAILED\n":"ALL SIX VERIFIED\n"); return bad; }
