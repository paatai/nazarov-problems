// Curated by Paata Ivanisvili. N131, line E: the numerical claims (N1)-(N5) of HULLS_12_E.md, h = 1.2, with certified upper bounds for levels (levup6.h).
// argv: table a aL estar
#include <stdio.h>
#include <stdlib.h>
#include "levup6.h"
static double mu[5000],Ph[5000]; static int K; static double Phi(double m){ if(m<=0) return 0; int k=0; while(k<K&&mu[k]<m) k++; if(mu[k]<m) return 1e9; return Ph[k]; }
static double longb(double S0,double m,double g){ double L[2]={S0-m,m},G[1]={g}; return levup(2,L,G,0); }
#define NC 24
static double worst(double m,double g,double S0){ double b=0; for(int i=0;i<NC;i++){ double x1=.5*m*i*i/(double)(NC*NC),x2=.5*m*(i+1)*(i+1)/(double)(NC*NC); double L[3]={x2,S0-m,m-x1},G[2]={g,g}; double v=levup(3,L,G,1); if(v>b)b=v; } return b; }
// upper bound for Xi(e) = inf_{m<=.12} e+2G(m,e)+Phi(m)
static double Xi(double e){ static double mh=0; double S0=1+e,xi=9,bm=0; double m0=mh>0&&mh*.6>e*1.02?mh*.6:e*1.02; if(m0<1e-6)m0=1e-6; for(double m=m0;m<=.12;m*=1.03){ double lo=1e-16,hi=2; if(longb(S0,m,hi)>1) continue; for(int t=0;t<44;t++){ double z=sqrt(lo*hi); if(longb(S0,m,z)<=1)hi=z; else lo=z; } double g=hi; int tr=0; while(worst(m,g,S0)>1&&tr++<300) g*=1.01; if(tr>=300)continue; double x=e+2*g+Phi(m); if(x<xi){xi=x;bm=m;} else if(x>1.5*xi)break; } mh=bm; return xi*(1+1e-12); }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); double lam; if(fscanf(f,"%d %lf",&K,&lam)!=2)return 1; for(int k=0;k<=K;k++) if(fscanf(f,"%lf %lf",mu+k,Ph+k)!=2)return 1; double a=atof(v[2]),aL=atof(v[3]),es=atof(v[4]); int bad=0;
  if(lam>1/1.44||mu[K]<.12){printf("table does not fit\n");return 1;} printf("lambda0=%.6f <= 1/1.44, masses up to %.4f\n",lam,mu[K]);
  // (N2)
  { double wr=9,we=0; int n=0; double e=1e-14; while(e<es){ double q=e<.012?1.1:(e<.022?1.03:1.006); double e2=e*q; if(e2>es)e2=es; double p=1-longb(1,.12,e); double r=p/(1-p)/Xi(e2*(1+1e-14)); n++; if(r<wr){wr=r;we=e;} if(r<=1)bad++; if(e2>=es)break; e=e2; } printf("(N2) %d cells in [1e-14,%.4f]: smallest quotient %.5f at e=%.4e %s\n",n,es,wr,we,wr>1?"ok":"FAILS"); }
  // (N3)
  { double go=(es-2*a)/2; double lv=longb(1+2*a,.12,go); printf("(N3) level of the long block in [%.4f|%.5f|.12] = %.5f %s\n",1+2*a-.12,go,lv,lv<1?"ok":"FAILS"); if(lv>=1)bad++; }
  // (N4)
  { double L[3]={.12,.76,.12},G1[2]={a,a},G2[2]={aL,es-aL},G3[2]={a,es-a}; double p1=1-levup(3,L,G1,1),p2=1-levup(3,L,G2,1),p3=1-levup(3,L,G3,1),p4=1-longb(1,.25,a),p5=1-longb(1,.44,aL); printf("(N4) losses %.5f %.5f %.5f %.5f %.5f > 1/6 %s\n",p1,p2,p3,p4,p5,(p1>1./6&&p2>1./6&&p3>1./6&&p4>1./6&&p5>1./6)?"ok":"FAILS"); if(!(p1>1./6&&p2>1./6&&p3>1./6&&p4>1./6&&p5>1./6))bad++; }
  // (N5)
  { double E[200],R[200]; int nE=0; E[0]=es; while(1){ double e2=E[nE]+(E[nE]<.055?.0025:.0015); double x=Xi(e2); if(x>=.2){ R[nE]=1./6; nE++; break; } R[nE]=x/(1+x); nE++; E[nE]=e2; } printf("(N5) %d cells in e1, the last one is [%.4f,oo)\n",nE,E[nE-1]);
    double wm=9,b[4]={0}; long cells=0; double x1=0; while(x1<.12-1e-12){ double x2=x1+(x1<.0119?.002:(x1<.03?.006:.015)); if(x2>.12)x2=.12; double y0=(.6-2*x2)/3; if(y0<.12)y0=.12;
      for(int i=0;i<nE;i++){ double g2=E[i]-a-aL; double D=.001; double wc=9; for(double p1=y0;p1<.25;p1+=D){ double p2=p1+D; for(double s1=.12;s1<p2;s1+=D){ double s2=s1+D; double L[4],G[3]; int n=0; if(x1>0){L[n]=x1;G[n]=aL;n++;} int w=n; L[n]=1-x1-p1;G[n]=a-D;n++; L[n]=p2-s1;G[n]=g2-D;n++; L[n]=s2;n++; double ls=1-levup(n,L,G,w); cells++; double m=ls-R[i]; if(m<wc)wc=m; if(m<wm){wm=m;b[0]=x1;b[1]=E[i];b[2]=p1;b[3]=s1;} } } if(wc<=0)bad++; }
      x1=x2; }
    printf("(N5) %ld cells: smallest difference %.5f at x=%.3f e1=%.4f z1=%.3f z2=%.3f %s\n",cells,wm,b[0],b[1],b[2],b[3],wm>0?"ok":"FAILS"); }
  printf("%s, evaluations %ld\n",bad?"SOME CLAIM FAILS":"ALL CLAIMS HOLD",NEV); return bad!=0; }
