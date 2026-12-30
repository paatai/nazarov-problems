// Curated by Paata Ivanisvili
// Prints for random cells of verify_M.cpp (included unchanged) the Taylor polynomial (midpoint and radius of the coefficients) and the remainder bound of the 11 functions.
#define main verify_main
#include "verify_M.cpp"
#undef main
#include <random>
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(!load(argv[1]))return 2; int N=atoi(argv[2]); mt19937_64 g(atoi(argv[3])); int q=8; auto rnd=[&](double a,double b){return a+(b-a)*((g()>>12)/4503599627370496.0);};
  for(int r=0;r<4;r++)for(int n=0;n<N;n++){ Cell C; C.r=(Reg)r;C.end=false;C.T=0; bool en=(r<3&&n%5==4);
    if(r<3){ C.hu=0.125;C.hv=0.0625; int iu=n%5==0?(int)rnd(0,4):n%5==1?(int)rnd(4,40):n%5==2?(int)rnd(50,70):(int)rnd(70,315); C.u0=-1.125-0.25*iu; C.v0=0.0625+0.125*(int)rnd(0,26); if(en){C.end=true;C.u0=0;C.hu=0;C.T=80;} }
    else { C.hu=C.hv=0.03125; do{ C.u0=-2.75+0.03125+0.0625*(int)rnd(0,88); C.v0=0.03125+0.0625*(int)rnd(0,44);}while(hypot(C.u0-1,C.v0)<0.36||hypot(C.u0,C.v0)<0.36); }
    static J b[4][4],bh,p[4][4],ph; setq(q+1); if(!build(C,true,b,bh))return 3; setq(q); if(!build(C,false,p,ph))return 3;
    printf("CELL %d %d %.17g %.17g %.17g %.17g %.17g\n",r,(int)C.end,C.u0,C.hu,C.v0,C.hv,C.T);
    auto pr=[&](const J&P,const J&B){ double s=0; for(int c=NCq[q];c<NCq[q+1];c++){double t=mag(B.c[c]);for(int i=0;i<ex_[c];i++)t*=C.hu;for(int i=0;i<ey_[c];i++)t*=C.hv;s+=t;} printf("%.17g",s); for(int c=0;c<NCq[q];c++)printf(" %.17g %.17g",lo(P.c[c]),hi(P.c[c])); printf("\n"); };
    for(int i=0;i<4;i++)for(int j=i;j<4;j++)pr(p[i][j],b[i][j]); pr(ph,bh); } return 0; }
