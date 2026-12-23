// Curated by Paata Ivanisvili
// Attempt to refute Conjecture X (mode 0) and inequality (S) (mode 1: log of the quotient; mode 2: the sharper quotient T-1; mode 3: W = t - mu(T) with D(t,n) = cost_mu(K), the mass is free, M only sets the size of the start; mode 4: U-1 with the condition cost >= e^{B|K|}, B from the environment; mode 5: the inequality (*) for K = {k}; see engine.hpp): for every K in {1,...,mmax}, |K| = n <= nmax and each M of a list, maximize over atomic measures
// (at most J atoms, random starts, also starts near the equality cases).  usage: enum_small mode mmax nmax J starts seed M1 M2 ...
#include "engine.hpp"
#include <map>
int main(int c, char**a){ int mode=atoi(a[1]), mm=atoi(a[2]), nm=atoi(a[3]), J=atoi(a[4]), st=atoi(a[5]); std::mt19937_64 rng(atoi(a[6])); std::uniform_real_distribution<double> U(0,1); std::normal_distribution<double> G;
  for(int im=7;im<c;im++){ R M=atof(a[im]); for(int n=1;n<=nm;n++){ std::vector<std::pair<R,std::vector<int>>> top; long cnt=0; R viol=0; std::vector<int> K(n); for(int i=0;i<n;i++) K[i]=i+1;
    while(true){ int g=0; for(int k:K){ int x=g,y=k; while(y){ int t=x%y; x=y; y=t; } g=x; }
      { (void)g; Prob P(mode,M,K); if(getenv("B")) P.B=atof(getenv("B")); R best=-1e9L; std::vector<R> bx; for(int s=0;s<st;s++){ int j=1+rng()%J; std::vector<R> x(2*j); int gg=1+rng()%K.back(); bool lat=s%3==0; for(int i=0;i<j;i++){ x[i]=lat?.3*G(rng):1.2*G(rng); if(mode==3||mode==4) x[i]=logl(M*expl(x[i])/j); x[j+i]=lat?PI2*(rng()%gg)/gg+.05*G(rng):PI2*U(rng); } R f=P.maximize(x,80); cnt++; if(f>best){ best=f; bx=x; } }
        top.push_back({best,K}); if(best>1e-10L&&mode!=4){ viol=std::max(viol,best); printf("VIOLATION? mode %d M=%.6Lg value %.6Le K=",mode,M,best); for(int k:K) printf("%d ",k); std::vector<R> th,ms; P.split(bx,th,ms); for(size_t i=0;i<th.size();i++) printf("(%.9Lf,%.9Lf)",ms[i],th[i]/PI2); puts(""); } }
      int i=n-1; while(i>=0&&K[i]==mm-(n-1-i)) i--; if(i<0) break; K[i]++; for(int l=i+1;l<n;l++) K[l]=K[l-1]+1; }
    std::sort(top.begin(),top.end(),[](auto&p,auto&q){return p.first>q.first;}); printf("mode %d M=%.4Lg n=%d: %zu sets, %ld maximizations, violation %.1Le; largest values:",mode,M,n,top.size(),cnt,viol); for(size_t i=0;i<top.size()&&i<5;i++){ printf(" %.5Lf {",top[i].first); for(int k:top[i].second) printf("%d%s",k,k==top[i].second.back()?"}":","); } puts(""); fflush(stdout); } } }
