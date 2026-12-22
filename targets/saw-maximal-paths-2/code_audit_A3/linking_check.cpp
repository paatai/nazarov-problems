// Independent test of Section 3 of constructor_A_part3.md (evidence only; the proofs were checked by hand).
// A closed curve J is a cyclic list of sites; each step runs inside one unit square (given), so J meets the lattice edges only in sites.  E = component on the left of J.
// (1) (NV) is checked exactly for all pairs of boundary points (sites of J and points inside the steps of J) by shortest paths through the faces cut by J.
// (2) Lemma 3.1: for random (or all) sets of ports and random (or all) groupings, the links are the lowest paths, computed by a right-first search; all links must exist and be
//     disjoint, and every site of a link must be joined to J by an arc with at most 2 open sites whose end is covered by at least as many pairs of the group.  Links use only edges in E.
// (3) Lemma 3.2: for top pairs {a,b} two disjoint open paths from a, b to an open circuit Omega without sites of the other links (two augmenting paths).
// Mode "small": J = boundary ring of a small rectangle, all configurations.  Mode "random": J from a square ring in a random configuration, shortened by chords with <= 5 open sites
// (from both sides) until (NV) holds on both sides.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> vi;
int W,H; vector<char> op;                                   // op[site] = open
static const int DX[4]={1,0,-1,0}, DY[4]={0,1,0,-1};
inline int id(int x,int y){return y*W+x;}
struct Curve{ vi s, q; };                                   // sites, unit square of the step s[i] -> s[i+1]; square (x,y) = y*W+x (lower left corner)
Curve rev(const Curve&c){ int L=c.s.size(); Curve r; r.s.resize(L); r.q.resize(L); for(int i=0;i<L;i++) r.s[i]=c.s[L-1-i]; for(int i=0;i<L;i++) r.q[i]=c.q[(2*L-2-i)%L]; return r; }
struct Face{ vector<int> el; int side; };                   // el: cyclic, corners as site ids >=0, sides: -1-k lattice edge, -10-step for steps of J ; side 1 = E, 0 = other, -1 unknown
struct Geo{ Curve c; int L; vector<Face> F; vector<vi> sf; vi pos; vector<char> inE; vector<vi> tf; vector<double> af,ab; vi pre; int tot; bool ok; };
int corner(int sq,int k){ int x=sq%W,y=sq/W; static const int cx[4]={0,1,1,0},cy[4]={0,0,1,1}; return id(x+cx[k],y+cy[k]); }
double stepangle(int from,int to,int sq){ int dx=to%W-from%W, dy=to/W-from/W; if(dx&&dy) return (dx>0?(dy>0?45:315):(dy>0?135:225));
  double base= dx>0?0:dy>0?90:dx<0?180:270; // which side of the edge is the square
  double cx=(sq%W)+.5-(from%W), cy=(sq/W)+.5-(from/W); double cr=dx*cy-dy*cx; double a=base+(cr>0?10:-10); return a<0?a+360:a; }
Geo build(const Curve&c){ Geo g; g.c=c; int L=g.L=c.s.size(); g.ok=true; g.pos.assign(W*H,-1); for(int i=0;i<L;i++){ if(g.pos[c.s[i]]>=0) g.ok=false; g.pos[c.s[i]]=i; }
  unordered_map<int,vi> in; for(int i=0;i<L;i++) in[c.q[i]].push_back(i);
  vector<vi> fs(W*H);
  for(int y=0;y+1<H;y++)for(int x=0;x+1<W;x++){ int sq=y*W+x; vector<vector<int>> P(1); for(int k=0;k<4;k++){P[0].push_back(corner(sq,k)); P[0].push_back(-1-k);}
    auto it=in.find(sq); if(it!=in.end()) for(int i:it->second){ int p=c.s[i], q=c.s[(i+1)%L]; int ek=0; for(int k=0;k<4;k++){int u=corner(sq,k),v=corner(sq,(k+1)%4); if((u==p&&v==q)||(u==q&&v==p)) ek=-1-k;}
        bool done=false; for(size_t t=0;t<P.size()&&!done;t++){ auto&pl=P[t]; auto a=find(pl.begin(),pl.end(),p), b=find(pl.begin(),pl.end(),q); if(a==pl.end()||b==pl.end()) continue; if(ek&&find(pl.begin(),pl.end(),ek)==pl.end()) continue;
          int ia=a-pl.begin(), ib=b-pl.begin(), n=pl.size(); vi A,B; for(int z=ia;;z=(z+1)%n){A.push_back(pl[z]); if(z==ib)break;} A.push_back(-10-i); for(int z=ib;;z=(z+1)%n){B.push_back(pl[z]); if(z==ia)break;} B.push_back(-10-i);
          P[t]=A; P.push_back(B); done=true; }
        if(!done) g.ok=false; }
    for(auto&pl:P){ Face f; f.el=pl; f.side=-1; int n=pl.size(); for(int z=0;z<n;z++) if(pl[z]<=-10){ int i=-10-pl[z]; int before=pl[(z+n-1)%n]; int sd=(before==c.s[i])?1:0; if(f.side>=0&&f.side!=sd) g.ok=false; f.side=sd; }
      fs[sq].push_back(g.F.size()); g.F.push_back(f); } }
  // flood fill of the side through lattice edges
  auto faceWithEdge=[&](int sq,int k)->int{ for(int f:fs[sq]) for(int e:g.F[f].el) if(e==-1-k) return f; return -1; };
  deque<pair<int,int>> dq; for(int y=0;y+1<H;y++)for(int x=0;x+1<W;x++)for(int f:fs[y*W+x]) if(g.F[f].side>=0) dq.push_back({f,y*W+x});
  while(!dq.empty()){ auto [f,sq]=dq.front(); dq.pop_front(); int x=sq%W,y=sq/W; for(int e:g.F[f].el) if(e<0&&e>-10){ int k=-1-e; int nx=x+(k==1)-(k==3), ny=y+(k==2)-(k==0); if(nx<0||ny<0||nx+1>=W||ny+1>=H) continue; int f2=faceWithEdge(ny*W+nx,(k+2)%4);
        if(f2<0){g.ok=false;continue;} if(g.F[f2].side<0){g.F[f2].side=g.F[f].side; dq.push_back({f2,ny*W+nx});} else if(g.F[f2].side!=g.F[f].side) g.ok=false; } }
  g.sf.assign(W*H,{}); g.inE.assign(W*H,0); g.tf.assign(2*L,{});
  for(size_t f=0;f<g.F.size();f++) if(g.F[f].side==1) for(int e:g.F[f].el){ if(e>=0){ if(g.pos[e]>=0) g.tf[2*g.pos[e]].push_back(f); else {g.sf[e].push_back(f); g.inE[e]=1;} } else if(e<=-10) g.tf[2*(-10-e)+1].push_back(f); }
  g.af.resize(L); g.ab.resize(L); for(int i=0;i<L;i++){ g.af[i]=stepangle(c.s[i],c.s[(i+1)%L],c.q[i]); g.ab[i]=stepangle(c.s[i],c.s[(i+L-1)%L],c.q[(i+L-1)%L]); }
  g.pre.assign(2*L+1,0); for(int t=0;t<2*L;t++) g.pre[t+1]=g.pre[t]+((t%2==0)&&op[c.s[t/2]]); g.tot=g.pre[2*L]; return g; }
int between(const Geo&g,int y,int z){ if(y<z) return g.pre[z]-g.pre[y+1]; return g.tot-g.pre[y+1]+g.pre[z]; }      // open sites on the open forward arc y -> z
struct Chord{ int y,z,T; vi sites, faces; };
// all chords from terminal y with at most Tmax open sites; returns a violating one (T(A)>T for both side arcs) or false
bool violating(const Geo&g,int y,int Tmax,Chord&out){ static vector<int> dist,par,pf; static vi touched; if((int)dist.size()!=W*H){dist.assign(W*H,INT_MAX);par.assign(W*H,-1);pf.assign(W*H,-1);} for(int v:touched) dist[v]=INT_MAX; touched.clear();
  priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq; const int B=100000; unordered_map<int,pair<int,int>> best; vector<char> dummy; unordered_map<int,int> bf;
  auto term=[&](int f,int cost,int v){ for(int e:g.F[f].el){ int t=-1; if(e>=0&&g.pos[e]>=0) t=2*g.pos[e]; else if(e<=-10) t=2*(-10-e)+1; if(t<0||t==y) continue; auto it=best.find(t); if(it==best.end()||cost<it->second.first){best[t]={cost,v}; bf[t]=f;} } };
  for(int f:g.tf[y]){ term(f,0,-1); for(int e:g.F[f].el) if(e>=0&&g.pos[e]<0){ int c=(op[e]?B:0)+1; if(c<dist[e]){ if(dist[e]==INT_MAX)touched.push_back(e); dist[e]=c;par[e]=-1;pf[e]=f;pq.push({c,e}); } } }
  while(!pq.empty()){ auto [d,v]=pq.top(); pq.pop(); if(d!=dist[v]) continue; if(d/B>Tmax) break; for(int f:g.sf[v]){ term(f,d,v); for(int e:g.F[f].el) if(e>=0&&g.pos[e]<0){ int c=d+(op[e]?B:0)+1; if(c<dist[e]){ if(dist[e]==INT_MAX)touched.push_back(e); dist[e]=c;par[e]=v;pf[e]=f;pq.push({c,e}); } } } }
  bool found=false; int bc=INT_MAX; for(auto&kv:best){ int t=kv.first, T=kv.second.first/B; if(T>Tmax) continue; if(between(g,y,t)>T&&between(g,t,y)>T&&kv.second.first<bc){ bc=kv.second.first; found=true; out.y=y; out.z=t; out.T=T; out.sites.clear(); out.faces.clear(); out.faces.push_back(bf[t]); for(int v=kv.second.second;v>=0;v=par[v]){out.sites.push_back(v); out.faces.push_back(pf[v]);} reverse(out.sites.begin(),out.sites.end()); reverse(out.faces.begin(),out.faces.end()); } }
  return found; }
int faceSquare(const Geo&g,int f){ int mx=INT_MAX,my=INT_MAX; const auto&el=g.F[f].el; // recover the square from an edge or step
  for(int e:el){ if(e<=-10) return g.c.q[-10-e]; } vi cs; for(int e:el) if(e>=0) cs.push_back(e); for(int v:cs){mx=min(mx,v%W);my=min(my,v/W);} return my*W+mx; }
Curve cut(const Geo&g,Chord c){ int L=g.L; int f=((c.z-c.y)+2*L)%(2*L); int y=c.y,z=c.z; if(f>L){ swap(y,z); reverse(c.sites.begin(),c.sites.end()); reverse(c.faces.begin(),c.faces.end()); }
  // replace the forward arc y -> z ; keep z -> y
  int first=(z%2==0)?z/2:((z+1)/2)%L, last=(y%2==0)?y/2:(y-1)/2; Curve r; for(int i=first;;i=(i+1)%L){ r.s.push_back(g.c.s[i]); if(i==last)break; r.q.push_back(g.c.q[i]); }
  for(size_t i=0;i<c.sites.size();i++){ r.q.push_back(faceSquare(g,c.faces[i])); r.s.push_back(c.sites[i]); } r.q.push_back(faceSquare(g,c.faces.back())); return r; }
bool insector(double a,double f,double b){ double x=fmod(a-f+720,360), w=fmod(b-f+720,360); if(w==0) w=360; return x>0&&x<w; }
// lowest path from J-site ia to J-site ib along the forward arc; X = open sites of E not blocked
bool lowest(const Geo&g,int ia,int ib,const vector<char>&blocked,vi&path){ static vector<int> vis; static int stamp=0; if((int)vis.size()!=W*H){vis.assign(W*H,0);} stamp++; int a=g.c.s[ia], b=g.c.s[ib]; path.clear(); path.push_back(a);
  vi ord; { vector<pair<double,int>> v; for(int k=0;k<4;k++) if(insector(90*k,g.af[ia],g.ab[ia])) v.push_back({fmod(90*k-g.af[ia]+720,360),k}); sort(v.begin(),v.end()); for(auto&p:v) ord.push_back(p.second); }
  vector<vi> st; st.push_back(ord); vector<size_t> ptr(1,0);
  while(!st.empty()){ if(ptr.back()>=st.back().size()){ st.pop_back(); ptr.pop_back(); path.pop_back(); continue; } int k=st.back()[ptr.back()++]; int u=path.back(), x=u%W+DX[k], y=u/W+DY[k]; if(x<0||y<0||x>=W||y>=H) continue; int n=id(x,y);
    if(n==b){ if(insector(90*((k+2)%4),g.af[ib],g.ab[ib])){ path.push_back(b); return true; } continue; }
    if(!g.inE[n]||!op[n]||blocked[n]||vis[n]==stamp) continue; vis[n]=stamp; path.push_back(n); int r=(k+2)%4; st.push_back({(r+1)%4,(r+2)%4,(r+3)%4}); ptr.push_back(0); }
  return false; }
long long nLinks=0,nCases=0,nAccess=0,nTau2=0,nTau1=0,nPortEnd=0;
// min over arcs from v to a point of the forward arc (ia,ib) of the number of open sites (v included), no other restriction
int tauTo(const Geo&g,int v,int ia,int ib,int Tmax,int&endt){ priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq; unordered_map<int,int> d; d[v]=1; pq.push({1,v}); int L2=2*g.L; int len=((2*ib-2*ia)+L2)%L2; if(len==0)len=L2; 
  while(!pq.empty()){ auto [c,u]=pq.top(); pq.pop(); if(d[u]<c) continue; if(c>Tmax) return Tmax+1; for(int f:g.sf[u]) for(int e:g.F[f].el){ int t=-1; if(e>=0&&g.pos[e]>=0) t=2*g.pos[e]; else if(e<=-10) t=2*(-10-e)+1; if(t>=0){ int o=(t-2*ia+L2)%L2; if(o>0&&o<len){endt=t; return c;} } else if(e>=0&&g.pos[e]<0){ int c2=c+(op[e]?1:0); auto it=d.find(e); if(it==d.end()||c2<it->second){d[e]=c2;pq.push({c2,e});} } } }
  return Tmax+1; }
struct Group{ int from,to; };                                // indices of ports (in the cyclic list), from..to, even number of ports
// returns "" if everything is fine
string testLinks(const Geo&g,const vi&ports,const vector<Group>&gr,const vector<char>*omega,bool tauCheck,mt19937&rng){ int n=ports.size(); vector<int> owner(W*H,-1); vector<vi> links; vector<pair<int,int>> pairs; vector<int> grp; vector<char> top; vector<char> none(W*H,0);
  for(size_t q=0;q<gr.size();q++){ int m=gr[q].to-gr[q].from+1; auto P=[&](int i){return ports[(gr[q].from+i)%n];}; if(m==2){ vi p; if(!lowest(g,P(0),P(1),none,p)) return "no link for a single pair"; links.push_back(p); pairs.push_back({P(0),P(1)}); grp.push_back(q); top.push_back(1); }
    else { vector<char> bl(W*H,0); for(int i=1;i+1<m-1+0;i+=2){ vi p; if(!lowest(g,P(i),P(i+1),none,p)) return "no inner link"; for(size_t z=1;z+1<p.size();z++) bl[p[z]]=1; links.push_back(p); pairs.push_back({P(i),P(i+1)}); grp.push_back(q); top.push_back(0); }
      vi p; if(!lowest(g,P(0),P(m-1),bl,p)) return "no outer link"; links.push_back(p); pairs.push_back({P(0),P(m-1)}); grp.push_back(q); top.push_back(1); } }
  for(size_t i=0;i<links.size();i++){ nLinks++; for(size_t z=1;z+1<links[i].size();z++){ if(owner[links[i][z]]>=0) return "links not disjoint"; owner[links[i][z]]=i; } }
  if(tauCheck) for(size_t i=0;i<links.size();i++) for(size_t z=1;z+1<links[i].size();z++){ int e=-1; int t=tauTo(g,links[i][z],pairs[i].first,pairs[i].second,2,e); if(t>2) return "tau > 2"; if(t==1)nTau1++; else nTau2++; if(e%2==0&&find(ports.begin(),ports.end(),e/2)!=ports.end()) nPortEnd++; }
  if(omega) for(size_t i=0;i<links.size();i++) if(top[i]){ // two vertex-disjoint paths from a, b to Omega avoiding the other links
      vector<char> bl(W*H,0); for(size_t j=0;j<links.size();j++) if(j!=i) for(size_t z=1;z+1<links[j].size();z++) bl[links[j][z]]=1; int src[2]={pairs[i].first,pairs[i].second};
      // unit vertex capacities: node 2v (in), 2v+1 (out)
      vector<int> nxt(W*H,-1), prv(W*H,-1); vector<char> used(W*H,0); int flow=0; vector<char> srcused(2,0);
      for(int it=0;it<2;it++){ vector<int> par(2*W*H,-2); deque<int> dq; for(int s=0;s<2;s++) if(!srcused[s]){ int a=g.c.s[src[s]]; par[2*a+1]=-1; dq.push_back(2*a+1);} int endn=-1;
        while(!dq.empty()&&endn<0){ int nd=dq.front(); dq.pop_front(); int v=nd/2; if(nd&1){ // out
              bool isJ=g.pos[v]>=0; for(int k=0;k<4;k++){ if(isJ&&!insector(90*k,g.af[g.pos[v]],g.ab[g.pos[v]])) continue; int x=v%W+DX[k],y=v/W+DY[k]; if(x<0||y<0||x>=W||y>=H) continue; int u=id(x,y); if(!g.inE[u]||!op[u]||bl[u]) continue; if(nxt[v]==u) continue; if(par[2*u]==-2){par[2*u]=nd;dq.push_back(2*u);} }
              if(used[v]&&!isJ&&par[2*v]==-2){par[2*v]=nd;dq.push_back(2*v);} } // residual of in->out
            else { if(!used[v]){ if((*omega)[v]){endn=nd;break;} if(par[2*v+1]==-2){par[2*v+1]=nd;dq.push_back(2*v+1);} } else { int u=prv[v]; if(u>=0&&par[2*u+1]==-2){par[2*u+1]=nd;dq.push_back(2*u+1);} } } }
        if(endn<0) break; flow++; // augment
        vector<int> seq; for(int nd=endn;nd!=-1;nd=par[nd]) seq.push_back(nd); reverse(seq.begin(),seq.end()); for(int s=0;s<2;s++) if(2*g.c.s[src[s]]+1==seq[0]) srcused[s]=1;
        set<pair<int,int>> add,del; for(size_t z=0;z+1<seq.size();z++){ int A=seq[z],B=seq[z+1]; if(A/2!=B/2){ if((A&1)&&!(B&1)) add.insert({A/2,B/2}); else del.insert({B/2,A/2}); } }
        for(auto&e:del){ nxt[e.first]=-1; prv[e.second]=-1; } for(auto&e:add){ nxt[e.first]=e.second; prv[e.second]=e.first; } fill(used.begin(),used.end(),0); for(int v=0;v<W*H;v++) if(prv[v]>=0) used[v]=1; }
      nAccess++; if(flow<2) return "no two access paths"; }
  nCases++; return ""; }
vector<Group> randomGroups(int k,double pm,mt19937&rng){ vector<Group> r; uniform_real_distribution<> U(0,1); int i=0; while(i<k){ int j=i; while(j+1<k&&U(rng)<pm) j++; r.push_back({2*i,2*j+1}); i=j+1; } return r; }
void allGroups(int k,vector<vector<Group>>&out){ for(int m=0;m<(1<<(k-1));m++){ vector<Group> r; int i=0; while(i<k){ int j=i; while(j+1<k&&(m>>j&1)) j++; r.push_back({2*i,2*j+1}); i=j+1; } out.push_back(r);} }
Curve ring(int x0,int y0,int x1,int y1,int mode,mt19937&rng){ Curve c; vector<pair<int,int>> p; for(int x=x0;x<x1;x++)p.push_back({x,y0}); for(int y=y0;y<y1;y++)p.push_back({x1,y}); for(int x=x1;x>x0;x--)p.push_back({x,y1}); for(int y=y1;y>y0;y--)p.push_back({x0,y}); // counterclockwise, E inside on the left
  int L=p.size(); for(int i=0;i<L;i++){ auto a=p[i],b=p[(i+1)%L]; c.s.push_back(id(a.first,a.second)); int mx=min(a.first,b.first),my=min(a.second,b.second); bool in= mode==0?false: mode==1?true: (rng()&1); // in: the step runs on the inner side of the edge
    int sx=mx,sy=my; if(a.second==b.second){ bool bottom=a.second==y0; sy = (bottom==in)?my:my-1; } else { bool right=a.first==x1; sx=(right==in)?mx-1:mx; } c.q.push_back(sy*W+sx); } return c; }
int main(int argc,char**argv){ string mode=argv[1]; mt19937 rng(atoi(argv[2]));
  if(mode=="small"){ int w=atoi(argv[3]),h=atoi(argv[4]); long long sample=argc>5?atoll(argv[5]):0; W=w+2; H=h+2; int nr=2*(w+h)-4, ni=(w-2)*(h-2); long long total=1LL<<(nr+ni), nv=0, tried=0;
    for(int jm=0;jm<3;jm++){ op.assign(W*H,0); Curve c=ring(1,1,w,h,jm,rng); Curve rc=rev(c); vector<int> inner; for(int y=2;y<h;y++)for(int x=2;x<w;x++) inner.push_back(id(x,y)); long long N=sample?sample:total;
      for(long long z=0;z<N;z++){ long long m=sample?(((long long)rng()<<20)^rng())%total:z; if(sample){ // bias to larger interior density
             m=0; for(int i=0;i<nr+ni;i++) if((rng()%100)<(unsigned)(i<nr?45:75)) m|=1LL<<i; }
        fill(op.begin(),op.end(),0); for(int i=0;i<nr;i++) op[c.s[i]]=m>>i&1; for(int i=0;i<ni;i++) op[inner[i]]=m>>(nr+i)&1; int on=__builtin_popcountll(m&((1LL<<nr)-1)); if(on<2) continue; tried++;
        Geo g=build(c); if(!g.ok){puts("geometry");return 1;} Chord ch; bool bad=false; for(int y=0;y<2*g.L&&!bad;y++) bad=violating(g,y,3,ch); if(bad) continue; nv++; vi os; for(int i=0;i<nr;i++) if(op[c.s[i]]) os.push_back(i);
        for(int S=1;S<(1<<on);S++){ int k2=__builtin_popcount(S); if(k2%2) continue; vi pt; for(int i=0;i<on;i++) if(S>>i&1) pt.push_back(os[i]); vector<vector<Group>> G; allGroups(k2/2,G); for(int rot=0;rot<k2;rot++){ vi q(pt.begin(),pt.end()); rotate(q.begin(),q.begin()+rot,q.end()); for(auto&gg:G){ string e=testLinks(g,q,gg,nullptr,true,rng); if(e!=""){ printf("FAIL %s jm=%d m=%lld S=%d rot=%d\n",e.c_str(),jm,m,S,rot); return 1; } } } } }
    }
    printf("ring %d x %d, three positions of J at the edges: %lld configurations, %lld with (NV) for chords with <= 3 open sites; %lld cases (ports, groups), %lld links: all links exist and are disjoint; tau = 1: %lld, tau = 2: %lld; arcs that end at a port: %lld\n",w,h,tried,nv,nCases,nLinks,nTau1,nTau2,nPortEnd); }
  else { int K=atoi(argv[3]); double p=atof(argv[4]); int rep=atoi(argv[5]); W=H=K; uniform_real_distribution<> U(0,1); long long sumT=0,sumL=0; int done=0,lost=0,cuts=0;
    for(int r=0;r<rep;r++){ op.assign(W*H,0); for(auto&c:op) c=U(rng)<p; int d=K/4; int o1=K/2-K/16, o2=K/2+K/16; vector<char> om(W*H,0), om2(W*H,0); for(int y=0;y<K;y++)for(int x=0;x<K;x++){ if((x>=o1&&x<=o2&&y>=o1&&y<=o2)&&(x==o1||x==o2||y==o1||y==o2)){om[id(x,y)]=1;op[id(x,y)]=1;} if((x==2||x==K-3||y==2||y==K-3)&&x>=2&&y>=2&&x<=K-3&&y<=K-3){om2[id(x,y)]=1;op[id(x,y)]=1;} }
      Curve c=ring(d,d,K-1-d,K-1-d,2,rng); bool ok=true; int start=0; for(;;){ Geo g=build(c); if(!g.ok){puts("geometry");return 1;} Curve rc=rev(c); Geo g2=build(rc); Chord ch; bool ch1=false; for(int y=0;y<2*g.L&&!ch1;y++) if(violating(g,(y+start)%(2*g.L),5,ch)){ch1=true;c=cut(g,ch);start=0;} if(!ch1) for(int y=0;y<2*g2.L&&!ch1;y++) if(violating(g2,y,5,ch)){ch1=true;c=cut(g2,ch);c=rev(c);} if(!ch1) break; cuts++; if((int)c.s.size()<8){ok=false;break;} }
      if(ok){ int mnx=K,mxx=0,mny=K,mxy=0; for(int v:c.s){mnx=min(mnx,v%W);mxx=max(mxx,v%W);mny=min(mny,v/W);mxy=max(mxy,v/W);} if(!(mnx<o1-3&&mxx>o2+3&&mny<o1-3&&mxy>o2+3&&mnx>5&&mny>5&&mxx<K-6&&mxy<K-6)) ok=false; for(int v:c.s) if(v%W>=o1-2&&v%W<=o2+2&&v/W>=o1-2&&v/W<=o2+2) ok=false; }
      if(!ok){lost++;continue;} done++; sumL+=c.s.size();
      for(int side=0;side<2;side++){ Curve cc=side?rev(c):c; Geo g=build(cc); sumT+=g.tot; vi os; for(int i=0;i<g.L;i++) if(op[cc.s[i]]) os.push_back(i); for(int t=0;t<12;t++){ double dens=t<4?1.0:t<8?.7:.3; vi pt; for(int i:os) if(U(rng)<dens) pt.push_back(i); if(pt.size()%2) pt.pop_back(); if(pt.size()<2) continue; rotate(pt.begin(),pt.begin()+rng()%pt.size(),pt.end()); auto G=randomGroups(pt.size()/2,t%4==0?1.0:t%4==1?.7:t%4==2?.3:0.0,rng);
          string e=testLinks(g,pt,G,side?&om2:&om,true,rng); if(e!=""){ printf("FAIL %s rep %d side %d t %d\n",e.c_str(),r,side,t); return 1; } } } }
    printf("K = %d, p = %.2f: %d curves with (NV) on both sides (%d discarded), mean number of sites %.0f, of open sites %.0f, %d shortcuts; %lld cases, %lld links, %lld top pairs with two access paths; tau = 1: %lld, tau = 2: %lld; arcs that end at a port: %lld; no failure\n",K,p,done,lost,double(sumL)/max(1,done),double(sumT)/max(1,2*done),cuts,nCases,nLinks,nAccess,nTau1,nTau2,nPortEnd); }
}
