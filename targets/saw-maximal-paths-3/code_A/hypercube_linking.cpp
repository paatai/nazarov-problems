// Curated by Paata Ivanisvili
// Side computation for SKETCH.md, idea 1 (not used in the report). Usage: hypercube_linking n maxO
// Linking property of hypercubes: for P (even), O obstacles, every perfect matching MU of K(P): is there a system of disjoint paths in Q_n - O
// linking P in pairs (M) with M u MU one cycle?
#include <bits/stdc++.h>
using namespace std;
int n,N; vector<int> st; // 0 free 1 port 2 obstacle
vector<vector<int>> nb;
typedef array<signed char,16> Pr;
set<Pr> Ms; 
void rec(vector<int>&used, Pr &pr);
void ext(int start,int cur,vector<int>&used,Pr&pr){
  for(int w:nb[cur]) if(!used[w]){
    if(st[w]==1){ used[w]=1; pr[start]=w; pr[w]=start; rec(used,pr); used[w]=0; pr[start]=pr[w]=-1; }
    else if(st[w]==0){ used[w]=1; ext(start,w,used,pr); used[w]=0; }
  }
}
void rec(vector<int>&used, Pr &pr){
  int v=-1; for(int i=0;i<N;i++) if(st[i]==1&&!used[i]){v=i;break;}
  if(v<0){ Ms.insert(pr); return; }
  used[v]=1; ext(v,v,used,pr); used[v]=0;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); int maxO=atoi(argv[2]); N=1<<n; nb.assign(N,{}); for(int v=0;v<N;v++) for(int i=0;i<n;i++) nb[v].push_back(v^(1<<i));
  // symmetry group
  vector<vector<int>> aut; vector<int> pm(n); iota(pm.begin(),pm.end(),0);
  do{ for(int x=0;x<N;x++){ vector<int> g(N); for(int v=0;v<N;v++){ int w=0; for(int i=0;i<n;i++) if(v>>i&1) w|=1<<pm[i]; g[v]=w^x; } aut.push_back(g);} }while(next_permutation(pm.begin(),pm.end()));
  set<pair<int,int>> seen; long long total=0,bad=0; 
  for(int P=1;P<(1<<N);P++){ int k=__builtin_popcount(P); if(k&1) continue;
    int R=((1<<N)-1)^P; 
    // obstacle subsets of R with size<=maxO
    vector<int> Os; for(int O=R;;O=(O-1)&R){ if(__builtin_popcount(O)<=maxO) Os.push_back(O); if(!O) break; }
    for(int O:Os){
      pair<int,int> key(P,O); bool canon=true;
      for(auto&g:aut){ int p=0,o=0; for(int v=0;v<N;v++){ if(P>>v&1)p|=1<<g[v]; if(O>>v&1)o|=1<<g[v]; } if(make_pair(p,o)<key){canon=false;break;} }
      if(!canon) continue;
      st.assign(N,0); for(int v=0;v<N;v++){ if(P>>v&1) st[v]=1; if(O>>v&1) st[v]=2; }
      Ms.clear(); vector<int> used(N,0); for(int v=0;v<N;v++) if(st[v]==2) used[v]=1; Pr pr; pr.fill(-1); rec(used,pr);
      vector<Pr> L(Ms.begin(),Ms.end()); mt19937 rg(1); shuffle(L.begin(),L.end(),rg);
      vector<int> ports; for(int v=0;v<N;v++) if(st[v]==1) ports.push_back(v);
      long long cnt=0,b=0; Pr mu; mu.fill(-1); Pr ex; bool have=false; size_t last=0;
      function<void()> go=[&](){ int v=-1; for(int x:ports) if(mu[x]<0){v=x;break;}
        if(v<0){ cnt++; bool ok=false; size_t m=L.size(); for(size_t t=0;t<m;t++){ size_t q=(last+t)%m; const Pr&M=L[q]; int c=ports[0],len=0; do{ c=M[mu[c]]; len+=2; }while(c!=ports[0]); if(len==(int)ports.size()){ok=true;last=q;break;} }
          if(!ok){ b++; if(!have){ex=mu;have=true;} } return; }
        for(int y:ports) if(y>v&&mu[y]<0){ mu[v]=y;mu[y]=v; go(); mu[v]=mu[y]=-1; } };
      go(); total+=cnt; bad+=b;
      if(b){ printf("BAD |P|=%d P=%x O=%x pairings=%zu bad %lld of %lld  ex:",k,P,O,L.size(),b,cnt); for(int x:ports) if(ex[x]>x) printf(" %d-%d",x,(int)ex[x]); printf("\n"); fflush(stdout);} }
  }
  printf("n=%d maxO=%d total MU (classes) %lld bad %lld\n",n,maxO,total,bad);
}
