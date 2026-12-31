// Curated by Paata Ivanisvili
// Negative control: the test M'-SHIFT*I > 0 on some cells near the places of the smallest eigenvalues (5.2131e-5 in region 1, 2.19e-6 in the middle region).
// control_inc.cpp = verify_M.cpp with a global number SHIFT that is added to beta in sub(), depth limit 18, and main renamed to verify_main.
#include "control_inc.cpp"
int main(){ fesetround(FE_UPWARD); initjets(); if(!load("cert_s1400.txt"))return 2;
  struct Q{int r;double lo;}; for(double sh: {5.0e-5,5.15e-5,5.25e-5,6e-5}){ SHIFT=sh; int bad=0,n=0; double wu=0,wv=0; for(double v=0.0625;v-0.0625<3.1416;v+=0.125){ Cell C={R0,-1.125,0.125,v,0.0625,false,0}; n++; if(!cell(C,8)){bad++; wu=C.u0; wv=v;} } printf("0-end, |p| in [e^-1.25,e^-1], shift %.3g: cells %d, failures %d%s",sh,n,bad,bad?"":"\n"); if(bad)printf(" (last one theta in [%.4f,%.4f])\n",wv-0.0625,wv+0.0625); }
  for(double sh: {1.8e-6,2.0e-6,2.3e-6,3e-6}){ SHIFT=sh; int bad=0,n=0; for(double a=-2.75+0.0625;a<-1.9;a+=0.125)for(double b=1.4375;b<2.2;b+=0.125){ double am=fabs(a)-0.0625,bm=b-0.0625; if(am*am+bm*bm>=2.7183*2.7183)continue; Cell C={RM,a,0.0625,b,0.0625,false,0}; n++; if(!cell(C,8)){bad++; if(bad<3)printf("   failing cell a in [%.4f,%.4f] b in [%.4f,%.4f]\n",a-.0625,a+.0625,b-.0625,b+.0625);} } printf("middle region near (-2.14,1.73), shift %.3g: cells %d, failures %d\n",sh,n,bad); } return 0; }
