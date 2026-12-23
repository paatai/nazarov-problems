// Curated by Paata Ivanisvili
// Audit of Lemma 3 (staircases). Own program, written from the statement; nothing is taken from code_A/.
//   g++ -O2 -std=c++17 -o staircase_check staircase_check.cpp ; ./staircase_check loads | ./staircase_check chains d m1 m2 [reps]
// Part "loads": the flow of 3.3 far away from the coordinate hyperplanes depends only on the vector u=(u_k), k != i. For all u with
//   min u <= 5 and entries <= U the load l(u) is computed from the recursion (predecessors u-(1,..,1)-e_j) and compared with the bounds of the text.
// Part "chains": for all sites of L_m (all signs, zero coordinates included) a maximal family of disjoint chains is computed by max-flow
//   (random order of the arcs), and the family of staircases is checked against (i), (ii) of Lemma 3, from the definitions.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <map>
#include <array>
#include <random>
#include <algorithm>
#include <unordered_map>
#include <unordered_set>
using namespace std;
typedef array<int,7> P; static int d;
static int nrm(const P&x){int s=0;for(int i=0;i<d;i++)s+=abs(x[i]);return s;}
static int imax(const P&x){int b=0;for(int i=1;i<d;i++)if(abs(x[i])>abs(x[b]))b=i;return b;}   // smallest index with maximal |x_i|
static int sg(int a){return a>0?1:(a<0?-1:0);}
static P phi(P x){int i=imax(x);x[i]-=sg(x[i]);return x;}
static int lev(const P&x){int i=imax(x),r=1<<30;for(int k=0;k<d;k++)if(k!=i)r=min(r,abs(x[i])-abs(x[k])-(k<i?1:0));return r;}
static long key(const P&x){long h=0;for(int i=0;i<d;i++)h=h*1024+(x[i]+512);return h;}
static bool nb(const P&a,const P&b){int s=0;for(int i=0;i<d;i++)s+=abs(a[i]-b[i]);return s==1;}
struct Flow{ struct E{int to,cap;}; vector<E> e; vector<vector<int>> g; vector<int> lv,it; int S,T;
  Flow(int n):g(n),lv(n),it(n){} void add(int a,int b){g[a].push_back(e.size());e.push_back({b,1});g[b].push_back(e.size());e.push_back({a,0});}
  bool bfs(){fill(lv.begin(),lv.end(),-1);vector<int>q={S};lv[S]=0;for(size_t h=0;h<q.size();h++)for(int k:g[q[h]])if(e[k].cap&&lv[e[k].to]<0){lv[e[k].to]=lv[q[h]]+1;q.push_back(e[k].to);}return lv[T]>=0;}
  bool dfs(int u){if(u==T)return true;for(int&i=it[u];i<(int)g[u].size();i++){int k=g[u][i];if(e[k].cap&&lv[e[k].to]==lv[u]+1&&dfs(e[k].to)){e[k].cap--;e[k^1].cap++;return true;}}return false;}
  int run(){int f=0;while(bfs()){fill(it.begin(),it.end(),0);while(dfs(S))f++;}return f;} };
static void sites(int m,vector<P>&out){P x{};struct R{static void go(int i,int rest,P&x,vector<P>&o){if(i==d-1){x[i]=rest;o.push_back(x);if(rest){x[i]=-rest;o.push_back(x);}return;}for(int a=-rest;a<=rest;a++){x[i]=a;go(i+1,rest-abs(a),x,o);}}};R::go(0,m,x,out);}
static int loads(){ int bad=0; puts("loads of the flow of 3.3 (difference vectors u, no coordinate near 0); bounds of the text: h=1: 1-1/(2n), h=2: 1, h=3: 1-1/(4n^2), h=4: 1, h=5: 1");
  for(int n=1;n<=5;n++){ int U= n<=3?60:(n==4?24:14); double kap=1.0/(16*n*n),lam=1+kap; auto psi=[&](int t){return t==0?1.0:pow(lam,1-t);};
    long tot=1;for(int i=0;i<n;i++)tot*=U+1; vector<float> dummy; vector<double> L(tot,-1); double mx[6]={0,0,0,0,0,0}; vector<int>u(n);
    auto idx=[&](const vector<int>&v){long k=0;for(int a:v)k=k*(U+1)+a;return k;};
    for(int h=0;h<=5;h++) for(long c=0;c<tot;c++){ long t=c;int mn=1<<30;for(int i=n-1;i>=0;i--){u[i]=t%(U+1);t/=U+1;mn=min(mn,u[i]);} if(mn!=h)continue; if(h==0){L[c]=1;continue;}
        double s=0; for(int j=0;j<n;j++){ vector<int>v=u;bool ok=true;for(int i=0;i<n;i++){v[i]-=1+(i==j);if(v[i]<0)ok=false;} if(!ok)continue; int lx=*min_element(v.begin(),v.end()); if(lx>3)continue; double Psi=0;for(int a:v)Psi+=psi(a-lx); s+=L[idx(v)]*psi(v[j]-lx)/Psi; } L[c]=s; mx[h]=max(mx[h],s);}
    double b[6]={1,1-1.0/(2*n),1,1-1.0/(4.0*n*n),1,1}; printf("  d=%d (n=%d, entries <= %d): max load",n+1,n,U); for(int h=1;h<=5;h++){printf("  h=%d: %.6f (<= %.6f)",h,mx[h],b[h]); if(mx[h]>b[h]+1e-12)bad++;} puts(""); }
  printf("  violations: %d\n",bad); return bad; }
static bool chains(int m,mt19937&G,bool quiet){ vector<P> A; sites(m,A); unordered_map<long,int> id; vector<int> lv(A.size()); vector<int> V; for(size_t i=0;i<A.size();i++){lv[i]=lev(A[i]);if(lv[i]<=5){id[key(A[i])]=V.size();V.push_back(i);}} int n=V.size(); Flow F(2*n+2);F.S=2*n;F.T=2*n+1; vector<int> ord(n);for(int i=0;i<n;i++)ord[i]=i;shuffle(ord.begin(),ord.end(),G); int D=0;
  for(int a:ord){const P&x=A[V[a]];int l=lv[V[a]];F.add(2*a,2*a+1);if(l==0){F.add(F.S,2*a);D++;} if(l>=4)F.add(2*a+1,F.T); if(l<=3){int i=imax(x);vector<int>ks;for(int k=0;k<d;k++)if(k!=i&&x[k])ks.push_back(k);shuffle(ks.begin(),ks.end(),G);for(int k:ks){P y=x;y[i]+=sg(x[i]);y[k]-=sg(x[k]);auto it=id.find(key(y));if(it==id.end()){puts("MOVE LEAVES THE SET");return false;}F.add(2*a+1,2*it->second);}}}
  for(auto&g:F.g)shuffle(g.begin(),g.end(),G); int f=F.run(); long Lm=A.size();
  if(f<D){printf("  d=%d m=%d |L_m|=%ld |D_m|=%d: only %d disjoint chains\n",d,m,Lm,D,f);return false;}
  // read off the chains and check the lemma from the definitions
  unordered_set<long> onx,ony; int minq=99,maxq=0; bool ok=true; for(int a=0;a<n;a++)if(lv[V[a]]==0){ vector<P> xs={A[V[a]]}; int c=a; while(true){int nx=-1;for(int k:F.g[2*c+1])if(!(k&1)&&F.e[k].cap==0){int t=F.e[k].to;if(t==F.T)nx=-2;else if(t!=2*c)nx=t/2;} if(nx==-2)break; if(nx<0){puts("  broken chain");return false;} c=nx;xs.push_back(A[V[c]]);}
      int q=xs.size()-1;minq=min(minq,q);maxq=max(maxq,q); if(q<2)ok=false; for(int j=0;j<=q;j++){ if(!onx.insert(key(xs[j])).second)ok=false; if(nrm(xs[j])!=m||lev(xs[j])>5)ok=false; if(j){P y=phi(xs[j]);if(nrm(y)!=m-1||!nb(y,xs[j])||!nb(y,xs[j-1])||!ony.insert(key(y)).second)ok=false;}} }
  for(auto&x:A)if(!onx.count(key(x))){P y=phi(x);if(nrm(y)!=m-1||!nb(x,y)||!ony.insert(key(y)).second)ok=false;}   // (i): distinct and off the staircases
  if(!quiet||!ok)printf("  d=%d m=%d |L_m|=%ld |D_m|=%d: %d staircases, q from %d to %d, Lemma 3 %s\n",d,m,Lm,D,f,minq,maxq,ok?"holds":"FAILS"); return ok; }
int main(int c,char**v){ puts("Curated by Paata Ivanisvili"); if(c>1&&!strcmp(v[1],"loads"))return loads()?1:0; d=atoi(v[2]);int a=atoi(v[3]),b=atoi(v[4]),rep=c>5?atoi(v[5]):1;mt19937 G(20261222); int last=-1; for(int m=a;m<=b;m++)for(int r=0;r<rep;r++)if(!chains(m,G,m!=a&&m!=b))last=m; printf("d=%d, %d <= m <= %d, %d random families each: largest m without a full family: %d (-1: none)\n",d,a,b,rep,last); }
