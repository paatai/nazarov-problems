// Curated by Paata Ivanisvili
// Reduced model of nested circles (see reduced_model.py). Long runs with given rates; records depth/log t.
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
  int R=atoi(argv[1]); double q=atof(argv[2]); double a=atof(argv[3]); long long N=atoll(argv[4]); int seeds=atoi(argv[5]);
  const double L2=log(2.0);
  for(int sd=1;sd<=seeds;sd++){
    mt19937_64 g(sd); uniform_real_distribution<double> U(0,1);
    vector<double> mu(R); double s=0; for(int i=0;i<R;i++){ mu[i]=pow(q,-(i+0.8*U(g)-0.4)); s+=mu[i]; } for(auto&x:mu)x/=s;
    vector<double> tail(R+1,0); for(int i=R-1;i>=0;i--) tail[i]=tail[i+1]+mu[i];
    vector<double> dr(R,0); for(int i=1;i<R;i++) dr[i]=dr[i-1]-a*tail[i];
    vector<double> F(R,0),dep(R,0); vector<long long> nu(R,0);
    double best=0,bestr=0; long long bt=0;
    for(long long t=1;t<=N;t++){
      int k=0; double m=1e300; for(int i=0;i<R;i++){ double l=F[i]-dep[i]; if(l<m){m=l;k=i;} }
      nu[k]++; for(int i=0;i<R;i++) F[i]+=dr[i]+a*min(i,k);
      dep[k]=L2*__builtin_popcountll(nu[k]);
      m=1e300; double M=-1e300; for(int i=0;i<R;i++){ m=min(m,F[i]-dep[i]); M=max(M,F[i]); }
      double d=M-m; if(t>50){ double r=d/log((double)t); if(r>bestr){bestr=r;bt=t;best=d;} }
    }
    printf("R=%d q=%.2f a=%.2f seed %d: max depth/log t = %.3f (depth %.2f at t=%lld), R*a=%.1f\n",R,q,a,sd,bestr,best,bt,R*a);
  }
}
