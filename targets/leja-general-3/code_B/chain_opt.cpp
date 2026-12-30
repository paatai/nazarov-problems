// Curated by Paata Ivanisvili
// Reduced model of nested circles: optimise the rates mu_i (hill climbing on log-rates) to maximise the final depth at a fixed time N (max over the last W steps).
#include <bits/stdc++.h>
using namespace std;
static const double L2=log(2.0);
int R; double a; long long N;
double run(const vector<double>&mu,bool print=false){
  vector<double> tail(R+1,0); for(int i=R-1;i>=0;i--) tail[i]=tail[i+1]+mu[i];
  vector<double> dr(R,0); for(int i=1;i<R;i++) dr[i]=dr[i-1]-a*tail[i];
  vector<double> F(R,0),dep(R,0); vector<long long> nu(R,0), last(R,0);
  double best=0; vector<double> Fb; vector<long long> nb; long long tb=0;
  for(long long t=1;t<=N;t++){
    int k=0; double m=1e300; for(int i=0;i<R;i++){ double l=F[i]-dep[i]; if(l<m){m=l;k=i;} }
    nu[k]++; last[k]=t; for(int i=0;i<R;i++) F[i]+=dr[i]+a*min(i,k);
    dep[k]=L2*__builtin_popcountll(nu[k]);
    m=1e300; double M=-1e300; for(int i=0;i<R;i++){ m=min(m,F[i]-dep[i]); M=max(M,F[i]); }
    if(t>N/2 && M-m>best){ best=M-m; if(print){Fb=F; for(auto&x:Fb)x-=m; nb=nu; tb=t;} }
  }
  if(print){ printf("  at t=%lld depth %.2f; levels:",tb,best); for(double x:Fb)printf(" %.2f",x); printf("\n  nu:"); for(auto x:nb)printf(" %lld",x); printf("\n"); }
  return best;
}
int main(int argc,char**argv){
  R=atoi(argv[1]); double q=atof(argv[2]); a=atof(argv[3]); N=atoll(argv[4]); int it=atoi(argv[5]); int sd=atoi(argv[6]);
  mt19937_64 g(sd); normal_distribution<double> G(0,1); uniform_real_distribution<double> U(0,1);
  vector<double> lm(R); for(int i=0;i<R;i++) lm[i]=-i*log(q)+0.3*G(g);
  auto norm=[&](const vector<double>&l){ vector<double> m(R); double s=0; for(int i=0;i<R;i++){m[i]=exp(l[i]);s+=m[i];} for(auto&x:m)x/=s; return m; };
  double cur=run(norm(lm)); double best=cur; auto bl=lm;
  for(int k=0;k<it;k++){
    auto l2=lm; int c=1+(int)(U(g)*2); double sc=pow(10,-3.5*U(g));
    for(int j=0;j<c;j++){ int i=(int)(U(g)*R); l2[i]+=sc*G(g); }
    double v=run(norm(l2)); double T=0.15*(1-(double)k/it)+1e-3;
    if(v>=cur||U(g)<exp((v-cur)/T)){ lm=l2; cur=v; if(v>best){best=v;bl=lm;} }
  }
  printf("R=%d q=%.2f a=%.2f N=%lld: best depth %.3f, log N %.2f, ratio %.3f\n",R,q,a,N,best,log((double)N),best/log((double)N));
  run(norm(bl),true);
}
