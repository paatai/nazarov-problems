// Curated by Paata Ivanisvili
#include "eval2.h"
int main(int ac,char**av){ Data D=readData(av[1]); int K=atoi(av[2]); int reg; double u,t,s; while(scanf("%d %lf %lf %lf",&reg,&u,&t,&s)==4){Model M; M.build(D,s,0,K); double si,co; sincos_pt(t,si,co); J<double> F=evalF<2>(M,reg,pt(u),B1{co,1e-14},B1{si,1e-14});
    printf("%.12g %.3g %.10g %.10g %.10g",F.v.c,F.v.r,F.g[0].c,F.g[1].c,F.g[2].c); for(int i=0;i<6;i++) printf(" %.8g",F.h[i].c); printf("\n");}}
