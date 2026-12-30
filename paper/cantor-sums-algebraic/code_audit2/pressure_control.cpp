// Curated by Paata Ivanisvili
// Paper audit 2 of paper/cantor-sums-algebraic: own computation of Z_{0,n,tau} (Section 2.3), tau = kappa/2, for pairs of the paper and for two
// CONTROL pairs for which the hypotheses fail and the sums must grow: (1+sqrt2,(1+sqrt2)^2), lambda=1 (rational ratio of the logarithms, Pisot
// numbers; the convolution is singular) and (5,6) (sum of the dimensions 0.82 < 1).  Build: g++ -O2 -fopenmp pressure_control.cpp
#include <cstdio>
#include <cmath>
#include <vector>
typedef double D;
static D Z(long double b,long double g,long double lam,int n,int kn,long double ka){
  std::vector<long double> a; long double p=1; for(int j=1;j<=n;j++){p/=b;a.push_back(p);} p=lam; for(int k=1;k<=kn;k++){p/=g;a.push_back(p);}
  long long M=(long long)floorl(powl(b,n)*(1+1e-15L)); D s=0; const long double PI=acosl(-1.0L);
  #pragma omp parallel for reduction(+:s) schedule(static,4096)
  for(long long z=1;z<=M;z++){ D e=0; for(long double x:a){ long double u=x*z; u-=rintl(u); D c=cos((D)(PI*u)); c*=c; e+=-log(2*(D)ka+(1-2*(D)ka)*c)+(D)ka*(1-c); if(e>35) break; } if(e<=35) s+=2*exp(-e); }
  return 1+s; }
int main(){
  printf("Curated by Paata Ivanisvili\nZ_{0,n,tau} for kappa = 0.01, own program\n");
  long double r2=sqrtl(2.0L), t=2.8900536382639638125L;
  struct P{const char*n; long double b,g,lam; int N;} ps[]={
   {"(5/2,5), lambda=1",2.5L,5,1,16},{"(7/3,9), lambda=1",7.0L/3,9,1,17},{"(3,4), lambda=1",3,4,1,14},{"(3,3+sqrt2), lambda=1",3,3+r2,1,14},
   {"(2.890..(Salem),4), lambda=1",t,4,1,14},{"(1+sqrt2,5), lambda=1",1+r2,5,1,16},
   {"CONTROL (1+sqrt2,(1+sqrt2)^2), lambda=1",1+r2,3+2*r2,1,16},{"CONTROL (5,6), lambda=1",5,6,1,10}};
  for(auto&p:ps){ long double th=logl(p.b)/logl(p.g); printf("%s:",p.n); for(int n=2;n<=p.N;n+=2){ int kn=(int)floorl(n*th+1e-12L); printf(" %d:%.3f",n,Z(p.b,p.g,p.lam,n,kn,0.01L)); fflush(stdout);} printf("\n"); }
}
