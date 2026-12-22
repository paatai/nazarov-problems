// Curated by Paata Ivanisvili
// Sanity check (not part of the proof) for the parameters of Proposition 3: in every round the threshold is computed from the
// measured law of the numbers of available neighbours, because on a finite graph fixed thresholds amplify the fluctuations.
//   usage: simulate_adaptive n d q J alpha seed     (alpha=1/J: proportion of activated available neighbours per round)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std; typedef vector<double> V;
int main(int c,char**v){ int n=atoi(v[1]),d=atoi(v[2]),q=atoi(v[3]),J=atoi(v[4]); double alpha=atof(v[5]); int seed=atoi(v[6]); mt19937_64 R(seed); uniform_real_distribution<double> U(0,1);
  vector<int> h(n*d); for(int i=0;i<n*d;i++)h[i]=i/d; shuffle(h.begin(),h.end(),R); vector<vector<int>> g(n); for(int i=0;i<n*d;i+=2) if(h[i]!=h[i+1]){ g[h[i]].push_back(h[i+1]); g[h[i+1]].push_back(h[i]); }
  vector<int> st(n,0); vector<char> act(n,0); for(int r=1;r<=J;r++){ V m(d+1,0); double tot=0; vector<int> A; for(int x=0;x<n;x++) if(!st[x]){int k=0; for(int w:g[x]) if(!st[w])k++; m[k]+=k; tot+=k; act[x]=k; A.push_back(x);} V pi(d+1,0); double rem=alpha; pi[0]=1; for(int i=1;i<=d;i++){ double pe=tot>0?m[i]/tot:0; if(pe<=rem){pi[i]=1;rem-=pe;} else {pi[i]=rem/pe;rem=0;} }
    // exact number of activations of the threshold class: choose a random subset of the right size to reduce fluctuations
    for(int i=0;i<=d;i++) if(pi[i]>0&&pi[i]<1){ vector<int> C; for(int x:A) if(act[x]==i) C.push_back(x); shuffle(C.begin(),C.end(),R); size_t k=(size_t)(pi[i]*C.size()+0.5); for(size_t t=0;t<C.size();t++) act[C[t]]= t<k?100:101; }
    vector<int> jn,ac; for(int x:A){ int k=act[x]; bool a= k==100|| (k<=d&&pi[k]>=1); act[x]=a?120:0; } for(int x:A) if(act[x]==120){ ac.push_back(x); bool ok=true; for(int w:g[x]) if(!st[w]&&act[w]==120) ok=false; if(ok) jn.push_back(x);} for(int x:ac) st[x]=2; for(int x:jn){ st[x]=1; for(int w:g[x]) if(!st[w]) st[w]=2; } }
  long I=0,L=0; for(int x=0;x<n;x++){I+=st[x]==1;L+=st[x]==0;} 
  vector<int> D(n,0); vector<double> clk(n,2); vector<int> ord; for(int x=0;x<n;x++) if(st[x]!=1){ for(int w:g[x]) if(st[w]!=1)D[x]++; double e=max(1,3*D[x]-2); clk[x]=1-pow(U(R),1/e); ord.push_back(x);} sort(ord.begin(),ord.end(),[&](int a,int b){return clk[a]<clk[b];});
  vector<int> Ls(n,(1<<q)-1),col(n,0); vector<double> tm(n,2); int bad=0,big=0; double tb=0; for(int x0:ord){ if(col[x0])continue; double t=clk[x0]; vector<int> S={x0}; int sz=0; while(!S.empty()){ int y=S.back();S.pop_back(); if(col[y])continue; if(!Ls[y]){bad++;col[y]=-1;tm[y]=t;continue;} vector<int> o; for(int a=0;a<q;a++) if(Ls[y]>>a&1)o.push_back(a); int a=o[R()%o.size()]; col[y]=a+1; tm[y]=t; sz++; for(int w:g[y]) if(st[w]!=1&&!col[w]){ int old=__builtin_popcount(Ls[w]); Ls[w]&=~(1<<a); if(__builtin_popcount(Ls[w])<=1&&old>=2) S.push_back(w);} } if(sz>big){big=sz;tb=t;} }
  printf("sim n=%d d=%d q=%d J=%d: density I %.5f leftover %.5f conflicts %d largest cascade %d at t=%.4f\n uncoloured F-vertices at t:",n,d,q,J,I/(double)n,L/(double)n,bad,big,tb); for(double t:{0.0,0.005,0.01,0.015,0.02,0.03,0.05,0.1}){ long k=0; for(int x=0;x<n;x++) if(st[x]!=1&&tm[x]>t)k++; printf(" %.3f:%.5f",t,k/(double)n);} puts(""); }
