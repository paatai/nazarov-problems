// Curated by Paata Ivanisvili
// Part C of the certificate for Result 1k of notes_F.md (problem N121): |c(K)-o| < wbar(K)/2 for every convex body K in R^3. The terms from the two ends of the axis.
// Proved here: F - (8-1.5 kappa)*.1711*S^-*(1-sigma) > -.02 (F as in step (5) of the text) for all positions (eta,r1,r2,xi) of the three contact points
// (r1, r2 = rho_1, rho_2 of the text; 0 <= eta <= .5543, 0 <= r1 <= 1, 0 <= r2 <= 1.75, 0 <= xi <= pi/2) and all S that satisfy the constraints of step (1); for these |S| <= .72.
// F is concave in (gamma_L,gamma_R), so only the corners of [gm,1]^2 are checked (gm = .7 if |S| <= .5, gm = .6 if .5 < |S| <= .72); |S| is replaced by its largest possible value.
// Double intervals with outward rounding, mean value form, bisection. A box is skipped only if one of the constraints fails on the whole box.
// Branches per box: sigma >= nu or >= x1 (bs), X >= x1 or >= x2 (bX), the two lower bounds of Gamma (bG): any one of them may be used. The maxima (b1, b2): both cases must hold.
// Compile and run:  g++ -O2 -frounding-math -ffp-contract=off cert_N121_d3_ends.cpp -o ends3 && ./ends3     Running time: about 95 seconds of processor time.
// Expected last line of the output:
//   F > -0.020: proved, 194874 boxes, 0 failures
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
static double dn(double x){return nextafter(x,-INFINITY);} static double up(double x){return nextafter(x,INFINITY);}
struct V{double a,b;V(double x=0):a(x),b(x){}V(double x,double y):a(x),b(y){}};
static V operator+(V x,V y){return V(dn(x.a+y.a),up(x.b+y.b));} static V operator-(V x){return V(-x.b,-x.a);} static V operator-(V x,V y){return x+(-y);}
static double pr(double a,double b){return (a==0||b==0)?0:a*b;}
static V operator*(V x,V y){double p=pr(x.a,y.a),q=pr(x.a,y.b),r=pr(x.b,y.a),s=pr(x.b,y.b);return V(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static V inv(V x){return x.a>0?V(dn(1/x.b),up(1/x.a)):V(-INFINITY,INFINITY);}
static V sqr(V x){V r=x*x;if(r.a<0)r.a=0;return r;}
static V Sq(V x){double a=max(x.a,0.),b=max(x.b,0.);return V(max(0.,dn(sqrt(a))),up(sqrt(b)));}
static V cosI(V x){return V(max(-1.,cos(x.b)-1e-15),min(1.,cos(x.a)+1e-15));} static V sinI(V x){return V(max(-1.,sin(x.a)-1e-15),min(1.,sin(x.b)+1e-15));} // 0 <= x <= pi/2 (+1e-12)
struct J{V v,g[4];J(V x=V()):v(x){}J(double x):v(x){}};
static J operator+(const J&x,const J&y){J r(x.v+y.v);for(int i=0;i<4;i++)r.g[i]=x.g[i]+y.g[i];return r;} static J operator-(const J&x){J r(-x.v);for(int i=0;i<4;i++)r.g[i]=-x.g[i];return r;} static J operator-(const J&x,const J&y){return x+(-y);}
static J operator*(const J&x,const J&y){J r(x.v*y.v);for(int i=0;i<4;i++)r.g[i]=x.g[i]*y.v+x.v*y.g[i];return r;}
static J ch(const J&x,V v,V d){J r(v);for(int i=0;i<4;i++)r.g[i]=x.g[i]*d;return r;}
static J sq(const J&x){return ch(x,sqr(x.v),V(2)*x.v);} static J Sq(const J&x){V r=Sq(x.v);return ch(x,r,inv(V(2)*r));} static J inv(const J&x){V r=inv(x.v);return ch(x,r,-sqr(r));}
static const V PI(3.141592653589793,3.1415926535897936);
static double GMAX=.59709,GMIN=.56,DEL=.02,SMAX=.72;                                               // gamma >= .7 if |S| <= .5, gamma >= .6 if .5 < |S| <= .72
static double Sa(double G){return up(up((up(up(8-dn(16*dn(G*G)))/dn(2*G))-1)/3)+1e-15);}          // upper bound of ((8-16G^2)/(2G)-1)/3
struct Conf{J c3,x1,x2,nu,Ga,Gb,eta;V per,d12,d13,d23;bool okx,oknu;};
static bool conf(const V z[4],Conf&c,bool jets){ // false: empty box
  J e(z[0]),r1(z[1]),r2(z[2]),xi(z[3]);if(jets){e.g[0]=r1.g[1]=r2.g[2]=xi.g[3]=V(1);}
  J cx=ch(xi,cosI(z[3]),-sinI(z[3])),sx=ch(xi,sinI(z[3]),cosI(z[3])),one(1.),two(2.),half(.5);
  J q1=one-sq(e)-two*e*r1*cx-sq(r1),q2=one-sq(e)+two*e*r2*cx-sq(r2);if(q1.v.b<0||q2.v.b<0)return false;c.okx=q1.v.a>0&&q2.v.a>0;
  c.eta=e;c.c3=Sq(one-sq(e));c.x1=Sq(q1);c.x2=Sq(q2);J s=r1+r2;c.oknu=s.v.a>0;if(c.oknu)c.nu=(r2*c.x1+r1*c.x2)*inv(s);
  J w=xi*J(inv(PI));c.Ga=c.x1+e+r1*cx;c.Gb=e+half*(r1*(one+cx)+r2*(one-cx))+(one-w)*c.x1+w*c.x2;
  c.d12=Sq(sqr(c.x1.v-c.x2.v)+sqr(s.v));c.d13=Sq(sqr(c.x1.v+c.c3.v)+sqr(r1.v));c.d23=Sq(sqr(c.x2.v+c.c3.v)+sqr(r2.v));c.per=c.d12+c.d13+c.d23;return true;}
static long cnt=0,bad=0;
static bool test(const double x[4],const double h[4]){
  V z[4],m[4];for(int i=0;i<4;i++){z[i]=V(dn(x[i]-h[i])-1e-13,up(x[i]+h[i])+1e-13);if(z[i].a<0)z[i].a=0;m[i]=V(x[i]);}
  Conf B,C;if(!conf(z,B,true))return true;double t0=Sa(GMIN);if(z[0].a>t0)return true;
  if(B.per.a>up(8*GMAX))return true;if(B.d12.a>B.d13.b||B.d12.a>B.d23.b)return true;                 // perimeter; [p1,p2] is the shortest side
  double Gl=max(GMIN,dn(B.per.a/8));if(Gl>=GMAX)return true;t0=Sa(Gl);if(z[0].a>t0)return true;
  bool mv=B.okx&&conf(m,C,false);
  for(int sg=-1;sg<=1;sg+=2){for(int co=0;co<4;co++){bool good=false;
    for(int bs=0;bs<2&&!good;bs++)for(int bX=0;bX<2&&!good;bX++)for(int bG=0;bG<2&&!good;bG++){if(bs==0&&!B.oknu)continue;
      const J&sB=bs?B.x1:B.nu,&XB=bX?B.x2:B.x1,&GB=bG?B.Gb:B.Ga;double sl=sB.v.a,Xl=XB.v.a;
      double aL=0,aR=0,cS=0,gm=.7;double el=z[0].a;
      if(sg<0){ // largest |S| with |S| sigma + eta C <= t0, C >= eta/t0
        double S,R=dn(sqrt(max(0.,dn(dn(sl*sl)+dn(el*el)))));double top=up(sqrt(max(0.,up(1-dn(dn(el/t0)*dn(el/t0))))));
        if(sl<=up(sqrt(max(0.,up(up(t0*t0)-dn(el*el)))))||R<=t0)S=top;else{double be=dn(atan2(el,sl))-1e-15,an=up(asin(min(1.,up(t0/R))))+1e-15-be;if(an<0)an=0;S=min(top,up(sin(min(an,1.5)))+1e-15);}
        if(S>SMAX){good=false;continue;}double Cm=dn(sqrt(dn(1-up(S*S))));aR=up(up(1.125*S)/Cm);cS=S;if(S>.5)gm=.6;}
      else{double an=up(asin(t0))+1e-15-(asin(el)-1e-15);if(an<0)an=0;if(an>.8)continue;if(sin(an)>.4999999)gm=.6;aL=up(1.125*(up(tan(an))+1e-15));}
      double gL=co&1?1:gm,gR=co&2?1:gm,cG=up(.1711*cS);V k=V(gL)+V(gR);V W=B.c3.v+XB.v;double e=(gR==1||sl<.6)?1:0;V rX(0,up(sqrt(max(0.,up(1-dn(Xl*Xl))))));rX.a=rX.b;double gdef=max(0.,1-GB.v.a);
      auto F=[&](const Conf&c,int b1,int b2){const J&s=bs?c.x1:c.nu,&X=bX?c.x2:c.x1,&G=bG?c.Gb:c.Ga;J one(1.),K(k),iW=inv(c.c3+X),q75=J(V(.75)*k)*iW;J A=q75*(c.eta+J(V(e)*rX));
        J m1=b1?J(V(2)*V(1))*q75*c.eta:J(V(2)-V(gL)+k*V(aL)),m2=b2?A:J(V(2)-V(gR)+k*V(aR));
        return J(V(gL))*(c.c3+c.eta-one)-(one-c.c3)*m1+J(V(gR))*(G-one)-(one-X)*m2-(X-s)*A+J(V(.5)*k)*c.eta-J((V(8)-V(1.5)*k)*V(cG))*(one-s)-q75*J(V(gdef))*(one-s);};
      bool all=true;for(int b1=0;b1<2&&all;b1++)for(int b2=0;b2<2&&all;b2++){J f=F(B,b1,b2);double lo=f.v.a;if(mv){J c=F(C,b1,b2);V s=c.v;for(int i=0;i<4;i++)s=s+f.g[i]*V(-h[i]-2e-13,h[i]+2e-13);lo=max(lo,s.a);}if(!(lo>-DEL))all=false;}
      if(all)good=true;}
    if(!good)return false;}}
  return true;}
static bool prove(double x[4],double h[4],int dep){cnt++;if(test(x,h))return true;if(dep>60){if(bad++<8)printf("FAIL eta %.5f r1 %.5f r2 %.5f xi %.5f  h %.2g %.2g %.2g %.2g\n",x[0],x[1],x[2],x[3],h[0],h[1],h[2],h[3]);return false;}
  double w[4]={h[0]*2,h[1]*1.5,h[2]*(.35+x[3]*.6),h[3]*(.1+.6*x[2]+x[1]*.6)};int k=max_element(w,w+4)-w;double H[4];copy(h,h+4,H);H[k]/=2;bool r=true;for(int s=-1;s<=1;s+=2){double y[4];copy(x,x+4,y);y[k]+=s*H[k];r=prove(y,H,dep+1)&&r;}return r;}
int main(int c,char**v){int n=20;double e1=c>1?atof(v[1]):0,e2=c>2?atof(v[2]):.5545; // eta <= t_G <= .5543
  if(c>3)DEL=atof(v[3]);int B1=0,B2=7;if(c>5){B1=atoi(v[4]);B2=atoi(v[5]);}  // r1 <= sqrt(1-eta^2) <= 1, r2 <= 1+eta < 1.75
  bool ok=true;for(int i=0;i<n;i++){long c0=cnt;double he=(e2-e1)/n/2;bool r=true;for(int a=0;a<4;a++)for(int b=B1;b<B2;b++)for(int d=0;d<4;d++){double x[4]={e1+(2*i+1)*he,(2*a+1)/8.,(2*b+1)/8.,(2*d+1)*M_PI/16},h[4]={he+1e-14,.125,.125,M_PI/16+1e-14};r=prove(x,h,0)&&r;}ok=ok&&r;printf("eta up to %.4f: %s, %ld boxes\n",e1+(2*i+2)*he,r?"proved":"NOT PROVED",cnt-c0);fflush(stdout);}
  printf("F > -%.3f: %s, %ld boxes, %ld failures\n",DEL,ok?"proved":"NOT PROVED",cnt,bad);}
