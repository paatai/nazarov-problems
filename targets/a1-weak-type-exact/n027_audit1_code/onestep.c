/* Curated by Paata Ivanisvili */
/* Hostile audit 1 of N027: random test of the full one-step inequality for V(z,w,m)=m U*(z,w/m), 2-4 children, arbitrary probabilities,
   |eps|<=1 (admissible directions), jumps over w=Qm of all sizes, minima m_i>1 of all but one child; and convexity of t -> H_t. */
#include "ustar.h"
static unsigned long long st=88172645463325252ULL; static double rnd(void){ st^=st<<13; st^=st>>7; st^=st<<17; return (st>>11)*(1.0/9007199254740992.0);} 
static double lu(double lo,double hi){ return exp(log(lo)+rnd()*log(hi/lo)); }
static double V(double a,double b,double w,double m){ double s=w/m; if(s>Q)s=Q; if(s<1)s=1; return m*Ustar(a,b,s,0);} 
int main(int c,char**v){ load(v[1]); long N=atol(v[2]); st+=1234567ULL*atol(v[3]); st*=2862933555777941757ULL; for(int i=0;i<20;i++)rnd(); double worst=1e9,worstrel=1e9; long cnt=0,over=0; double wd[32]={0};
 for(long it=0;it<N;it++){ double B=1.6*CST; double a=rnd()<0.3?lu(1e-4,B):rnd()*B,b=rnd()<0.2?a*(1+lu(1e-5,1)):rnd()*B; double s=rnd()<0.4?Q:(rnd()<0.2?1+(Q-1)*lu(1e-5,1):1+(Q-1)*rnd()); if(rnd()<0.1)s=Q-(Q-1)*lu(1e-6,1);
  double da,db; double q=rnd(); if(q<0.35){da=1;db=0;} else if(q<0.7){da=0;db=1;} else {double th=rnd()*M_PI/2; da=cos(th); db=-sin(th);} if(rnd()<0.5){da=-da;db=-db;}
  int n=2+(int)(rnd()*2.999); double lam[4],rho[4],w[4],m[4]; int j0=0; double L=0,Rm=0,Wm=0; /* children 1..n-1 random, child 0 determined */
  double tot=lu(1e-6,0.98); double e=0; for(int i=1;i<n;i++){lam[i]=rnd()+1e-3; e+=lam[i];} for(int i=1;i<n;i++)lam[i]*=tot/e; lam[0]=1-tot;
  double sc=lu(1e-4,2*B); for(int i=1;i<n;i++){ rho[i]=sc*(2*rnd()-0.5)*(rnd()<0.2?0:1); Rm+=lam[i]*rho[i]; } rho[0]=-Rm/lam[0];
  for(int i=1;i<n;i++){ if(rnd()<0.6){ /* over the edge */ double maxw=(s-lam[0])/tot; if(maxw>Q) w[i]=lu(Q,maxw*0.999999+1e-9<Q?Q:maxw); else w[i]=1+(Q-1)*rnd(); } else w[i]=1+(Q-1)*rnd(); double mm=fmax(1,w[i]/Q); m[i]=mm; if(rnd()<0.2){ double r2=rnd(); m[i]=fmin(w[i],mm*(1+r2*r2*(w[i]/mm-1))); if(m[i]<mm)m[i]=mm;} Wm+=lam[i]*w[i]; }
  w[0]=(s-Wm)/lam[0]; m[0]=1; if(w[0]<1||w[0]>Q)continue; cnt++; int ov=0; double sum=0; for(int i=0;i<n;i++){ if(w[i]>Q)ov=1; sum+=lam[i]*V(a+rho[i]*da,b+rho[i]*db,w[i],m[i]); }
  over+=ov; double u=V(a,b,s,1),mar=u-sum; if(mar<worst){worst=mar; printf("  margin %.3e  a=%.5f b=%.5f s=%.5f dir(%.2f,%.2f) n=%d lam1=%.2e rho1=%.3e w1=%.4g over=%d\n",mar,a,b,s,da,db,n,lam[1],rho[1],w[1],ov); fflush(stdout);} }
 printf("Q=%g tests %ld (with jumps over s=Q: %ld) worst margin %.3e\n",Q,cnt,over,worst);
 /* convexity of t->H_t(a,b) */ double wc=1e9; for(int it=0;it<20000;it++){ double B=1.6*CST,b=rnd()*B,a=b*rnd(); double una=uA(a),uM=UMb(b),pa=fmax(una/KAP,1e-12); double p1=pa*pow(1/pa,rnd()),p3=pa*pow(1/pa,rnd()),l=rnd(),p2=l*p1+(1-l)*p3; double x=l*Hp(p1,a,b,una,uM)+(1-l)*Hp(p3,a,b,una,uM)-Hp(p2,a,b,una,uM); if(x<wc)wc=x; } printf("convexity of t->H_t: worst value %.3e\n",wc); }
