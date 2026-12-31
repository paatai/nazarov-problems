// Curated by Paata Ivanisvili
// own values of kap-A[sigma] at the limit parameters: A = (1/2) sum w_k (2A sigma_R)(zeta_k) + sum w_k (2A sigma_T)(zeta_k) + w_T^2 (e_0 + H-part), H on the tail at x exact (quadrature)
#include "own.h"
int main(int ac,char**av){gl(12);for(int f=1;f<ac;f++){Cert C=loadc(av[f]);for(int i=0;i<5;i++){Q s=C.sm+C.hw*(Q)(i-2)/2;Mod M=setup(C,lim(s));Q A=0;for(size_t k=0;k<M.z.size();k++){const Pt&y=M.z[k];A+=M.w[k]*(potR(M,y,M.fz[k],M.Tq[k],M.Hz[k])/2+potT(M,y,M.fz[k],M.Tq[k],M.Hz[k]));}
  Q q=M.P.q,e0=(3-pw(2,2-q))/(2*q*(1-q)),h=0;/* (1/4q) int int (H+H')(t+t')^-q = (1/2q) int H(t) [(t+T0)^(1-q)-t^(1-q)]/(1-q) dt */
  for(size_t j=0;j<GX.size();j++)for(int b=0;b<40;b++){Q u=b+0.5Q+0.5Q*GX[j],t=C.T0*expq(-u);Pt z={1,0,t};h+=0.5Q*GW[j]*t*Hf(M,z)*(pw(t+C.T0,1-q)-pw(t,1-q))/(1-q);}h/=2*q;A+=C.wT*C.wT*(e0+h);
  Q x=ldexpq(1,-60);Pt yx={1,x*0.6Q,x*x*0.64Q};Val v=evalS(M,yx,0);Q R=ldexpq(1,60);Pt yi={0,R*0.6Q,R*R*0.64Q};Val w=evalS(M,yi,0);double f0=1e9;for(int a=0;a<=40;a++)for(int b=0;b<40;b++){Q r=ldexpq(1,-60)*pw(C.r,(Q)b/40),th=M_PIq*a/40;Pt y={0,r*cosq(th),r*r*sinq(th)*sinq(th)};f0=min(f0,D(evalS(M,y,0).S0));}
  printf("%s s=%.6f A[sigma]=%.8f kap-A=%.8f  limits: X^q S(x)=%.6f  W^q S(inf)=%.6f  min over a period of |y|^(s/2)S at 2^-60: %.6f\n",av[f],D(s),D(A),D(C.kap-A),D(v.Sx),D(w.Si),f0);fflush(stdout);}}}
