// Sanity check (not part of any proof): run the sequential rule of the report on a random
// d-regular multigraph with n vertices (configuration model).
//   - every vertex has an independent uniform time U_v;
//   - at time U_v, if v is uncoloured, it takes a uniformly random colour of its list;
//   - after that, every vertex whose list has exactly one colour is coloured at once.
// Printed: density of uncoloured vertices against the closed formula, mean/maximal cluster
// size, number of conflicts (they can only come from the cycles of the finite graph).
// usage: ./sim d k n seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
int d,k;
double gfun(double x,int m){ // P(at most k-2 distinct colours among m children)
  vector<double> p(k+1,0.0); p[0]=1;
  for(int i=0;i<m;i++){ vector<double> q(k+1,0.0);
    for(int r=0;r<=k;r++){ q[r]+=p[r]*x; q[r]+=p[r]*(1-x)*r/k; if(r<k) q[r+1]+=p[r]*(1-x)*(k-r)/k; }
    p=q; }
  double s=0; for(int r=0;r<=k-2;r++) s+=p[r]; return s;
}
int main(int c,char**v){
  d=atoi(v[1]); k=atoi(v[2]); int n=atoi(v[3]); unsigned seed=atoi(v[4]);
  mt19937_64 R(seed);
  vector<int> h((size_t)n*d); for(size_t i=0;i<h.size();i++) h[i]=i/d;
  shuffle(h.begin(),h.end(),R);
  vector<vector<int>> A(n);
  for(size_t i=0;i+1<h.size();i+=2){ A[h[i]].push_back(h[i+1]); A[h[i+1]].push_back(h[i]); }
  vector<int> col(n,-1), mask(n,0);
  int full=(1<<k)-1;
  vector<int> ord(n); for(int i=0;i<n;i++) ord[i]=i; shuffle(ord.begin(),ord.end(),R);
  long conflicts=0, bad=0; size_t maxc=0; double sumsq=0,sum=0; long un=n;
  int next=1; double wsum=0,wcnt=0; size_t wmax=0;
  printf("   t     uncoloured   formula     mean cluster  max cluster (in this tenth)\n");
  for(int i=0;i<n;i++){
    int s=ord[i];
    if(col[s]<0){
      vector<int> st; 
      int L=full&~mask[s]; int m=__builtin_popcount(L);
      if(m==0){conflicts++; col[s]=0; un--; }
      else {
      int r=R()%m; int cc=0; for(int q=0;q<k;q++) if(L>>q&1){ if(r==0){cc=q;break;} r--; }
      col[s]=cc; st.push_back(s); un--; }
      for(size_t a=0;a<st.size();a++){ int u=st[a];
        for(int w:A[u]) if(col[w]<0){
          mask[w]|=1<<col[u]; int Lw=full&~mask[w]; int mw=__builtin_popcount(Lw);
          if(mw==0){ conflicts++; }
          else if(mw==1){ col[w]=__builtin_ctz(Lw); un--; st.push_back(w);} } }
      wsum+=st.size(); wcnt++; wmax=max(wmax,st.size()); maxc=max(maxc,st.size());
    }
    if((long)(i+1)*20>=(long)next*n){ double t=next/20.0; 
      if(t<1){ // solve x=(1-t) g_{d-1}(x) by iteration from 1
        double x=1; for(int it=0;it<200000;it++) x=(1-t)*gfun(x,d-1);
        printf(" %.2f   %.6f   %.6f   %8.4f  %6zu\n",t,(double)un/n,(1-t)*gfun(x,d),wsum/max(1.0,wcnt),wmax);
      }
      wsum=wcnt=0; wmax=0; next++; }
  }
  for(int u=0;u<n;u++) for(int w:A[u]) if(col[u]==col[w]) bad++;
  printf("d=%d k=%d n=%d: monochromatic edges %ld of %ld, conflicts %ld, largest forced cluster %zu\n",d,k,n,bad/2,(long)n*d/2,conflicts,maxc);
}
