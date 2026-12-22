// Corner check for the drawing in Statement B.
// Corner square C = {0..S-1}^2. Entry sites: (0,j), (i,0). W = {(0,0),(0,1),(1,0),(1,1),(0,2),(2,0)}.
// Glued visits: visits of s contained in W (kept as they are). Active entry sites: ends of the other visits.
// Necessary condition from s: disjoint paths in W minus glued sites from the active entries in W to the exits (0,3),(1,2),(2,1),(3,0).
// For every pattern and every local system of arcs of level <= 1 (track 0 = ring 0, track 1 = ring 1 at the two interfaces)
// look for vertex-disjoint paths in C.
#include <bits/stdc++.h>
using namespace std;
int S; typedef unsigned int u32; typedef unsigned long long u64;
int id(int x,int y){return x*S+y;}
vector<vector<int>> adj;
bool route(vector<pair<int,int>>&st,size_t k,u32 used);
bool walk(vector<pair<int,int>>&st,size_t k,int v,int target,u32 used){
  if(v==target) return route(st,k+1,used);
  for(int w:adj[v]){ if(w==target) {if(route(st,k+1,used|(1u<<w)))return true; continue;} if(used>>w&1) continue; if(walk(st,k,w,target,used|(1u<<w))) return true;}
  return false;}
bool route(vector<pair<int,int>>&st,size_t k,u32 used){ if(k==st.size()) return true; return walk(st,k,st[k].first,st[k].second,used);}
int main(int argc,char**argv){
  S=argc>1?atoi(argv[1]):5; adj.assign(S*S,{});
  for(int x=0;x<S;x++)for(int y=0;y<S;y++){ if(x)adj[id(x,y)].push_back(id(x-1,y)); if(y)adj[id(x,y)].push_back(id(x,y-1)); if(x<S-1)adj[id(x,y)].push_back(id(x+1,y)); if(y<S-1)adj[id(x,y)].push_back(id(x,y+1)); }
  vector<int> W={id(0,0),id(0,1),id(1,0),id(1,1),id(0,2),id(2,0)}; u32 Wm=0; for(int w:W)Wm|=1u<<w;
  // positions along the boundary, from the top of the left side to the right end of the bottom side
  vector<int> pos; for(int j=S-1;j>=0;j--)pos.push_back(id(0,j)); for(int i=1;i<S;i++)pos.push_back(id(i,0));
  // visits contained in W: (occupied sites, used ports); ports: 2 at the corner
  vector<pair<u32,u32>> vis; vector<int> pe; // port entries
  for(int j=0;j<=2;j++)pe.push_back(id(0,j)); for(int i=0;i<=2;i++)pe.push_back(id(i,0)); // ports 0..2 left, 3..5 bottom
  set<pair<u32,u32>> vs;
  for(int a=0;a<6;a++)for(int b=0;b<6;b++) if(a!=b){ // all simple paths in W from pe[a] to pe[b]
    function<void(int,u32)> rec=[&](int v,u32 u){ if(v==pe[b]) vs.insert({u,(1u<<a)|(1u<<b)}); for(int w:adj[v]) if((Wm>>w&1)&&!(u>>w&1)) rec(w,u|(1u<<w)); };
    if(pe[a]==pe[b]) vs.insert({1u<<pe[a],(1u<<a)|(1u<<b)}); else rec(pe[a],1u<<pe[a]); }
  // open visits (the last visit of s, if s ends inside W): from an entry to any site of W; at most one in a family
  set<pair<u32,u32>> open_;
  for(int a=0;a<6;a++){ function<void(int,u32)> rec=[&](int v,u32 u){ open_.insert({u,1u<<a}); for(int w:adj[v]) if((Wm>>w&1)&&!(u>>w&1)) rec(w,u|(1u<<w)); }; rec(pe[a],1u<<pe[a]); }
  vis.assign(vs.begin(),vs.end());
  set<pair<u32,u32>> glue; // families
  function<void(size_t,u32,u32)> fam=[&](size_t k,u32 o,u32 p){ if(k==vis.size()){glue.insert({o,p});return;} fam(k+1,o,p); if(!(vis[k].first&o)&&!(vis[k].second&p)) fam(k+1,o|vis[k].first,p|vis[k].second); };
  fam(0,0,0);
  { set<pair<u32,u32>> more=glue; for(auto&g:glue) for(auto&o:open_) if(!(g.first&o.first)&&!(g.second&o.second)) more.insert({g.first|o.first,g.second|o.second}); glue=more; }
  set<u32> occ; for(auto&g:glue) occ.insert(g.first);
  long pat=0,sys=0,bad=0; map<string,int> badex;
  int A3=id(0,3),X12=id(1,2),X21=id(2,1),B3=id(3,0);
  for(u32 O:occ) for(u32 m=0;m<(1u<<pos.size());m++){
    vector<int> act; bool ok=true; u32 am=0; for(size_t i=0;i<pos.size();i++) if(m>>i&1){ if(O>>pos[i]&1){ok=false;break;} act.push_back(pos[i]); am|=1u<<pos[i]; }
    if(!ok) continue;
    // necessary condition
    vector<int> inner; for(int v:act) if(Wm>>v&1) inner.push_back(v);
    vector<int> ex={A3,X12,X21,B3}; bool real=false;
    { vector<int> perm={0,1,2,3}; sort(perm.begin(),perm.end()); u32 block=0; for(int v=0;v<S*S;v++) if(!(Wm>>v&1)) block|=1u<<v; block|=O; for(int v:inner) block|=1u<<v;
      if(inner.empty()) real=true; else if(inner.size()<=4) do{ vector<pair<int,int>> st; for(size_t i=0;i<inner.size();i++) st.push_back({inner[i],ex[perm[i]]}); if(route(st,0,block)){real=true;break;} }while(next_permutation(perm.begin(),perm.end())); }
    if(!real) continue; pat++;
    int N=act.size();
    // points: T1 T0 x_1..x_N R0 R1; enumerate systems of level <= 1
    for(int f=0;f<16;f++){ bool T1=f&1,T0=f&2,R0=f&4,R1=f&8; vector<int> pt; vector<int> ty; if(T1){pt.push_back(id(1,S-1));ty.push_back(1);} if(T0){pt.push_back(id(0,S-1));ty.push_back(2);} for(int v:act){pt.push_back(v);ty.push_back(0);} if(R0){pt.push_back(id(S-1,0));ty.push_back(3);} if(R1){pt.push_back(id(S-1,1));ty.push_back(4);}
      int M=pt.size(); if(M%2) continue; vector<int> mt(M,-1);
      function<void(int)> rec=[&](int i){ while(i<M&&mt[i]>=0)i++; if(i==M){ // check levels
            vector<int> lev(M,0); for(int len=1;len<M;len++) for(int a=0;a+len<M;a++) if(mt[a]==a+len){ int L=0; for(int c=a+1;c<a+len;c++) L=max(L,lev[c]+1); lev[a]=lev[a+len]=L; if(L>1) return; }
            for(int a=0;a<M;a++){ int b=mt[a]; if(b<a) continue; bool t0=(ty[a]==2||ty[a]==3||ty[b]==2||ty[b]==3), t1=(ty[a]==1||ty[a]==4||ty[b]==1||ty[b]==4); if(t0&&t1) return; if(t0&&lev[a]>0) return; }
            sys++; vector<pair<int,int>> st; u32 used=O; for(int a=0;a<M;a++){ used|=1u<<pt[a]; }
            // if a track site equals an active site they must be partners
            for(int a=0;a<M;a++) for(int b=a+1;b<M;b++) if(pt[a]==pt[b] && mt[a]!=b){ return; }
            vector<pair<int,pair<int,int>>> tmp; for(int a=0;a<M;a++) if(mt[a]>a){ int p=pt[a],q=pt[mt[a]]; int d=abs(p/S-q/S)+abs(p%S-q%S); tmp.push_back({d,{p,q}}); } sort(tmp.begin(),tmp.end()); for(auto&t:tmp) st.push_back(t.second);
            if(!route(st,0,used)){ bad++; string s="O:"; for(int v=0;v<S*S;v++) if(O>>v&1) s+="("+to_string(v/S)+","+to_string(v%S)+")"; s+=" act:"; for(int v:act) s+="("+to_string(v/S)+","+to_string(v%S)+")"; s+=" arcs:"; for(int a=0;a<M;a++) if(mt[a]>a) s+=" ["+to_string(ty[a])+":"+to_string(pt[a]/S)+","+to_string(pt[a]%S)+" - "+to_string(ty[mt[a]])+":"+to_string(pt[mt[a]]/S)+","+to_string(pt[mt[a]]%S)+"]"; if(badex.size()<40) badex[s]++; }
            return; }
        for(int j=i+1;j<M;j+=1){ if(mt[j]>=0) break; if((j-i)%2==0) continue; // non-crossing: inside must be matched among itself
            mt[i]=j;mt[j]=i; // match inside first
            function<void(int)> dummy; rec(i+1); mt[i]=mt[j]=-1; }
      };
      // simple non-crossing generator with check
      function<void()> gen=[&](){ vector<int> stck; function<void(int)> g=[&](int i){ if(i==M){ if(stck.empty()) rec(M); return;} if(!stck.empty()){ int a=stck.back(); stck.pop_back(); mt[a]=i;mt[i]=a; g(i+1); mt[a]=mt[i]=-1; stck.push_back(a);} stck.push_back(i); g(i+1); stck.pop_back(); }; g(0); };
      gen(); } }
  printf("S=%d glued families %zu, occupied sets %zu, patterns %ld, systems %ld, not drawable %ld\n",S,glue.size(),occ.size(),pat,sys,bad);
  for(auto&b:badex) printf("%s\n",b.first.c_str());
}
