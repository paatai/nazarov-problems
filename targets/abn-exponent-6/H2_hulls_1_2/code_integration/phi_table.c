// Curated by Paata Ivanisvili
// phi.c : own table (integrator) of a step function Phi with (Q0)-(Q2) of Proposition 5 of HULLS_12 (Proposition 4 of LEVELS_ONLY), lambda_0 = .6944; every accepted inequality is an upper bound in interval arithmetic (ivlevel.h).
// usage: phi mu0 q zeta rc mbar fac > table ; suprema over lengths: boxes [x1,x2]x[y1,y2], middle block of [1-x1-y1|c|x2|c'-(x2-x1)|y2] (enlarge the block, shorten the gap, enlarge the right block)
#include "ivlevel.h"
static iv one={-1,1},LAM,ZT; static double mu[900],Ph[900]; static double need,cc,cp_; static double MU; static long nbx=0;
static double lo(iv a){ return -a.n; }
static int c2(double x1,double x2,double c,int d){ iv L[2]={sub(one,ex(x1)),ex(x2)},G[1]={ex(c)}; nbx++; if(levelup(2,L,G,1)<=need) return 1; if(d<=0) return 0; double m=.5*(x1+x2); return c2(m,x2,c,d-1)&&c2(x1,m,c,d-1); }         // sup of V_2(x;c), x in [x1,x2]
static int c3(double x1,double x2,double y1,double y2,int d){ if(x1+y1>MU) return 1; if(y2>MU-x1) y2=MU-x1; if(y2<y1) y2=y1; nbx++; iv gp=sub(ex(cp_),sub(ex(x2),ex(x1))),gm=sub(ex(cc),sub(ex(x2),ex(x1))); iv l=sub(sub(one,ex(x1)),ex(y1));
  if(gp.n<0){ if(y2>0){ iv L[3]={l,ex(x2),ex(y2)},G[2]={ex(cc),gp}; if(levelup(3,L,G,1)<=need) return 1; } else { iv L[2]={l,ex(x2)},G[1]={ex(cc)}; if(levelup(2,L,G,1)<=need) return 1; } }
  if(gm.n<0&&y2>0&&x2-x1>.3*cp_){ iv L[3]={l,ex(x2),ex(y2)},G[2]={gm,ex(cp_)}; if(levelup(3,L,G,1)<=need) return 1; }
  if(d<=0) return 0; if(x2-x1>=.8*(y2-y1)||(x2-x1)>.5*cp_){ double m=.5*(x1+x2); return c3(m,x2,y1,y2,d-1)&&c3(x1,m,y1,y2,d-1); } double m=.5*(y1+y2); return c3(x1,x2,m,y2,d-1)&&c3(x1,x2,y1,m,d-1); }
static int quick(double X,double M){ // a necessary test at some points
  for(int i=0;i<=8;i++){ double x=X*i/8.; if(x<=0) x=X/64; double y=M-x; iv L[3]={sub(one,ex(M)),ex(x),ex(y)},G[2]={ex(cc),ex(cp_)}; if(y>1e-9){ if(levelup(3,L,G,1)>need*1.0005) return 0; } } return 1; }
static int ok(int k,double P,double rc){ double z2=lo(sub(one,mulp(ex(2),ZT)))-1e-15; int j=k-1; while(j>=0&&!(Ph[j]<z2*P-1e-15)) j--; need=lo(mulp(LAM,add(mulp(sub(one,mulp(ex(2),ZT)),ex(P)),ex(j>=0?mu[j]:0)))); double X=mu[k]; MU=X;
  if(!c2(0,X,P,7)) return 0; double cl=lo(mulp(ZT,ex(P))); int h=k/2; while(cl<P){ double ch=cl*rc; if(ch>P) ch=P; if(c2(0,X,cl,5)) break; int f=0; for(int d=0;d<=k&&!f;d++) for(int s=-1;s<=1;s+=2){ int m=h+s*d; if(m<-1||m>k-1||(d==0&&s>0)) continue; double pm=m>=0?Ph[m]:0,mm=m>=0?mu[m]:0; cp_=P-ch-pm-1e-14; cc=cl; if(cp_<=1e-6) continue; double Xb=X-mm+1e-15; if(!quick(Xb,X)) continue; if(c3(0,Xb,0,X,13)){ f=1; h=m; break; } }
    if(!f){ if(ch-cl>cl*.004&&rc>1.011){ rc=1+(rc-1)*.5; continue; } return 0; } cl=ch; } return 1; }
int main(int c,char**v){ double m0=atof(v[1]),q=atof(v[2]),mb=atof(v[5]),fac=atof(v[6]),rc=atof(v[4]); fesetround(FE_UPWARD); LAM=divp(ex(6944),ex(10000)); ZT=divp(ex(atof(v[3])*1000),ex(1000)); int K=0; mu[0]=m0; double l=1e-9,h=1; for(int t=0;t<60;t++){ double m=sqrt(l*h); need=lo(mulp(LAM,ex(m/2))); if(c2(0,m0,m/4*(1-1e-15),0)) h=m; else l=m; } Ph[0]=h; int tr=0;
  while(mu[K]<mb){ int k=K+1; mu[k]=mu[K]*q; double a=1e-3,b=1; for(int t=0;t<40;t++){ double m=.5*(a+b); iv L[2]={sub(one,ex(mu[k])),ex(mu[k])},G[1]={ex(m)}; if(levelup(2,L,G,1)>.6944*(m+mu[k])) a=m; else b=m; } double P=b*fac; if(P<Ph[K]) P=Ph[K]; int n=0; while(!ok(k,P,rc)){ P*=1.004; if(++n>400){ fprintf(stderr,"stuck\n"); return 1; } } Ph[k]=P; tr+=n; K=k; if(k%20==0){ fprintf(stderr,"k=%d mu=%.5f Phi=%.5f quotient to one block %.4f tries %d boxes %ld\n",k,mu[k],P,P/b,tr,nbx); } }
  printf("%d 0.6944\n",K); for(int k=0;k<=K;k++) printf("%.17g %.17g\n",mu[k],Ph[k]); fprintf(stderr,"done K=%d boxes %ld levels %ld\n",K,nbx,NEV); return 0; }
