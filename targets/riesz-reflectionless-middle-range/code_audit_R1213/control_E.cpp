// Curated by Paata Ivanisvili
// Negative control of the positivity test of indep_E.cpp: G is replaced by G-SHIFT*M33 (M33 = coefficient of W^2 before the elimination); the smallest ratio G/M33 on a fine grid is
// 0.00128 (certificate (b), s=1.44, chart 5) and 0.01033 (R13, s=1.4605, chart 5). The test must pass for a smaller SHIFT and fail for a larger one.
static double SHIFT=0;
#define main main0
#include "indep_E_shift.cpp"     // indep_E.cpp with the line "G=G-SHIFT*M33;" after the computation of G
#undef main
static bool ctl(const Cell&C,int lev){static ZS H,G,I;if(build(C,H,G,I))return true;if(lev>=10)return false;for(int q=0;q<4;q++){Cell B=C;B.hu/=2;B.hv/=2;B.u+=(q&1)?B.hu:-B.hu;B.v+=(q&2)?B.hv:-B.hv;B.axis=C.axis&&!(q&2);if(!ctl(B,lev+1))return false;}return true;}
int main(int argc,char**argv){init();if(!load(argv[1]))return 2;double s=atof(argv[2]),hs=atof(argv[3]);for(int i=4;i<argc;i++){SHIFT=atof(argv[i]);int bad=0,n=0;double wu=0,wv=0;for(int a=0;a<8;a++)for(int b=0;b<4;b++){Cell C={5,log(X2)-0.25*a-0.125,0.125,(2*b+1)/8.,1/8.,false,b==0,s,hs};n++;if(!ctl(C,0)){bad++;wu=C.u;wv=C.v;}}
  printf("%s s=%.4f+-%.3f SHIFT %.5f: cells %d, failures %d",argv[1],s,hs,SHIFT,n,bad);if(bad)printf(" (one at log k in [%.3f,%.3f], tau in [%.3f,%.3f])",wu-.125,wu+.125,wv-.125,wv+.125);printf("\n");}return 0;}
