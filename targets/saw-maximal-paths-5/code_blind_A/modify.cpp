// Curated by Paata Ivanisvili
// Tests for blind_reconstruction_A.md (constants of the report: r = 20, rho = 28, n = 100).
// Mode 1 (links):  for pairs a,b in N(S0) build pi and the edge {u,v} of Section 5, check (5.2) and (5.3).
// Mode 2 (whole):  random configurations with many good edges, find pivotal sites x, do the modification of
//                  Sections 5-7 and check directly that the site u is mark-pivotal and that all changes are in B(x,70).
// usage: modify links d samples seed | modify whole d trials seed
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <unordered_set>
#include <unordered_map>
#include <queue>
#include <random>
#include <algorithm>
#include <string>
using namespace std;
typedef vector<int> P; typedef unsigned long long K;
int d; const int r=20, rho=28; int n=100; mt19937_64 rng;
K key(const P&p){K k=0; for(int c:p) k=k*2048+(K)(c+1024); return k;}
int nrm(const P&p){int m=0; for(int c:p) m=max(m,abs(c)); return m;}
P sub(const P&a,const P&b){P c(a); for(int i=0;i<d;i++) c[i]-=b[i]; return c;}
P add(const P&a,const P&b){P c(a); for(int i=0;i<d;i++) c[i]+=b[i]; return c;}
int l1(const P&a){int s=0; for(int c:a) s+=abs(c); return s;}
bool adj(const P&a,const P&b){return l1(sub(a,b))==1;}
P sh(P a,int i,int t){a[i]+=t; return a;}
int rnd(int a,int b){return a+(int)(rng()%(K)(b-a+1));}
template<class F> void nbrs(const P&z,F f){P y=z; for(int i=0;i<d;i++) for(int s=-1;s<=1;s+=2){y[i]+=s; f(y); y[i]-=s;}}
#define DIE(msg) do{printf("FAILED: %s\n",msg); exit(1);}while(0)
vector<P> room(const P&u,const P&v,int fi,int fs,int c){ // U_{f,c}(u,v), f = fs*e_fi
  P e=sub(v,u); vector<P> R; for(int k=1;k<=6;k++){int lo=k<=2?0:c, hi=k<=2?1:c+3; for(int a=lo;a<=hi;a++){P y=u; for(int i=0;i<d;i++) y[i]+=a*e[i]; y[fi]+=k*fs; R.push_back(y);}} return R;}
struct Link{vector<P> pi; P u,v; int fi,fs,c; string tag;};
bool inInt(const P&y){return nrm(y)<=r-1;}
bool inF(const P&y){int m=0; for(int c:y){if(abs(c)>r) return false; if(abs(c)==r) m++;} return m==1;}
bool inS0(const P&y){return inInt(y)||inF(y);}
bool inNS0(const P&y){if(inS0(y)) return false; bool q=false; nbrs(y,[&](const P&z){if(inS0(z)) q=true;}); return q;}
int faceDir(const P&y){for(int i=0;i<d;i++) if(abs(y[i])==r) return i; return -1;}
void walk(vector<P>&pi,int i,int to){ while(pi.back()[i]!=to) pi.push_back(sh(pi.back(),i,to>pi.back()[i]?1:-1)); }
int fit(int x,int R){return x>0?-1:(x<0?1:(rng()&1?1:-1));}
int chooseC(int x,int tau,int R){ if(abs(x-2*tau)<=R&&abs(x+tau)<=R) return -2; return 0; }
int sg(int x){return x>=0?1:-1;}
Link build(const P&a,const P&b,int ca=-1,int cb=-1){ // coordinates relative to x
  Link L; vector<P> fa,fb; nbrs(a,[&](const P&z){if(inS0(z)) fa.push_back(z);}); nbrs(b,[&](const P&z){if(inS0(z)) fb.push_back(z);});
  for(auto&u:fa) for(auto&w:fb) if(u==w){ // case 1
    int i=faceDir(u), si=sg(u[i]); P da=sub(a,u), db=sub(b,u); P v=(da[i]==0)?a:b; if(sub(v,u)[i]!=0) DIE("case 1: both of the first kind");
    L.pi={u}; L.u=u; L.v=v; L.fi=i; L.fs=-si; L.c=-2; L.tag="1"; return L; }
  P A=fa[(ca<0?rng():ca)%fa.size()], B=fb[(cb<0?rng():cb)%fb.size()]; int i=faceDir(A), j=faceDir(B);
  vector<P>&pi=L.pi; pi.push_back(A); vector<int> ord; for(int m=0;m<d;m++) ord.push_back(m); shuffle(ord.begin(),ord.end(),rng);
  if(i==j && A[i]==B[i]){ for(int m:ord) if(m!=i) walk(pi,m,B[m]); L.u=pi[0]; L.v=pi[1]; P e=sub(L.v,L.u); int m=0; while(!e[m]) m++;
    L.fi=i; L.fs=-sg(A[i]); L.c=chooseC(L.u[m],e[m],r-1); L.tag="2a"; return L; }
  if(i==j){ int s=sg(A[i]); walk(pi,i,0); for(int m:ord) if(m!=i) walk(pi,m,B[m]); walk(pi,i,B[i]);
    L.u=A; L.u[i]=5*s; L.v=A; L.v[i]=6*s; int m=ord[0]==i?ord[1]:ord[0]; L.fi=m; L.fs=fit(A[m],r-1); L.c=-2; L.tag="2b"; return L; }
  int si=sg(A[i]), sj=sg(B[j]); int b_=si*B[i], a_=sj*A[j]; // heights of the corner in directions i and j
  walk(pi,i,B[i]); size_t corner=pi.size()-1; for(int m:ord) if(m!=i&&m!=j) walk(pi,m,B[m]); bool same=(pi.size()-1==corner); walk(pi,j,B[j]);
  if(b_< -(r-7)){ L.u=A; L.u[i]=0; L.v=A; L.v[i]=si; L.fi=j; L.fs=fit(A[j],r-1); L.c=-2; L.tag="c1"; }
  else if(!same){ L.u=pi[corner]; L.v=pi[corner+1]; P e=sub(L.v,L.u); int m=0; while(!e[m]) m++; L.fi=i; L.fs=-si; L.c=chooseC(L.u[m],e[m],r-1); L.tag="c2"; }
  else if(a_>= -(r-7)){ L.u=pi[corner]; L.v=sh(L.u,i,si); L.fi=j; L.fs=-sj; L.c=-2; L.tag="c3"; }
  else { L.u=B; L.u[j]=0; L.v=B; L.v[j]=sj; L.fi=i; L.fs=fit(B[i],r-1); L.c=-2; L.tag="c4"; }
  return L; }
void checkLink(const P&a,const P&b,const Link&L){
  vector<P> s; s.push_back(a); for(auto&y:L.pi){ if(!inS0(y)) DIE("pi not in S0"); s.push_back(y);} s.push_back(b);
  unordered_map<K,int> pos; for(size_t t=0;t<s.size();t++){ if(pos.count(key(s[t]))) DIE("repetition"); pos[key(s[t])]=t; }
  for(size_t t=0;t+1<s.size();t++) if(!adj(s[t],s[t+1])) DIE("not a path");
  for(size_t t=0;t<s.size();t++) nbrs(s[t],[&](const P&z){auto q=pos.find(key(z)); if(q!=pos.end()&&abs(q->second-(int)t)!=1) DIE("(5.2) chord");});
  int iu=pos.count(key(L.u))?pos[key(L.u)]:-9, iv=pos.count(key(L.v))?pos[key(L.v)]:-9; if(abs(iu-iv)!=1) DIE("{u,v} is not a step"); if(iu<1||iu>(int)L.pi.size()) DIE("u not in pi");
  auto R=room(L.u,L.v,L.fi,L.fs,L.c); if(R.size()!=20) DIE("room"); P e=sub(L.v,L.u); if(e[L.fi]!=0) DIE("f not orthogonal"); if(L.c<-2||L.c>0) DIE("c");
  for(auto&y:R){ if(!inS0(y)) DIE("U not in S0"); if(pos.count(key(y))) DIE("U meets pi"); nbrs(y,[&](const P&z){ if(!(z==L.u)&&!(z==L.v)&&pos.count(key(z))) DIE("(5.3) N[U] meets pi or a or b"); }); } }
// ---------- mode 2 ----------
typedef unordered_set<K> Set; struct Conf{ Set open; Set zero; K salt; Set one; }; // marks: pseudo-random with density 1/2, 0 on 'zero'
bool mark(const Conf&C,const P&z){K k=key(z); if(C.one.count(k)) return true; if(C.zero.count(k)) return false; K h=(k^C.salt)*0x9E3779B97F4A7C15ULL; h^=h>>29; h*=0xBF58476D1CE4E5B9ULL; h^=h>>32; return h&1;}
bool op(const Conf&C,const P&z){return C.open.count(key(z))>0;}
bool good(const Conf&C,const P&u,const P&v){ P e=sub(v,u); K ku=key(u),kv=key(v); for(int fi=0;fi<d;fi++) if(!e[fi]) for(int fs=-1;fs<=1;fs+=2) for(int c=-2;c<=0;c++){ bool ok=true; for(auto&y:room(u,v,fi,fs,c)){ if(op(C,y)){ok=false;break;} nbrs(y,[&](const P&z){K k=key(z); if(k!=ku&&k!=kv&&C.open.count(k)) ok=false;}); if(!ok) break; } if(ok) return true; } return false; }
bool weak(const Conf&C,const P&z){ vector<P> o; nbrs(z,[&](const P&y){if(op(C,y)) o.push_back(y);}); if(o.size()>=3) return false; if(o.size()<=1) return true; return good(C,z,o[0])||good(C,z,o[1]); }
bool usable(const Conf&C,const P&z){ int m=nrm(z); if(m>n||!op(C,z)) return false; if(m==n||m==0) return true; return !(mark(C,z)&&weak(C,z)); }
bool connect(const Conf&C,vector<P>*path=nullptr){ P o(d,0); if(!op(C,o)) return false; unordered_map<K,K> par; unordered_map<K,P> pt; queue<P> q; q.push(o); par[key(o)]=key(o); pt[key(o)]=o;
  while(!q.empty()){ P z=q.front(); q.pop(); if(nrm(z)==n){ if(path){ path->clear(); K k=key(z); while(true){ path->push_back(pt[k]); if(par[k]==k) break; k=par[k]; } reverse(path->begin(),path->end()); } return true; }
    nbrs(z,[&](const P&y){K k=key(y); if(!par.count(k)&&usable(C,y)){par[k]=key(z); pt[k]=y; q.push(y);}}); } return false; }

vector<P> wander(P z,int steps,int straight){ // random path with straight pieces, biased outwards
  vector<P> W; int i=rnd(0,d-1), s=rnd(0,1)?1:-1; for(int t=0;t<steps&&nrm(z)<=n+7;t++){ W.push_back(z); if(rnd(1,straight)==1){int j=rnd(0,d-1); if(j!=i){i=j; s=rnd(0,1)?1:-1; if(rnd(0,2)&&z[i]) s=sg(z[i]);}} z[i]+=s; } return W; }
void line(vector<P>&W,int i,int to){ while(W.back()[i]!=to) W.push_back(sh(W.back(),i,to>W.back()[i]?1:-1)); }
vector<P> hairpin(){ // two parallel staircases that meet near (m,m): both arms reach the box at one corner
  int m=rnd(26,34), top=m+rnd(26,34); vector<P> W; W.push_back(P(d,0)); int h=d>2?rnd(-3,3):0; if(d>2) line(W,2,h);
  line(W,1,-rnd(1,9)); line(W,0,top+2); line(W,1,top+1); for(int k=top;k>=m;k--){ line(W,1,k); line(W,0,k+1); } line(W,1,m-1); line(W,0,m-1); line(W,1,m+1); line(W,0,m);
  for(int k=m;k<top;k++){ line(W,1,k+2); line(W,0,k+1); } line(W,1,n+7);
  vector<int> pr; for(int i=0;i<d;i++) pr.push_back(i); shuffle(pr.begin(),pr.end(),rng); vector<int> sg_; for(int i=0;i<d;i++) sg_.push_back(rnd(0,1)?1:-1);
  for(auto&z:W){ P y(d); for(int i=0;i<d;i++) y[pr[i]]=sg_[i]*z[i]; z=y; } return W; }
unordered_map<string,long> stat; long nweakx=0;
void modification(const Conf&C,const P&x){ // C^x has a connection, C_x has not
  Conf Cx=C; Cx.open.erase(key(x)); vector<P> g; if(!connect(C,&g)) DIE("no path in C^x");
  P x0; int R; vector<P> Gam,pi; P u; string tag; int nx=nrm(x);
  if(nx>=r+1&&nx<=n-r-1){ x0=x; R=r; int ia=-1,ib=-1; for(size_t t=0;t<g.size();t++){P y=sub(g[t],x); if(inS0(y)||inNS0(y)){ if(ia<0) ia=t; ib=t; }} if(ia<0) DIE("gamma misses the box"); P a=sub(g[ia],x), b=sub(g[ib],x); if(!inNS0(a)||!inNS0(b)||a==b||adj(a,b)) DIE("a,b");
    Link L=build(a,b); checkLink(a,b,L); for(int t=0;t<=ia;t++) Gam.push_back(g[t]); for(size_t t=ib;t<g.size();t++) Gam.push_back(g[t]); for(auto&y:L.pi) pi.push_back(add(y,x)); u=add(L.u,x); tag="bulk "+L.tag; }
  else if(nx<=r){ x0=P(d,0); R=rho; int ib=-1; for(size_t t=0;t<g.size();t++) if(nrm(g[t])<=rho+1){ int q=0; for(int c:g[t]) q+=max(0,abs(c)-rho); if(q<=1) ib=t; } P b=g[ib]; int i=-1; for(int m=0;m<d;m++) if(abs(b[m])==rho+1) i=m; if(i<0) DIE("near 0: b"); int s=sg(b[i]);
    for(size_t t=ib;t<g.size();t++) Gam.push_back(g[t]); pi.push_back(P(d,0)); for(int m=0;m<d;m++) if(m!=i) line(pi,m,b[m]); line(pi,i,s*rho); u=b; u[i]=s*(rho-10); tag="near 0"; }
  else { x0=x; R=rho; vector<int> lo(d),hi(d); for(int i=0;i<d;i++){lo[i]=max(x[i]-rho,-n); hi[i]=min(x[i]+rho,n);} int ia=-1; for(size_t t=0;t<g.size()&&ia<0;t++){ int q=0; for(int i=0;i<d;i++) q+=max(0,max(lo[i]-g[t][i],g[t][i]-hi[i])); if(q<=1) ia=t; } if(ia<0) DIE("near boundary: a"); P a=g[ia]; int i=-1,s=0; for(int m=0;m<d;m++){ if(a[m]==lo[m]-1){i=m;s=1;} if(a[m]==hi[m]+1){i=m;s=-1;} } if(i<0) DIE("near boundary: a in S"); if(nrm(a)>=n) DIE("a in the boundary");
    for(int t=0;t<=ia;t++) Gam.push_back(g[t]); P ap=sh(a,i,s); pi.push_back(ap); if(s*x[i]>=n-r) line(pi,i,s*n); else { if(s*x[i]<=-(n-r)) DIE("near boundary: position"); line(pi,i,ap[i]+12*s); int m=-1; for(int l=0;l<d;l++) if(l!=i&&abs(x[l])>=n-r) m=l; if(m<0) DIE("near boundary: no direction"); line(pi,m,sg(x[m])*n); }
    u=sh(ap,i,5*s); tag="near boundary"; for(size_t t=0;t<pi.size();t++){ if((nrm(pi[t])==n)!=(t+1==pi.size())) DIE("pi and the boundary"); for(int l=0;l<d;l++) if(pi[t][l]<lo[l]||pi[t][l]>hi[l]) DIE("pi not in S"); } }
  int L=R+8; Conf D=Cx; Set piS; for(auto&y:pi) piS.insert(key(y)); vector<K> all(Cx.open.begin(),Cx.open.end()); auto dec=[&](K k){P y(d); for(int i=d-1;i>=0;i--){y[i]=(int)(k%2048)-1024; k/=2048;} return y;};
  for(K k:all){ P y=dec(k); int q=nrm(sub(y,x0)); if(q<=L) D.open.erase(k); if(q<=L+7&&usable(Cx,y)) D.zero.insert(k); }
  for(auto&y:Gam) if(nrm(sub(y,x0))<=L+7){ if(nrm(sub(y,x0))<=L) D.open.insert(key(y)); D.zero.insert(key(y)); } for(auto&y:pi){ D.open.insert(key(y)); D.zero.insert(key(y)); }
  if(nrm(sub(x,x0))+L+7>70) DIE("D > 70"); if(nrm(u)==0||nrm(u)>=n||!piS.count(key(u))) DIE("position of u");
  for(auto&y:Gam) if(!usable(D,y)) DIE("Gamma not in V'"); for(auto&y:pi) if(!usable(D,y)) DIE("pi not in V'");
  for(K k:D.open) if(!piS.count(k)){ P y=dec(k); if(usable(D,y)&&!usable(Cx,y)) DIE("V' minus pi not in V_x"); }
  if(!weak(D,u)) DIE("u not weak"); if(!connect(D)) DIE("no connection with mark 0"); D.zero.erase(key(u)); D.one.insert(key(u)); if(usable(D,u)) DIE("u not deleted"); if(connect(D)) DIE("connection with mark 1"); stat[tag]++; }
int main(int argc,char**argv){ string mode=argv[1]; d=atoi(argv[2]); long N=atol(argv[3]); rng.seed(atoi(argv[4]));
  if(mode=="links"){ // pairs a,b: everywhere, and close to each other near edges and corners
    vector<P> all; auto randNS0=[&](bool corner){ while(true){ P y(d); for(int i=0;i<d;i++) y[i]=corner?(rnd(0,3)?rnd(16,21):rnd(-20,20)):rnd(-20,20); if(rnd(0,1)){ int i=rnd(0,d-1); y[i]=rnd(0,1)||corner?21:-21; } else { int i=rnd(0,d-1),j=rnd(0,d-1); if(i==j) continue; y[i]=corner||rnd(0,1)?20:-20; y[j]=corner||rnd(0,1)?20:-20; } if(inNS0(y)) return y; } };
    if(d==2){ for(int i=-21;i<=21;i++) for(int j=-21;j<=21;j++){P y={i,j}; if(inNS0(y)) all.push_back(y);} long c=0; for(auto&a:all) for(auto&b:all) if(!(a==b)&&!adj(a,b)) for(int p=0;p<2;p++) for(int q=0;q<2;q++){ Link L=build(a,b,p,q); checkLink(a,b,L); stat[L.tag]++; c++; } printf("d=2: all %ld pairs/choices of a,b in N(S0), |N(S0)| = %zu\n",c,all.size()); }
    else for(long t=0;t<N;t++){ bool cor=t%4!=0; P a=randNS0(cor), b; if(t%2){ do{ b=a; for(int k=rnd(2,6);k>0;k--) b[rnd(0,d-1)]+=rnd(0,1)?1:-1; }while(!inNS0(b)); } else b=randNS0(cor); if(a==b||adj(a,b)) continue; Link L=build(a,b); checkLink(a,b,L); stat[L.tag]++; }
  } else { long done=0; while(done<N){ Conf C; C.salt=rng(); vector<P> W=rnd(0,2)?wander(P(d,0),6000,rnd(1,12)):hairpin(); for(auto&z:W) C.open.insert(key(z)); int ex=rnd(0,4); for(int e=0;e<ex;e++){ P z(d); for(auto&c:z) c=rnd(-60,60); for(auto&y:wander(z,400,rnd(2,12))) C.open.insert(key(y)); }
      int noise=rnd(0,60); for(int e=0;e<noise;e++){ P z=W[rng()%W.size()]; for(auto&c:z) c+=rnd(-7,7); C.open.insert(key(z)); }
      for(int pass=0;pass<3;pass++) for(auto&z:W) if(nrm(z)<n&&nrm(z)>0&&!C.zero.count(key(z))&&mark(C,z)&&weak(C,z)){ if(rnd(1,10)<=8||pass==2) C.zero.insert(key(z)); else { P y=z; y[rnd(0,d-1)]+=rnd(0,1)?1:-1; C.open.insert(key(y)); } }
      vector<P> g; if(!connect(C,&g)) continue; int found=0; for(int t=0;t<200&&found<6;t++){ P x=g[rng()%g.size()]; int w=rnd(0,5); if(w==0) x=g[rng()%min<size_t>(g.size(),25)]; if(w==1) x=g[g.size()-1-rng()%min<size_t>(g.size(),25)]; if(w>=3){ vector<P> cand; nbrs(x,[&](const P&y){ if(op(C,y)&&find(g.begin(),g.end(),y)==g.end()) cand.push_back(y); }); if(cand.empty()) continue; x=cand[rng()%cand.size()]; } if(!op(C,x)) continue; Conf Cx=C; Cx.open.erase(key(x)); if(connect(Cx)) continue; found++; bool on=false; for(auto&y:g) if(y==x) on=true; if(!on) nweakx++; modification(C,x); done++; } } printf("d=%d: %ld pivotal sites treated, %ld of them not on gamma (they act only through weakness)\n",d,done,nweakx); }
  vector<string> ks; for(auto&q:stat) ks.push_back(q.first); sort(ks.begin(),ks.end()); for(auto&k:ks) printf("   case %-14s %ld\n",k.c_str(),stat[k]); printf("all checks passed\n"); }
