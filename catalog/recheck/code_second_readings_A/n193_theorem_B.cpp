// Curated by Paata Ivanisvili
// N193, Theorem B of audit_extension_B.md: check of (*)  tau(x) > (2/k)(1+N x), 0<=x<1, N = floor(k ln k)-1,
// tau(x) = P(M_x>=2)/P(M_x=2), by the exact occupancy chain (all terms positive, relative error < 1e-10).
// tau is nondecreasing (Lemma 4.1), so it is enough to have points x_0=0<x_1<... with tau(x_i) > (2/k)(1+N x_{i+1}).
// Compile: g++ -O3 -march=native; run: ./a.out kmin kmax step
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
static double tau(int k,int N,double x){
  // O = number of occupied boxes; keep only the states o; M = k-O
  vector<double> q(k+2,0.0),up(k+2),st(k+2); q[0]=1;
  for(int o=0;o<=k;o++){up[o]=(1-x)*(k-o)/k; st[o]=1-up[o];}
  for(int i=0;i<N;i++){int top=min(i,k-1); for(int o=top+1;o>=1;o--) q[o]=q[o]*st[o]+q[o-1]*up[o-1]; q[0]*=st[0];}
  double s=0; for(int o=0;o<=k-2;o++) s+=q[o];
  return s/q[k-2];
}
int main(int c,char**v){
  int a=atoi(v[1]),b=atoi(v[2]),st=atoi(v[3]); int mx=0,bad=0; double worst=1e9; int kw=0;
  for(int k=a;k<=b;k+=st){
    int n=(int)floor(k*log((double)k)); int N=n-1; double x=0; int pts=0; bool ok=false;
    while(pts<200){ double t=tau(k,N,x)*(1-1e-9); pts++; double y=(k*t/2-1)/N; // tau(x) = (2/k)(1+N y)
      if(y>1+1e-9){ok=true;break;} if(y<=x+1e-6)break; double g=(y-x); x=x+0.999*g; }
    if(!ok){bad++; printf("k=%d N=%d: FAIL at x=%.6f\n",k,N,x);} if(pts>mx)mx=pts;
    // margin on a grid of 40 points
    if(k<=200){ for(int i=0;i<40;i++){double z=i/40.0,r=tau(k,N,z)/((2.0/k)*(1+N*z)); if(r<worst){worst=r;kw=k;}} }
  }
  printf("k=%d..%d step %d: %s, at most %d points per k",a,b,st,bad?"FAILURES":"(*) holds for all",mx);
  if(kw) printf("; smallest ratio tau/((2/k)(1+Nx)) on the grid %.4f (k=%d)",worst,kw);
  printf("\n"); return 0;}
