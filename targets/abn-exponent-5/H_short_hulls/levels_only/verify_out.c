// Curated by Paata Ivanisvili. N131, line E: step function Phi (table) with the closure conditions (Q1), (Q2) of LEVELS_ONLY_E.md. Floating point, safety factor s.
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static long nev=0;
static double V2(double x,double c){ double L[2]={1-x,x},G[1]={c},w[4]; lev(2,L,G,w); nev++; return w[1]; }
static double V3(double x,double y,double c,double cp){ if(y<=0) return V2(x,c); double L[3]={1-x-y,x,y},G[2]={c,cp},w[4]; lev(3,L,G,w); nev++; return w[1]; }
static double V2h(double mu,double c){ return V2(mu,c); } // V2 is increasing in the block length (M1)
static long nin=0,nto=0;
static double Vh(double xb,double mu,double c,double cp){ double b=0,e=0; for(int k=0;k<=8;k++){ double v=V3(xb,(mu-xb)*k/8.,c,cp); if(v>b)b=v; if(k==0||k==8){if(v>e)e=v;} } nto++; if(b>e*(1+1e-9))nin++; return b; } // x = xb by (M2), y on a grid
int main(int c,char**v){ double lam=atof(v[1]),mu0=atof(v[2]),q=atof(v[3]),zeta=atof(v[4]),rc=atof(v[5]),s=atof(v[6]),mbar=atof(v[7]); static double mu[5000],Ph[5000]; int K=0;
  double lo=1e-9,hi=2; for(int t=0;t<100;t++){ double G=sqrt(lo*hi); if(lam*G/2<=V2h(mu0,G/4)) lo=G; else hi=G; } mu[0]=mu0;Ph[0]=hi; fprintf(stderr,"base mu0=%g Phi0=%g\n",mu0,hi);
  double worst=0; while(mu[K]<mbar){ int k=K+1; mu[k]=mu[K]*q; double cand=Ph[K]; double g2=Ph[K]*pow(q,.55)*.985; if(g2>cand)cand=g2; int tries=0;
    while(1){ tries++; double G=cand; int j=k-1; while(j>=0&&Ph[j]>=(1-2*zeta)*G) j--; double mm=j>=0?mu[j]:0; double need=s*lam*((1-2*zeta)*G+mm); int ok=V2h(mu[k],G)<=need; double wl=0;
      for(double cl=zeta*G;ok&&cl<G;cl*=rc){ double ch=cl*rc; if(ch>G)ch=G; double b=V2h(mu[k],cl); if(b<=need) break; // larger c: smaller level
        int J=-1; while(J<k-1&&Ph[J+1]<G-ch) J++; if(J<0&&!(G-ch>0)){ok=0;break;} double bb=9; int bj=-2; int step=J>60?J/24:2; if(step<1)step=1;
        for(int jj=J;jj>=-1;jj-=step){ double cp=G-ch-(jj>=0?Ph[jj]:0); if(cp<=0)continue; double m=jj>=0?mu[jj]:0; double x=mu[k]-m; double val=V3(x,mu[k]-x,cl,cp); if(val<bb){bb=val;bj=jj;} else if(val>bb*1.15) break; }
        if(bj<-1){ok=0;break;} int lo_=bj-step,hi_=bj+step; if(lo_<-1)lo_=-1; if(hi_>J)hi_=J; int st2=step/5+1; for(int jj=lo_;jj<=hi_;jj+=st2){ double cp=G-ch-(jj>=0?Ph[jj]:0); if(cp<=0)continue; double m=jj>=0?mu[jj]:0; double x=mu[k]-m; double val=V3(x,mu[k]-x,cl,cp); if(val<bb){bb=val;bj=jj;} }
        double cp=G-ch-(bj>=0?Ph[bj]:0),m=bj>=0?mu[bj]:0; double full=bb<=need?Vh(mu[k]-m,mu[k],cl,cp):9; if(full>need) ok=0; if(full/need*s>wl)wl=full/need*s; }
      if(ok){ if(wl>worst)worst=wl; break; } cand*=1.003; if(tries>800){fprintf(stderr,"stuck at mu=%g\n",mu[k]);return 1;} }
    Ph[k]=cand; K=k; if(k%20==0) fprintf(stderr,"mu=%.4g Phi=%.5g Phi/mu^(2/3)=%.4f tries=%d\n",mu[k],cand,cand/pow(mu[k],2./3),tries); }
  printf("%d %.12f\n",K,lam); for(int k=0;k<=K;k++) printf("%.10g %.10g\n",mu[k],Ph[k]); fprintf(stderr,"done K=%d evaluations=%ld largest ratio=%.4f; maximum over y inside in %ld of %ld cases\n",K,nev,worst,nin,nto); return 0; }
