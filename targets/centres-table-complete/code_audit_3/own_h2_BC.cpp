// Curated by Paata Ivanisvili
// N121, audit 3: independent proof of the statements (B) and (C) of HIGHER_2.md (Theorem A, d=3).  Own arithmetic (rounding mode upward, negative lower ends stored).
// (B): own search for gamma, gamma', 40 nodes.  (C): the numbers sigma, X, Gamma are taken as true maxima (no branches); a maximum of two functions gets the hull of both gradients.
// g++ -O2 -frounding-math -ffp-contract=off own_h2_BC.cpp -o own_h2 ; ./own_h2 B ; ./own_h2 C
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
using namespace std; typedef double D; static const D INF=1e300;
struct I{D n,h;I(D x=0):n(-x),h(x){}I(D l,D u,int):n(-l),h(u){}D lo()const{return -n;}};
static inline I operator+(I a,I b){I r;r.n=a.n+b.n;r.h=a.h+b.h;return r;} static inline I operator-(I a){I r;r.n=a.h;r.h=a.n;return r;} static inline I operator-(I a,I b){return a+(-b);}
static inline I operator*(I a,I b){I r;D al=-a.n,bl=-b.n;r.h=max(max(al*bl,al*b.h),max(a.h*bl,a.h*b.h));r.n=max(max(a.n*bl,a.n*b.h),max((-a.h)*bl,(-a.h)*b.h));return r;}
static inline I inv(I a){if(!(a.lo()>1e-150))return I(-INF,INF,0);I r;r.h=1/a.lo();r.n=(-1.)/a.h;return r;}
static inline D sdn(D x){if(!(x>0))return 0;D s=sqrt(x);return nextafter(nextafter(s,0),0);} static inline I Sqrt(I a){return I(sdn(a.lo()),sqrt(max(a.h,0.)),0);}
static inline I sq(I a){I r=a*a;if(r.n>0)r.n=0;return r;} static inline I hull(I a,I b){I r;r.n=max(a.n,b.n);r.h=max(a.h,b.h);return r;}
static D near(D(*f)(D),D x){fesetround(FE_TONEAREST);D r=f(x);fesetround(FE_UPWARD);return r;}
static const I PI(3.141592653589793,3.1415926535897936,0);
// ---------------- (B)
static const int N=40; static I cub[N+1],wt[N+1]; static D fc[N+1],fw[N+1];
static void initB(){for(int i=0;i<=N;i++){I x=I(i)*inv(I(N));cub[i]=x*x*x;wt[i]=I(0);}for(int i=0;i<N;i++){I a(i),b(i+1),a3=a*a*a,b3=b*b*b,th=((b3*b-a3*a)*I(.25)-a3)*inv(b3-a3);wt[i]=wt[i]+(I(1)-th)*inv(I(N));wt[i+1]=wt[i+1]+th*inv(I(N));}for(int i=0;i<=N;i++){fc[i]=cub[i].h;fw[i]=wt[i].h;}}
static D Qlow(D a,I c){I s(0);for(int i=0;i<=N;i++){I g=I(a)-c*cub[i];D m=max(fabs(g.h),fabs(g.lo()));D v=m>=1?0:sdn((I(1)-I(m)*I(m)).lo());s=s+wt[i]*I(v);}return s.lo();}
static D qf(D a,D c){D s=0;for(int i=0;i<=N;i++){D g=a-c*fc[i];s+=fw[i]*sqrt(max(0.,1-g*g));}return s;}
static D Af(D S,D G,D t,D L,D R){D k=L+R;return 2+(1+t)*qf(L,k*(1+t)/2)+(1-t)*qf(R,k*(1-t)/2)+1.5*k/sqrt(1-S*S)*(G-S*t/2)-8*G;}
static D Gs(D S){return (-(1+3*S)+sqrt((1+3*S)*(1+3*S)+128))/16;} static long nb=0,nfail=0; static D minA=9;
static bool proveB(D S1,D S2,D G1,D G2,D t1,D t2,int dep){if(G1>min(.6+1e-12,Gs(S1)+1e-12)||G2<min(.56-1e-12,Gs(S2)-1e-12))return true;nb++;D S=(S1+S2)/2,G=(G1+G2)/2,t=(t1+t2)/2,gm=S1>=.5?.6:.7;
  D bx=1,by=1,b=-9;for(int i=0;i<=6;i++)for(int j=0;j<=6;j++){D x=gm+(1-gm)*i/6,y=gm+(1-gm)*j/6,f=Af(S,G,t,x,y);if(f>b){b=f;bx=x;by=y;}}for(D h=(1-gm)/12;h>.002;h/=2)for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){D x=min(1.,max(gm,bx+i*h)),y=min(1.,max(gm,by+j*h)),f=Af(S,G,t,x,y);if(f>b){b=f;bx=x;by=y;}}
  if(dep==0||(S2-S1)<.02)minA=min(minA,b); I Si(S1,S2,0),Gi(G1,G2,0),ti(t1,t2,0),k=I(bx)+I(by),l(max(0.,-((-t1)-1)),t2+1,0),r(max(0.,-(t2-1)),1-t1,0),a=I(1.5)*k*inv(Sqrt(I(1)-Si*Si));D q1=Qlow(bx,k*l*I(.5)),q2=Qlow(by,k*r*I(.5));
  I In=q1>=q2?I(2)*I(q2)+l*(I(q1)-I(q2)):I(2)*I(q1)+r*(I(q2)-I(q1));I v=I(2)+I(In.lo())+Gi*(a-I(8))-a*I(.5)*Si*ti;if(v.lo()>.0201)return true;if(dep>45){if(nfail++<5)printf("FAIL B: S %g G %g t %g  A %g\n",S,G,t,b);return false;}
  D w[3]={(S2-S1)*1.3,(G2-G1)*5.5,(t2-t1)*(.8*S+.3)};int i=max_element(w,w+3)-w;if(i==0){bool u=proveB(S1,S,G1,G2,t1,t2,dep+1);return proveB(S,S2,G1,G2,t1,t2,dep+1)&&u;}if(i==1){bool u=proveB(S1,S2,G1,G,t1,t2,dep+1);return proveB(S1,S2,G,G2,t1,t2,dep+1)&&u;}bool u=proveB(S1,S2,G1,G2,t1,t,dep+1);return proveB(S1,S2,G1,G2,t,t2,dep+1)&&u;}
// ---------------- (C)
struct J{I v,d[4];J(D x=0):v(x){}J(I x):v(x){}};
static inline J operator+(const J&a,const J&b){J r;r.v=a.v+b.v;for(int i=0;i<4;i++)r.d[i]=a.d[i]+b.d[i];return r;} static inline J operator-(const J&a){J r;r.v=-a.v;for(int i=0;i<4;i++)r.d[i]=-a.d[i];return r;} static inline J operator-(const J&a,const J&b){return a+(-b);}
static inline J operator*(const J&a,const J&b){J r;r.v=a.v*b.v;for(int i=0;i<4;i++)r.d[i]=a.d[i]*b.v+a.v*b.d[i];return r;} static inline J ch(const J&a,I v,I dv){J r;r.v=v;for(int i=0;i<4;i++)r.d[i]=(a.d[i].h==0&&a.d[i].n==0)?I(0):dv*a.d[i];return r;}
static inline J Inv(const J&a){I w=inv(a.v);return ch(a,w,-(w*w));} static inline J Root(const J&a){I w=Sqrt(a.v);return ch(a,w,I(.5)*inv(w));} static inline J Max(const J&a,const J&b){if(a.v.lo()>=b.v.h)return a;if(b.v.lo()>=a.v.h)return b;J r;r.v=I(max(a.v.lo(),b.v.lo()),max(a.v.h,b.v.h),0);for(int i=0;i<4;i++)r.d[i]=hull(a.d[i],b.d[i]);return r;}
struct Cf{J eta,chi,x1,x2,sig,X,Ga;I d12,d13,d23;bool smooth;};
static bool conf(const I z[4],Cf&c,bool grad){J e(z[0]),a(z[1]),b(z[2]),xi(z[3]);if(grad){e.d[0]=a.d[1]=b.d[2]=xi.d[3]=I(1);}I co(max(0.,near(cos,z[3].h)-1e-15),min(1.,near(cos,z[3].lo())+1e-15),0),si(max(0.,near(sin,z[3].lo())-1e-15),min(1.,near(sin,min(z[3].h,1.5707963267))+1e-15+1e-10),0);J cx=ch(xi,co,-si),one(1.);
  J q1=one-e*e-J(2.)*e*a*cx-a*a,q2=one-e*e+J(2.)*e*b*cx-b*b;if(q1.v.h<0||q2.v.h<0)return false;c.smooth=q1.v.lo()>0&&q2.v.lo()>0;c.eta=e;c.chi=Root(one-e*e);c.x1=Root(q1);c.x2=Root(q2);J s=a+b;J nu;
  if(s.v.lo()>1e-9)nu=(b*c.x1+a*c.x2)*Inv(s);else{nu.v=hull(c.x1.v,c.x2.v);if(grad)c.smooth=false;}
  I h12=hull(c.x1.v,c.x2.v);nu.v=I(max(nu.v.lo(),h12.lo()),min(nu.v.h,h12.h),0);c.sig=Max(nu,c.x1);c.X=Max(c.x1,c.x2);J w=xi*J(inv(PI));J g1=c.x1+e+a*cx,g2=e+J(.5)*(a*(one+cx)+b*(one-cx))+(one-w)*c.x1+w*c.x2;c.Ga=Max(g1,g2);
  c.d12=Sqrt(sq(c.x1.v-c.x2.v)+sq(s.v));c.d13=Sqrt(sq(c.x1.v+c.chi.v)+sq(a.v));c.d23=Sqrt(sq(c.x2.v+c.chi.v)+sq(b.v));return true;}
static D tG(D G){I g(G);return ((I(8)-I(16)*g*g)*inv(I(2)*g)-I(1)).h*(1./3)+1e-15;}   // upper bound (rounding upward) of t_G
static bool test(const D*x,const D*h){I z[4],m[4];for(int i=0;i<4;i++){z[i]=I(max(0.,-((-x[i])+h[i]+1e-13)),x[i]+h[i]+1e-13,0);m[i]=I(x[i]);}Cf B,C;if(!conf(z,B,true))return true;
  if(B.d12.lo()>B.d13.h||B.d12.lo()>B.d23.h)return true;D per=(B.d12+B.d13+B.d23).lo();if(per>4.8000000001)return true;D Gl=max(.56,-((-per)/8)),t0=tG(Gl),el=z[0].lo();if(el>t0)return true;
  bool mv=B.smooth&&conf(m,C,false);D sl=max(0.,B.sig.v.lo()),Xl=B.X.v.lo(),r0=sqrt(max(0.,(I(1)-I(Xl)*I(Xl)).h)),gd=max(0.,(I(1)-B.Ga.v).h);
  for(int neg=0;neg<2;neg++){D aL=0,aR=0,cS=0,gm=.7;
    if(neg){I q=I(el)*inv(I(t0));D top=sqrt(max(0.,(I(1)-q*q).h)),R=sdn((I(sl)*I(sl)+I(el)*I(el)).lo()),S=top;if(R>t0+1e-12){D an=near(asin,min(1.,t0/R))+1e-14-near(atan,el/max(sl,1e-300)*(1-1e-15))+1e-14;if(an<0)an=0;if(an<1.5)S=min(top,near(sin,an)+1e-14);}if(S>.72)return false;aR=(I(1.125)*I(S)*inv(Sqrt(I(1)-I(S)*I(S)))).h;cS=S;if(S>.5)gm=.6;}
    else{D an=near(asin,t0)+1e-14-near(asin,el)+1e-14;if(an<0)an=0;if(an>.8)return false;if(near(sin,an)>.4999999)gm=.6;aL=(I(1.125)*I(near(tan,an)+1e-14)).h;}
    for(int co=0;co<4;co++){D gL=co&1?1:gm,gR=co&2?1:gm;I k=I(gL)+I(gR);D rt=(gR<1&&sl>=.6)?0:r0;I cost=(I(8)-I(1.5)*k)*I(.1711)*I(cS);
      auto F=[&](const Cf&c,int b1,int b2){J one(1.),qt=J(I(.75)*k)*Inv(c.chi+c.X),La=qt*(c.eta+J(rt)),m1=b1?J(2.)*qt*c.eta:J(I(2)-I(gL)+k*I(aL)),m2=b2?La:J(I(2)-I(gR)+k*I(aR));return J(gL)*(c.chi+c.eta-one)-(one-c.chi)*m1+J(gR)*(c.Ga-one)-(one-c.X)*m2-(c.X-c.sig)*La+J(I(.5)*k)*c.eta-(J(cost)+qt*J(gd))*(one-c.sig);};
      for(int b1=0;b1<2;b1++)for(int b2=0;b2<2;b2++){J f=F(B,b1,b2);if(f.v.lo()>-.02)continue;if(!mv)return false;I s=F(C,b1,b2).v;for(int i=0;i<4;i++)s=s+f.d[i]*I(-h[i]-2e-13,h[i]+2e-13,0);if(!(s.lo()>-.02))return false;}}}
  return true;}
static bool proveC(const D*x,const D*h,int dep){nb++;if(test(x,h))return true;if(dep>60){if(nfail++<5)printf("FAIL C: %g %g %g %g\n",x[0],x[1],x[2],x[3]);return false;}D w[4]={h[0]*2,h[1]*1.5,h[2]*(.35+x[3]*.6),h[3]*(.1+.6*x[2]+x[1]*.6)};int k=max_element(w,w+4)-w;D H[4],y[4];copy(h,h+4,H);H[k]=h[k]/2;bool r=true;for(int s=-1;s<=1;s+=2){copy(x,x+4,y);y[k]=x[k]+s*H[k];r=proveC(y,H,dep+1)&&r;}return r;}
int main(int c,char**v){fesetround(FE_UPWARD);bool ok=true;if(v[1][0]=='B'){initB();if(!(Gs(.72)>.53))return 1;for(int i=0;i<24;i++)for(int j=0;j<6;j++)ok&=proveB(.03*i,i==23?.7200001:.03*(i+1),.53,.6000001,-1+j/3.,j==5?1:-1+(j+1)/3.,0);
    // S=1/2 must be proved with gm=.7: the strips above S=.48 start again
    ok&=proveB(.48,.5,.53,.6000001,-1,1,0);printf("(B) on 0<=S<=.72, 4 G-range, |t|<=1: %s, %ld boxes, %ld failures; smallest optimum of A at box centres %.5f\n",ok?"PROVED":"NOT PROVED",nb,nfail,minA);}
  else{const int n=16;for(int i=0;i<n;i++)for(int a=0;a<4;a++)for(int b=0;b<8;b++)for(int d=0;d<4;d++){D he=.5545/n/2,x[4]={(2*i+1)*he,(2*a+1)/8.,(2*b+1)*.11,(2*d+1)*M_PI/16},h[4]={he+1e-13,.125,.11+1e-13,M_PI/16+1e-13};ok&=proveC(x,h,0);}
    printf("(C) on eta<=.5545, rho1<=1, rho2<=1.76, xi<=pi/2: %s, %ld boxes, %ld failures\n",ok?"PROVED":"NOT PROVED",nb,nfail);}}
