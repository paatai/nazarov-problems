// Curated by Paata Ivanisvili
// containment test of the Taylor pipeline of verify_A: for random cells and random (y,s) in cell x interval, own S (quadruple precision, own formula) must be >= P0+(s-s0)P1 - r0-|s-s0|r1+(s-s0)^2 min(c2,0).
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <random>
#define main verify_main
#include "../n047_H_audit_version/code/verify_A.cpp"
#undef main
namespace own {
#include "own.h"
}
int main(int ac,char**av){fesetround(FE_UPWARD);initjets();if(!load(av[1]))return 1;own::Cert C=own::loadc(av[1]);int N=atoi(av[2]);std::mt19937 g(atoi(av[3]));auto U=[&](double a,double b){return a+(b-a)*std::uniform_real_distribution<double>(0,1)(g);};
  long n=0,bad=0;double tight=1e9,worst=0,two=0;for(int t=0;t<N;t++){Bx B;B.c=g()%2;B.m=B.c?-(int)(2+g()%23):(int)(g()%57)-30;int dep=2+g()%5;double h=ldexp(1.0,-dep);B.ha=h;B.hb=h;B.a0=-2+h+2*h*(double)(g()%(unsigned)(4/(2*h)));B.b0=h+2*h*(double)(g()%(unsigned)(4/(2*h)));if(fabs(B.a0)<1&&B.b0<1)B.b0+=1;if(B.c==0&&B.m>=-1&&B.m<=0)continue;
    grid(g()%4,4);Pol O;mkpol(B,O);double cc=O.c2<0?O.c2:0;fesetround(FE_TONEAREST);
    for(int k=0;k<4;k++){double u=U(-1,1)*B.ha,v=U(-1,1)*B.hb,ds=U(-1,1)*ETA;if(k==0){u=B.ha;v=-B.hb;ds=ETA;}if(k==1){u=-B.ha;v=B.hb;ds=-ETA;}double p0=0,p1=0;for(int i=0;i<=NQ;i++)for(int j=0;i+j<=NQ;j++){double w=pow(u,i)*pow(v,j);p0+=w*.5*(lo(O.p0[idx(i,j)])+hi(O.p0[idx(i,j)]));p1+=w*.5*(lo(O.p1[idx(i,j)])+hi(O.p1[idx(i,j)]));}
      own::Q s=(own::Q)S0c+(own::Q)ds;own::Mod M=own::setup(C,own::lim(s));own::Q lam=ldexpq(1,B.m);own::Pt y={B.c,lam*((own::Q)B.a0+(own::Q)u),lam*lam*((own::Q)B.b0+(own::Q)v)};double S=(double)own::evalS(M,y,0).Sn;double low=p0+ds*p1-O.r0-fabs(ds)*O.r1+ds*ds*cc;n++;
      double dev=S-(p0+ds*p1),bd=O.r0+fabs(ds)*O.r1-ds*ds*cc;if(S<low-1e-9){bad++;printf("VIOLATION c %d m %d a %.5f b %.5f h %.4f: own %.9e lower bound %.9e\n",B.c,B.m,B.a0,B.b0,h,S,low);}if(bd<1e-2){worst=std::max(worst,-dev/bd);two=std::max(two,fabs(dev)/bd);}}
    fesetround(FE_UPWARD);}
  printf("%s: %ld tests, %ld violations; largest (P-S)/bound = %.3f, largest |S-P|/bound = %.3f (cells with bound < 0.01)\n",av[1],n,bad,worst,two);}
