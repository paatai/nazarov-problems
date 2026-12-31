// Curated by Paata Ivanisvili
// Part B of the certificate for Result 1k of notes_F.md (problem N121): |c(K)-o| < wbar(K)/2 for every convex body K in R^3. The main term.
// Proved here: for all 0 <= S <= .72, min(.56,Ga(S)) <= G <= min(.59709,Ga(S)), -1 <= t <= 1 there are gamma_L, gamma_R in [gm,1], gm = .7 for S <= .5 and gm = .6 for S > .5, with
//   A = 2 + int_{-1}^1 sqrt(1-g^2) ds + (3 kappa/(2C)) (G - S t/2) - 8 G > .0201,   kappa = gamma_L+gamma_R, C = sqrt(1-S^2), g = gamma_L - kappa V_t.
// (V_t(s) = mass on [-1,s] of the density (3/2)(tent)^2 with peak t; Ga(S) = (sqrt((1+3S)^2+128)-1-3S)/16.)
// Double intervals with outward rounding; bisection in (S,G,t). gamma_L, gamma_R come from a floating point search, which needs no justification.
// The integral is bounded from below by linear interpolation in g between nodes, because sqrt(1-g^2) is concave in g.
// Compile and run:  g++ -O2 -frounding-math -ffp-contract=off cert_N121_d3_main.cpp -o main3 && ./main3     Running time: less than one second.
// Expected last line of the output:
//   A > 0.0201 for 0 <= S <= .72: proved, 4712 boxes, 0 failures
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
static double dn(double x){return nextafter(x,-INFINITY);} static double up(double x){return nextafter(x,INFINITY);}
struct V{double a,b;V(double x=0):a(x),b(x){}V(double x,double y):a(x),b(y){}};
static V operator+(V x,V y){return V(dn(x.a+y.a),up(x.b+y.b));} static V operator-(V x){return V(-x.b,-x.a);} static V operator-(V x,V y){return x+(-y);}
static V operator*(V x,V y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return V(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static V inv(V x){return V(dn(1/x.b),up(1/x.a));}                                   // x > 0
static V Sq(V x){double a=max(x.a,0.),b=max(x.b,0.);return V(max(0.,dn(sqrt(a))),up(sqrt(b)));}
static double low(V g){double x=max(fabs(g.a),fabs(g.b));return x>=1?0:max(0.,dn(sqrt(max(0.,dn(1-up(x*x))))));}
static const int N=32;static V cub[N+1];static double wt[N+1],fc[N+1],fw[N+1];            // nodes x_i^3 and lower bounds of the weights
static void init(){V w[N+1];for(int i=0;i<=N;i++){V x=V(i)*inv(V(N));cub[i]=x*x*x;fc[i]=pow((double)i/N,3);}
  for(int i=0;i<N;i++){V a=V(i),b=V(i+1),n=V(N);V a3=a*a*a,b3=b*b*b;V th=((b3*b-a3*a)*V(.25)-a3)*inv(b3-a3);w[i]=w[i]+(V(1)-th)*inv(n);w[i+1]=w[i+1]+th*inv(n);} // sqrt(1-g^2) is concave in g, g is affine in x^3
  for(int i=0;i<=N;i++){wt[i]=w[i].a;fw[i]=(w[i].a+w[i].b)/2;}}
static double Q(double gm,V c){double s=0;for(int i=0;i<=N;i++)s=dn(s+dn(wt[i]*low(V(gm)-c*cub[i])));return s;}   // lower bound of int_0^1 sqrt(1-(gm-c x^3)^2) dx
static double q(double gm,double c){double s=0;for(int i=0;i<=N;i++){double g=gm-c*fc[i];s+=fw[i]*sqrt(max(0.,1-g*g));}return s;}
static double Ga(double S){return (-(1+3*S)+sqrt((1+3*S)*(1+3*S)+128))/16;}
static double A(double S,double G,double t,double L,double R){double k=L+R,C=sqrt(1-S*S);return 2+(1+t)*q(L,k*(1+t)/2)+(1-t)*q(R,k*(1-t)/2)+1.5*k/C*(G-S*t/2)-8*G;}
static double TARGET=.0201;static long cnt=0,bad=0;
static bool prove(double S1,double S2,double G1,double G2,double t1,double t2,int dep){
  if(G1>min(.59709,Ga(S1)+1e-12)||G2<min(.56,Ga(S2)-1e-12))return true;cnt++;                              // Ga decreases
  double S=(S1+S2)/2,G=(G1+G2)/2,t=(t1+t2)/2,g=S1>=.5?.6:.7,x=max(g,.75),y=max(g,.9),st=.1,b=A(S,G,t,x,y);
  while(st>.004){bool im=false;for(int d=0;d<8;d++){static const int dx[8]={1,-1,0,0,1,1,-1,-1},dy[8]={0,0,1,-1,1,-1,1,-1};double X=min(1.,max(g,x+dx[d]*st)),Y=min(1.,max(g,y+dy[d]*st)),f=A(S,G,t,X,Y);if(f>b+1e-9){b=f;x=X;y=Y;im=true;}}if(!im)st/=2;}
  if(b>TARGET){V Si(S1,S2),Gi(dn(G1),up(G2)),ti(t1,t2),k=V(x)+V(y),l=V(1)+ti,r=V(1)-ti,C=Sq(V(1)-Si*Si);if(l.a<0)l.a=0;if(r.a<0)r.a=0;
    double q1=Q(x,k*l*V(.5)),q2=Q(y,k*r*V(.5));V I=q1>=q2?V(2)*V(q2)+l*V(dn(q1-q2)):V(2)*V(q1)+r*V(dn(q2-q1));                     // l+r = 2
    V a=V(1.5)*k*inv(C);V v=V(2)+V(I.a)+Gi*(a-V(8))-a*V(.5)*Si*ti;if(v.a>TARGET)return true;}
  if(dep>50){if(bad++<8)printf("FAIL S %.5f G %.5f t %.5f value %.5f\n",S,G,t,b);return false;}
  double w[3]={(S2-S1)*1.3,(G2-G1)*5.5,(t2-t1)*(.8*S+.3)};int i=max_element(w,w+3)-w;if(i==0)return prove(S1,S,G1,G2,t1,t2,dep+1)&&prove(S,S2,G1,G2,t1,t2,dep+1);if(i==1)return prove(S1,S2,G1,G,t1,t2,dep+1)&&prove(S1,S2,G,G2,t1,t2,dep+1);return prove(S1,S2,G1,G2,t1,t,dep+1)&&prove(S1,S2,G1,G2,t,t2,dep+1);}
int main(int c,char**v){init();if(c>1)TARGET=atof(v[1]);bool ok=true;int n=36;for(int i=0;i<n;i++){long c0=cnt;bool r=true;for(int j=0;j<8;j++)r=prove(.02*i,.02*(i+1),.53,.59709,-1+j*.25,-.75+j*.25,0)&&r;ok=ok&&r;if(i%5==4||i==n-1||!r)printf("S up to %.2f: %s, %ld boxes\n",.02*(i+1),r?"proved":"NOT PROVED",cnt-c0);fflush(stdout);}
  printf("A > %.4f for 0 <= S <= .72: %s, %ld boxes, %ld failures\n",TARGET,ok?"proved":"NOT PROVED",cnt,bad);}
