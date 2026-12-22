// Audit test of Lemma 5.1 of constructor_A.md (floating output, evidence only).
// G_r(b) = r^{-s(b)} P(|A + b^m B_b| <= r); printed: means over random b in J of 2^{-m} G_r(b) (upper brackets),
// for short intervals J next to the resonance b = a and elsewhere.  Lemma 5.1 says that the means stay below ONE constant
// for all J, provided r <= r_J.  Partial sums in 128-bit fixed point (2^-118); digits are -1,0,1 with weights 1/4,1/2,1/4.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
#include <quadmath.h>
typedef __int128 I; struct Nd{I x; double w;};
static std::vector<double> ratios(double ad,__float128 qb,int m,const std::vector<double>&rs){
  __float128 qa=ad==0.1?0.1Q:(__float128)ad, S=powq(2,118); double b=(double)qb, s=log(2)/log(1/ad)+log(2)/log(1/b);
  std::vector<__float128> d; __float128 t=1-qa; while(t>1e-34Q){d.push_back(t);t*=qa;} t=(1-qb); for(int i=0;i<m;i++)t*=qb; while(t>1e-34Q){d.push_back(t);t*=qb;}
  std::sort(d.begin(),d.end(),[](const __float128&x,const __float128&y){return x>y;});
  int N=d.size(); std::vector<I> di(N); std::vector<double> rem(N+1,0); for(int i=0;i<N;i++) di[i]=(I)(d[i]*S+0.5Q); for(int i=N-1;i>=0;i--) rem[i]=rem[i+1]+(double)d[i];
  double SS=(double)S; std::vector<double> out; std::vector<Nd> L{{0,1.0}},M; size_t ir=0;
  for(int k=0;k<N&&ir<rs.size();k++){
    double r=rs[ir]; I W=(I)((r+rem[k+1])*SS); M.clear();
    for(auto&n:L) for(int e=-1;e<=1;e++){ I y=n.x+(I)e*di[k]; if(y<=W&&y>=-W) M.push_back({y,n.w*(e?0.25:0.5)});} L.swap(M);
    // merge identical sums (exact coincidences)
    std::sort(L.begin(),L.end(),[](const Nd&p,const Nd&q){return p.x<q.x;}); size_t j=0; for(size_t i=0;i<L.size();i++){ if(j&&L[j-1].x==L[i].x) L[j-1].w+=L[i].w; else L[j++]=L[i]; } L.resize(j);
    while(ir<rs.size()&&rem[k+1]<=0.01*rs[ir]){ double u=0; for(auto&n:L) if(std::fabs((double)n.x)/SS<=rs[ir]+rem[k+1]) u+=n.w; out.push_back(u*pow(rs[ir],-s)*pow(0.5,m)); ir++; }
  }
  return out;
}
int main(int argc,char**argv){
  double a=atof(argv[1]), b1=atof(argv[2]), len=atof(argv[3]); int m=atoi(argv[4]), n=atoi(argv[5]); std::mt19937_64 g(5); std::uniform_real_distribution<double> U(0,1);
  std::vector<double> rs; for(int j=4;j<=26;j+=2) rs.push_back(pow(10,-j)); std::vector<double> sum(rs.size(),0),mx(rs.size(),0);
  for(int i=0;i<n;i++){ auto v=ratios(a,(__float128)(b1+len*U(g)),m,rs); for(size_t j=0;j<v.size();j++){sum[j]+=v[j]; mx[j]=std::max(mx[j],v[j]);} }
  printf("a=%g J=[%g,%g] m=%d n=%d\n  r=1e-4,1e-6,..: mean",a,b1,b1+len,m,n); for(double x:sum) printf(" %.2f",x/n); printf("\n                 max ",0); for(double x:mx) printf(" %.2f",x); printf("\n"); fflush(stdout);
}
