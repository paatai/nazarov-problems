// Curated by Paata Ivanisvili
// Evidence only for NOTE_A2.md, Lemma 1: box of side L in Z^3, sites open with probability p, dense random disjoint strands (paths in depth-first trees) and two half strands that end near the centre.
// Is there one more disjoint path between terminals? (Gallai's reduction to matchings; one augmenting-path search with blossoms.) Usage: note_A2_link_test L p trials seed
#include <bits/stdc++.h>
using namespace std; int L; mt19937 rg;
struct Blossom{ int n; vector<vector<int>> g; vector<int> mt,p,base,q; vector<char> used,bl;
 Blossom(int n):n(n),g(n),mt(n,-1),p(n),base(n),used(n),bl(n){}
 int lca(int a,int b){ vector<char> u(n,0); for(;;){ a=base[a];u[a]=1; if(mt[a]==-1)break; a=p[mt[a]]; } for(;;){ b=base[b]; if(u[b])return b; b=p[mt[b]]; } }
 void mark(int v,int b,int c){ while(base[v]!=b){ bl[base[v]]=bl[base[mt[v]]]=1; p[v]=c; c=mt[v]; v=p[mt[v]]; } }
 int find(int r){ fill(used.begin(),used.end(),0); fill(p.begin(),p.end(),-1); for(int i=0;i<n;i++)base[i]=i; used[r]=1; q.assign(1,r); for(size_t h=0;h<q.size();h++){ int v=q[h]; for(int to:g[v]){ if(base[v]==base[to]||mt[v]==to)continue; if(to==r||(mt[to]!=-1&&p[mt[to]]!=-1)){ int cb=lca(v,to); fill(bl.begin(),bl.end(),0); mark(v,cb,to); mark(to,cb,v); for(int i=0;i<n;i++) if(bl[base[i]]){ base[i]=cb; if(!used[i]){used[i]=1;q.push_back(i);} } } else if(p[to]==-1){ p[to]=v; if(mt[to]==-1) return to; used[mt[to]]=1; q.push_back(mt[to]); } } } return -1; } };
int main(int c,char**v){ L=atoi(v[1]); double pr=atof(v[2]); int tr=atoi(v[3]); rg.seed(atoi(v[4])); int N=L*L*L, ok=0,tot=0; double dens=0,ns=0;
 auto id=[&](int x,int y,int z){return (x*L+y)*L+z;}; auto bd=[&](int s){ int x=s/L/L,y=s/L%L,z=s%L; return min({x,y,z,L-1-x,L-1-y,L-1-z})==0; };
 for(int t=0;t<tr;t++){ vector<char> st(N); for(auto&s:st) s=(rg()%1000000)<pr*1e6; vector<char> occ(N,0); vector<vector<int>> P;
  auto nb=[&](int s){ vector<int> r; int x=s/L/L,y=s/L%L,z=s%L; if(x)r.push_back(s-L*L); if(x<L-1)r.push_back(s+L*L); if(y)r.push_back(s-L); if(y<L-1)r.push_back(s+L); if(z)r.push_back(s-1); if(z<L-1)r.push_back(s+1); return r; };
  auto dfs=[&](int s,bool skip)->bool{ vector<int> par(N,-2),stk{s}; par[s]=-1; vector<int> ends; vector<int> cur; // randomized depth-first tree
    function<void(int)> dummy; vector<pair<int,vector<int>>> S; auto sh=[&](int a){ auto r=nb(a); shuffle(r.begin(),r.end(),rg); return r; }; S.push_back({s,sh(s)});
    while(!S.empty()){ auto &b=S.back(); if(b.second.empty()){S.pop_back();continue;} int w=b.second.back(); b.second.pop_back(); int a=b.first; if(par[w]==-2&&st[w]&&!occ[w]){ par[w]=a; if(bd(w)) ends.push_back(w); else S.push_back({w,sh(w)}); } }
    if(ends.empty()) return false; int e=ends[rg()%ends.size()]; vector<int> pa; for(int a=e;a>=0;a=par[a]) pa.push_back(a); for(int a:pa) occ[a]=1; P.push_back(pa); return true; };
  int m=L/2; vector<int> C; for(int x=m-2;x<=m+1;x++)for(int y=m-2;y<=m+1;y++)for(int z=m-2;z<=m+1;z++) C.push_back(id(x,y,z)); shuffle(C.begin(),C.end(),rg); int h=0; for(int s:C) if(h<2&&st[s]&&!occ[s]) if(dfs(s,false)) h++; if(h<2) continue;
  vector<int> B; for(int s=0;s<N;s++) if(st[s]&&bd(s)) B.push_back(s); shuffle(B.begin(),B.end(),rg); for(int s:B) if(!occ[s]) dfs(s,true);
  vector<char> T(N,0); for(size_t i=0;i<P.size();i++){ T[P[i][0]]=1; if(i>=2) T[P[i].back()]=1; }
  Blossom G(2*N); for(int s=0;s<N;s++) if(st[s]){ if(!T[s]){ G.g[s].push_back(s+N); G.g[s+N].push_back(s);} for(int w:nb(s)) if(st[w]&&w>s) for(int i=0;i<2;i++)for(int j=0;j<2;j++){ if((i&&T[s])||(j&&T[w]))continue; int a=s+i*N,b=w+j*N; G.g[a].push_back(b); G.g[b].push_back(a);} }
  auto M=[&](int a,int b){G.mt[a]=b;G.mt[b]=a;}; for(size_t i=2;i<P.size();i++){ auto&q=P[i]; int k=q.size(); int prev=q[0]; for(int j=1;j<k-1;j++){ M(prev,q[j]); prev=q[j]+N; } M(prev,q[k-1]); } for(int s=0;s<N;s++) if(st[s]&&!T[s]&&G.mt[s]==-1) M(s,s+N);
  int sites=0,op=0; for(int s=0;s<N;s++){ sites+=occ[s]; op+=st[s]; } tot++; int r=P[0][0]; bool f=G.find(r)>=0; ok+=f; dens+=double(sites)/op; ns+=P.size(); }
 printf("L=%d p=%.2f trials=%d: two ends can be joined in %d; mean number of strands %.0f, mean share of open sites on strands %.2f\n",L,pr,tot,ok,ns/tot,dens/tot); }
