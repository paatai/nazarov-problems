#include "iv.hpp"
#include <random>
int main(){ Fun F; std::mt19937_64 g(7); std::uniform_real_distribution<double> u(0,1);
 for(int i=0;i<4000;i++){ double x=std::ldexp(std::floor(std::ldexp(u(g),30)),-30); if(x<=1e-6||x>=1-1e-6) continue; double z=0.1+0.9*x; if(z>=1) continue; z=std::ldexp(std::floor(std::ldexp(z,30)),-30);
  Iv a=log_pt(x*37+1e-3*x), b=expm_pt(x*9), c=Phi_pt(8*x-4), d=F.J(z), e=F.dJ(z), l=F.L(x), m=F.dL(x*0.5), n=F.d2L(x*0.5), q=F.Q(Iv(x)), r=F.dQ(Iv(x));
  printf("%a %a",x,z); for(Iv v:{a,b,c,d,e,l,m,n,q,r}) printf(" %a %a",v.lo,v.hi); printf("\n"); } }
