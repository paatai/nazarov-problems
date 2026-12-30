// Curated by Paata Ivanisvili
// Reduced model, end phase only: nu_i = 2^m + r_i(t), start balanced at time -S, optimise the exhaustion times. Maximise F_{innermost} - min level over the last steps.
#include <bits/stdc++.h>
using namespace std;
static const double L2=log(2.0);
int R,m0; double a,q,P; long long S; vector<double> mu;
static inline double dpt(long long r){ if(r>=0) return L2*__builtin_popcountll(r); return P-L2*__builtin_popcountll(-r-1); }
double run(const vector<double>&K,bool print=false){
  vector<double> tail(R+1,0); for(int i=R-1;i>=0;i--) tail[i]=tail[i+1]+mu[i];
  vector<double> dr(R,0); for(int i=1;i<R;i++) dr[i]=dr[i-1]-a*tail[i];
  vector<double> F(R),dep(R); vector<long long> r(R); const unsigned long long B=1ULL<<m0;
  for(int i=0;i<R;i++){ r[i]=(long long)floor(K[i]-S*mu[i]); dep[i]=dpt(r[i]); F[i]=dep[i]; }
  double best=-1; vector<double> Fb; vector<long long> rb; long long tb=0; vector<long long> last(R,0);
  for(long long t=1;t<=S;t++){
    int k=0; double m=1e300; for(int i=0;i<R;i++){ double l=F[i]-dep[i]; if(l<m){m=l;k=i;} }
    r[k]++; last[k]=S-t; for(int i=0;i<R;i++) F[i]+=dr[i]+a*min(i,k);
    dep[k]=dpt(r[k]);
    if(t>S/2){ m=1e300; double M=-1e300; for(int i=0;i<R;i++){ m=min(m,F[i]-dep[i]); M=max(M,F[i]); }
      if(M-m>best){ best=M-m; if(print){Fb=F; for(auto&x:Fb)x-=m; rb=r; tb=S-t;} } }
  }
  if(print){ printf("  at t=-%lld depth %.2f; levels:",tb,best); for(double x:Fb)printf(" %.1f",x); printf("\n  r:"); for(auto x:rb)printf(" %lld",x); printf("\n"); }
  return best;
}
int main(int argc,char**argv){
  R=atoi(argv[1]); m0=atoi(argv[2]); q=atof(argv[3]); a=atof(argv[4]); int it=atoi(argv[5]); int sd=atoi(argv[6]); P=m0;
  mu.resize(R); double s=0; for(int i=0;i<R;i++){mu[i]=pow(q,-i);s+=mu[i];} for(auto&x:mu)x/=s;
  S=(long long)((60+1.5*P)/mu[R-1]);
  mt19937_64 g(sd); normal_distribution<double> G(0,1); uniform_real_distribution<double> U(0,1);
  vector<double> K(R); for(auto&x:K) x=(20+0.5*P)*U(g);
  double cur=run(K),best=cur; auto bK=K;
  for(int k=0;k<it;k++){ auto K2=K; int c=1+(int)(U(g)*2); for(int j=0;j<c;j++){int i=(int)(U(g)*R); K2[i]+=(U(g)<0.4?0.2*P:3)*G(g);} 
    double v=run(K2); double T=0.5*(1-(double)k/it)+1e-3; if(v>=cur||U(g)<exp((v-cur)/T)){K=K2;cur=v;if(v>best){best=v;bK=K;}} }
  printf("R=%d P=%d q=%.2f a=%.2f S=%lld best depth %.2f ; excess over P %.2f\n",R,m0,q,a,S,best,best-P); run(bK,true);
}
