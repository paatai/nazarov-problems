// Curated by Paata Ivanisvili. N131, line E: step function Phi with (Q0)-(Q2) of LEVELS_ONLY_E.md, all suprema bounded by inclusion of sets (no monotonicity in the lengths is used):
//  V_2(x;c), x <= X           <= level of the right block of [1|c|X]                                      (inclusion)
//  V_3(x,y;c,c'), x1<=x<=x2, x+y<=mu <= level of the middle block of [1|c|x2|c'-(x2-x1)|mu-x1]            (inclusion: extend the middle block into the gap c')
// argv: lambda mu0 q zeta rc mbar [out]
#include <stdio.h>
#include <stdlib.h>
#include "levup6.h"
static double U2(double X,double c){ double L[2]={1,X},G[1]={c}; return levup(2,L,G,1); }
static double U3cell(double x1,double x2,double mu,double c,double cp){ double g=cp-(x2-x1); double y=mu-x1; if(g<=0) return 9; double L[3]={1,x2,y},G[2]={c,g}; if(y<=1e-300) return U2(x2,c); return levup(3,L,G,1); }
static int U3ok(double X,double mu,double c,double cp,double need){ double x2=X; static const double th[7]={.7,.45,.25,.12,.06,.03,.01}; int guard=0; double last=.25; while(x2>0){ if(++guard>400) return 0; int ok=0; for(int i=0;i<7;i++){ double w=th[i]*cp; double x1=x2-w; if(x1<0)x1=0; if(x2-x1>=cp) continue; if(U3cell(x1,x2,mu,c,cp)<=need){ ok=1; x2=x1; break; } } if(!ok) return 0; } (void)last; return 1; }
int main(int c,char**v){ double lam=atof(v[1]),mu0=atof(v[2]),q=atof(v[3]),zeta=atof(v[4]),rc=atof(v[5]),mbar=atof(v[6]); static double mu[5000],Ph[5000]; int K=0;
  double lo=1e-9,hi=2; for(int t=0;t<60;t++){ double G=sqrt(lo*hi); if(U2(mu0,G/4)<=lam*G/2*(1-1e-12)) hi=G; else lo=G; } mu[0]=mu0;Ph[0]=hi; if(U2(mu0,Ph[0]/4)>lam*Ph[0]/2) return 1; fprintf(stderr,"base mu0=%g Phi0=%g\n",mu0,hi);
  while(mu[K]<mbar){ int k=K+1; mu[k]=mu[K]*q; double cand=Ph[K]; double g2=Ph[K]*pow(q,.55)*.985; if(g2>cand)cand=g2; int tries=0;
    while(1){ tries++; double G=cand; int j=k-1; while(j>=0&&Ph[j]>=(1-2*zeta)*G) j--; double mm=j>=0?mu[j]:0; double need=(1-1e-12)*lam*((1-2*zeta)*G+mm); int ok=U2(mu[k],G)<=need; int hint=-5;
      for(double cl=zeta*G;ok&&cl<G;cl*=rc){ double ch=cl*rc*(1+1e-14); if(ch>G)ch=G; if(U2(mu[k],cl)<=need) break;
        int J=-1; while(J<k-1&&Ph[J+1]<G-ch) J++; if(G-ch<=0){ok=0;break;} double bb=9; int bj=-2; int step=J>60?J/24:2; if(step<1)step=1; int from=J,to=-1; if(hint>-2&&hint<=J){ from=hint+2*step>J?J:hint+2*step; to=hint-2*step<-1?-1:hint-2*step; }
        for(int jj=from;jj>=to;jj-=step){ double cp=G-ch-(jj>=0?Ph[jj]:0); if(cp<=0)continue; double m=jj>=0?mu[jj]:0; double x=mu[k]-m; double L[3]={1,x,m>0?m:1e-300},GG[2]={cl,cp}; double val=m>0?levup(3,L,GG,1):U2(x,cl); if(val<bb){bb=val;bj=jj;} }
        int st2=step/4+1; for(int jj=bj-step+1<-1?-1:bj-step+1;jj<bj+step&&jj<=J;jj+=st2){ double cp=G-ch-(jj>=0?Ph[jj]:0); if(cp<=0)continue; double m=jj>=0?mu[jj]:0; double x=mu[k]-m; double L[3]={1,x,m>0?m:1e-300},GG[2]={cl,cp}; double val=m>0?levup(3,L,GG,1):U2(x,cl); if(val<bb){bb=val;bj=jj;} }
        if(bj<-1||bb>need){ok=0;break;} hint=bj; int good=0; for(int d=0;d<=3*st2&&!good;d+=st2){ for(int sg=0;sg<2&&!good;sg++){ int jj=bj+(sg?-d:d); if(jj<-1||jj>J||(sg&&!d))continue; double cp=G-ch-(jj>=0?Ph[jj]:0),m=jj>=0?mu[jj]:0; if(cp>0&&U3ok(mu[k]-m,mu[k],cl,cp,need)) good=1; } } if(!good) ok=0; }
      if(ok) break; cand*=1.003; if(tries>900){fprintf(stderr,"stuck at mu=%g\n",mu[k]);return 1;} }
    Ph[k]=cand; K=k; if(k%25==0) fprintf(stderr,"mu=%.4g Phi=%.5g Phi/mu^(2/3)=%.4f tries=%d evaluations=%ld\n",mu[k],cand,cand/pow(mu[k],2./3),tries,NEV); }
  printf("%d %.12f\n",K,lam); for(int k=0;k<=K;k++) printf("%.17g %.17g\n",mu[k],Ph[k]); fprintf(stderr,"done K=%d evaluations=%ld\n",K,NEV); return 0; }
