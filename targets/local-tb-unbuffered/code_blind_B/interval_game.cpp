// Two-ended model (evidence only). Walk S on {0,..,N}, N = 2n, stopped at 0 and N.
// T1 = u(end)-u, T*1 = u*(end)-u*, u-u* = S; u alternates between two values u1(S), u2(S) = S-u1(S),
// u(0)=0, u(N)=N/2.  State (S; f, y), y = f u - A.  Step of type u: S -> S+-1, f -> f +- d, y -> y +- u d + d.
// End cost |f|^s + |A|^s: S=0: |f|^s+|y|^s ; S=N: |f|^s+|n f - y|^s.  V_S(f,y) = V_{N-S}(f, n f - y) by symmetry.
// For T* the same recursion with u replaced by S-u, so T and T* have the same values.
// Output: K = max over S and admissible starts y=u in {u1,u2,(u1+u2)/2} of V_S(1,u), and V_n(1, n/2).
// usage: interval_game s n iterations mode   (mode 0: u in {0,S}; mode 1: u = S/2 only)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
int n,G=1440; double s; vector<vector<double>> V; 
static inline double ev(int S,double f,double y){ // S in 0..n
  double e=y/(S+1); double r2=f*f+e*e; if(r2<1e-300) return 0;
  double a=atan2(e,f); if(a<0)a+=M_PI; if(a>=M_PI)a-=M_PI; a=a/M_PI*G; int i=(int)a; double t=a-i; if(i>=G)i-=G; int j=i+1==G?0:i+1;
  return pow(r2,s/2)*((1-t)*V[S][i]+t*V[S][j]); }
static inline double evx(int S,double f,double y){ return S<=n?ev(S,f,y):ev(2*n-S,f,n*f-y); }
int main(int c,char**v){ s=atof(v[1]); n=atoi(v[2]); int IT=atoi(v[3]); int mode=atoi(v[4]);
  V.assign(n+1,vector<double>(G)); for(int S=0;S<=n;S++)for(int i=0;i<G;i++){double a=M_PI*i/G; V[S][i]=pow(fabs(cos(a)),s)+pow(fabs(sin(a)),s);}
  vector<vector<double>> D[2]; for(int k=0;k<2;k++)D[k].assign(n+1,vector<double>(G,0)); double g=(sqrt(5)-1)/2;
  auto K=[&](){double m=0;int mS=0;double mu=0; for(int S=1;S<=n;S++)for(int k=0;k<3;k++){double u=mode==1?S/2.0:(k==0?0:k==1?S:S/2.0);double z=ev(S,1,u);if(z>m){m=z;mS=S;mu=u;}}
     printf("s=%.2f n=%d K^s=%.4f at S=%d u=%.1f  V_n(1,n/2)=%.4f V_n(1,0)=%.4f",s,n,m,mS,mu,ev(n,1,n/2.0),ev(n,1,0)); };
  auto W=V; int next=IT/16; double last=0;
  for(int it=1;it<=IT;it++){ bool full=(it<=3||it%100==0);
    for(int S=1;S<=n;S++)for(int i=0;i<G;i++){ double a=M_PI*i/G,f=cos(a),y=sin(a)*(S+1); double tot=0; int nt=mode==1?1:2;
      for(int k=0;k<nt;k++){ double u=mode==1?S/2.0:(k==0?0:S);
        auto ob=[&](double d){return 0.5*(evx(S+1,f+d,y+(u+1)*d)+evx(S-1,f-d,y-(u-1)*d));};
        double d0=D[k][S][i],w=full?1.5:0.004; double lo=d0-w,hi=d0+w; double x1=hi-g*(hi-lo),x2=lo+g*(hi-lo),f1=ob(x1),f2=ob(x2); int m=full?22:6;
        for(int t=0;t<m;t++){ if(f1<f2){hi=x2;x2=x1;f2=f1;x1=hi-g*(hi-lo);f1=ob(x1);} else {lo=x1;x1=x2;f1=f2;x2=lo+g*(hi-lo);f2=ob(x2);} }
        double b=f1<f2?x1:x2,fb=min(f1,f2),f0=ob(d0); if(f0<=fb){b=d0;fb=f0;} D[k][S][i]=b; tot+=fb/nt; }
      W[S][i]=tot; }
    for(int S=1;S<=n;S++)V[S]=W[S];
    if(it==next||it==IT){K();printf(" it=%d\n",it);fflush(stdout);next*=2;}
  } }
