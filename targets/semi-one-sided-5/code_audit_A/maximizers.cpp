// Curated by Paata Ivanisvili
// The repaired inequality (S_max): for a maximizer mu of cost_.(K) among the measures of mass M,  A^2 := max |v|^2 <= Psi_n(|v|^2).  Equivalently t*(M) has slope <= 1, where D(t*(M),n)^2 = max_mu cost_mu(K)^2.
// For each K the maximizer is searched from many starts (numerical; not a proof).  Prints for each K: the largest T = (A^2-c)/(Psi_n(c)-c), the M where it occurs, and the largest t*(M)/M.
// usage: maximizers mmax nmin nmax starts seed Mmax steps
#include "engine.hpp"
int main(int c, char**a){ int mm=atoi(a[1]), n0=atoi(a[2]), n1=atoi(a[3]), st=atoi(a[4]); std::mt19937_64 rng(atoi(a[5])); double Mx=atof(a[6]); int ns=atoi(a[7]); std::uniform_real_distribution<double> U(0,1); std::normal_distribution<double> G; R worst=0;
  for(int n=n0;n<=n1;n++){ std::vector<std::pair<R,std::string>> res; std::vector<int> K(n); for(int i=0;i<n;i++) K[i]=i+1;
    while(true){ int d=0; for(int k:K){ int u=d,w=k; while(w){ int t=u%w; u=w; w=t; } d=u; }
      if(K.back()!=n*d){ int m=K.back(); R bT=-9,bM=0,bq=0; std::vector<std::vector<R>> pool; for(int s=1;s<=ns;s++){ R M=Mx*s*s/(ns*(R)ns); Prob P(0,M,K); R best=-1e9L; std::vector<R> bx; std::vector<std::vector<R>> np; for(int q=0;q<st+(int)pool.size();q++){ std::vector<R> x; if(q<(int)pool.size()) x=pool[q]; else { int j=1+rng()%m; x.resize(2*j); int gg=1+rng()%m; bool lat=q%2; for(int i=0;i<j;i++){ x[i]=(lat?.3:1.1)*G(rng); x[j+i]=lat?PI2*(i%gg)/gg+.03*G(rng):PI2*U(rng); } } R f=P.maximize(x,150); if(f>best){ best=f; bx=x; } np.push_back(x); }
          std::vector<std::pair<R,int>> o; for(size_t i=0;i<np.size();i++) o.push_back({P.val(np[i]),(int)i}); std::sort(o.rbegin(),o.rend()); pool.clear(); R last=1e9L; for(auto&z:o){ if(fabsl(z.first-last)>1e-6L){ pool.push_back(np[z.second]); last=z.first; } if(pool.size()>=4) break; }
          P.val(bx); R A=0,w,dw; for(int i=0;i<4096;i++){ P.e.at(PI2*i/4096,w,dw); A=std::max(A,w); } std::vector<R> th,ms; P.split(bx,th,ms); for(R t:th){ P.e.at(t,w,dw); A=std::max(A,w); } R cc=P.e.cost2, ps=Psi(n,cc); if(cc>1+1e-7L){ R T=(A-cc)/(ps-cc); if(T>bT){ bT=T; bM=M; } bq=std::max(bq,invD(n,cc)/M); } }
        char buf[300]; std::string ks; for(int k:K) ks+=std::to_string(k)+(k==K.back()?"":","); snprintf(buf,300,"{%s}: T=%.4Lf at M=%.3Lf, max t*/M=%.4Lf",ks.c_str(),bT,bM,bq); res.push_back({bT,buf}); worst=std::max(worst,bT); }
      int i=n-1; while(i>=0&&K[i]==mm-(n-1-i)) i--; if(i<0) break; K[i]++; for(int l=i+1;l<n;l++) K[l]=K[l-1]+1; }
    std::sort(res.rbegin(),res.rend()); printf("n=%d, %zu heads not of the form d{1..n}; largest T:\n",n,res.size()); for(size_t i=0;i<res.size()&&i<8;i++) printf("   %s\n",res[i].second.c_str()); fflush(stdout); }
  printf("largest T over all: %.5Lf\n",worst); }
