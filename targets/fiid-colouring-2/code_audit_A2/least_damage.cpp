// Curated by Paata Ivanisvili
// Exploration (simulation, not a proof): greedy colouring with forced colours where the colour of a chosen vertex is the one that
// does the least damage to the lists of its uncoloured neighbours. Random d-regular multigraph, configuration model.
// Phase 1 (if c1=1): one colour class = independent set by the rule "smallest number i of available neighbours first"; among M1 random
//   candidates with this i the one with the largest sum of the numbers of available neighbours of its neighbours is taken.
// Phase 2: q colours. After every step all vertices with one free colour are coloured (queue). The next vertex is chosen among the
//   vertices with the smallest number L of free colours and, among these, the largest number u of uncoloured neighbours; M2 random
//   candidates of this type are compared, the one with the smallest damage is taken. The damage of a free colour a at x is the sum
//   of lam^(L_y-2) over the uncoloured neighbours y of x at which a is free; ties are broken at random.
//   If the vertex has more than Lmax free colours, it takes a uniformly random free colour (Lmax=0: always random; default: q).
// Output: conflicts (vertices without free colour), longest chain of forced colourings. At the end the colouring is checked edge by
//   edge ("bad edges": both ends coloured with the same colour, loops excluded; must be 0).
//   A rule that works on the tree has O(1) conflicts and chains that grow slowly with N.
// The order of the types can be changed: with alpha>0 the vertex with the smallest value of alpha*L-u is taken (alpha=0: L first, then u).
// One colour can be preferred: beta is subtracted from the damage of the first colour (beta=0: all colours alike).
// usage: least_damage d q c1 N seed M1 M2 lam [Lmax [alpha [beta]]]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <numeric>
using namespace std;
int main(int c,char**v){ int d=atoi(v[1]),q=atoi(v[2]),c1=atoi(v[3]),N=atoi(v[4]); mt19937_64 g(atoi(v[5])); int M1=atoi(v[6]),M2=atoi(v[7]); double lam=atof(v[8]); int Lmax= c>9? atoi(v[9]):q; double alpha= c>10? atof(v[10]):0, beta= c>11? atof(v[11]):0;
  vector<double> W(q+2,1.0); for(int L=3;L<=q;L++) W[L]=pow(lam,L-2);
  vector<int> pt((size_t)N*d),nb((size_t)N*d); iota(pt.begin(),pt.end(),0); shuffle(pt.begin(),pt.end(),g);
  for(size_t i=0;i+1<pt.size();i+=2){ nb[pt[i]]=pt[i+1]/d; nb[pt[i+1]]=pt[i]/d; }
  vector<char> in(N,0); long I=0;
  if(c1){ vector<char> av(N,1); vector<int> deg(N,d); vector<vector<int>> B(d+1); for(int i=0;i<N;i++) B[d].push_back(i);
    auto kill=[&](int x){ if(!av[x]) return; av[x]=0; for(int i=0;i<d;i++){ int y=nb[(size_t)x*d+i]; if(av[y]){ deg[y]--; B[deg[y]].push_back(y); } } };
    for(;;){ int best=-1,bs=-1; for(int k=0;k<=d&&best<0;k++){ vector<int> cand; while(!B[k].empty()&&(int)cand.size()<M1){ size_t j=g()%B[k].size(); swap(B[k][j],B[k].back()); int y=B[k].back(); B[k].pop_back(); if(av[y]&&deg[y]==k) cand.push_back(y); }
        for(int y:cand){ int s=0; for(int i=0;i<d;i++){ int z=nb[(size_t)y*d+i]; if(av[z]) s+=deg[z]; } if(s>bs){bs=s;best=y;} }
        for(int y:cand) if(y!=best) B[k].push_back(y); }
      if(best<0) break;
      int x=best; bool loop=false; for(int i=0;i<d;i++) loop|=nb[(size_t)x*d+i]==x; in[x]=!loop; I+=!loop; for(int i=0;i<d;i++) kill(nb[(size_t)x*d+i]); kill(x); } }
  vector<int> u(N,0),seen(N,0); vector<char> col(N,0); double sd=0; for(int i=0;i<N;i++) if(!in[i]){ for(int j=0;j<d;j++) u[i]+=!in[nb[(size_t)i*d+j]]; sd+=u[i]; }
  auto L=[&](int y){ return q-__builtin_popcount(seen[y]); }; auto key=[&](int y){ return alpha>0? (int)lround(4*(alpha*L(y)-u[y]+d)) : L(y)*(d+1)+d-u[y]; };
  vector<vector<int>> P(max((q+1)*(d+1),(int)(4*(alpha*q+d))+5));
  for(int i=0;i<N;i++) if(!in[i]) P[key(i)].push_back(i);
  auto damage=[&](int x,int&mask){ double best=1e18; mask=0; for(int a=0;a<q;a++) if(!(seen[x]>>a&1)){ double s= a==0? -beta:0; for(int j=0;j<d;j++){ int y=nb[(size_t)x*d+j]; if(!in[y]&&!col[y]&&y!=x&&!(seen[y]>>a&1)) s+=W[L(y)]; } if(s<best-1e-12){best=s;mask=0;} if(s<best+1e-12) mask|=1<<a; } return best; };
  long bad=0; int chain=0; double firstbad=-1; long done=0; vector<int> Q; vector<double> big;
  for(;;){ int s=-1; double bs=1e18; for(size_t k=0;k<P.size()&&s<0;k++){ vector<int> cand; while(!P[k].empty()&&(int)cand.size()<M2){ size_t j=g()%P[k].size(); swap(P[k][j],P[k].back()); int y=P[k].back(); P[k].pop_back(); if(!col[y]&&key(y)==(int)k) cand.push_back(y); }
      for(int y:cand){ int m; double z= M2>1?damage(y,m):0; if(z<bs){bs=z;s=y;} } for(int y:cand) if(y!=s) P[k].push_back(y); }
    if(s<0) break;
    Q.assign(1,s); size_t h=0;
    while(h<Q.size()){ int x=Q[h++]; if(col[x]) continue; int fr=((1<<q)-1)&~seen[x]; done++; if(!fr){ col[x]=100; bad++; if(firstbad<0) firstbad=done/(double)(N-I); continue; }
      if((fr&(fr-1))&&__builtin_popcount(fr)<=Lmax) damage(x,fr); int m=__builtin_popcount(fr),r=g()%m; while(r--) fr&=fr-1; int b=__builtin_ctz(fr); col[x]=b+1;
      for(int j=0;j<d;j++){ int y=nb[(size_t)x*d+j]; if(in[y]||col[y]||y==x) continue; seen[y]|=1<<b; u[y]--; P[key(y)].push_back(y); if(L(y)<=1) Q.push_back(y); } }
    chain=max(chain,(int)Q.size()); }
  long be=0,un=0; for(int x=0;x<N;x++){ int cx= in[x]?50:col[x]; if(!cx) un++; for(int j=0;j<d;j++){ int y=nb[(size_t)x*d+j]; if(y!=x&&cx!=100&&(in[y]?50:col[y])==cx) be++; } }
  printf("d=%d q=%d%s N=%d M1=%d M2=%d lam=%.2f Lmax=%d alpha=%.2f beta=%.1f: density of class 1 %.4f, average degree of the rest %.3f; conflicts %ld (%.1e), first at %.3f; longest chain %d; bad edges %ld, uncoloured %ld\n",d,q,c1?"+1":"",N,M1,M2,lam,Lmax,alpha,beta,I/(double)N,sd/(N-I),bad,bad/(double)N,firstbad,chain,be/2,un); }
