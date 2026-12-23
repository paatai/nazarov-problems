// Curated by Paata Ivanisvili
// Paper audit 2: brute force test of Proposition 4.1.  All quadruples of angles that are multiples of 60/D degrees, D <= Dmax: sum 360, each < 180,
// some full vertex has exactly three corners (so 120 is an angle or 2x+y = 360), and there are y_m >= 0 (m = types of corner, half and full vertices)
// with sum y_m m = const (1,1,1,1) and positive weight on the corner types.  Exact simplex method with integer pivoting (__int128).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <set>
#include <numeric>
#include <algorithm>
typedef __int128 I; typedef std::array<int,4> V; using std::vector;
static void types(const V&a,int t,vector<V>&o){ for(int i=0;i*a[3]<=t;i++)for(int j=0;i*a[3]+j*a[2]<=t;j++)for(int k=0;i*a[3]+j*a[2]+k*a[1]<=t;k++){int r=t-i*a[3]-j*a[2]-k*a[1]; if(r%a[0]==0)o.push_back({r/a[0],k,j,i});} }
static bool neighbours(const V&a,int D){ // (2.5): if every corner type is a single angle, one of these angles has two low neighbours (another corner may have the same size)
  vector<V> c,h; types(a,D,c); types(a,3*D,h); bool low[4]={0,0,0,0}; for(auto&L:{c,h})for(const V&v:L)for(int i=0;i<4;i++)if(v[i])low[i]=true;
  for(const V&v:c){int s=v[0]+v[1]+v[2]+v[3]; if(s>1)return true; int n=0; for(int i=0;i<4;i++)if(!v[i]&&low[i])n++; if(n>=2)return true;} return false; }
static bool balanced(const V&a,int D){
  vector<V> c,h; types(a,D,c); if(c.empty())return false; types(a,3*D,h); types(a,6*D,h); int nc=c.size(),n=nc+h.size()+1,m=5;
  vector<vector<I>> T(m+1,vector<I>(n+1,0)); vector<int> B(m);
  for(int j=0;j<n-1;j++){const V&v=j<nc?c[j]:h[j-nc]; for(int i=0;i<4;i++)T[i][j]=v[i]; T[4][j]=j<nc;} for(int i=0;i<4;i++)T[i][n-1]=-1; T[4][n]=1;
  for(int j=0;j<=n;j++)for(int i=0;i<m;i++)T[m][j]+=T[i][j]; for(int i=0;i<m;i++)B[i]=n+i; I q=1;      // artificial columns are never re-entered
  while(true){ int e=-1; for(int j=0;j<n;j++)if(T[m][j]>0){e=j;break;} if(e<0)break; int l=-1;
    for(int i=0;i<m;i++)if(T[i][e]>0){ if(l<0){l=i;continue;} I x=T[i][n]*T[l][e],y=T[l][n]*T[i][e]; if(x<y||(x==y&&B[i]<B[l]))l=i; }
    if(l<0){printf("unbounded\n");exit(1);} I p=T[l][e];
    for(int i=0;i<=m;i++)if(i!=l){ I f=T[i][e]; for(int j=0;j<=n;j++){ I z=p*T[i][j]-f*T[l][j]; if(z%q!=0){printf("division\n");exit(1);} T[i][j]=z/q; } } q=p; B[l]=e; }
  return T[m][n]==0; }
int main(int argc,char**argv){ int Dm=atoi(argv[1]); long cand=0,fam=0; std::set<std::array<long,8>> found,excl;
  for(int D=1;D<=Dm;D++){ std::set<V> S;
    for(int x=1;x<3*D;x++){ // 120 is an angle
      for(int y=x;y<3*D;y++){int z=4*D-x-y; if(z<y)break; if(z<3*D){V v={x,y,z,2*D}; std::sort(v.begin(),v.end()); S.insert(v);}}
      int y=6*D-2*x; if(y>0&&y<3*D&&x!=2*D){int r=6*D-x-y; for(int u=1;2*u<=r;u++){int w=r-u; if(w>0&&w<3*D){V v={x,y,u,w}; std::sort(v.begin(),v.end()); S.insert(v);}}}
    }
    for(const V&v:S){ int g=D; for(int x:v)g=std::gcd(g,x); if(g!=1)continue; bool has1=false,has2=false; for(int x:v){has1|=x==D;has2|=x==2*D;} if(has1&&has2){fam++;continue;}
      cand++; if(balanced(v,D)){ std::array<long,8> k; for(int i=0;i<4;i++){long p=60L*v[i],gg=std::gcd(p,(long)D); k[2*i]=p/gg;k[2*i+1]=D/gg;} if(neighbours(v,D))found.insert(k); else excl.insert(k); } } }
  printf("denominators D <= %d: %ld quadruples tested, %ld more contain 60 and 120; balanced ones:\n",Dm,cand,fam); printf("excluded by the neighbours of the angle at a corner of the triangle, (2.5):\n"); for(auto&k:excl){ for(int i=0;i<4;i++)if(k[2*i+1]==1)printf(" %ld",k[2*i]); else printf(" %ld/%ld",k[2*i],k[2*i+1]); printf("\n"); } printf("left:\n");
  for(auto&k:found){ for(int i=0;i<4;i++)if(k[2*i+1]==1)printf(" %ld",k[2*i]); else printf(" %ld/%ld",k[2*i],k[2*i+1]); printf("\n"); } }
