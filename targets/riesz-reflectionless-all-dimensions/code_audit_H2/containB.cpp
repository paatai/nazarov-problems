// Curated by Paata Ivanisvili
// containment test for verify_B: random cells, random (y,s) in cell x interval: own S must be >= P0+(s-s0)P1 - r0-|s-s0|r1+(s-s0)^2 min(c2,0)
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <random>
#define main verify_main
#include "../n047_H2_audit_version/code_H_all_d_2/verify_B.cpp"
#undef main
namespace own {
#include "own2.h"
}
int main(int ac,char**av){fesetround(FE_UPWARD);initjets();if(!load(av[1],CC))return 1;SM=CC.SM;HW=CC.HW;own::Cert C=own::loadc(av[1]);int Nn=atoi(av[2]),nsub=atoi(av[4]);std::mt19937 g(atoi(av[3]));auto U=[&](double a,double b){return a+(b-a)*std::uniform_real_distribution<double>(0,1)(g);};
  long n=0,bad=0,acc=0,wrong=0;double worst=0;for(int t=0;t<Nn;t++){Bx B;B.c=g()%2;B.m=B.c?-(int)(2+g()%33):(int)(g()%67)-40;int dep=2+g()%5;double h=ldexp(1.0,-dep);B.ha=h;B.hb=h;B.a0=-2+h+2*h*(double)(g()%(unsigned)(4/(2*h)));B.b0=h+2*h*(double)(g()%(unsigned)(4/(2*h)));if(fabs(B.a0)<1&&B.b0<1)B.b0+=1;if(B.c==0&&B.m>=-1&&B.m<=0)continue;
    grid(g()%nsub,nsub);Pol O;mkpol(B,O);double cc=O.c2<0?O.c2:0;double e2=O.c2<0?-(ETA*ETA*(-O.c2)):0,sub=O.r0+ETA*O.r1-e2,lb=-(sub-lowpoly(O,0,B.ha,0,B.hb,sub,0));if(lb>0)acc++;fesetround(FE_TONEAREST);
    for(int k=0;k<4;k++){double u=U(-1,1)*B.ha,v=U(-1,1)*B.hb,ds=U(-1,1)*ETA;if(k==0){u=B.ha;v=-B.hb;ds=ETA;}if(k==1){u=-B.ha;v=B.hb;ds=-ETA;}double p0=0,p1=0;for(int i=0;i<=NQ;i++)for(int j=0;i+j<=NQ;j++){double w=pow(u,i)*pow(v,j);p0+=w*.5*(lo(O.p0[idx(i,j)])+hi(O.p0[idx(i,j)]));p1+=w*.5*(lo(O.p1[idx(i,j)])+hi(O.p1[idx(i,j)]));}
      own::Q_ s=(own::Q_)S0c+(own::Q_)ds;own::Mod M=own::setup(C,own::lim(s));own::Q_ lam=ldexpq(1,B.m);own::Pt y={B.c,lam*((own::Q_)B.a0+(own::Q_)u),lam*lam*((own::Q_)B.b0+(own::Q_)v)};double S=(double)own::evalS(M,y,0).Sn;double bd=O.r0+fabs(ds)*O.r1-ds*ds*cc,dev=S-(p0+ds*p1);n++;if(dev<-bd-1e-9*(1+fabs(S))){bad++;printf("VIOLATION c %d m %d a %.5f b %.5f h %.4f: own %.9e lower %.9e\n",B.c,B.m,B.a0,B.b0,h,S,p0+ds*p1-bd);}if(lb>0&&S<lb-1e-9)wrong++;if(bd<.05*fabs(p0))worst=std::max(worst,-dev/bd);}
    fesetround(FE_UPWARD);}
  printf("%s: %ld tests, %ld violations; accepted cells %ld, own S below the accepted bound: %ld; largest (P-S)/bound %.3f\n",av[1],n,bad,acc,wrong,worst);}
