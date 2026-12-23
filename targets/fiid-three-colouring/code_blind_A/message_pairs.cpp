// Sanity check of Section 2 of the report (not part of any proof).
// Population dynamics for the pair (Z_n, Z_{n+1}) of consecutive messages driven by the SAME labels:
// a new member takes d-1 random members of the old population and a fresh label (U,pi).
// Printed: P(Z_n != Z_{n+1}) (= the quantity controlled by Lemma 2) and x_n(t) = P(tau_n > t)
// for some t against the exact recursion x_n(t) = (1-t) g(x_{n-1}(t)).
// usage: ./message_pairs d k population nmax seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
struct Ev{ double t; int c; };                 // t=2: no event
static const double INF=2.0;
double gfun(double x,int m,int k){ vector<double> p(k+1,0.0); p[0]=1;
  for(int i=0;i<m;i++){ vector<double> q(k+1,0.0);
    for(int r=0;r<=k;r++){ q[r]+=p[r]*x+p[r]*(1-x)*r/k; if(r<k) q[r+1]+=p[r]*(1-x)*(k-r)/k; } p=q; }
  double s=0; for(int r=0;r<=k-2;r++) s+=p[r]; return s; }
Ev rule(double U,const int*pi,Ev*e,int m,int k){   // Psi of the report
  for(int i=1;i<m;i++) for(int j=i;j>0&&e[j].t<e[j-1].t;j--) swap(e[j],e[j-1]);
  int mask=0;
  for(int i=0;i<m&&e[i].t<U;i++){ mask|=1<<e[i].c;
    if(__builtin_popcount(mask)==k-1){ int f=0; while(mask>>f&1) f++; return {e[i].t,f}; } }
  for(int i=0;i<k;i++) if(!(mask>>pi[i]&1)) return {U,pi[i]};
  abort();
}
int main(int c,char**v){
  int d=atoi(v[1]),k=atoi(v[2]); size_t N=atol(v[3]); int nmax=atoi(v[4]); mt19937_64 R(atoi(v[5]));
  uniform_real_distribution<double> un(0,1);
  vector<Ev> A(N,{INF,0}),B(N),A2(N),B2(N);
  // n=0: Z_0 = empty, Z_1 = (U, pi(1))
  for(size_t i=0;i<N;i++) B[i]={un(R),(int)(R()%k)};
  double ts[4]={0.15,0.22,0.30,0.50}; double x[4]={1,1,1,1};
  printf("d=%d k=%d  population %zu\n   n   P(Z_n!=Z_n+1)   ratio    x_n(.15) exact    x_n(.22) exact    x_n(.30) exact    x_n(.50) exact\n",d,k,N);
  double prev=1;
  for(int n=0;n<=nmax;n++){
    size_t dis=0; double e[4]={0,0,0,0};
    for(size_t i=0;i<N;i++){ if(A[i].t!=B[i].t||(A[i].t<1&&A[i].c!=B[i].c)) dis++; for(int j=0;j<4;j++) e[j]+=A[i].t>ts[j]; }
    double p=(double)dis/N;
    if(n<=10||n%10==0){ printf("%4d   %.6f       %.4f ",n,p,n?p/prev:0.0); for(int j=0;j<4;j++) printf("  %.4f %.4f ",e[j]/N,x[j]); printf("\n"); }
    prev=p; if(dis==0){ printf("no disagreement left in the population at n=%d\n",n); break; }
    for(size_t i=0;i<N;i++){
      double U=un(R); int pi[16]; for(int j=0;j<k;j++) pi[j]=j; for(int j=k-1;j>0;j--) swap(pi[j],pi[R()%(j+1)]);
      Ev a[32],b[32]; for(int j=0;j<d-1;j++){ size_t q=R()%N; a[j]=A[q]; b[j]=B[q]; }
      A2[i]=rule(U,pi,a,d-1,k); B2[i]=rule(U,pi,b,d-1,k);
    }
    A.swap(A2); B.swap(B2);
    for(int j=0;j<4;j++) x[j]=(1-ts[j])*gfun(x[j],d-1,k);
  }
}
