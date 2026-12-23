// exhaustive search n<=5: minimum of E sqrt(h_A) for each |A|, and of E sqrt(w_A), E w_A^{p/2} for |A|=1/2
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <map>
#include <set>
typedef uint32_t u32;
static int n5h[32];
int main(){
  // n=4 : all 65536 sets; h_A profile stored
  for(int n=1;n<=4;n++){
    int V=1<<n; std::vector<double> mh(V+1,1e9), mw(V+1,1e9); std::vector<long> cnt(V+1,0);
    for(u32 A=0;A<(1u<<V);A++){
      int k=__builtin_popcount(A); double s=0,w=0;
      for(int x=0;x<V;x++){ int in=(A>>x)&1,h=0; for(int i=0;i<n;i++) h+=(((A>>(x^(1<<i)))&1)!=in); if(in) s+=std::sqrt((double)h); w+=std::sqrt((double)h);} 
      s/=V;w/=V; if(s<mh[k]-1e-12){mh[k]=s;cnt[k]=1;} else if(s<mh[k]+1e-12) cnt[k]++; if(w<mw[k]) mw[k]=w; }
    printf("n=%d\n",n);
    for(int k=0;k<=V;k++) printf("  k=%2d |A|=%.5f min E sqrt h_A=%.10f (attained by %ld sets)  min E sqrt w_A=%.10f\n",k,(double)k/V,mh[k],cnt[k],mw[k]);
  }
  // n=5: A=(A0,A1), A0 up to the symmetries of Q_4
  int perms[24][4],np=0; int p[4]={0,1,2,3}; do{ for(int i=0;i<4;i++)perms[np][i]=p[i]; np++; }while(std::next_permutation(p,p+4));
  std::vector<std::vector<int>> G; for(int a=0;a<24;a++) for(int m=0;m<16;m++){ std::vector<int> g(16); for(int x=0;x<16;x++){int y=0; for(int i=0;i<4;i++) if((x>>i)&1) y|=1<<perms[a][i]; g[x]=y^m;} G.push_back(g);} 
  std::vector<char> seen(65536,0); std::vector<u32> rep;
  for(u32 A=0;A<65536;A++) if(!seen[A]){ rep.push_back(A); for(auto&g:G){u32 B=0; for(int x=0;x<16;x++) if((A>>x)&1) B|=1u<<g[x]; seen[B]=1;} }
  printf("classes of subsets of Q_4: %zu\n",rep.size());
  static unsigned char diff[65536][16]; // number of boundary edges at x inside Q_4
  for(u32 A=0;A<65536;A++) for(int x=0;x<16;x++){int in=(A>>x)&1,h=0; for(int i=0;i<4;i++) h+=(((A>>(x^(1<<i)))&1)!=in); diff[A][x]=h;}
  double sq[7]; for(int i=0;i<7;i++) sq[i]=std::sqrt((double)i);
  std::vector<double> mh(33,1e9), mw(33,1e9); long cnt=0;
  for(u32 A0:rep) for(u32 A1=0;A1<65536;A1++){
    int k=__builtin_popcount(A0)+__builtin_popcount(A1); double s=0,w=0; u32 D=A0^A1;
    for(int x=0;x<16;x++){ int d=(D>>x)&1; double a=sq[diff[A0][x]+d],b=sq[diff[A1][x]+d]; w+=a+b; if((A0>>x)&1)s+=a; if((A1>>x)&1)s+=b; }
    s/=32;w/=32; mh[k]=std::min(mh[k],s); if(w<mw[k]-1e-12){mw[k]=w; if(k==16)cnt=1;} else if(k==16&&w<mw[k]+1e-12)cnt++; }
  printf("n=5\n"); for(int k=0;k<=32;k++) printf("  k=%2d |A|=%.5f min E sqrt h_A=%.10f  min E sqrt w_A=%.10f\n",k,k/32.,mh[k],mw[k]);
  printf("n=5, |A|=1/2: number of (representative,A1) pairs attaining the minimum of E sqrt w_A: %ld\n",cnt);
}
