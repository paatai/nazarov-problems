// Curated by Paata Ivanisvili
// Attempt to refute Conjecture X with larger heads: alternate (a) maximization of log cost - log D over atomic measures of fixed mass M and (b) the best single replacement in K, from structured
// starting points (random, arithmetic, residue classes, blocks, several scales, {1..n} with some elements moved away).  usage: search_large nmax mmax seconds seed Mmax
#include "engine.hpp"
#include <chrono>
#include <map>
int main(int c, char**a){ int nm=atoi(a[1]), mm=atoi(a[2]); double T=atof(a[3]); std::mt19937_64 rng(atoi(a[4])); double Mm=atof(a[5]); std::uniform_real_distribution<double> U(0,1); std::normal_distribution<double> G; auto t0=std::chrono::steady_clock::now();
  long runs=0, eq=0, vio=0; std::map<int,std::pair<R,std::vector<int>>> second; 
  while(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()<T){ int n=2+rng()%(nm-1), ty=rng()%6; R M=.3*pow(Mm/.3,U(rng)); std::vector<int> K; auto has=[&](int k){return std::find(K.begin(),K.end(),k)!=K.end();};
    int g=1+rng()%4; if(ty==1) for(int i=1;i<=n;i++) K.push_back(g*i); if(ty==2){ int p=2+rng()%5; std::vector<int> A; for(int r=0;r<p;r++) if(rng()%2) A.push_back(r); if(A.empty()) A.push_back(1); for(int k=1;(int)K.size()<n&&k<=mm;k++) if(std::find(A.begin(),A.end(),k%p)!=A.end()) K.push_back(k); }
    if(ty==3){ int k=1+rng()%5; while((int)K.size()<n){ int L=1+rng()%4; for(int i=0;i<L&&(int)K.size()<n;i++) K.push_back(k++); k+=1+rng()%5; } } if(ty==4){ double q=1.2+U(rng), z=1; int k=0; while((int)K.size()<n){ k=std::max(k+1,(int)z); K.push_back(k); z*=q; } } if(ty==5) for(int i=1;i<=n;i++) K.push_back(i+(rng()%4==0?(int)(rng()%(mm-n)):0));
    std::vector<int> K2; for(int k:K) if(k>=1&&k<=mm&&std::find(K2.begin(),K2.end(),k)==K2.end()) K2.push_back(k); K=K2; while((int)K.size()<n){ int k=1+rng()%mm; if(!has(k)) K.push_back(k); } std::sort(K.begin(),K.end());
    int J=1+rng()%10; std::vector<R> x(2*J); int gg=1+rng()%6; bool lat=rng()%2; for(int i=0;i<J;i++){ x[i]=G(rng); x[J+i]=lat?PI2*(rng()%gg)/gg+.1*G(rng):PI2*U(rng); }
    R f=-1e9L; bool fixedK=rng()%2; std::vector<int> K0=K;
    for(int round=0;round<12;round++){ Prob P(0,M,K); R h=P.maximize(x,60); runs++; if(h<f+1e-9L&&round) { f=std::max(f,h); break; } f=h; if(fixedK) break;
      std::vector<R> th,ms; P.split(x,th,ms); R bv=.5L*logl((P.e.solve(th,ms,K),P.e.cost2)); std::vector<int> bk; for(int i=0;i<n;i++) for(int k=1;k<=mm;k++){ if(std::find(K.begin(),K.end(),k)!=K.end()) continue; if(abs(k-K[i])>6&&rng()%4) continue; std::vector<int> L=K; L[i]=k; std::sort(L.begin(),L.end()); P.e.solve(th,ms,L); R z=.5L*logl(P.e.cost2); if(z>bv+1e-9L){ bv=z; bk=L; } } if(bk.empty()) break; K=bk; }
    int d=0; for(int k:K){ int u=d,w=k; while(w){ int t=u%w; u=w; w=t; } d=u; } bool dense=K.back()==n*d; if(f>1e-7L){ vio++; printf("VIOLATION? M=%.9Lg f=%.3Le K=",M,f); for(int k:K) printf("%d ",k); std::vector<R> th,ms; Prob(0,M,K).split(x,th,ms); for(size_t i=0;i<th.size();i++) printf("(%.12Lf,%.12Lf)",ms[i],th[i]/PI2); puts(""); fflush(stdout); }
    if(f>-1e-6L) eq++; if(!dense){ R z=f; if(!second.count(n)||second[n].first<z) second[n]={z,K}; } }
  printf("n<=%d m<=%d M<=%.3g seed %s: %ld maximizations, %ld ended in equality (K = d{1..n}), %ld violations; best log cost - log D over K not of the form d{1..n}:",nm,mm,Mm,a[4],runs,eq,vio); for(auto&s:second){ printf(" n=%d: %.4Lf {",s.first,s.second.first); for(int k:s.second.second) printf("%d%s",k,k==s.second.second.back()?"}":","); } puts(""); }
