// Curated by Paata Ivanisvili
// Own simulation of the first phase on a random d-regular graph (configuration model, loops and double edges are ignored).
// Compares, for every type kappa of directed edges (u,v) of F, the empirical law of the types of the edges (v,w), w!=u, w in F,
// with Phi_kappa(y): prints mean of prod y_{lambda(w)} for three fixed vectors y, and the frequencies of the pairs of types.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
int main(int c,char**a){ int d=atoi(a[1]); long N=atol(a[2]); unsigned seed=atoi(a[3]); int J=c-4; vector<double> th(J+1); for(int n=1;n<=J;n++) th[n]=atof(a[3+n]);
 mt19937_64 g(seed); uniform_real_distribution<double> U(0,1); vector<int> st(N*d); for(long i=0;i<N*d;i++) st[i]=i/d; shuffle(st.begin(),st.end(),g);
 vector<int> adj(N*d,-1),deg(N,0); for(long i=0;i+1<N*d;i+=2){int u=st[i],v=st[i+1]; adj[(long)u*d+deg[u]++]=v; adj[(long)v*d+deg[v]++]=u;}
 vector<char> avail(N,1),how(N,0),act(N); vector<int> ell(N,J+1); // how: 0 available at the end, 1 joined, 2 blocked, 3 removed
 for(int n=1;n<=J;n++){ fill(act.begin(),act.end(),0); for(long v=0;v<N;v++) if(avail[v]){int i=0; for(int k=0;k<d;k++) i+=avail[adj[v*d+k]]; double p=min(1.0,max(0.0,th[n]-i)); if(U(g)<p) act[v]=1;}
  vector<int> J1; for(long v=0;v<N;v++) if(act[v]){bool ok=true; for(int k=0;k<d;k++) if(act[adj[v*d+k]]) ok=false; if(ok) J1.push_back(v); how[v]=ok?1:2; ell[v]=n;}
  for(int v:J1) for(int k=0;k<d;k++){int w=adj[(long)v*d+k]; if(avail[w]&&!act[w]&&how[w]==0){how[w]=3; ell[w]=n;}}
  for(long v=0;v<N;v++) if(avail[v]&&ell[v]==n) avail[v]=0; }
 long inI=0; for(long v=0;v<N;v++) inI+=how[v]==1; printf("density %.6f\n",(double)inI/N);
 int T=4*J+1; auto type=[&](int u,int v){int n=min(ell[u],ell[v]); if(n==J+1) return 4*J; if(ell[v]==n){ if(how[v]==3) return 4*(n-1); if(ell[u]==n&&how[u]==2) return 4*(n-1)+2; return 4*(n-1)+1;} return 4*(n-1)+3;};
 vector<vector<double>> y(3,vector<double>(T)); mt19937 h(12345); for(auto&z:y) for(double&x:z) x=(h()%1000)/1000.0; vector<double> cnt(T,0); vector<vector<double>> S(3,vector<double>(T,0));
 vector<double> pr(T,0);
 for(long u=0;u<N;u++) if(how[u]!=1) for(int k=0;k<d;k++){int v=adj[u*d+k]; if(how[v]==1||v==u) continue; int ka=type(u,v); cnt[ka]++; bool skipped=false; double q[3]={1,1,1};
   for(int l=0;l<d;l++){int w=adj[(long)v*d+l]; if(w==(int)u&&!skipped){skipped=true;continue;} if(how[w]==1) continue; int la=type(v,w); for(int r=0;r<3;r++) q[r]*=y[r][la];} for(int r=0;r<3;r++) S[r][ka]+=q[r];}
 for(int k=0;k<T;k++){ printf("%d %.0f %.8f",k,cnt[k],cnt[k]/((double)N*d)); for(int r=0;r<3;r++) printf(" %.6f",cnt[k]?S[r][k]/cnt[k]:0.0); puts("");}
 FILE*f=fopen("y.txt","w"); for(auto&z:y){for(double x:z) fprintf(f,"%.3f ",x); fprintf(f,"\n");} fclose(f);
}
