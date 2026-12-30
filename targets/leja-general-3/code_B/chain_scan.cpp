// Curated by Paata Ivanisvili
// Reduced model, end phase, self-similar parameters: every circle becomes full at the time -K/mu_i (same K), plateau height P (real). Scan (K,P); final level of the innermost circle.
#include <bits/stdc++.h>
using namespace std;
static const double L2=log(2.0);
int R; double a,q,P; vector<double> mu; 
static inline double dpt(long long r){ if(r>=0) return L2*__builtin_popcountll(r); return P-L2*__builtin_popcountll(-r-1); }
double run(double K,long long S,bool print,double jit,int sd){
  mt19937_64 g(sd); uniform_real_distribution<double> U(0,1);
  vector<double> tail(R+1,0); for(int i=R-1;i>=0;i--) tail[i]=tail[i+1]+mu[i];
  vector<double> dr(R,0); for(int i=1;i<R;i++) dr[i]=dr[i-1]-a*tail[i];
  vector<double> F(R),dep(R); vector<long long> r(R),last(R,0);
  for(int i=0;i<R;i++){ r[i]=(long long)floor(K+jit*U(g)-S*mu[i]); dep[i]=dpt(r[i]); F[i]=dep[i]; }
  double fin=0;
  for(long long t=1;t<=S;t++){
    int k=0; double m=1e300; for(int i=0;i<R;i++){ double l=F[i]-dep[i]; if(l<m){m=l;k=i;} }
    r[k]++; last[k]=S-t; for(int i=0;i<R;i++) F[i]+=dr[i]+a*min(i,k);
    dep[k]=dpt(r[k]);
    if(print && (S-t==0||S-t==(long long)(1/mu[R/2])||S-t==(long long)(1/mu[2*R/3]))){ m=1e300; for(int i=0;i<R;i++) m=min(m,F[i]-dep[i]); printf("  t=-%lld L:",S-t); for(int i=0;i<R;i++)printf(" %.1f",F[i]-m); printf("\n    r:"); for(int i=0;i<R;i++)printf(" %lld",r[i]); printf("\n"); }
    if(S-t<=3){ m=1e300; for(int i=0;i<R;i++) m=min(m,F[i]-dep[i]); fin=max(fin,F[R-1]-m); }
  }
  return fin;
}
int main(int argc,char**argv){
  R=atoi(argv[1]); q=atof(argv[2]); a=atof(argv[3]); double P0=atof(argv[4]),P1=atof(argv[5]),dP=atof(argv[6]); double K0=atof(argv[7]),K1=atof(argv[8]),dK=atof(argv[9]);
  mu.resize(R); double s=0; for(int i=0;i<R;i++){mu[i]=pow(q,-i);s+=mu[i];} for(auto&x:mu)x/=s;
  double best=-1,bK=0,bP=0; int bs=0;
  for(P=P0;P<=P1;P+=dP) for(double K=K0;K<=K1;K+=dK) for(int sd=1;sd<=3;sd++){
    long long S=(long long)((K+16)/mu[R-1]);
    double v=run(K,S,false,sd==1?0:0.5,sd); if(v>best){best=v;bK=K;bP=P;bs=sd;} }
  printf("R=%d q=%.2f a=%.2f: best final level of the innermost circle %.2f at P=%.2f K=%.2f sd=%d ; per circle %.3f\n",R,q,a,best,bP,bK,bs,best/R);
  P=bP; run(bK,(long long)((bK+16)/mu[R-1]),true,bs==1?0:0.5,bs);
}
