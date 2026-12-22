// Direct verification, without the case distinction of the paper:
// G[B](x,y)=max(G1,G2)>0 for all (x,y) with x>=1/64, y<=1, y-x>=1/16.
// Only fact used: B (L on [0,1/4], Q on [1/4,1/2], J on [1/2,1]) is continuous,
// increasing on [0,x1] and decreasing on [x1,1], x1=35/64.
#include "iv.hpp"
#include <vector>
#include <cstring>
static const int N=1<<17;            // table step 2^-17 (midpoints of the 2^-16 grid)
static std::vector<double> Bl(N+1),Bh(N+1);
static double Bmax,rlo;              // upper bound of J(x1), lower bound of sqrt2-1
static const int X1=(35*N)/64;
static long cells=0; static int maxdep=0; static double mn=1e9; static bool ok=true; static double thr=0;
static double lb(int a,int A,int c,int C){ // cell [a,A]x[c,C] in units 2^-16
  double by=std::min(Bl[2*c],Bl[2*C]), bx=std::min(Bl[2*a],Bl[2*A]);
  int p=a+c,P=A+C; double bc= P<=X1?Bh[P]:(p>=X1?Bh[p]:Bmax);
  double d=(c-A)/65536.0; // exact
  double g1=dn(std::sqrt(dn(dn(d*d)+dn(by*by)))), g2=dn(d+dn(rlo*by));
  return dn(dn(std::max(g1,g2)+bx)-2*bc);
}
static void rec(int a,int A,int c,int C,int dep){
  if(!ok) return;
  double v=lb(a,A,c,C);
  if(v>thr){ cells++; if(dep>maxdep)maxdep=dep; if(v<mn)mn=v; return; }
  if(A-a==1){ ok=false; printf("FAILED at x=%.8f y=%.8f v=%.3g\n",a/65536.0,c/65536.0,v); return; }
  int m=(a+A)/2,n=(c+C)/2;
  rec(a,m,c,n,dep+1); rec(m,A,c,n,dep+1); rec(a,m,n,C,dep+1); rec(m,A,n,C,dep+1);
}
int main(){
  Fun F; for(int i=0;i<=N;i++){ double x=(double)i/N; Iv v= (4*(long)i<=N)?F.L(x):((2*i<=N)?F.Q(Iv(x)):F.J(x)); Bl[i]=std::max(0.0,v.lo); Bh[i]=v.hi; }
  // junctions: use the hull of both formulas
  { Iv a=hull(F.L(.25),F.Q(Iv(.25))); Bl[N/4]=a.lo; Bh[N/4]=a.hi; Iv b=hull(F.Q(Iv(.5)),F.J(.5)); Bl[N/2]=b.lo; Bh[N/2]=b.hi; }
  Bmax=F.J(F.x1).hi; rlo=(F.r2-Iv(1.0)).lo;
  // consistency test of the table with the claimed monotonicity (up to the width of the enclosures)
  long bad=0; for(int i=0;i<N;i++){ if(i<X1){ if(Bl[i]>Bh[i+1]) bad++; } else if(Bh[i]<Bl[i+1]) bad++; } printf("monotonicity contradictions in the table: %ld\n",bad);
  const int s=1024; // 1/64
  for(int i=1;i<64;i++){ for(int j=i+4;j<64;j++) rec(i*s,(i+1)*s,j*s,(j+1)*s,0); }
  printf("region x>=1/64, y-x>=1/16 : %s  cells=%ld depth=%d smallest certified lower bound=%.4g\n",ok?"G>0 VERIFIED":"FAILED",cells,maxdep,mn);
  return 0;
}
