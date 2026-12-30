// Curated by Paata Ivanisvili
// Z_{0,n,tau} = sum over |z| <= beta^n of the product of masks (paper, Section 2.3), long double, for a small kappa
#include <cstdio>
#include <cmath>
#include <vector>
typedef long double ld;
int main(){
  const ld PI=acosl(-1.0L);
  struct P{const char*n; ld b,g; int N;} ps[]={{"(5/2,5)",2.5L,5.0L,17},{"(3,sqrt10)",3.0L,sqrtl(10.0L),14},{"(3,2+sqrt3)",3.0L,2+sqrtl(3.0L),14},{"(3,(5+sqrt3)/2)",3.0L,(5+sqrtl(3.0L))/2,14},{"(1+sqrt2,5)",1+sqrtl(2.0L),5.0L,17}};
  ld ka=0.01L, tau=ka/2;
  for(auto&p:ps) for(ld lam:{1.0L,sqrtl(2.0L)}){
    ld th=logl(p.b)/logl(p.g); printf("%s lambda=%.4Lf kappa=%.2Lf: Z_n =",p.n,lam,ka);
    for(int n=1;n<=p.N;n+= (n<10?3:2)){
      int kn=(int)floorl(n*th); std::vector<ld> m; for(int j=1;j<=n;j++) m.push_back(powl(p.b,-j)); for(int k=1;k<=kn;k++) m.push_back(lam*powl(p.g,-k));
      long long M=(long long)floorl(powl(p.b,n)); double s=1;
      #pragma omp parallel for reduction(+:s) schedule(static)
      for(long long z=1;z<=M;z++){ ld f=1; for(ld a:m){ ld u=a*z; u-=rintl(u); ld c=cosl(PI*u); ld c2=c*c; f*=(2*ka+(1-2*ka)*c2)*expl(-2*tau*(1-c2)); if(f<1e-14L) break;} s+=2*(double)f; }
      printf(" %d:%.3f",n,s); fflush(stdout);
    }
    printf("\n");
  }
}
