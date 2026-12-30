// Curated by Paata Ivanisvili
// Prints the interval entries of verify_S.cpp (scaled matrix times w^(s-7/5), and H) at points: region, u, v, s are read from the standard input.
#define main main_of_verify_S
#include "verify_S.cpp"
#undef main
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(argc<2||!load(argv[1]))return 2; int r; double u,v,s; static J b[10],bh;
  while(scanf("%d %lf %lf %lf",&r,&u,&v,&s)==4){ Cell C={(Reg)r,u,0,v,0,false,0,s,0}; if(!build(C,false,false,2,1,b,bh)){printf("bad\n");continue;} for(int e=0;e<11;e++){I x=(e<10?b[e]:bh).c[0]; printf("%.17g %.17g ",lo(x),hi(x));} printf("\n"); } }
