// Curated by Paata Ivanisvili
// Program 3 for Theorem A (Section 10.2 of HIGHER_2.md): statement (B), the main term.
//
// PROVED HERE: for all 0 <= S <= .72, all G with min(.56,Gs(S)) <= G <= min(3/5,Gs(S)) and all -1 <= t <= 1 there are gamma_L, gamma_R in [gm,1],
// gm = .7 for S <= 1/2 and gm = .6 for S > 1/2, such that
//   A = 2 + int_{-1}^1 sqrt(1-g^2) ds + (3 kappa/(2C)) (G - S t/2) - 8 G > .0201,     kappa = gamma_L+gamma_R, C = sqrt(1-S^2), g = gamma_L - kappa V_t,
// V_t(s) = mass on [-1,s] of the density (3/2)(tent)^2 with the peak t, Gs(S) = (sqrt((1+3S)^2+128)-1-3S)/16 (decreasing in S; formula (5.6) of the text).
//
// METHOD: double intervals with outward rounding; bisection in (S,G,t). For each box gamma_L, gamma_R are found by a floating point search, which needs no justification:
// the hypothesis gm <= gamma <= 1 and the inequality are tested afterwards.  With s = -1+(1+t)x on [-1,t] we have V_t = (1+t)x^3/2, and in the same way from the right end; so
//   int_{-1}^1 sqrt(1-g^2) ds = (1+t) q(gamma_L, kappa(1+t)/2) + (1-t) q(gamma_R, kappa(1-t)/2),   q(a,c) = int_0^1 sqrt(1-(a-c x^3)^2) dx.
// q is bounded from below by linear interpolation in the variable x^3 between the nodes x = i/32, because sqrt(1-g^2) is a concave function of g and g is affine in x^3.
//   * A box is left out only if it contains no G of the range (the line marked SKIP).
//   * A comparison with an undefined value (nan) is false in "v.a > TARGET"; so such a box is never accepted. In addition undefined values are counted.
// Compile and run:  g++ -O2 -frounding-math -ffp-contract=off partA_main.cpp -o main3 && ./main3
// Expected last line: see Section 12 of the text.
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;

// ---------- intervals (all ends are finite in this program) ----------
static double dn(double x){return nextafter(x,-INFINITY);}
static double up(double x){return nextafter(x,INFINITY);}
struct V{double a,b; V(double x=0):a(x),b(x){} V(double x,double y):a(x),b(y){}};
static V operator+(V x,V y){return V(dn(x.a+y.a),up(x.b+y.b));}
static V operator-(V x){return V(-x.b,-x.a);}
static V operator-(V x,V y){return x+(-y);}
static V operator*(V x,V y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b; return V(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static bool okinv=true;                                                         // becomes false if inv is ever used for an interval that is not positive
static V inv(V x){if(!(x.a>0))okinv=false; return V(dn(1/x.b),up(1/x.a));}
static V Sq(V x){if(!(x.a>0))okinv=false; return V(max(0.,dn(sqrt(x.a))),up(sqrt(x.b)));}

// lower bound of sqrt(1-g^2) for g in an interval; the true g is in [-1,1], so 0 is a valid lower bound if the enclosure reaches +-1
static double low(V g){double x=max(fabs(g.a),fabs(g.b)); return x>=1?0:max(0.,dn(sqrt(max(0.,dn(1-up(x*x))))));}

// ---------- quadrature ----------
static const int N=32; static V cub[N+1]; static double wt[N+1],fc[N+1],fw[N+1];   // x_i^3; lower bounds of the weights (>= 0); floating point copies for the search
static void init(){ V w[N+1];
  for(int i=0;i<=N;i++){V x=V(i)*inv(V(N)); cub[i]=x*x*x; fc[i]=pow((double)i/N,3);}
  for(int i=0;i<N;i++){V a=V(i),b=V(i+1),n=V(N),a3=a*a*a,b3=b*b*b,th=((b3*b-a3*a)*V(.25)-a3)*inv(b3-a3);   // th = mean of (x^3-a^3)/(b^3-a^3) over [a,b], b = a+1 (units 1/N)
    w[i]=w[i]+(V(1)-th)*inv(n); w[i+1]=w[i+1]+th*inv(n);}
  for(int i=0;i<=N;i++){wt[i]=w[i].a; fw[i]=(w[i].a+w[i].b)/2; if(!(wt[i]>=0))okinv=false;}}
static double Q(double a,V c){double s=0; for(int i=0;i<=N;i++)s=dn(s+dn(wt[i]*low(V(a)-c*cub[i]))); return s;}          // rigorous lower bound of q(a,c) for all c in the interval
static double q(double a,double c){double s=0; for(int i=0;i<=N;i++){double g=a-c*fc[i]; s+=fw[i]*sqrt(max(0.,1-g*g));} return s;}   // floating point, only for the search

static double Gs(double S){return (-(1+3*S)+sqrt((1+3*S)*(1+3*S)+128))/16;}      // floating point, error < 1e-14; used with a margin 1e-12
static double A(double S,double G,double t,double L,double R){double k=L+R,C=sqrt(1-S*S); return 2+(1+t)*q(L,k*(1+t)/2)+(1-t)*q(R,k*(1-t)/2)+1.5*k/C*(G-S*t/2)-8*G;}

static const double TARGET=.0201,GMAX=.6000000000000001,GMIN=.56;               // GMAX > 3/5
static long boxes=0,failures=0,undefd=0;

static bool prove(double S1,double S2,double G1,double G2,double t1,double t2,int dep){
  if(G1>min(GMAX,Gs(S1)+1e-12)||G2<min(GMIN,Gs(S2)-1e-12))return true;          // SKIP: G above min(3/5,Gs(S)) or below min(.56,Gs(S)) for all S in the box (Gs decreases)
  boxes++;
  double S=(S1+S2)/2,G=(G1+G2)/2,t=(t1+t2)/2,gm=S1>=.5?.6:.7,x=max(gm,.75),y=max(gm,.9),st=.1,b=A(S,G,t,x,y);
  while(st>.004){bool im=false;                                                 // search: x = gamma_L, y = gamma_R
    for(int d=0;d<8;d++){static const int dx[8]={1,-1,0,0,1,1,-1,-1},dy[8]={0,0,1,-1,1,-1,1,-1};
      double X=min(1.,max(gm,x+dx[d]*st)),Y=min(1.,max(gm,y+dy[d]*st)),f=A(S,G,t,X,Y); if(f>b+1e-9){b=f; x=X; y=Y; im=true;}}
    if(!im)st/=2;}
  if(x>=gm&&x<=1&&y>=gm&&y<=1){                                                 // rigorous test for all (S,G,t) in the box with these gamma_L, gamma_R
    V Si(S1,S2),Gi(dn(G1),up(G2)),ti(t1,t2),k=V(x)+V(y),l=V(1)+ti,r=V(1)-ti,C=Sq(V(1)-Si*Si); if(l.a<0)l.a=0; if(r.a<0)r.a=0;   // 1+t, 1-t >= 0
    double q1=Q(x,k*l*V(.5)),q2=Q(y,k*r*V(.5));
    V I=q1>=q2?V(2)*V(q2)+l*V(dn(q1-q2)):V(2)*V(q1)+r*V(dn(q2-q1));             // l q1 + r q2 with l+r = 2
    V a=V(1.5)*k*inv(C),v=V(2)+V(I.a)+Gi*(a-V(8))-a*V(.5)*Si*ti;
    if(std::isnan(v.a)||std::isnan(v.b)||std::isnan(q1)||std::isnan(q2))undefd++;
    else if(v.a>TARGET)return true;}
  if(dep>50){if(failures++<8)printf("FAIL S %.5f G %.5f t %.5f value %.5f\n",S,G,t,b); return false;}
  double w[3]={(S2-S1)*1.3,(G2-G1)*5.5,(t2-t1)*(.8*S+.3)}; int i=max_element(w,w+3)-w;   // which side is halved
  if(i==0)return prove(S1,S,G1,G2,t1,t2,dep+1)&&prove(S,S2,G1,G2,t1,t2,dep+1);
  if(i==1)return prove(S1,S2,G1,G,t1,t2,dep+1)&&prove(S1,S2,G,G2,t1,t2,dep+1);
  return prove(S1,S2,G1,G2,t1,t,dep+1)&&prove(S1,S2,G1,G2,t,t2,dep+1);}

int main(){ init(); bool ok=true; const int n=36;                               // S in [.02 i,.02 (i+1)], G in [.53,GMAX], t in [-1+j/4,-1+(j+1)/4]
  if(!(.02*n>=.72)||!(.02*25==.5)||!(.53<Gs(.72)-1e-12))ok=false;               // the loops cover the whole range; S = 1/2 belongs to a box with gm = .7
  for(int i=0;i<n;i++){long c0=boxes; bool r=true; for(int j=0;j<8;j++)r=prove(.02*i,.02*(i+1),.53,GMAX,-1+j*.25,-.75+j*.25,0)&&r; ok=ok&&r;
    if(i%5==4||i==n-1||!r)printf("S up to %.2f: %s, %ld boxes in the last strip\n",.02*(i+1),r?"proved":"NOT PROVED",boxes-c0); fflush(stdout);}
  ok=ok&&okinv&&failures==0&&undefd==0;
  printf("(B), A > %.4f for 0 <= S <= .72 and G <= .6: %s, %ld boxes, %ld failures, %ld undefined values\n",TARGET,ok?"PROVED":"NOT PROVED",boxes,failures,undefd);
  return ok?0:1;}
