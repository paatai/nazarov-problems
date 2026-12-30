// Curated by Paata Ivanisvili
// Hostile audit of Theorem F2 (N027): independent lower bounds of g = U(.,Q), d = 1, multipliers +-1, in 80-bit arithmetic.
// Every stored value is a lower bound: an admissible operation applied to lower bounds, minus EPS = 2e-16. (Numbers < 64, fewer than 16 operations,
// unit roundoff 5.5e-20: rounding error < 16*64*5.5e-20 = 6e-17.) Operations: concavity on rows, symmetry, X_q >= X_q' - (Q-1)(q'-q),
// X_q(b,b) >= q(Q-1), X_q >= -|x|, and the jump X_q''(z) >= (X_q(z+)+X_q(z-))/2 for q''<q if X_q(z+) >= qQ.
// The jump target z+ is taken strictly inside {X_q >= qQ+1e-15} (so no error analysis of the level is needed).
// usage: low2 Q K grid.txt points.txt out.txt   (points: pairs of grid indices i j)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
typedef long double L; typedef std::vector<L> V; static const L EPS=2e-16L;
static int n; static V x;
static int cell(L t){ int k=int(std::upper_bound(x.begin(),x.end(),t)-x.begin())-1; return std::max(0,std::min(k,n-2)); }
static L row(const L*y,L t){ int k=cell(t); L w=(t-x[k])/(x[k+1]-x[k]); return (1-w)*y[k]+w*y[k+1]-EPS; }
static bool majorant(L*y,std::vector<int>&h){ h.clear(); for(int k=0;k<n;k++){ while(h.size()>1){ int p=h[h.size()-2],r=h.back(); if((y[r]-y[p])*(x[k]-x[r])<=(y[k]-y[r])*(x[r]-x[p])) h.pop_back(); else break; } h.push_back(k); }
  bool ch=false; for(size_t m=0;m+1<h.size();m++){ int p=h[m],r=h[m+1]; for(int k=p+1;k<r;k++){ L w=(x[k]-x[p])/(x[r]-x[p]),v=(1-w)*y[p]+w*y[r]-EPS; if(v>y[k]+1e-14L){ y[k]=v; ch=true; } } } return ch; }
int main(int c,char**a){ L Q=strtod(a[1],0); int K=atoi(a[2]); FILE*f=fopen(a[3],"r"); double t; while(fscanf(f,"%lf",&t)==1) x.push_back(t); fclose(f); n=x.size(); size_t nn=size_t(n)*n;
  V X(nn),S(nn,-1e30L); std::vector<int> h; auto lev=[&](int k){ L u=1-(L)k/K; return k>=K?0.0L:(L)ldexp(rint(ldexp((double)(u*u),30)),-30); }; long sweeps=0;
  for(int k=0;k<=K;k++){ L q=lev(k),dq=k?lev(k-1)-q:0; V Z(nn);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){ L v,A=std::min(x[i],x[j]),B=std::max(x[i],x[j]); if(A==0) v=Q-B/2-EPS; else { v=-(B-A)/2-EPS; if(i==j) v=std::max(v,q*(Q-1)-EPS); if(k) v=std::max(v,X[i*(size_t)n+j]-(Q-1)*dq-EPS); v=std::max(v,std::max(S[i*(size_t)n+j],S[j*(size_t)n+i])); } Z[i*(size_t)n+j]=v; }
    for(bool any=true;any;){ any=false; for(int i=0;i<n;i++) any|=majorant(&Z[i*(size_t)n],h); for(int i=0;i<n;i++)for(int j=0;j<i;j++){ L m=std::max(Z[i*(size_t)n+j],Z[j*(size_t)n+i]); Z[i*(size_t)n+j]=Z[j*(size_t)n+i]=m; } sweeps++; }
    X.swap(Z); if(k==K) break; L T=q*Q+1e-15L;
    for(int i=1;i<n;i++){ const L*y=&X[i*(size_t)n]; int m=int(std::max_element(y,y+n)-y); if(y[m]<T) continue;
      for(int dir=-1;dir<=1;dir+=2){ int r=m; while(r+dir>=0&&r+dir<n&&y[r+dir]>=T) r+=dir; if(r+dir<0||r+dir>=n) continue; int s=r+dir; L w=(y[r]-T)/(y[r]-y[s]); w=w*(1-1e-17L)-1e-18L; if(w<0) w=0; L bp=x[r]+w*(x[s]-x[r]); L vp=row(y,bp); if(vp<q*Q){ bp=x[r]; vp=y[r]; }
        for(int j=s;j>=0&&j<n;j+=dir){ L bm=2*x[j]-bp; if(bm<0||bm>=x[n-1]) break; L v=(vp+row(y,bm))/2-EPS; L&o=S[i*(size_t)n+j]; if(v>o) o=v; } } } }
  f=fopen(a[4],"r"); FILE*o=fopen(a[5],"w"); int i,j; while(fscanf(f,"%d %d",&i,&j)==2) fprintf(o,"%d %d %.25Lg %.17Lg\n",i,j,X[i*(size_t)n+j]-EPS,std::max(S[i*(size_t)n+j],S[j*(size_t)n+i])); fclose(o); int z=0; while(z<n&&X[z*(size_t)n+z]>1e-9L) z++; printf("n %d K %d sweeps %ld last positive diagonal point %.5f\n",n,K,sweeps,(double)x[z-1]); return 0; }
