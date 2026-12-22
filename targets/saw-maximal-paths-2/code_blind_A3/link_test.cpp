// Test of the linking lemma (Section 4 of the report) on random site percolation configurations.
// Radial graph: nodes = sites (even,even) and faces (odd,odd) in doubled coordinates, neighbours (a+-1,b+-1).  A curve that meets edges only in sites is a path in this graph; T counts open sites.
// J: simple cycle with the property (P): for every arc gamma with ends on J, interior on one side, at most 5 open sites: min over the two open arcs of J <= T(gamma interior).  Found by local shortening.
// Then: random ports, random non-crossing outside matching with two free ends (side 'in') or without (side 'out', closed circuit), arc system of level <= 1 (Lemma 1 of part 1),
// links chosen among sites that see their floor; check existence, disjointness, single path / circuit, and two disjoint open paths from every maximal link to the far side.
#include <bits/stdc++.h>
using namespace std; typedef pair<int,int> pii; mt19937_64 rng;
int K,W; vector<char> op,onJ,ins; vector<int> J; // node index a*W+b
inline int nd(int a,int b){return a*W+b;} inline bool site(int v){return ((v/W)&1)==0;} inline bool valid(int a,int b){return a>=0&&b>=0&&a<W&&b<W;}
int D4[4][2]={{1,1},{1,-1},{-1,1},{-1,-1}}; inline int cost(int v){return site(v)&&op[v];}
void nbr(int v,int*o,int&k){k=0;int a=v/W,b=v%W;for(auto&d:D4)if(valid(a+d[0],b+d[1]))o[k++]=nd(a+d[0],b+d[1]);}
bool inside(double x,double y){bool c=false;int n=J.size();for(int i=0,j=n-1;i<n;j=i++){double xi=J[i]/W,yi=J[i]%W,xj=J[j]/W,yj=J[j]%W;if((yi>y)!=(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c;}return c;}
void sides(){ fill(onJ.begin(),onJ.end(),0); for(int v:J)onJ[v]=1; fill(ins.begin(),ins.end(),1); deque<int>q; for(int a=0;a<W;a++)for(int b=0;b<W;b++)if((a+b)%2==0&&(a==0||b==0||a==W-1||b==W-1)&&!onJ[nd(a,b)]&&ins[nd(a,b)]){ins[nd(a,b)]=0;q.push_back(nd(a,b));}
  // flood of the outside: moves in the radial graph; two nodes of the same colour class separated by J cannot be adjacent
  while(!q.empty()){int v=q.front();q.pop_front();int o[4],k;nbr(v,o,k);for(int i=0;i<k;i++)if(ins[o[i]]&&!onJ[o[i]]){ins[o[i]]=0;q.push_back(o[i]);}}
  for(int v:J)ins[v]=0; }
// all nodes not reached by the flood and not on J are checked with the polygon test when used first
vector<int> pos,pre;
void index(){ pos.assign(W*W,-1); int n=J.size(); pre.assign(2*n+1,0); for(int i=0;i<n;i++)pos[J[i]]=i; for(int i=0;i<2*n;i++)pre[i+1]=pre[i]+cost(J[i%n]); }
int arcT(int i,int j){ int n=J.size(); if(j<=i)j+=n; return pre[j]-pre[i+1]; } // open arc from position i forward to j
bool shorten(int side,int lim){ int n=J.size(); vector<int> dist(W*W,-1),par(W*W,-1); int st=rng()%n; for(int t=0;t<n;t++){ int p=J[(st+t)%n]; deque<int>q; vector<int> touched; dist[p]=0; touched.push_back(p); q.push_back(p); int best=-1; vector<int> path;
    while(!q.empty()){ int v=q.front(); q.pop_front(); int o[4],k; nbr(v,o,k); for(int i=0;i<k;i++){ int w=o[i]; if(onJ[w]){ if(w==p)continue; int a=pos[p],b=pos[w]; int len1=(b-a+n)%n; if(v==p&&(len1==1||len1==n-1))continue; if(v==p){ double mx=(v/W+w/W)/2.0,my=(v%W+w%W)/2.0; bool in=inside(mx+1e-7,my+1e-7); if(in!=(side==0))continue; }
          int T1=arcT(a,b),T2=arcT(b,a); if(min(T1,T2)>dist[v]){ bool fwd=len1<=n-len1; // replace the short arc
            path.clear(); int x=v; while(x!=p){path.push_back(x);x=par[x];} reverse(path.begin(),path.end()); vector<int> N; if(fwd){ N.push_back(p); for(int y:path)N.push_back(y); for(int i2=b;;i2=(i2+1)%n){ if(i2==a)break; N.push_back(J[i2]); } } else { // arc from b to a (forward) is short: replace it
                for(int i2=a;;i2=(i2+1)%n){ N.push_back(J[i2]); if(i2==b)break; } reverse(path.begin(),path.end()); for(int y:path)N.push_back(y); }
            J=N; for(int z:touched)dist[z]=-1; return true; } continue; }
        if((side==0)!=(bool)ins[w])continue; int c=dist[v]+cost(w); if(c>lim)continue; if(dist[w]<0||c<dist[w]){ if(dist[w]<0)touched.push_back(w); dist[w]=c; par[w]=v; if(cost(w))q.push_back(w); else q.push_front(w);} } }
    for(int z:touched)dist[z]=-1; } return false; }
// arc systems (Lemma 1 of part 1): ports 0..N-1 in clockwise order given as ids; returns arcs (x,y) running clockwise from x to y; gap g after port g covered want times
typedef vector<pii> Arcs;
Arcs solve(vector<int> P,map<int,int> E,int a,int b,int g,int want){ int N=P.size(); map<int,int> I; for(int i=0;i<N;i++)I[P[i]]=i; if(N==2) return ((g==a)==(want==1))?Arcs{{a,b}}:Arcs{{b,a}};
  for(int i=0;i<N;i++){ int u=P[i],v=P[(i+1)%N]; if(E.count(u)&&E[u]==v){ int p=P[(i+N-1)%N],q=P[(i+2)%N]; vector<int> R; for(int z:P)if(z!=u&&z!=v)R.push_back(z); map<int,int> E2=E; E2.erase(u);E2.erase(v); map<int,int> I2; int n=R.size(); for(int k=0;k<n;k++)I2[R[k]]=k;
      auto len=[&](pii A){return (I2[A.second]-I2[A.first]+n)%n;}; auto cov=[&](Arcs&S){Arcs c; for(auto A:S)if((I2[p]-I2[A.first]+n)%n<len(A))c.push_back(A);return c;};
      auto split=[&](Arcs S){Arcs c=cov(S); assert(!c.empty()); pii A=*min_element(c.begin(),c.end(),[&](pii x,pii y){return len(x)<len(y);}); S.erase(find(S.begin(),S.end(),A)); S.push_back({A.first,u}); S.push_back({v,A.second}); return S;};
      auto ext=[&](Arcs S,int side){ for(auto A:S){ if(side==0&&A.second==p){S.erase(find(S.begin(),S.end(),A));S.push_back({p,u});S.push_back({A.first,v});return S;} if(side==1&&A.first==q){S.erase(find(S.begin(),S.end(),A));S.push_back({v,q});S.push_back({u,A.second});return S;} } assert(0);return S;};
      if(g!=p&&g!=u&&g!=v){Arcs S=solve(R,E2,a,b,g,want);return cov(S).empty()?ext(S,0):split(S);} if(g==p)return want==1?split(solve(R,E2,a,b,p,1)):ext(solve(R,E2,a,b,p,0),1); if(g==u)return want==1?ext(solve(R,E2,a,b,p,0),0):split(solve(R,E2,a,b,p,1)); return want==1?split(solve(R,E2,a,b,p,1)):ext(solve(R,E2,a,b,p,0),0); } }
  int i0=I[g],par=want==1?0:1; Arcs S; for(int k=0;k<N/2;k++)S.push_back({P[(i0+par+2*k)%N],P[(i0+par+2*k+1)%N]}); return S; }
void rmatch(vector<int> p,map<int,int>&E){ if(p.empty())return; int k=1+2*(rng()%(p.size()/2)); E[p[0]]=p[k];E[p[k]]=p[0]; rmatch(vector<int>(p.begin()+1,p.begin()+k),E); rmatch(vector<int>(p.begin()+k+1,p.end()),E); }
int side; bool inD(int v){return !onJ[v]&&((side==0)==(bool)ins[v]);}
bool edgeD(int s,int t){ if(inD(s)||inD(t))return true; double x=(s/W+t/W)/2.0,y=(s%W+t%W)/2.0; return inside(x+1e-7,y+1e-7)==(side==0); }
int main(int c,char**v){ K=atoi(v[1]); double p=atof(v[2]); int depth=atoi(v[3]); int trials=atoi(v[4]); rng.seed(atoi(v[5])); W=2*K+1; int lim=c>6?atoi(v[6]):5; long nl=0,l1=0,maxl=0,flow2=0,fails=0; long Jt=0,runs=0; int maxports=0;
 for(int tr=0;tr<trials;tr++){ op.assign(W*W,0);onJ.assign(W*W,0);ins.assign(W*W,0); for(int a=0;a<W;a+=2)for(int b=0;b<W;b+=2){bool o=(rng()%1000000)<p*1e6; int e=min(min(a,b),min(W-1-a,W-1-b))/2; op[nd(a,b)]=o||e<4;} /* four open layers around the random box: the plane continues there */ J.clear(); int lo=2*depth,hi=2*(K-depth); // square ring, faces outside
  for(int a=lo;a<hi;a+=2){J.push_back(nd(a,lo));J.push_back(nd(a+1,lo-1));} for(int b=lo;b<hi;b+=2){J.push_back(nd(hi,b));J.push_back(nd(hi+1,b+1));} for(int a=hi;a>lo;a-=2){J.push_back(nd(a,hi));J.push_back(nd(a-1,hi+1));} for(int b=hi;b>lo;b-=2){J.push_back(nd(lo,b));J.push_back(nd(lo-1,b-1));}
  sides();index(); while(true){ bool ch=false; for(int s2=0;s2<2;s2++) while(shorten(s2,lim)){sides();index();ch=true;} if(!ch)break; }
  if(!inside(K+.5+1e-3,K+.5+2e-3)){printf("J lost the centre\n");continue;} int T=pre[J.size()]; int mind=1e9; for(int x:J)mind=min(mind,min(min(x/W,x%W),min(W-1-x/W,W-1-x%W))); if(T<12||mind<6){printf("skipped: T=%d, distance to the box %d\n",T,mind);continue;} Jt+=T; runs++;
  { double A=0; int n=J.size(); for(int i=0;i<n;i++){int x=J[i],y=J[(i+1)%n];A+=(double)(x/W)*(y%W)-(double)(y/W)*(x%W);} if(A>0){reverse(J.begin(),J.end());index();} } // clockwise in (a,b)
  for(side=0;side<2;side++) for(double dens:{.15,.5,1.0}){ vector<int> S; for(int x:J)if(cost(x))S.push_back(x); vector<int> P; for(int x:S)if((rng()%1000)<dens*1000)P.push_back(x); if(P.size()%2)P.pop_back(); if(P.size()<2)continue; int N=P.size(); maxports=max(maxports,N); map<int,int>E; Arcs AS; int a=-1,b=-1;
    if(side==0){ int i=rng()%N,j=rng()%(N-1); if(j>=i)j++; a=P[i];b=P[j]; if((j-i+N)%2==0){ // a and b must leave even intervals for a perfect matching of the rest
          j=(j+1)%N; if(j==i)j=(j+2)%N; b=P[j]; }
        vector<int> r1,r2; for(int k=(i+1)%N;k!=j;k=(k+1)%N)r1.push_back(P[k]); for(int k=(j+1)%N;k!=i;k=(k+1)%N)r2.push_back(P[k]); // chords may also separate a from b: match the cyclic sequence without a,b
        vector<int> r=r1; r.insert(r.end(),r2.begin(),r2.end()); rmatch(r,E); AS=solve(P,E,a,b,P[rng()%N],1); }
    else { rmatch(P,E); int g=rng()%N; vector<int> P2; for(int k=0;k<N;k++){P2.push_back(P[k]); if(k==g){P2.push_back(-1);P2.push_back(-2);} } AS=solve(P2,E,-1,-2,-1,0); int x=0,y=0; Arcs B; for(auto A:AS){ if(A.second==-1)x=A.first; else if(A.first==-2)y=A.second; else {assert(A.first>=0&&A.second>=0);B.push_back(A);} } B.push_back({x,y}); AS=B; }
    int n=J.size(); auto inA=[&](pii A,int x){int L=(pos[A.second]-pos[A.first]+n)%n,d=(pos[x]-pos[A.first]+n)%n;return d>0&&d<L;}; int m=AS.size(); vector<vector<int>> in(m); vector<int> lev(m,0),mx(m,1); for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(i!=j&&inA(AS[i],AS[j].first)&&inA(AS[i],AS[j].second)&&(pos[AS[j].second]-pos[AS[j].first]+n)%n<(pos[AS[i].second]-pos[AS[i].first]+n)%n){in[i].push_back(j);lev[i]=1;mx[j]=0;} for(int i=0;i<m;i++)for(int j:in[i])if(lev[j]){printf("LEVEL 2\n");fails++;}
    vector<vector<int>> L(m); map<int,int> used; vector<int> ord(m); iota(ord.begin(),ord.end(),0); stable_sort(ord.begin(),ord.end(),[&](int i,int j){return lev[i]<lev[j];}); bool ok=true;
    for(int i:ord){ int x=AS[i].first,y=AS[i].second; vector<char> fl(W*W,0),see(W*W,0),blk(W*W,0); deque<int>q; for(int k=(pos[x]+1)%n;k!=pos[y];k=(k+1)%n)q.push_back(J[k]); for(int j:in[i])for(int z:L[j]){blk[z]=1;if(inD(z))q.push_back(z);} for(int z:q)fl[z]=1;
        while(!q.empty()){int z=q.front();q.pop_front();int o[4],k;nbr(z,o,k);for(int t=0;t<k;t++){int w=o[t];if(!inD(w)||fl[w])continue; if(cost(w)){see[w]=1;continue;} fl[w]=1;q.push_back(w);} }
        map<int,int> par; deque<int> Q; Q.push_back(x);par[x]=x; int dd[4][2]={{2,0},{-2,0},{0,2},{0,-2}}; while(!Q.empty()&&!par.count(y)){int z=Q.front();Q.pop_front();for(auto&d:dd){int A=z/W+d[0],B=z%W+d[1];if(!valid(A,B))continue;int w=nd(A,B);if(par.count(w)||!op[w]||blk[w])continue; if(w!=y&&!(inD(w)&&see[w]))continue; if(!edgeD(z,w))continue; par[w]=z;Q.push_back(w);}}
        nl++; l1+=lev[i]; if(!par.count(y)){printf("NO LINK side %d level %d\n",side,lev[i]);fails++;ok=false;break;} for(int z=y;;z=par[z]){L[i].push_back(z);if(z==x)break;} for(int z:L[i])if(used.count(z)){printf("LINKS MEET side %d levels %d %d\n",side,lev[i],lev[used[z]]);fails++;ok=false;}else used[z]=i; }
    if(!ok)continue;
    { map<int,int> lk; for(auto A:AS){lk[A.first]=A.second;lk[A.second]=A.first;} int cnt=0,z=side==0?a:P[0],z0=z; while(true){ z=lk[z];cnt+=2; if(side==0&&z==b)break; z=E[z]; if(side==1&&z==z0)break; if(cnt>2*N){break;} } if(cnt!=N){printf("NOT ONE PATH\n");fails++;} }
    // two disjoint open paths from every maximal link to the far side
    for(int i=0;i<m;i++)if(mx[i]){ maxl++; vector<char> ob(W*W,0); for(auto&u:used)if(u.second!=i)ob[u.first]=1; for(int x:J)if(!(x==AS[i].first||x==AS[i].second))ob[x]=1; set<int> src(L[i].begin(),L[i].end()); int R=K/4; auto far=[&](int z){int A=z/W-K,B=z%W-K;int r=max(abs(A),abs(B));return side==0?r<=2*R*1/1/2:min(min(z/W,z%W),min(W-1-z/W,W-1-z%W))<=2;};
        // vertex-capacity flow of value 2 by augmenting paths on split nodes
        map<int,int> nxt,prv; int fl2=0; for(int it=0;it<2;it++){ map<pii,pii> par; deque<pii> q; for(int z:src)if(!nxt.count(z)||false){q.push_back({z,1});par[{z,1}]={-1,-1};} pii end={-1,-1}; int dd[4][2]={{2,0},{-2,0},{0,2},{0,-2}};
            while(!q.empty()){ auto [z,o]=q.front();q.pop_front(); if(o==1&&far(z)&&!(nxt.count(z)&&nxt[z]==-2)){end={z,o};break;} auto push=[&](int w,int e){pii t={w,e};if(!par.count(t)){par[t]={z,o};q.push_back(t);}};
              if(o==1){ for(auto&d:dd){int A=z/W+d[0],B=z%W+d[1];if(!valid(A,B))continue;int w=nd(A,B);if(!op[w]||ob[w]||src.count(w)||!edgeD(z,w)||!inD(w))continue;if(nxt.count(z)&&nxt[z]==w)continue; push(w,0);} if(prv.count(z)&&!src.count(z))push(z,0); }
              else { if(!nxt.count(z))push(z,1); else { if(prv.count(z)){int w=prv[z];push(w,1);} } } }
            if(end.first<0)break; vector<pii> pt; for(pii t=end;t.first>=0;t=par[t])pt.push_back(t); reverse(pt.begin(),pt.end()); vector<pair<int,int>> addE,delE; for(size_t k=0;k+1<pt.size();k++){auto x=pt[k],y=pt[k+1];if(x.first!=y.first){ if(x.second==1&&y.second==0)addE.push_back({x.first,y.first}); else delE.push_back({y.first,x.first}); }} for(auto e:delE){if(nxt.count(e.first)&&nxt[e.first]==e.second)nxt.erase(e.first);if(prv.count(e.second)&&prv[e.second]==e.first)prv.erase(e.second);} for(auto e:addE){nxt[e.first]=e.second;prv[e.second]=e.first;} nxt[end.first]=-2; fl2++; }
        if(fl2<2){printf("ONLY %d DISJOINT PATHS side %d dens %.2f level %d ports %d\n",fl2,side,dens,lev[i],N);fails++;}else flow2++; } } }
 printf("K=%d p=%.3f seed %s, arcs with at most %d open sites: curves %ld, mean T(J) %.0f, largest number of ports %d, links %ld (level 1: %ld), maximal links with two disjoint paths to the far side %ld of %ld, failures %ld\n",K,p,v[5],lim,runs,runs?(double)Jt/runs:0.,maxports,nl,l1,flow2,maxl,fails); }
