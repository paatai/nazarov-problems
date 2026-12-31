// Curated by Paata Ivanisvili
// Lemma 6 tested directly: S and kap-A[sigma] at s'=4-s-dl, e=(3s-4)/2+dl (these satisfy (1.1)); test charge as in the proof of Lemma 6. All tails by quadrature / long sums.
#include "own.h"
static Q energy(const Mod&M,Q&self){const Pr&P=M.P;Q A=0;size_t n=M.z.size();for(size_t i=0;i<n;i++){const Pt&y=M.z[i];Q fy=M.fz[i],Xq=M.Tq[i],Hy=M.Hz[i];Q s=potR(M,y,fy,Xq,Hy)/2+potT(M,y,fy,Xq,Hy);A+=M.w[i]*s;}
  // tail with itself: (1/2) int_0^T0 pot_T(1,sqrt X) w_T (X/T0)^(g-1) dX, iterated integral, outer variable X=T0 e^-t
  Q g=(P.p+P.q)/2;self=0;for(int k=0;k<120;k++)for(size_t j=0;j<GX.size();j++){Q t=k+0.5Q+0.5Q*GX[j],X=M.C.T0*expq(-t);Pt y={1,0,X};Q fy=pw(X,-P.p),Xq=pw(X,-P.q),Hy=Hf(M,y);Q v=potT(M,y,fy,Xq,Hy,true,260)/2;self+=0.5Q*GW[j]*v*M.C.wT*M.C.T0*expq(-g*t);}return A+self;}
int main(int ac,char**av){Cert C=loadc(av[1]);Q s=strtoflt128(av[2],0),dl=strtoflt128(av[3],0);double step=atof(av[4]);int na=atoi(av[5]);gl(12);Pr P=par(s,4-s-dl,(3*s-4)/2+dl);Mod M=setup(C,P,150);
  printf("%s s=%.6f dl=%.1e: s'=%.6f e=%.6f, s'+2e-2s=%.2e, p-q=%.6f, j0=%.6f\n",av[1],D(s),D(dl),D(P.sp),D(P.e),D(P.sp+2*P.e-2*s),D(P.n0),D(P.j0));
  if(ac>6){Q self;Q A=energy(M,self);Q q=P.q,p=P.p;printf("   A[sigma]=%.9f kap-A=%.9f; tail self energy/w_T^2 = %.9f, e_0(q)=%.9f\n",D(A),D(C.kap-A),D(self/(C.wT*C.wT)),D((3-pw(2,2-q))/(2*q*(1-q))));(void)p;}
  struct B{double v,l,th;}b[4]={{1e9,0,0},{1e9,0,0},{1e9,0,0},{1e9,0,0}};long n=0,neg=0;
  for(double l=-70;l<=-1;l+=step)for(int k=0;k<=na;k++){double th=M_PI*k/na;Q r=pw(2,l);Pt y={1,r*(Q)cos(th),r*r*(Q)(sin(th)*sin(th))};double x=D(evalS(M,y,1).Sn);n++;if(x<=0)neg++;if(x<b[0].v)b[0]={x,l,th};}
  for(double l=-70;l<=70;l+=step)for(int k=0;k<=na;k++){double th=M_PI*k/na;Q r=pw(2,l);Pt y={0,r*(Q)cos(th),r*r*(Q)(sin(th)*sin(th))};if(Xof(y)<0.25)continue;double x=D(evalS(M,y,1).Sn);n++;if(x<=0)neg++;B&c=l<-4?b[1]:(l>4?b[3]:b[2]);if(x<c.v)c={x,l,th};}
  printf("   points %ld, not positive %ld; min near x %.4e (%.1f,%.2f); near 0 %.4e (%.1f,%.2f); middle %.4e (%.1f,%.2f); far %.4e (%.1f,%.2f)\n",n,neg,b[0].v,b[0].l,b[0].th,b[1].v,b[1].l,b[1].th,b[2].v,b[2].l,b[2].th,b[3].v,b[3].l,b[3].th);fflush(stdout);}
