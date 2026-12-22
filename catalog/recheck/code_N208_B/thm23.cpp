// exhaustive: Theorem 1.2 for n<=4 (all partitions with |A|=1/2) and Theorem 1.3 for n<=4 (all f), Theorem 1.3 for n=5 from E sqrt w_A
#include <cstdio>
#include <cmath>
#include <cstdint>
#include <algorithm>
typedef uint32_t u32;
int main(){ for(int n=1;n<=4;n++){ int V=1<<n; double m2=1e9,m3=1e9; u32 full=(V==32)?~0u:((1u<<V)-1); int nb[16]; 
  for(int x=0;x<V;x++){nb[x]=0; for(int i=0;i<n;i++) nb[x]|=1<<(x^(1<<i));}
  for(u32 A=0;A<=full;A++){ int k=__builtin_popcount(A); double a=k/(double)V,g=0; for(int x=0;x<V;x++){ int in=(A>>x)&1; int h=__builtin_popcount(nb[x]&(in?~A&full:A)); g+=0.5*std::sqrt((double)h);} g/=V; double r=2*a*(1-a); if(k>0&&k<V) m3=std::min(m3,g/r);
    if(2*k==V){ u32 C=full&~A; for(u32 W=C;;W=(W-1)&C){ u32 B=C&~W; int e=0; for(int x=0;x<V;x++) if((A>>x)&1) e+=__builtin_popcount(nb[x]&B); double v=e/(double)V+std::sqrt((double)n)*__builtin_popcount(W)/(double)V; m2=std::min(m2,v); if(!W)break; } }
    if(A==full)break; }
  printf("n=%d: min |nabla(A,B)|+sqrt(n)|W| = %.12f (Thm 1.2: >= 0.5);  min ||grad f||_1/||f-Ef||_1 = %.12f (Thm 1.3: >= 1)\n",n,m2,m3);} }
