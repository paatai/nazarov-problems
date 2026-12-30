// Curated by Paata Ivanisvili
// Theorem 9 (b and o relative to the mean width, all d>=8). Verification of (9.8) and (9.9), both for d=8 (n=7) only.
// Variables: c in [c0(t),1], t, y in [0,1], h in [0,1] (m = h*t*sqrt(1-y^2)), theta = t*y.
//   Jlow(k) = 1/2 int_0^{pi/2} max( t cos, k theta cos + sqrt(R2 sin^2 - V cos^2)_+ ),  R2 = 1-theta+k theta(y-t)-k^2 m^2, V = theta-k theta(y-t)-k^2 theta^2
//   A       = 1/2 int max( c cos, sqrt(sin^2 - theta)_+ )
//   D       = 1/2 int max( c cos, sqrt((m^2/theta) sin^2 - theta cos^2)_+, ((c+y) cos + (m/t - sqrt(1-t^2)/n) sin)/2 )
// (9.8)  0<=t<=0.9:       max_k Jlow + max(A,D) > R(c,t)      (upper bound of rho)
// (9.9)  0.9<=t<=0.9875:  max_k Jlow + max(A,D) > c+(c-t)_+/6+2(1-t)/6
// Method: branch and bound. On a box all parameters are replaced by their worst values; the integrals are bounded from below by Riemann sums
// (cos at the right end, sin at the left end of each of the N cells). Double precision; every inequality is required with the margin 1e-7.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
const int N=720; const double MARG=1e-7, PI2=M_PI/2; double CR[N],SL[N];   // cos(phi_{i+1}), sin(phi_i)
const double KS[6]={0,.2,.4,.6,.8,1.};
struct Box{double ca,cb,ta,tb,ya,yb,ha,hb;};
static double sq(double x){return x*x;}
double Jlow(const Box&b,double k){ double tha=b.ta*b.ya,thb=b.tb*b.yb,df=b.ya-b.tb; double lb=df>=0?tha*df:thb*df; double mm=sq(b.hb*b.tb)*(1-sq(b.ya));   // max of m^2
  double R2=1-thb+k*lb-k*k*mm, V=max(0.,thb-k*lb-k*k*tha*tha), S=0; if(R2<0)R2=0;
  for(int i=0;i<N;i++){double c=CR[i],s=SL[i],cl=(i==0?1.0:CR[i-1]); double Z=R2*s*s-V*cl*cl; S+=max(b.ta*c,k*tha*c+(Z>0?sqrt(Z):0));} return .5*S*PI2/N;}
double A(const Box&b){ double thb=b.tb*b.yb,S=0; for(int i=0;i<N;i++){double Z=sq(SL[i])-thb; S+=max(b.ca*CR[i],Z>0?sqrt(Z):0);} return .5*S*PI2/N;}
double D(const Box&b){ double thb=b.tb*b.yb,q=sqrt(max(0.,1-sq(b.yb))),R=b.yb>0?sq(b.ha)*b.ta*q*q/b.yb:0,mt=b.ha*q-sqrt(1-sq(b.ta))/7,S=0;
  for(int i=0;i<N;i++){double c=CR[i],s=SL[i],cl=(i==0?1.0:CR[i-1]),sr=(i==N-1?1.0:SL[i+1]); double Z=R*s*s-thb*cl*cl; double L3=.5*((b.ca+b.ya)*c+(mt>=0?mt*s:mt*sr)); S+=max(max(b.ca*c,L3),Z>0?sqrt(Z):0);} return .5*S*PI2/N;}
const double G8=0.2910262, TH=G8/6;      // gamma_8 = Gamma(4)/(sqrt(pi) Gamma(9/2)) = 0.29102618..., rounded up
double R(const Box&b){ double ze=(7*b.cb-b.ta)/6, X0=1+(7*b.ca-b.ta)*b.ta/8, best=0; const int K=400; for(int i=0;i<K;i++){double m0=i*.4/K,m1=(i+1)*.4/K,mc=min(max(.125,m0),m1); double q=1-mc*mc-(2./9)*(X0-1.125*mc); double r=min(ze+m1/6,(4./3)*sqrt(max(0.,q))); best=max(best,r);} return min(best,ze/(1-TH)); }
double c0(double t){return (6*(1-TH)+t)/7;}
bool test(const Box&b,int reg,double&ex){ double tar=reg==1?R(b):b.cb+max(0.,b.cb-b.ta)/6+2*(1-b.ta)/6; double up=max(A(b),D(b)); double lo=-1; for(double k:KS){lo=max(lo,Jlow(b,k)); if(lo+up>tar+MARG){ex=lo+up-tar;return true;}} ex=lo+up-tar; return false; }
int main(){ for(int i=0;i<N;i++){CR[i]=(i==N-1)?0:cos((i+1)*PI2/N);SL[i]=sin(i*PI2/N);}
  // check of the constant gamma_8
  printf("gamma_8 = %.10f <= %.10f\n",tgamma(4.)/(sqrt(M_PI)*tgamma(4.5)),G8);
  for(int reg=1;reg<=2;reg++){ double t0=reg==1?0:.9,t1=reg==1?.9:.9875; int nt=reg==1?45:20; vector<Box> st; for(int i=0;i<nt;i++){double a=t0+(t1-t0)*i/nt,b=t0+(t1-t0)*(i+1)/nt; double cl=c0(a); for(int j=0;j<10;j++)for(int p=0;p<10;p++)for(int q=0;q<4;q++) st.push_back({cl+(1-cl)*j/10,cl+(1-cl)*(j+1)/10,a,b,p/10.,(p+1)/10.,q/4.,(q+1)/4.});}
    long ok=0,nb=0,open=0; double worst=9; while(!st.empty()){Box b=st.back();st.pop_back();nb++; double ex; if(b.cb<c0(b.ta))continue; if(test(b,reg,ex)){ok++;worst=min(worst,ex);continue;} double wc=(b.cb-b.ca)*.8,wt=(b.tb-b.ta)*.6,wy=(b.yb-b.ya)*.35,wh=(b.hb-b.ha)*.25; if(max(max(wc,wt),max(wy,wh))<2e-4){open++; if(open<10)printf("OPEN c=%.4f t=%.4f y=%.4f h=%.4f ex=%.2e\n",b.ca,b.ta,b.ya,b.ha,ex); continue;}
      Box x=b,z=b; if(wc>=wt&&wc>=wy&&wc>=wh){x.cb=z.ca=(b.ca+b.cb)/2;} else if(wt>=wy&&wt>=wh){x.tb=z.ta=(b.ta+b.tb)/2;} else if(wy>=wh){x.yb=z.ya=(b.ya+b.yb)/2;} else {x.hb=z.ha=(b.ha+b.hb)/2;} st.push_back(x);st.push_back(z); if(nb%2000000==0){printf("  %ld boxes, stack %zu\n",nb,st.size());fflush(stdout);} }
    printf("region %d: %ld boxes examined, %ld verified, %ld open, smallest excess %.2e\n",reg,nb,ok,open,worst); fflush(stdout);} return 0; }
