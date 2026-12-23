// Curated by Paata Ivanisvili
// Independent test of the numerical statements in Section 5 of constructor_A2.md (not a proof).
// Free q-colouring of T_d; every colour is revealed with probability t. Population dynamics for the message
//   m_v(a) = h_v(a) prod_w (1-m_w(a)) / Z     (posterior law of the colour of v given the data in its branch).
// By symmetry only messages whose true colour is 0 are stored; a child of true colour c gets a stored message after
// a uniformly random permutation of the colours with 0 -> c.
// Two starts: uniform messages (nothing known at distance n) and true colours (everything known at distance n).
// Growth factor: next to every message a random perturbation y with sum 0 is carried,
//   y_v = sum_w eps_w J_w y_w,  eps_w independent signs,  J_w = derivative of the message map in m_w.
// Since the signs are independent, E|y_v|^2 = (d-1) E|J_w y_w|^2 in the norm |y|^2 = sum y(a)^2/m(a). The factor is the
// ratio of these numbers in two consecutive generations, averaged (geometric mean) over the second half of the run.
// This is a method different from paths weighted by their influence.
// usage: planted_check d q N iterations seed t1 t2 ...
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
struct Rng { uint64_t s[4];
  static uint64_t sm(uint64_t &x){ uint64_t z=(x+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
  explicit Rng(uint64_t x){ for(auto &a:s) a=sm(x); }
  static uint64_t rot(uint64_t x,int k){ return (x<<k)|(x>>(64-k)); }
  uint64_t next(){ uint64_t r=rot(s[1]*5,7)*9,t=s[1]<<17; s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rot(s[3],45); return r; }
  double u(){ return (next()>>11)*0x1.0p-53; }
  uint32_t below(uint32_t n){ return (uint32_t)(((next()>>32)*(uint64_t)n)>>32); } };
int main(int c,char**v){
  int d=atoi(v[1]),q=atoi(v[2]),N=atoi(v[3]),T=atoi(v[4]); uint64_t seed=strtoull(v[5],0,10);
  for(int k=6;k<c;k++){ double t=atof(v[k]); double res[2],err[2],fac[2];
    for(int start=0;start<2;start++){
      Rng g(seed*1000003ULL+17*k+start); std::vector<double> m(N*q),y(N*q),m2(N*q),y2(N*q);
      for(int i=0;i<N;i++){ double s=0; for(int a=0;a<q;a++){ m[i*q+a]= start? (a==0) : 1.0/q; y[i*q+a]=g.u()-0.5; s+=y[i*q+a]; } for(int a=0;a<q;a++) y[i*q+a]-=s/q; }
      double lf=0; int nf=0; std::vector<double> tail;
      std::vector<int> perm(q); std::vector<double> P(q),cm((d-1)*q),cy((d-1)*q);
      for(int it=0;it<T;it++){ double e0=0,e1=0;
        for(int i=0;i<N;i++) for(int a=0;a<q;a++) if(m[i*q+a]>0) e0+=y[i*q+a]*y[i*q+a]/m[i*q+a];
        for(int i=0;i<N;i++){
          if(g.u()<t){ for(int a=0;a<q;a++){ m2[i*q+a]=(a==0); y2[i*q+a]=0; } continue; }
          for(int a=0;a<q;a++) P[a]=1;
          for(int w=0;w<d-1;w++){ int j=g.below(N), col=1+g.below(q-1);
            for(int a=0;a<q;a++) perm[a]=a; std::swap(perm[0],perm[col]);          // perm[true]=col
            // random order of the images of 1..q-1
            for(int a=q-1;a>1;a--){ int b=1+g.below(a); std::swap(perm[a],perm[b]); }
            double sg=(g.next()>>63)?1:-1;
            for(int a=0;a<q;a++){ cm[w*q+perm[a]]=m[j*q+a]; cy[w*q+perm[a]]=sg*y[j*q+a]; }
            for(int a=0;a<q;a++) P[a]*=1-cm[w*q+a]; }
          double Z=0; for(int a=0;a<q;a++) Z+=P[a];
          for(int a=0;a<q;a++) m2[i*q+a]=P[a]/Z;
          // derivative: d m(a) = m(a) ( L(a) - sum_b m(b) L(b) ), L(a) = -sum_w y_w(a)/(1-m_w(a)); colours with m(a)=0 stay 0
          double av=0; std::vector<double>&L=P; for(int a=0;a<q;a++){ L[a]=0; if(m2[i*q+a]>0) for(int w=0;w<d-1;w++) L[a]-=cy[w*q+a]/(1-cm[w*q+a]); av+=m2[i*q+a]*L[a]; }
          for(int a=0;a<q;a++) y2[i*q+a]=m2[i*q+a]*(L[a]-av);
        }
        for(int i=0;i<N;i++) for(int a=0;a<q;a++) if(m2[i*q+a]>0) e1+=y2[i*q+a]*y2[i*q+a]/m2[i*q+a];
        if(e0>0&&e1>0&&it>=T/2){ lf+=std::log(e1/e0); nf++; }
        double sc= e1>0? 1/std::sqrt(e1/N):0; for(auto&x:y2) x*=sc;
        m.swap(m2); y.swap(y2);
        if(it>=T-T/4){ double s=0; for(int i=0;i<N;i++) s+=m[i*q]; tail.push_back(s/N); } }
      double s=0,s2=0; for(double x:tail){ s+=x; s2+=x*x; } s/=tail.size(); s2=s2/tail.size()-s*s;
      res[start]=s; err[start]=std::sqrt(std::max(0.0,s2)); fac[start]= nf? std::exp(lf/nf):0; }
    printf("d=%d q=%d t=%.3f: uniform start %.4f (fluct. %.4f), true start %.4f (%.4f); factor %.3f / %.3f\n",d,q,t,res[0],err[0],res[1],err[1],fac[0],fac[1]); fflush(stdout); }
}
