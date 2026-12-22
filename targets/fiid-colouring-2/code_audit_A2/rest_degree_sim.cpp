// Curated by Paata Ivanisvili
// Simulation for the statement "the greedy rule with forced colours breaks down when the average degree of the rest is
// above about 4.1 (three colours) and about 7 (four colours)" (Section 3 of constructor_A2.md). Not a proof.
// Random d-regular multigraph (configuration model). Phase 1: independent set I by a sequential greedy rule; with
// probability rho the next vertex is a uniformly random available vertex, otherwise a random available vertex with the smallest
// number of available neighbours. So rho moves the density of I. Phase 2: the rest F is coloured with q colours; vertices in the
// order of times U with P(U>t)=(1-t)^max(1,3D-2), D = degree in F; a vertex with one free colour is coloured at once.
// Output: density of I, average degree in F, vertices without free colour ("conflicts") for two sizes N, longest forced chain.
// rho<0: no phase 1 and uniform times (the one-phase rule, first row of the table in Section 4).
// If q is written as "3b", the second phase uses priorities in place of times: the next vertex is a random one among the vertices
// with the smallest number of free colours and, among these, with the largest number of uncoloured neighbours; it takes the free
// colour that is free at the smallest number of its uncoloured neighbours ("least damage").
// usage: rest_degree_sim d q N seed rho1 rho2 ...
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <numeric>
using namespace std;
int main(int c,char**v){ int d=atoi(v[1]),q=atoi(v[2]); bool prio=v[2][1]=='b'; int N=atoi(v[3]); mt19937_64 g(atoi(v[4])); uniform_real_distribution<double> U(0,1);
  for(int z=5;z<c;z++){ double rho=atof(v[z]);
    vector<int> pt((size_t)N*d),nb((size_t)N*d); iota(pt.begin(),pt.end(),0); shuffle(pt.begin(),pt.end(),g);
    for(size_t i=0;i+1<pt.size();i+=2){ nb[pt[i]]=pt[i+1]/d; nb[pt[i+1]]=pt[i]/d; }
    // phase 1: buckets by current degree, lazy
    vector<char> av(N,1),in(N,0); vector<int> deg(N,d); vector<vector<int>> B(d+1); for(int i=0;i<N;i++) B[d].push_back(i); shuffle(B[d].begin(),B[d].end(),g);
    vector<int> order(N); iota(order.begin(),order.end(),0); shuffle(order.begin(),order.end(),g); size_t op=0;
    auto kill=[&](int x){ if(!av[x]) return; av[x]=0; for(int i=0;i<d;i++){ int y=nb[(size_t)x*d+i]; if(av[y]){ deg[y]--; B[deg[y]].push_back(y); } } };
    while(rho>=0){ int x=-1; if(U(g)<rho){ while(op<order.size()&&!av[order[op]]) op++; if(op<order.size()) x=order[op]; }
      else { for(int k=0;k<=d&&x<0;k++) while(!B[k].empty()){ size_t j=g()%B[k].size(); swap(B[k][j],B[k].back()); int y=B[k].back(); B[k].pop_back(); if(av[y]&&deg[y]==k){ x=y; break; } } }
      if(x<0){ while(op<order.size()&&!av[order[op]]) op++; if(op>=order.size()) break; x=order[op]; }
      bool loop=false; for(int i=0;i<d;i++) loop|=nb[(size_t)x*d+i]==x; in[x]=!loop; for(int i=0;i<d;i++) kill(nb[(size_t)x*d+i]); kill(x); }
    long I=0; for(int i=0;i<N;i++) I+=in[i];
    // phase 2
    vector<int> D(N,0); double sd=0; for(int i=0;i<N;i++) if(!in[i]){ for(int j=0;j<d;j++) D[i]+=!in[nb[(size_t)i*d+j]]; sd+=D[i]; }
    vector<pair<double,int>> t; for(int i=0;i<N;i++) if(!in[i]) t.push_back({1-pow(U(g),1.0/(rho<0?1:max(1,3*D[i]-2))),i}); sort(t.begin(),t.end());
    vector<int> col(N,0),seen(N,0); long bad=0; int chain=0; vector<int> Q;
    // priorities: buckets by (free colours, uncoloured neighbours), lazy
    vector<int> ud(D); vector<vector<int>> P((q+1)*(d+1)); auto key=[&](int y){ return (q-__builtin_popcount(seen[y]))*(d+1)+d-ud[y]; };
    if(prio) for(auto&e:t) P[key(e.second)].push_back(e.second);
    size_t tp=0; for(;;){ int s=-1;
      if(prio){ for(size_t k=0;k<P.size()&&s<0;k++) while(!P[k].empty()){ size_t j=g()%P[k].size(); swap(P[k][j],P[k].back()); int y=P[k].back(); P[k].pop_back(); if(!col[y]&&key(y)==(int)k){ s=y; break; } } }
      else if(tp<t.size()) s=t[tp++].second;
      if(s<0) break; if(col[s]) continue; Q.assign(1,s); size_t h=0;
      while(h<Q.size()){ int x=Q[h++]; if(col[x]) continue; int fr=((1<<q)-1)&~seen[x]; if(!fr){ col[x]=-1; bad++; continue; }
        if(prio&&__builtin_popcount(fr)>1){ int best=1e9,bm=0; for(int a=0;a<q;a++) if(fr>>a&1){ int dam=0; for(int j=0;j<d;j++){ int y=nb[(size_t)x*d+j]; if(!in[y]&&!col[y]&&y!=x&&!(seen[y]>>a&1)) dam++; } if(dam<best){best=dam;bm=0;} if(dam==best) bm|=1<<a; } fr=bm; }
        int m=__builtin_popcount(fr),r=g()%m; while(r--) fr&=fr-1; int b=__builtin_ctz(fr); col[x]=b+1;
        for(int j=0;j<d;j++){ int y=nb[(size_t)x*d+j]; if(in[y]||col[y]||y==x) continue; seen[y]|=1<<b; ud[y]--; if(prio) P[key(y)].push_back(y); if(__builtin_popcount(seen[y])>=q-1) Q.push_back(y); } }
      chain=max(chain,(int)Q.size()); }
    printf("%sd=%d q=%d N=%d rho=%.2f: density %.4f, average degree of the rest %.3f, conflicts %ld (%.2e of N), longest forced chain %d\n",prio?"priorities: ":"",d,q,N,rho,I/(double)N,sd/(N-I),bad,bad/(double)N,chain); fflush(stdout); } }
