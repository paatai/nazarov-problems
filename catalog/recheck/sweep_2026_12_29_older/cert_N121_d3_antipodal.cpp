// Curated by Paata Ivanisvili
// Certificate for Result 1j of notes_F.md (N121, d = 3, bodies with diam K = 2R: |c(K)-o| < wbar(K)/2). Double intervals with outward rounding.
// Claim: 2 + int sqrt(1-g^2) ds + kappa*E > 8G,  g = gl - kappa*V_t(s), E = (3/(2C))(G - S*t/2), for 0<=S<=S1, 1/2<=G<=Gm(S), -1<=t<=1.
// g++ -O2 -frounding-math -ffp-contract=off cert_N121_d3_antipodal.cpp ; ./a.out   (default S1 = .99, the range used in the notes; a few seconds)
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
static double dn(double x){return nextafter(x,-INFINITY);} static double up(double x){return nextafter(x,INFINITY);}
struct V{double a,b;V(double x=0):a(x),b(x){}V(double x,double y):a(x),b(y){}};
static V operator+(V x,V y){return V(dn(x.a+y.a),up(x.b+y.b));} static V operator-(V x){return V(-x.b,-x.a);} static V operator-(V x,V y){return x+(-y);}
static V operator*(V x,V y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return V(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static V inv(V x){return V(dn(1/x.b),up(1/x.a));}                      // x > 0
static V Sq(V x){double a=max(x.a,0.),b=max(x.b,0.);return V(max(0.,dn(sqrt(a))),up(sqrt(b)));}
static double low(double x){return x>=1?0:max(0.,dn(sqrt(max(0.,dn(1-up(x*x))))));}  // lower bound of sqrt(1-x^2) for |x| <= x
// lower bound of int_{-1}^1 sqrt(1-g^2) ds; left part s=-1+l r, V=(l/2) r^3; right part s=1-l' r, V=1-(l'/2) r^3
static double integral(V t,double k,double gl){const int N=40;double s=0;for(int side=0;side<2;side++){V l=side?V(1)-t:V(1)+t;if(l.a<0)l.a=0;for(int i=0;i<N;i++){V r(dn((double)i/N),up((double)(i+1)/N)),v=l*V(.5)*r*r*r;V g=side?V(gl)-V(k)+V(k)*v:V(gl)-V(k)*v;double m=max(fabs(g.a),fabs(g.b));s=dn(s+dn(dn(l.a/N)*low(m)));}}return s;}
static double Gm(double S){return min(0.59709,(-(1+3*S)+sqrt((1+3*S)*(1+3*S)+128))/16+1e-12);}   // decreasing in S; Theorem 2 (a) and |c(K)-o| <= c_3 R
static long cnt=0,bad=0;
static double F(double S,double G,double t,double k,double gl){double C=sqrt(1-S*S),l=1+t,r=1-t,s=0;for(int i=0;i<40;i++){double x=(i+.5)/40,v=l/2*x*x*x,g=gl-k*v;s+=l/40*sqrt(max(0.,1-g*g));v=1-r/2*x*x*x;g=gl-k*v;s+=r/40*sqrt(max(0.,1-g*g));}return 2+s+k*1.5/C*(G-S*t/2)-8*G;}
static bool prove(double S1,double S2,double G1,double G2,double t1,double t2,int dep){if(G1>Gm(S1))return true;cnt++;double S=(S1+S2)/2,G=(G1+G2)/2,t=(t1+t2)/2,bk=1.5,bg=.75,b=-9,st=.4;
  for(;st>.01;){bool im=false;for(int d=0;d<4;d++){double k=bk+(d==0?st:d==1?-st:0),g=bg+(d==0?st/2:d==1?-st/2:d==2?st/2:-st/2);if(k<0||k>2||g>1||g-k<-1)continue;double f=F(S,G,t,k,g);if(f>b+1e-9){b=f;bk=k;bg=g;im=true;}}if(!im)st/=2;}
  if(b>0){V Si(S1,S2),Gi(G1,min(G2,up(Gm(S1)))),ti(t1,t2),C=Sq(V(1)-Si*Si);if(C.a>0){double I=integral(ti,bk,bg);V E=V(1.5)*inv(C)*(Gi-V(.5)*Si*ti);V r=V(2)+V(I)+V(bk)*E-V(8)*Gi;if(r.a>0)return true;}}
  if(dep>40){if(bad++<5)printf("FAIL S %.5f G %.5f t %.5f value %.5f\n",S,G,t,b);return false;}
  double w[3]={(S2-S1)*(1+.3/(1-S*S)),(G2-G1)*6,(t2-t1)*.6*(S+.2)};int k=max_element(w,w+3)-w;if(k==0)return prove(S1,S,G1,G2,t1,t2,dep+1)&&prove(S,S2,G1,G2,t1,t2,dep+1);if(k==1)return prove(S1,S2,G1,G,t1,t2,dep+1)&&prove(S1,S2,G,G2,t1,t2,dep+1);return prove(S1,S2,G1,G2,t1,t,dep+1)&&prove(S1,S2,G1,G2,t,t2,dep+1);}
int main(int c,char**v){double S1=c>1?atof(v[1]):.99;bool ok=true;int n=49;for(int i=0;i<n;i++){long c0=cnt;bool r=true;for(int j=0;j<4;j++)r=prove(S1*i/n,S1*(i+1)/n,.5,.59709,-1+j*.5,-.5+j*.5,0)&&r;ok=ok&&r;if(i%7==0||!r)printf("S up to %.3f: %s, %ld boxes\n",S1*(i+1)/n,r?"proved":"NOT PROVED",cnt-c0);fflush(stdout);}printf("0 <= S <= %.4f: %s, %ld boxes\n",S1,ok?"proved":"NOT PROVED",cnt);}
