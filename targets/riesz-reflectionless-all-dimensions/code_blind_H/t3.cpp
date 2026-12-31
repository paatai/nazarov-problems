// Curated by Paata Ivanisvili
#include "eval.h"
int main(int ac,char**av){ // print F, gradient at given points: args file; stdin: reg u theta s
  Data D=readData(av[1]); int reg; double u,t,s; while(scanf("%d %lf %lf %lf",&reg,&u,&t,&s)==4){Model M; M.build(D,s,0,99); double si,co; sincos_pt(t,si,co); J<double> F=evalF<2>(M,reg,pt(u),B1{co,1e-14},B1{si,1e-14});
    printf("%.12g %.3g %.10g %.10g %.10g",F.v.c,F.v.r,F.g[0].c,F.g[1].c,F.g[2].c); for(int i=0;i<6;i++) printf(" %.8g",F.h[i].c); printf("\n");}}
