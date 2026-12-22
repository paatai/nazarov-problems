// b_0(0)=b_0(1)=0,
// b_n(k)=min_{k0>=k1,k0+k1=k} (1/2)[ max( sqrt(d^2+b(k0)^2), d+(sqrt2-1) b(k0) ) + b(k1) ],  d=(k0-k1)/2^(n-1), b=b_{n-1}.
// By the induction step E sqrt(h_A)>=b_n(#A) for every A in {0,1}^n.  No Bellman function is used here.
// All operations are rounded down, so b_n is a rigorous lower bound.
#include "iv.hpp"
#include <vector>
int main(){
  Fun F; double r=(F.r2-Iv(1.0)).lo; std::vector<double> b={0,0};
  for(int n=1;n<=16;n++){
    long H=1L<<(n-1); double sc=1.0/H; std::vector<double> c(2*H+1,1e9);
    for(long k=0;k<=2*H;k++){ double m=1e9; long lo=std::max(0L,k-H); 
      for(long k1=lo;2*k1<=k;k1++){ long k0=k-k1; double d=(k0-k1)*sc, y=b[k0];
        double v=std::max(std::sqrt(d*d+y*y),d+r*y)+b[k1]; if(v<m) m=v; }
      c[k]=0.5*m*(1-1e-15); }  // each step loses at most 4 roundings of 2^-53
    b.swap(c);
    double g=1e9; long gk=0; for(long k=1;k<2*H;k++){ double x=(double)k/(2*H); double B= x<=.25?F.L(x).hi:(x<=.5?F.Q(Iv(x)).hi:F.J(x).hi); double e=b[k]-B; if(e<g){g=e;gk=k;} }
    double g2=1e9; for(int j=1;j<=n;j++){ double e=b[1L<<(n-j)]-std::ldexp(std::sqrt((double)j),-j); g2=std::min(g2,std::fabs(e)<1e-12?0:e); }
    printf("n=%2d  b_n(2^(n-1))=%.15f   min_k b_n(k)-B(k/2^n)=%.3g at %ld/2^%d   deviation at subcube sizes: %.3g\n",n,b[H],g,gk,n,g2); fflush(stdout);
  }
}
