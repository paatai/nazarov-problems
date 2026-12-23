// Curated by Paata Ivanisvili
// Usage: ./search n k < types_file        (types_file from ./types n k)
// For every marked graph: all choices of flat angles, all labellings of the corners of the pieces by the corners of the prototile
// (rotations and reflections; the first piece gets the identity labelling), subject to exact necessary conditions:
//  (A) angles: the angle sums at all vertices, the sum of the angles of the prototile, 0 < angle < 180;
//  (S) sides: on every maximal chain of collinear segments both sides have the same length, the points on it come in the right
//      order, the three outer sides are equal, all sides of the prototile are positive.
// Units: 60 degrees = 1.  All arithmetic is exact (integers / rationals with overflow checks).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
typedef vector<vector<int>> Rot;
static int n,k,N;
static ll gcdll(ll a,ll b){a=a<0?-a:a;b=b<0?-b:b;while(b){ll t=a%b;a=b;b=t;}return a;}
static ll chk(LL x){assert(x<(LL)4e18&&x>-(LL)4e18);return (ll)x;}
struct Fr{ll p,q;Fr(ll a=0,ll b=1){if(b<0){a=-a;b=-b;}ll g=gcdll(a,b);if(g==0)g=1;p=a/g;q=b/g;}};
static Fr operator+(Fr a,Fr b){LL q=(LL)a.q*b.q,p=(LL)a.p*b.q+(LL)b.p*a.q;return Fr(chk(p),chk(q));}
static Fr operator-(Fr a,Fr b){return a+Fr(-b.p,b.q);}
static Fr operator*(Fr a,Fr b){ll g=gcdll(a.p,b.q),h=gcdll(b.p,a.q);if(!g)g=1;if(!h)h=1;return Fr(chk((LL)(a.p/g)*(b.p/h)),chk((LL)(a.q/h)*(b.q/g)));}
static Fr inv(Fr a){return Fr(a.q,a.p);}
static bool zero(Fr a){return a.p==0;}
typedef vector<Fr> Row; typedef vector<Row> Mat;
// add a row (length c+1: coefficients | right side) to a reduced row echelon matrix; returns false if inconsistent
static bool addRow(Mat&M,Row r,int c){
  for(auto&m:M){int p=0;while(zero(m[p]))p++;if(!zero(r[p])){Fr f=r[p];for(int j=0;j<=c;j++)r[j]=r[j]-f*m[j];}}
  int p=0;while(p<c&&zero(r[p]))p++;
  if(p==c)return zero(r[c]);
  Fr f=inv(r[p]);for(auto&x:r)x=x*f;
  for(auto&m:M)if(!zero(m[p])){Fr g=m[p];for(int j=0;j<=c;j++)m[j]=m[j]-g*r[j];}
  M.push_back(r);sort(M.begin(),M.end(),[&](const Row&a,const Row&b){int i=0,j=0;while(zero(a[i]))i++;while(zero(b[j]))j++;return i<j;});
  return true;}
// strict linear inequalities sum c_j y_j + c_d > 0 : solvable?  exact Fourier-Motzkin on primitive integer vectors
static bool strictFeasible(vector<vector<ll>> I,int d){
  auto norm=[&](vector<ll>&v){ll g=0;for(ll x:v)g=gcdll(g,x);if(g>1)for(ll&x:v)x/=g;};
  for(auto&v:I)norm(v);
  for(int e=d-1;e>=0;e--){set<vector<ll>> Z;vector<vector<ll>>P,Q;
    for(auto&v:I){if(v[e]>0)P.push_back(v);else if(v[e]<0)Q.push_back(v);else Z.insert(v);}
    for(auto&a:P)for(auto&b:Q){vector<ll> w(d+1);for(int j=0;j<=d;j++)w[j]=chk((LL)a[j]*(-b[e])+(LL)b[j]*a[e]);norm(w);Z.insert(w);}
    I.assign(Z.begin(),Z.end());}
  for(auto&v:I)if(v[d]<=0)return false;
  return true;}
// feasibility of  rows*(coeffs|const) > 0 on the solution set of M (c unknowns)
static bool feasible(const Mat&M,int c,const vector<Row>&ineq){
  vector<int> piv,fre;{size_t i=0;for(int j=0;j<c;j++){if(i<M.size()&&[&]{int p=0;while(zero(M[i][p]))p++;return p==j;}()){piv.push_back(j);i++;}else fre.push_back(j);}}
  int d=fre.size();vector<vector<ll>> I;
  for(auto&r:ineq){Row w(d+1);w[d]=r[c];for(int j=0;j<d;j++)w[j]=r[fre[j]];
    for(size_t i=0;i<piv.size();i++)if(!zero(r[piv[i]])){Fr f=r[piv[i]];w[d]=w[d]+f*M[i][c];for(int j=0;j<d;j++)w[j]=w[j]-f*M[i][fre[j]];}
    ll l=1;for(auto&x:w)l=chk((LL)l/gcdll(l,x.q)*x.q);vector<ll> v;for(auto&x:w)v.push_back(chk((LL)x.p*(l/x.q)));I.push_back(v);}
  return strictFeasible(I,d);}
static string show(const Mat&M,int c){string s;for(auto&r:M){s+="[";for(int j=0;j<=c;j++){s+=to_string(r[j].p);if(r[j].q!=1)s+="/"+to_string(r[j].q);s+=j<c-1?" ":(j==c-1?" | ":"]");}}return s;}
// ---- cache of the affine angle spaces
static vector<Mat> spaces;static unordered_map<string,int> spid;static vector<unordered_map<ll,int>> trans;
static int spaceId(const Mat&M){string s=show(M,k);auto it=spid.find(s);if(it!=spid.end())return it->second;int id=-1;
  vector<Row> I;for(int j=0;j<k;j++){Row a(k+1),b(k+1);a[j]=Fr(1);b[j]=Fr(-1);b[k]=Fr(3);I.push_back(a);I.push_back(b);}
  if(feasible(M,k,I)){id=spaces.size();spaces.push_back(M);trans.push_back({});}
  spid[s]=id;return id;}
static int step(int sp,const int*m,int rhs){ll key=rhs;for(int j=0;j<k;j++)key=key*32+m[j];
  auto it=trans[sp].find(key);if(it!=trans[sp].end())return it->second;
  Row r(k+1);for(int j=0;j<k;j++)r[j]=Fr(m[j]);r[k]=Fr(rhs);Mat M=spaces[sp];int id=-1;if(addRow(M,r,k))id=spaceId(M);
  trans[sp][key]=id;return id;}
static int idx(const vector<int>&a,int x){return find(a.begin(),a.end(),x)-a.begin();}
struct Tile{int v;vector<int> nb,f;vector<int> flat;vector<int> cor;};   // boundary ccw: edge to nb[0], vertex f[0], edge to nb[1], ...
static long nPat=0,nLeaf=0,nSide=0,nNodes=0;
static map<string,long> surv;static map<string,string> example;
int main(int argc,char**argv){n=atoi(argv[1]);k=atoi(argv[2]);N=n+3;bool verbose=argc>3;
  Mat M0;{Row r(k+1,Fr(1));r[k]=Fr(3*(k-2));addRow(M0,r,k);}int sp0=spaceId(M0);
  string line;long gi=0;
  while(getline(cin,line)){gi++;Rot R(1);for(char c:line){if(c=='|')R.push_back({});else R.back().push_back(c-'a');}R.pop_back();
    assert((int)R.size()==N);
    // faces
    map<pair<int,int>,int> face;vector<vector<int>> F;
    for(int u=0;u<N;u++)for(int v:R[u])if(!face.count({u,v})){int a=u,b=v;vector<int> cyc;while(!face.count({a,b})){face[{a,b}]=F.size();cyc.push_back(a);int d=R[b].size();int c=R[b][(idx(R[b],a)+d-1)%d];a=b;b=c;}F.push_back(cyc);}
    int inf=face[{0,1}];assert(F[inf].size()==3);int w=-1;for(int x:F[inf])if(x!=0&&x!=1)w=x;
    auto outer=[&](int x){return x==0||x==1||x==w;};
    int nF=F.size();vector<int> bd(nF,0);for(int f=0;f<nF;f++)for(int x:F[f])if(outer(x))bd[f]++;
    vector<Tile> T;for(int v=0;v<N;v++)if(!outer(v)){Tile t;t.v=v;t.nb=R[v];for(int x:R[v])t.f.push_back(face[{v,x}]);for(int f:t.f)assert(f!=inf);T.push_back(t);}
    // order of the pieces: greedy, many already seen vertices first
    {vector<Tile> O;vector<char> used(n,0);set<int> seen;
      for(int s=0;s<n;s++){int best=-1;double bs=-1;for(int i=0;i<n;i++)if(!used[i]){double sc=0;for(int f:T[i].f){int left=0;for(int x:F[f])if(!outer(x)){for(int j=0;j<n;j++)if(T[j].v==x&&!used[j])left++;}
            if(left==1)sc+=100;else if(seen.count(f))sc+=10.0/left;if(s==0&&bd[f]==2)sc+=1000;}
          if(sc>bs){bs=sc;best=i;}}
        used[best]=1;O.push_back(T[best]);for(int f:T[best].f)seen.insert(f);}
      T=O;}
    // flat choices
    vector<int> flatAt(nF,-1);
    function<void(int)> chooseFlat;
    auto process=[&](){nPat++;
      for(auto&t:T){t.cor.clear();for(int i=0;i<(int)t.f.size();i++)if(flatAt[t.f[i]]!=t.v)t.cor.push_back(i);assert((int)t.cor.size()==k);}
      vector<int> need(nF,0),rhs(nF,0);
      for(int f=0;f<nF;f++)if(f!=inf){rhs[f]=bd[f]==2?1:(bd[f]==1?3:(flatAt[f]>=0?3:6));}
      for(auto&t:T)for(int i:t.cor)need[t.f[i]]++;
      for(int f=0;f<nF;f++)if(f!=inf&&need[f]==0)return;
      // chains of collinear segments; an edge of the graph = a segment.  half-segments: (vertex x, index i in R[x])
      // link[(x,i)] : for the flat element x at the vertex between nb i and i+1
      // elements: pieces and outer sides
      struct Side{int t;int s;};                                     // piece index in T, side slot (between cor[s] and cor[s+1])
      vector<int> tix(N,-1);for(int i=0;i<n;i++)tix[T[i].v]=i;
      auto slot=[&](int x,int y){int i=tix[x];int e=idx(T[i].nb,y);int d=T[i].nb.size();  // edge e lies after vertex f[e-1], before f[e]
        int s=-1;for(int j=0;j<k;j++){int a=T[i].cor[j],b=T[i].cor[(j+1)%k];int p=a;while(p!=b){p=(p+1)%d;if(p==e)s=j;}}
        assert(s>=0);return s;};
      auto isFlat=[&](int x,int f){return outer(x)?bd[f]==1:flatAt[f]==x;};
      struct Chain{bool out;vector<vector<Side>> side;vector<int> brk;};   // side[0], side[1]; brk[i]: which side breaks at the i-th inner point
      vector<Chain> chains;set<pair<int,int>> done;
      for(int x=0;x<N;x++)for(int y:R[x]){if(outer(x)&&outer(y))continue;if(done.count({x,y})||done.count({y,x}))continue;
        // directed representation: left element A, right element B; the segment is crossed by the graph edge A-B.  move "forward" = towards the face left of A->B
        int A=x,B=y;
        // go backwards to the start
        auto fwd=[&](int&a,int&b)->int{int f=face[{a,b}];         // the end point of the segment: face to the left of a->b
          int da=R[a].size(),db=R[b].size();
          if(isFlat(a,f)){b=R[a][(idx(R[a],b)+1)%da];return 1;}     // a passes, b breaks
          if(isFlat(b,f)){a=R[b][(idx(R[b],a)+db-1)%db];return 0;}  // b passes, a breaks
          return -1;};
        {int a=B,b=A;while(fwd(a,b)>=0)if(a==B&&b==A)return;A=b;B=a;}   // backwards; a closed chain of collinear segments is impossible
        Chain c;c.side.resize(2);auto put=[&](int s,int e,int other){if(outer(e))return;Side z{tix[e],slot(e,other)};if(c.side[s].empty()||c.side[s].back().t!=z.t||c.side[s].back().s!=z.s)c.side[s].push_back(z);};
        while(true){done.insert({A,B});put(0,A,B);put(1,B,A);int r=fwd(A,B);if(r<0)break;c.brk.push_back(r);}
        c.out=outer(A)||outer(B);chains.push_back(c);}
      // labels: lab=2r+s ; corner j -> r+j or r-j ; side slot j -> r+j or r-j-1
      auto cl=[&](int lab,int j){int r=lab/2;return lab%2?((r-j)%k+k)%k:(r+j)%k;};
      auto sl=[&](int lab,int j){int r=lab/2;return lab%2?((r-j-1)%k+k)%k:(r+j)%k;};
      vector<int> L(n,0);vector<array<int,8>> m(nF);for(auto&a:m)a.fill(0);vector<int> rem=need;
      function<void(int,int)> dfs=[&](int t,int sp){nNodes++;
        if(t==n){nLeaf++;
          Mat S;bool ok=true;vector<Row> I;for(int j=0;j<k;j++){Row a(k+1);a[j]=Fr(1);I.push_back(a);}
          vector<Row> outs;
          for(auto&c:chains){Row tot[2];for(int s=0;s<2;s++){tot[s]=Row(k+1);}
            // partial sums
            Row last(k+1);size_t p[2]={0,0};Row cum[2]={Row(k+1),Row(k+1)};
            for(size_t i=0;i<=c.brk.size();i++){int s;if(i<c.brk.size()){s=c.brk[i];}else s=c.side[0].empty()?1:0;
              auto&z=c.side[s][p[s]++];cum[s][sl(L[z.t],z.s)]=cum[s][sl(L[z.t],z.s)]+Fr(1);
              Row df(k+1);for(int j=0;j<k;j++)df[j]=cum[s][j]-last[j];I.push_back(df);last=cum[s];}
            if(c.out){outs.push_back(last);}
            else{int s=1;assert(p[1]+1==c.side[1].size());auto&z=c.side[s][p[s]++];cum[s][sl(L[z.t],z.s)]=cum[s][sl(L[z.t],z.s)]+Fr(1);
              Row df(k+1);for(int j=0;j<k;j++)df[j]=cum[1][j]-cum[0][j];if(!addRow(S,df,k)){ok=false;break;}}
            assert(p[0]==c.side[0].size()&&p[1]==c.side[1].size());}
          assert(!ok||outs.size()==3);
          if(ok)for(int i=1;i<3&&ok;i++){Row df(k+1);for(int j=0;j<k;j++)df[j]=outs[i][j]-outs[0][j];ok=addRow(S,df,k);}
          if(ok&&(int)S.size()<k&&feasible(S,k,I)){nSide++;
            string key="A "+show(spaces[sp],k)+"  S "+show(S,k);surv[key]++;
            if(!example.count(key)||verbose){string e=line+" flats:";for(int f=0;f<nF;f++)if(flatAt[f]>=0){e+=" ";e+=char('a'+flatAt[f]);e+="(";for(int x:F[f])e+=char('a'+x);e+=")";}e+=" labels:";for(int i=0;i<n;i++){e+=" ";e+=char('a'+T[i].v);e+=":";for(int j=0;j<k;j++)e+=char('1'+cl(L[i],j));e+="@";for(int j=0;j<k;j++){e+=j?",":"";for(int x:F[T[i].f[T[i].cor[j]]])e+=char('a'+x);}}
              example[key]=e;if(verbose)printf("%s\n   %s\n",key.c_str(),e.c_str());}}
          return;}
        for(int lab=0;lab<(t==0?1:2*k);lab++){L[t]=lab;int s2=sp;auto&tt=T[t];
          for(int j=0;j<k;j++){int f=tt.f[tt.cor[j]];m[f][cl(lab,j)]++;rem[f]--;}
          for(int j=0;j<k&&s2>=0;j++){int f=tt.f[tt.cor[j]];if(rem[f]==0)s2=step(s2,m[f].data(),rhs[f]);}
          if(s2>=0)dfs(t+1,s2);
          for(int j=0;j<k;j++){int f=tt.f[tt.cor[j]];m[f][cl(lab,j)]--;rem[f]++;}}};
      dfs(0,sp0);};
    chooseFlat=[&](int t){if(t==n){process();return;}
      int d=T[t].f.size(),q=d-k;vector<int> c;for(int i=0;i<d;i++)if(bd[T[t].f[i]]==0&&flatAt[T[t].f[i]]<0)c.push_back(i);
      if((int)c.size()<q)return;
      vector<int> sel(c.size(),0);fill(sel.begin(),sel.begin()+q,1);
      do{for(size_t i=0;i<c.size();i++)if(sel[i])flatAt[T[t].f[c[i]]]=T[t].v;chooseFlat(t+1);for(size_t i=0;i<c.size();i++)if(sel[i])flatAt[T[t].f[c[i]]]=-1;}while(prev_permutation(sel.begin(),sel.end()));};
    chooseFlat(0);
    if(gi%200==0){fprintf(stderr,"graph %ld patterns %ld nodes %ld leaves %ld side-feasible %ld spaces %zu\n",gi,nPat,nNodes,nLeaf,nSide,spaces.size());}}
  printf("n=%d k=%d: marked graphs %ld, flat patterns %ld, nodes %ld, angle-feasible labellings %ld, of these side-feasible %ld, different systems %zu, angle spaces %zu\n",n,k,gi,nPat,nNodes,nLeaf,nSide,surv.size(),spaces.size());
  for(auto&s:surv)printf("%6ld  %s\n      e.g. %s\n",s.second,s.first.c_str(),example[s.first].c_str());
}
