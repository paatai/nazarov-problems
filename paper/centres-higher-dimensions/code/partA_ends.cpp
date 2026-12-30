// Curated by Paata Ivanisvili
// Program 4 for Theorem A (Section 10.3 of HIGHER_2.md): statement (C), the terms from the two ends of the axis.
//
// PROVED HERE: for every configuration (eta, r1, r2, xi), 0 <= eta <= .5545, 0 <= r1 <= 1, 0 <= r2 <= 1.75, 0 <= xi <= pi/2 (r1, r2 = rho_1, rho_2 of the text) and every S that
// satisfy the constraints (6.2)-(6.5) with some G in [.56, 3/5]:  |S| <= .72, and the lower bound (10.3) of  F - (8-1.5 kappa)*.1711*S^-*(1-sigma)  is > -.02
// for all gamma_L, gamma_R in [gm,1], where gm = .7 if |S| <= .5 and gm = .6 if |S| > .5.
//
// METHOD: double intervals with outward rounding; bisection in (eta, r1, r2, xi); on each box the interval value and the mean value form (with interval derivatives).
//   * A box is left out only if one of the constraints fails for all its points (function test, the lines marked SKIP; each of them has a reason in the text).
//   * F is concave in (gamma_L, gamma_R): only the four corners of [gm,1]^2 are checked (loop co).
//   * |S| is replaced by the largest value that the constraints allow for the box (separately for S < 0 and S >= 0, loop sg). If this value is > .72, nothing is accepted.
//   * Branches s = nu or x1 (bs), X' = x1 or x2 (bX), Gamma' = Gamma_1 or Gamma_2 (bG): each choice gives a valid lower bound, one success is enough.
//   * The two maxima in (10.3) (b1, b2): the inequality has to hold for all four combinations.
//   * A comparison with an undefined value (nan) is false in "lo > -DEL"; so such a box is never accepted. In addition undefined values are counted.
// Compile and run:  g++ -O2 -frounding-math -ffp-contract=off partA_ends.cpp -o ends && ./ends
// Expected last line: see Section 12 of the text.
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;

// ---------- intervals ----------
static double dn(double x){return nextafter(x,-INFINITY);}
static double up(double x){return nextafter(x,INFINITY);}
struct V{double a,b; V(double x=0):a(x),b(x){} V(double x,double y):a(x),b(y){}};
static V operator+(V x,V y){return V(dn(x.a+y.a),up(x.b+y.b));}
static V operator-(V x){return V(-x.b,-x.a);}
static V operator-(V x,V y){return x+(-y);}
static double pr(double a,double b){return (a==0||b==0)?0:a*b;}          // 0*inf = 0: infinite ends stand for "arbitrarily large real numbers", never for the value infinity
static V operator*(V x,V y){double p=pr(x.a,y.a),q=pr(x.a,y.b),r=pr(x.b,y.a),s=pr(x.b,y.b); return V(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static V inv(V x){return x.a>0?V(dn(1/x.b),up(1/x.a)):V(-INFINITY,INFINITY);}
static V sqr(V x){V r=x*x; if(r.a<0)r.a=0; return r;}                    // a square is >= 0
static V Sq(V x){double a=max(x.a,0.),b=max(x.b,0.); return V(max(0.,dn(sqrt(a))),up(sqrt(b)));}   // the radicand is >= 0 for every real configuration
static V cosI(V x){return V(max(-1.,cos(x.b)-1e-15),min(1.,cos(x.a)+1e-15));}                      // for 0 <= x <= pi/2+1e-12
static V sinI(V x){return V(max(-1.,sin(x.a)-1e-15),min(1.,sin(x.b)+1e-15));}

// ---------- jets: an interval for the value and intervals for the four partial derivatives ----------
struct J{V v,g[4]; J(V x=V()):v(x){} J(double x):v(x){}};
static J operator+(const J&x,const J&y){J r(x.v+y.v); for(int i=0;i<4;i++)r.g[i]=x.g[i]+y.g[i]; return r;}
static J operator-(const J&x){J r(-x.v); for(int i=0;i<4;i++)r.g[i]=-x.g[i]; return r;}
static J operator-(const J&x,const J&y){return x+(-y);}
static J operator*(const J&x,const J&y){J r(x.v*y.v); for(int i=0;i<4;i++)r.g[i]=x.g[i]*y.v+x.v*y.g[i]; return r;}
static J ch(const J&x,V v,V d){J r(v); for(int i=0;i<4;i++)r.g[i]=x.g[i]*d; return r;}             // chain rule
static J sq(const J&x){return ch(x,sqr(x.v),V(2)*x.v);}
static J Sq(const J&x){V r=Sq(x.v); return ch(x,r,inv(V(2)*r));}
static J inv(const J&x){V r=inv(x.v); return ch(x,r,-sqr(r));}

// ---------- constants ----------
static const V PI(3.141592653589793,3.1415926535897936);
static const double GMAX=.6000000000000001, GMIN=.56, DEL=.02, SMAX=.72;     // GMAX > 3/5
static double Sa(double G){return up(up((up(up(8-dn(16*dn(G*G)))/dn(2*G))-1)/3)+1e-15);}   // upper bound of t_G = ((8-16G^2)/(2G)-1)/3, which decreases in G
static long boxes=0,failures=0,undefd=0;

// ---------- the configuration of the three contact points, formulas (6.1), (8.3) ----------
struct Conf{J chi,x1,x2,nu,Ga,Gb,eta; V per,d12,d13,d23; bool smooth,hasnu;};
static bool conf(const V z[4],Conf&c,bool jets){                                // false: x_1^2 < 0 or x_2^2 < 0 for all points of the box
  J e(z[0]),r1(z[1]),r2(z[2]),xi(z[3]); if(jets){e.g[0]=r1.g[1]=r2.g[2]=xi.g[3]=V(1);}
  J cx=ch(xi,cosI(z[3]),-sinI(z[3])),one(1.),two(2.),half(.5);
  J q1=one-sq(e)-two*e*r1*cx-sq(r1),q2=one-sq(e)+two*e*r2*cx-sq(r2);            // x_1^2, x_2^2 from |p_1| = |p_2| = 1
  if(q1.v.b<0||q2.v.b<0)return false;
  c.smooth=q1.v.a>0&&q2.v.a>0;                                                  // only then the mean value form is used
  c.eta=e; c.chi=Sq(one-sq(e)); c.x1=Sq(q1); c.x2=Sq(q2);
  J s=r1+r2; c.hasnu=s.v.a>0; if(c.hasnu)c.nu=(r2*c.x1+r1*c.x2)*inv(s);
  J w=xi*J(inv(PI)); c.Ga=c.x1+e+r1*cx; c.Gb=e+half*(r1*(one+cx)+r2*(one-cx))+(one-w)*c.x1+w*c.x2;   // Gamma_1, Gamma_2
  c.d12=Sq(sqr(c.x1.v-c.x2.v)+sqr(s.v)); c.d13=Sq(sqr(c.x1.v+c.chi.v)+sqr(r1.v)); c.d23=Sq(sqr(c.x2.v+c.chi.v)+sqr(r2.v)); c.per=c.d12+c.d13+c.d23;
  return true;}

// ---------- one box: centre x, half widths h ----------
static bool test(const double x[4],const double h[4]){
  V z[4],m[4]; for(int i=0;i<4;i++){z[i]=V(dn(x[i]-h[i])-1e-13,up(x[i]+h[i])+1e-13); if(z[i].a<0)z[i].a=0; m[i]=V(x[i]);}   // 1e-13 covers all rounding in the subdivision
  Conf B,C;
  if(!conf(z,B,true))return true;                                               // SKIP 1: no real x_1 or x_2
  double t0=Sa(GMIN); if(z[0].a>t0)return true;                                 // SKIP 2: eta > t_G for all G >= .56
  if(B.per.a>up(8*GMAX))return true;                                            // SKIP 3: perimeter > 8*(3/5)
  if(B.d12.a>B.d13.b||B.d12.a>B.d23.b)return true;                              // SKIP 4: [p_1,p_2] is not the shortest side
  double Gl=max(GMIN,dn(B.per.a/8)); if(Gl>=GMAX)return true;                   // SKIP 5: 8G >= perimeter; Gl is a lower bound for G
  t0=Sa(Gl); if(z[0].a>t0)return true;                                          // SKIP 6: eta > t_G for all G >= Gl
  bool mv=B.smooth&&conf(m,C,false);
  for(int sg=-1;sg<=1;sg+=2)for(int co=0;co<4;co++){ bool good=false;
    for(int bs=0;bs<2&&!good;bs++)for(int bX=0;bX<2&&!good;bX++)for(int bG=0;bG<2&&!good;bG++){
      if(bs==0&&!B.hasnu)continue;                                              // (this branch gives nothing; not an acceptance)
      const J&sB=bs?B.x1:B.nu,&XB=bX?B.x2:B.x1,&GB=bG?B.Gb:B.Ga; double sl=sB.v.a,Xl=XB.v.a,el=z[0].a;
      double aL=0,aR=0,cS=0,gm=.7;                                              // upper bounds of (9/8)S^+/C, (9/8)S^-/C, S^-; gm = gamma_min
      if(sg<0){                                                                 // S < 0: |S| s + eta C <= t0 and C >= eta/t0
        double S,R=dn(sqrt(max(0.,dn(dn(sl*sl)+dn(el*el))))),top=up(sqrt(max(0.,up(1-dn(dn(el/t0)*dn(el/t0))))));
        if(sl<=up(sqrt(max(0.,up(up(t0*t0)-dn(el*el)))))||R<=t0)S=top;
        else{double be=dn(atan2(el,sl))-1e-15,an=up(asin(min(1.,up(t0/R))))+1e-15-be; if(an<0)an=0; S=min(top,up(sin(min(an,1.5)))+1e-15);}   // sin 1.5 > SMAX
        if(S>SMAX)continue;                                                     // not accepted
        double Cm=dn(sqrt(dn(1-up(S*S)))); aR=up(up(1.125*S)/Cm); cS=S; if(S>.5)gm=.6;}
      else{                                                                     // S >= 0: chi S + eta C = sin(arcsin S + arcsin eta) <= t0
        double an=up(asin(t0))+1e-15-(asin(el)-1e-15); if(an<0)an=0;
        if(an>.8)continue;                                                      // not accepted (sin .8 = .7173... < SMAX)
        if(sin(an)>.4999999)gm=.6; aL=up(1.125*(up(tan(an))+1e-15));}
      double gL=co&1?1:gm,gR=co&2?1:gm,cost=up(.1711*cS); V k=V(gL)+V(gR);
      double root=(gR==1||sl<.6)?1:0;                                           // 0 only if gamma_R = gm and s >= .6: then gamma_R+mu_R <= 1, see 10.3
      double r0=up(sqrt(max(0.,up(1-dn(Xl*Xl))))); V rX(r0,r0);                 // upper bound of sqrt(1-X'^2) on the box
      double gdef=max(0.,up(1-GB.v.a));                                         // upper bound of (1-Gamma')^+ on the box
      auto F=[&](const Conf&c,int b1,int b2){ const J&s=bs?c.x1:c.nu,&X=bX?c.x2:c.x1,&G=bG?c.Gb:c.Ga; J one(1.),K(k);
        J qt=J(V(.75)*k)*inv(c.chi+X),La=qt*(c.eta+J(V(root)*rX));              // q~ and Lambda
        J m1=b1?J(2.)*qt*c.eta:J(V(2)-V(gL)+k*V(aL)),m2=b2?La:J(V(2)-V(gR)+k*V(aR));
        return J(V(gL))*(c.chi+c.eta-one)-(one-c.chi)*m1+J(V(gR))*(G-one)-(one-X)*m2-(X-s)*La+J(V(.5)*k)*c.eta-J((V(8)-V(1.5)*k)*V(cost))*(one-s)-qt*J(V(gdef))*(one-s);};
      bool all=true;
      for(int b1=0;b1<2&&all;b1++)for(int b2=0;b2<2&&all;b2++){ J f=F(B,b1,b2); double lo=f.v.a; if(std::isnan(f.v.a)||std::isnan(f.v.b))undefd++;
        if(mv){J c=F(C,b1,b2); V s=c.v; for(int i=0;i<4;i++)s=s+f.g[i]*V(-h[i]-2e-13,h[i]+2e-13); if(std::isnan(s.a))undefd++; if(s.a>lo)lo=s.a;}
        if(!(lo>-DEL))all=false;}
      if(all)good=true;}
    if(!good)return false;}
  return true;}

static bool prove(const double x[4],const double h[4],int dep){
  boxes++; if(test(x,h))return true;
  if(dep>60){if(failures++<8)printf("FAIL eta %.5f r1 %.5f r2 %.5f xi %.5f  h %.2g %.2g %.2g %.2g\n",x[0],x[1],x[2],x[3],h[0],h[1],h[2],h[3]); return false;}
  double w[4]={h[0]*2,h[1]*1.5,h[2]*(.35+x[3]*.6),h[3]*(.1+.6*x[2]+x[1]*.6)},H[4]; int k=max_element(w,w+4)-w; copy(h,h+4,H); H[k]/=2;   // which side is halved
  bool r=true; for(int s=-1;s<=1;s+=2){double y[4]; copy(x,x+4,y); y[k]+=s*H[k]; r=prove(y,H,dep+1)&&r;}
  return r;}

int main(){
  const int n=20; const double he=.5545/n/2; bool ok=true;                      // t_G <= Sa(.56) = .5543 < .5545
  if(!(Sa(GMIN)<.5545)||!(up(sin(.8))<SMAX)||!(sin(1.5)>SMAX))ok=false;
  for(int i=0;i<n;i++){long c0=boxes; bool r=true;
    for(int a=0;a<4;a++)for(int b=0;b<7;b++)for(int d=0;d<4;d++){               // r1 in [a/4,(a+1)/4], r2 in [b/4,(b+1)/4], xi in [d,d+1]*pi/8
      double x[4]={(2*i+1)*he,(2*a+1)/8.,(2*b+1)/8.,(2*d+1)*M_PI/16},h[4]={he+1e-14,.125,.125,M_PI/16+1e-14}; r=prove(x,h,0)&&r;}
    ok=ok&&r; printf("eta up to %.4f: %s, %ld boxes\n",(2*i+2)*he,r?"proved":"NOT PROVED",boxes-c0); fflush(stdout);}
  ok=ok&&failures==0&&undefd==0;
  printf("(C), F - cost > -%.3f for .56 <= G <= .6, 0 <= eta <= .5545: %s, %ld boxes, %ld failures, %ld undefined values\n",DEL,ok?"PROVED":"NOT PROVED",boxes,failures,undefd);
  return ok?0:1;}
