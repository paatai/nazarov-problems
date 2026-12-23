// Curated by Paata Ivanisvili
// Sanity check (not part of the proof): direct simulation of the two-phase rule on a random d-regular multigraph.
//   usage: simulate_rule n d q seed J c_1 ... c_J      (c_n in thousandths)
// Output: density of I, frequencies of the classes of directed edges of F, fraction of uncoloured vertices of F at some times.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
int main(int c,char**v){ int n=atoi(v[1]),d=atoi(v[2]),q=atoi(v[3]),seed=atoi(v[4]),J=atoi(v[5]); vector<double> th(J+1); for(int r=1;r<=J;r++) th[r]=atof(v[5+r])/1000; mt19937_64 R(seed); uniform_real_distribution<double> U(0,1);
  vector<int> h((size_t)n*d); for(size_t i=0;i<h.size();i++)h[i]=i/d; shuffle(h.begin(),h.end(),R); vector<vector<int>> g(n); for(size_t i=0;i<h.size();i+=2){ g[h[i]].push_back(h[i+1]); g[h[i+1]].push_back(h[i]); }
  vector<int> rem(n,0),inI(n,0),acr(n,0); // rem: round in which v left the set of available vertices (0: still available); acr: round of activation
  vector<char> act(n); for(int r=1;r<=J;r++){ vector<int> A; for(int x=0;x<n;x++){ act[x]=0; if(!rem[x]){ int k=0; for(int w:g[x]) k+=!rem[w]; if(U(R)<th[r]-k){ act[x]=1; A.push_back(x);} } } vector<int> jn; for(int x:A){ bool ok=true; for(int w:g[x]) if(act[w]) ok=false; if(ok) jn.push_back(x);} for(int x:A){ rem[x]=r; acr[x]=r; } for(int x:jn) inI[x]=1; for(int x:jn) for(int w:g[x]) if(!rem[w]) rem[w]=r; }
  for(int x=0;x<n;x++) if(!rem[x]) rem[x]=J+1;
  long I=0; for(int x=0;x<n;x++) I+=inI[x]; printf("density of I %.5f\n",I/(double)n); vector<vector<long>> K(J+2,vector<long>(4,0)); for(int u=0;u<n;u++) if(!inI[u]) for(int w:g[u]) if(!inI[w]){ int m=min(rem[u],rem[w]); if(m==J+1) K[m][0]++; else if(rem[w]>m) K[m][3]++; else if(acr[w]!=m) K[m][0]++; else if(acr[u]!=m) K[m][1]++; else K[m][2]++; }
  printf("frequencies of the classes (per directed edge):\n"); for(int r=1;r<=J;r++) printf("  round %d: a %.5f b %.5f c %.5f d %.5f\n",r,K[r][0]/((double)n*d),K[r][1]/((double)n*d),K[r][2]/((double)n*d),K[r][3]/((double)n*d)); printf("  left over: %.5f\n",K[J+1][0]/((double)n*d));
  vector<double> clk(n,2),tm(n,2); vector<int> ord,L(n,(1<<q)-1),col(n,0); for(int x=0;x<n;x++) if(!inI[x]){ int D=0; for(int w:g[x]) D+=!inI[w]; clk[x]=1-pow(U(R),1.0/max(1,3*D-2)); ord.push_back(x);} sort(ord.begin(),ord.end(),[&](int a,int b){return clk[a]<clk[b];}); long bad=0; size_t big=0;
  for(int x0:ord){ if(col[x0]) continue; vector<int> S={x0}; size_t sz=0; while(!S.empty()){ int y=S.back();S.pop_back(); if(col[y])continue; if(!L[y]){bad++;col[y]=-1;tm[y]=clk[x0];continue;} vector<int> o; for(int a=0;a<q;a++) if(L[y]>>a&1) o.push_back(a); int a=o[R()%o.size()]; col[y]=a+1; tm[y]=clk[x0]; sz++; for(int w:g[y]) if(!inI[w]&&!col[w]){ int old=__builtin_popcount(L[w]); L[w]&=~(1<<a); if(old>=2&&__builtin_popcount(L[w])<=1) S.push_back(w);} } big=max(big,sz); }
  printf("vertices without admissible colour: %ld of %d; largest chain %zu\nuncoloured at time t (fraction of all vertices):",bad,n,big); for(double t:{0.0,0.01,0.03,0.06,0.1,0.2,0.4}){ long k=0; for(int x=0;x<n;x++) if(!inI[x]&&tm[x]>t) k++; printf("  %.2f:%.5f",t,k/(double)n);} puts(""); }
