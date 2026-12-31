// Curated by Paata Ivanisvili
// Random sets: my interval upper bound (ivlevel.h) against the constructor's levup6.h; prints sets for the high-precision check (cmp_level.py).
#include "ivlevel.h"
#undef NB
#define NEV NEV2
#define NB NBL
#include "levup6.h"
static unsigned long long S=88172645463325252ULL; static double rnd(void){ S^=S<<13;S^=S>>7;S^=S<<17; return (S>>11)*0x1p-53; }
int main(void){ double wmax=-1,wmin=1; long cnt=0,neg=0; for(int it=0;it<200000;it++){ int n=2+(int)(3*rnd()); double L[4],G[4]; for(int i=0;i<n;i++){ L[i]=exp(-11*rnd()*rnd()); G[i]=exp(-1-(rnd()<.2?30:9)*rnd()); } int w=(int)(n*rnd()); 
    fesetround(FE_TONEAREST); double a=levup(n,L,G,w); fesetround(FE_UPWARD); iv l[4],g[4]; for(int i=0;i<n;i++){l[i]=ex(L[i]);g[i]=ex(G[i]);} double b=levelup(n,l,g,w); double hull=0; for(int i=0;i<n;i++)hull+=L[i]; double d=(a-b)/hull; cnt++; if(d<0)neg++; if(d>wmax)wmax=d; if(d<wmin){wmin=d;}
    if(it<24||(it<20000&&(d>1e-9||d<-1e-12)&&neg<40)){ printf("%d %d %.17g",n,w,b); for(int i=0;i<n;i++)printf(" %a",L[i]); for(int i=0;i<n-1;i++)printf(" %a",G[i]); printf(" %.17g\n",a); } }
  fprintf(stderr,"%ld sets: (constructor's bound - mine)/|T| in [%.3e, %.3e]; negative in %ld cases\n",cnt,wmin,wmax,neg); return 0; }
