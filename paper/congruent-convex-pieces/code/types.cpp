// Curated by Paata Ivanisvili
// All combinatorial types of a dissection of a triangle into n convex pieces, given by the dual graph:
// plane 3-connected graphs on n+3 vertices with a marked triangular face (the three outer sides 0,1,w),
// such that every other vertex (a piece) has degree >= k.  Usage: ./types n k > file
// Method: (1) all simple triangulations of the sphere with N=n+3 vertices, by edge flips from one of them (Wagner's theorem);
// (2) mark a face; (3) delete edges one at a time (never an edge of the marked face), keeping 3-connectedness and degrees >= k.
// Every wanted graph is reached: if a face is not a triangle, a diagonal of it can be added, and all conditions are kept.
// Output: one line per marked graph: the rotation system (ccw neighbours) in canonical numbering; the marked face lies to the
// left of the directed edge 0->1.
#include <bits/stdc++.h>
using namespace std;
typedef vector<vector<int>> Rot;
static int N,n,k;
static string code(const Rot&R,int u,int v,int dir){           // BFS code from the directed edge u->v, orientation dir
  vector<int> num(R.size(),-1),ord,ent(R.size()); string s;
  num[u]=0;ord.push_back(u);ent[u]=v;
  for(size_t q=0;q<ord.size();q++){int x=ord[q];int d=R[x].size();
    int p=find(R[x].begin(),R[x].end(),ent[x])-R[x].begin();
    for(int t=0;t<d;t++){int y=R[x][((p+dir*t)%d+d)%d];
      if(num[y]<0){num[y]=ord.size();ord.push_back(y);ent[y]=x;}
      s.push_back('a'+num[y]);}
    s.push_back('|');}
  return s;}
static Rot decode(const string&s){Rot R(1);for(char c:s){if(c=='|')R.push_back({});else R.back().push_back(c-'a');}R.pop_back();return R;}
static int idx(const vector<int>&a,int x){return find(a.begin(),a.end(),x)-a.begin();}
static int pred(const Rot&R,int v,int u){int d=R[v].size();return R[v][(idx(R[v],u)+d-1)%d];}   // next vertex of the face left of u->v
static string canonFree(const Rot&R){string b;for(int u=0;u<(int)R.size();u++)for(int v:R[u])for(int d:{1,-1}){string s=code(R,u,v,d);if(b.empty()||s<b)b=s;}return b;}
// marked face: left of a->b->c->a
static string canonMarked(const Rot&R,int a,int b,int c){string best;int o[3]={a,b,c};
  for(int i=0;i<3;i++){string s=code(R,o[i],o[(i+1)%3],1);if(best.empty()||s<best)best=s;
    s=code(R,o[(i+1)%3],o[i],-1);if(s<best)best=s;}
  return best;}
static bool conn3(const Rot&R){int M=R.size();vector<unsigned> ad(M,0);for(int i=0;i<M;i++)for(int y:R[i])ad[i]|=1u<<y;unsigned all=(1u<<M)-1;
  for(int a=0;a<M;a++)for(int b=a+1;b<M;b++){unsigned rem=all&~(1u<<a)&~(1u<<b),seen=rem&-rem,fr=seen;
    while(fr){int x=__builtin_ctz(fr);fr&=fr-1;unsigned nw=ad[x]&rem&~seen;seen|=nw;fr|=nw;}
    if(seen!=rem)return false;}
  return true;}
int main(int argc,char**argv){n=atoi(argv[1]);k=atoi(argv[2]);N=n+3;
  // start: vertex 0 and 1 joined to a path 2..N-1 (stacked triangulation), built by inserting vertices into faces
  Rot R(4);R[0]={1,2,3};R[1]={0,3,2};R[2]={0,1,3};R[3]={0,2,1};
  while((int)R.size()<N){int a=0,b=R[0][0],c=pred(R,b,a);int x=R.size();           // face left of a->b->c
    auto ins=[&](int v,int before){int i=idx(R[v],before);R[v].insert(R[v].begin()+i+1,x);};
    // the new neighbour of v lies between its two neighbours on the face: ccw after the outgoing one
    ins(a,b);ins(b,c);ins(c,a);R.push_back({a,b,c});}
  // consistency: Euler
  auto faces=[&](const Rot&Q){set<pair<int,int>> s;int f=0;for(int u=0;u<(int)Q.size();u++)for(int v:Q[u])if(!s.count({u,v})){f++;int a=u,b=v;while(!s.count({a,b})){s.insert({a,b});int c=pred(Q,b,a);a=b;b=c;}}return f;};
  assert(faces(R)==2*N-4);
  set<string> T;deque<string> Q;string c0=canonFree(R);T.insert(c0);Q.push_back(c0);
  while(!Q.empty()){Rot A=decode(Q.front());Q.pop_front();
    for(int u=0;u<N;u++)for(int v:A[u])if(u<v){int w=pred(A,v,u),x=pred(A,u,v);           // triangles u v w and v u x
      if(find(A[w].begin(),A[w].end(),x)!=A[w].end())continue;
      Rot B=A;B[u].erase(B[u].begin()+idx(B[u],v));B[v].erase(B[v].begin()+idx(B[v],u));
      // at w the neighbours u,v are consecutive (ccw: u then v?)  insert x between them; same at x
      auto between=[&](int p,int q,int r,int y){int d=B[p].size();int i=idx(B[p],q),j=idx(B[p],r);if((i+1)%d==j)B[p].insert(B[p].begin()+i+1,y);else{assert((j+1)%d==i);B[p].insert(B[p].begin()+j+1,y);}};
      if(B[u].size()<3||B[v].size()<3)continue;
      between(w,u,v,x);between(x,u,v,w);
      string s=canonFree(B);if(T.insert(s).second)Q.push_back(s);}}
  for(auto&s:T)assert(faces(decode(s))==2*N-4);
  fprintf(stderr,"N=%d triangulations: %zu\n",N,T.size());
  set<string> cur;long total=0;
  for(auto&s:T){Rot A=decode(s);for(int u=0;u<N;u++)for(int v:A[u]){int w=pred(A,v,u);if(u>v||u>w)continue;   // each face once
      bool ok=true;for(int y=0;y<N&&ok;y++)if(y!=u&&y!=v&&y!=w&&(int)A[y].size()<k)ok=false;
      if(ok)cur.insert(canonMarked(A,u,v,w));}}
  for(int e=3*N-6;!cur.empty();e--){fprintf(stderr,"edges %d: marked graphs %zu\n",e,cur.size());total+=cur.size();
    set<string> nx;
    for(auto&s:cur){puts(s.c_str());Rot A=decode(s);int w=pred(A,1,0);
      for(int u=0;u<N;u++)for(int v:A[u])if(u<v){bool ou=(u==0||u==1||u==w),ov=(v==0||v==1||v==w);if(ou&&ov)continue;
        if((int)A[u].size()<=(ou?3:max(3,k))||(int)A[v].size()<=(ov?3:max(3,k)))continue;
        Rot B=A;B[u].erase(B[u].begin()+idx(B[u],v));B[v].erase(B[v].begin()+idx(B[v],u));
        if(!conn3(B))continue;
        nx.insert(canonMarked(B,0,1,w));}}
    cur.swap(nx);}
  fprintf(stderr,"total marked graphs: %ld\n",total);}
