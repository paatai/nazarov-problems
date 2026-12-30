// Curated by Paata Ivanisvili
// Second, independent verification of the n=4 certificates in double interval arithmetic (outward rounding by one ulp after
// every IEEE operation), C++ standard library only.  Differences to verify_exact.py: the matrix of the quadratic form is obtained by
// polarization from the displayed definition of D (no hand expansion), Taylor arithmetic of order 2 in x with adaptive bisection
// instead of exact polynomials, other formulas for the zonal coefficients (sine/cosine series), own quadrature for the type 7 test.
// usage: verify_interval certificates.txt [v]   (text format written by conv.py)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <string>
#include <vector>
#include <fstream>
#include <sstream>
#include <iostream>
#include <map>
#include <algorithm>
using namespace std;
static inline double dn(double a){return nextafter(a,-INFINITY);} 
static inline double up(double a){return nextafter(a,INFINITY);} 
struct I{double lo,hi; I(double a=0):lo(a),hi(a){} I(double a,double b):lo(a),hi(b){}};
static inline I operator+(I a,I b){return I(dn(a.lo+b.lo),up(a.hi+b.hi));}
static inline I operator-(I a,I b){return I(dn(a.lo-b.hi),up(a.hi-b.lo));}
static inline I operator-(I a){return I(-a.hi,-a.lo);} 
static inline I operator*(I a,I b){double p=a.lo*b.lo,q=a.lo*b.hi,r=a.hi*b.lo,s=a.hi*b.hi;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline I inv(I a){if(a.lo<=0&&a.hi>=0){fprintf(stderr,"division by zero\n");exit(3);}return I(dn(1/a.hi),up(1/a.lo));}
static inline I operator/(I a,I b){return a*inv(b);} 
static inline I sq(I a){double l=fabs(a.lo),h=fabs(a.hi);double M=max(l,h),m=(a.lo<=0&&a.hi>=0)?0:min(l,h);return I(max(0.0,dn(m*m)),up(M*M));}
static inline I isqrt(I a){return I(max(0.0,dn(sqrt(max(0.0,a.lo)))),up(sqrt(a.hi)));}
static inline I hull(I a,I b){return I(min(a.lo,b.lo),max(a.hi,b.hi));}
static inline I imax(I a,I b){return I(max(a.lo,b.lo),max(a.hi,b.hi));}
static inline I imin(I a,I b){return I(min(a.lo,b.lo),min(a.hi,b.hi));}
static inline I iabs(I a){if(a.lo>=0)return a;if(a.hi<=0)return -a;return I(0,max(-a.lo,a.hi));}
static I ipow(I a,int n){I r(1);for(int i=0;i<n;i++)r=r*a;return r;}
static I parse1(const string&s){ // decimal string -> interval
  double v=strtod(s.c_str(),nullptr); if(v==floor(v)&&fabs(v)<1e15&&s.find('.')==string::npos&&s.find('e')==string::npos)return I(v); return I(dn(v),up(v));}
static I parse(const string&s){size_t p=s.find('/');if(p==string::npos)return parse1(s);return parse1(s.substr(0,p))/parse1(s.substr(p+1));}
static const I PI(3.141592653589793,3.1415926535897936);
// Taylor numbers of order 2
struct T{I a,b,c; T(I x=I(0)):a(x),b(0),c(0){} T(double x):a(x),b(0),c(0){} T(I x,I y,I z):a(x),b(y),c(z){}};
static inline T operator+(T x,T y){return T(x.a+y.a,x.b+y.b,x.c+y.c);} static inline T operator-(T x,T y){return T(x.a-y.a,x.b-y.b,x.c-y.c);} 
static inline T operator-(T x){return T(-x.a,-x.b,-x.c);} 
static inline T operator*(T x,T y){return T(x.a*y.a,x.a*y.b+x.b*y.a,x.a*y.c+x.b*y.b+x.c*y.a);} 
static inline T tinv(T x){I r=inv(x.a);I b=-(x.b*r*r);return T(r,b,-(x.c*r+x.b*b)*r);} // y=1/x: y1=-x1 y0^2, y2=-(x2 y0+x1 y1) y0
static T tpow(T x,int n){T r(1.0);for(int i=0;i<n;i++)r=r*x;return r;}
static I I0f(I k){I u=I(1)-k;return (I(1)-ipow(u,4))/(I(4)*k);} 
static I I2f(I k){return I(1)/I(3)-I(3)/I(4)*k+I(3)/I(5)*sq(k)-ipow(k,3)/I(6);} 
static I J2f(I k){I b=(I(4)*I0f(k)-I(1))/I(3),g=I(1)-b;return ipow(b,3)/I(3)+g*(sq(b)/I(4)+b*g/I(10)+sq(g)/I(60));}
static I Cf(I k){return I(3)*PI/(I(16)*I0f(k));} static I lf(I k){return isqrt(I0f(k)/(I(6)*I2f(k)));} static I Hf(I k){return isqrt(I0f(k)/(I(6)*J2f(k)));}

struct Cert{string kind;I k0,k1,u,v,c0,c1,r0,r1;bool hasr;int nx;vector<I>x;map<string,I>s;map<string,vector<I>>f;I w0,w1,qy;vector<I>bq;struct W{int ty,p,q;I w;};vector<W>wt;string id;};
static const char*SN[]={"A","R","T","D","E","F","G","P","Q","W","B","tau","U1","U2","W1","W2","Z","th","J0","J1","O0","O1","hX0","hX1","hd0","hd1","ht0","ht1"};
static const char*FN[]={"psi","N","b","y","a0","mu","nu","beta","ga","eta","Hx","be0"};

// sine series of cos^{2p} sin^{2q} sin(phi): coefficients c[k] of sin(k phi)   (all operations are exact halvings/additions of dyadic numbers, enclosed anyway)
static vector<I> sineSeries(int p,int q){int N=2*(p+q)+4;vector<I>c(N+1,I(0));c[1]=I(1);
  auto mulcos=[&](vector<I>&a){vector<I>b(N+1,I(0));for(int k=1;k<=N;k++){if(k+1<=N)b[k+1]=b[k+1]+a[k]*I(.5);if(k-1>=1)b[k-1]=b[k-1]+a[k]*I(.5);}a=b;};
  for(int i=0;i<2*p;i++)mulcos(c);
  for(int i=0;i<q;i++){vector<I>e=c;mulcos(e);mulcos(e);for(int k=0;k<=N;k++)c[k]=c[k]-e[k];} // times sin^2=1-cos^2
  return c;}
// cosine series of P=cos^{2p} sin^{2q+2}
static vector<I> cosSeries(int p,int q){int N=2*(p+q)+6;vector<I>c(N+1,I(0));c[0]=I(1);
  auto mulcos=[&](vector<I>&a){vector<I>b(N+1,I(0));for(int k=0;k<=N;k++){if(k==0){b[1]=b[1]+a[0];continue;}if(k+1<=N)b[k+1]=b[k+1]+a[k]*I(.5);b[k-1]=b[k-1]+a[k]*I(.5);}a=b;};
  for(int i=0;i<2*p;i++)mulcos(c);
  for(int i=0;i<q+1;i++){vector<I>e=c;mulcos(e);mulcos(e);for(int k=0;k<=N;k++)c[k]=c[k]-e[k];}
  return c;}
// lower bound of int_0^phi0 W sin^2 (1/cos(phi0-phi)-1) dphi / int_0^{pi/2} W sin^2 dphi, substitution t=tan(phi/2)
static double beta7m1(int p,int q,I r1,I H){I c0=r1/H,s0=isqrt(I(1)-sq(c0));double t0=(s0/(I(1)+c0)).lo; const int N=6000;I S(0);
  for(int i=0;i<N;i++){double a=t0*i/N,b=t0*(i+1)/N; I t(a,b);I de=I(1)+sq(t);I si=I(2)*t/de,co=(I(1)-sq(t))/de;
    I g=ipow(sq(co),p)*ipow(sq(si),q+1)*imax(I(0),(inv(c0*co+s0*si)-I(1)))*I(2)/de; S=S+I(max(0.0,g.lo))*(I(b)-I(a));}
  // total = pi/2 * p0 where P=sum p_k cos(k phi): int_0^{pi/2} P = pi/2 p_0  (even k)
  I tot=PI/I(2)*cosSeries(p,q)[0]; return (S/tot).lo;}

struct Ctx{const Cert*C;I L,H,cm,cp,Cm,Cp,zm,zp,K2,GG[2];map<string,I>s;};
static T lin(const vector<I>&f,const vector<I>&x,int i,T X){I sl=(f[i+1]-f[i])/(x[i+1]-x[i]);return T(f[i])+T(sl)*(X-T(x[i]));}
// D at (x,c;d,t,Y), literally from the text (Test 6.1) plus the be0 term
struct Loc{T psi,N,b,y,a0,mu,nu,beta,ga,eta,Hx,be0,x,X,g,r4;};
static T Dval(const Ctx&K,const Loc&l,int ic,double d,double t,double Y){
  const map<string,I>&s=K.s;auto S=[&](const char*n){return T(s.at(n));};string e=ic?"1":"0";
  I c=ic?K.cp:K.cm;T z(1+d),w=T(c)*l.x-z;T td(d),tt(t),tY(Y);
  T Ical=l.eta*z*w-T(3.0)*l.x*(l.b*w+l.y)-l.Hx*(T(inv(sq(K.L)))-l.x*l.x)+(-l.psi+l.N*td)*tt-l.be0*(T(3.0)*z*z-z*tt);
  T M0=S("U1")*(l.r4-T(c/K.Cp))+S("U2")*(T(c/K.Cm)-l.r4)+S("W1")*(l.g-T(sq(K.C->u))*l.r4)+S("W2")*(T(sq(K.C->v))*l.r4-l.g);
  T Q=S("A")*l.X*l.X+S("R")*l.X*td+S("T")*l.X*tt-S("D")*td*td+S("E")*td*tt-S("F")*tt*tt-S("G")*tY*tY
     +T(2.0)*tY*(S("P")*l.X+S("Q")*td+S("W")*tt+T(s.at("J"+e))*(l.g-T(1.0))+T(s.at("O"+e)))
     +T(s.at("hX"+e))*l.X+T(s.at("hd"+e))*td+T(s.at("ht"+e))*tt+M0+S("Z")*T(K.K2)*l.X*l.X;
  T Sx=T(1.0)+T(I(2)*sq(K.H))*l.x*l.x;
  return Ical-Q+T(K.GG[ic])-T(3.0)*T(K.C->qy)*l.X*l.X-(l.a0+l.ga*(z-T(K.zm)))*w-l.mu*(z-T(K.zm))-l.nu*(T(K.zp)-z)-l.beta*(Sx*z-tt);}
// returns the two Taylor numbers: d-pivot and determinant of the remaining 2x2 block
static void pivots(const Ctx&K,int i,int ic,T x,T&add,T&det){const Cert&C=*K.C;Loc l;auto f=[&](const char*n){return lin(C.f.at(n),C.x,i,x);};
  l.x=x;l.psi=f("psi");l.N=f("N");l.b=f("b");l.y=f("y");l.a0=f("a0");l.mu=f("mu");l.nu=f("nu");l.beta=f("beta");l.ga=f("ga");l.eta=f("eta");l.Hx=f("Hx");l.be0=f("be0");
  T r=tinv(x);T r2=r*r;l.r4=r2*r2;l.g=l.r4*r2;l.X=r2*r-T(1.0);
  auto D=[&](double d,double t,double Y){return Dval(K,l,ic,d,t,Y);};
  T h(.5),q4(.25),e8(.125);
  T m00=D(0,0,0);T pd=D(1,0,0),nd=D(-1,0,0),pt=D(0,1,0),nt=D(0,-1,0),pY=D(0,0,1),nY=D(0,0,-1);
  T m0d=(pd-nd)*q4,m0t=(pt-nt)*q4,m0Y=(pY-nY)*q4;T mdd=(pd+nd)*h-m00,mtt=(pt+nt)*h-m00,mYY=(pY+nY)*h-m00;
  T mdt=(D(1,1,0)-D(1,-1,0)-D(-1,1,0)+D(-1,-1,0))*e8,mdY=(D(1,0,1)-D(1,0,-1)-D(-1,0,1)+D(-1,0,-1))*e8,mtY=(D(0,1,1)-D(0,1,-1)-D(0,-1,1)+D(0,-1,-1))*e8;
  // constants that are known exactly are replaced by their thin values (they do not depend on x)
  const map<string,I>&s=K.s; mYY=T(s.at("G"));mtt=T(s.at("F"));mdY=T(-s.at("Q"));mtY=T(-s.at("W"));
  T gi=tinv(mYY);T a00=m00-m0Y*m0Y*gi,a0d=m0d-m0Y*mdY*gi,a0t=m0t-m0Y*mtY*gi,add0=mdd-mdY*mdY*gi,adt=mdt-mdY*mtY*gi,att=mtt-mtY*mtY*gi;
  if(!(att.a.lo>0)){add=T(-1.0);det=T(-1.0);return;}
  T ti=tinv(att);a00=a00-a0t*a0t*ti;a0d=a0d-a0t*adt*ti;add=add0-adt*adt*ti;det=a00*add-a0d*a0d;}
static long nint_=0;
static bool cover(const Ctx&K,int i,int ic,double a,double b,int depth,int touch){ // touch: 0 none, -1: a is the ball point x=1, +1: b is
  double m=.5*(a+b);double r=max(up(m-a),up(b-m));T A1,D1,A2,D2;nint_++;
  pivots(K,i,ic,T(I(m),I(1),I(0)),A1,D1);pivots(K,i,ic,T(I(a,b),I(1),I(0)),A2,D2);
  auto lowb=[&](T&p,T&P){double v=(p.a-iabs(p.b)*I(r)+imin(I(0),P.c)*sq(I(r))).lo;return max(v,P.a.lo);};
  bool okA=lowb(A1,A2)>0;bool okD=lowb(D1,D2)>0; if(!okD&&touch&&D2.c.lo>0)okD=true; // det and its derivative vanish at x=1, second derivative>0
  if(okA&&okD)return true; if(depth>=40)return false;
  return cover(K,i,ic,a,m,depth+1,touch==-1?-1:0)&&cover(K,i,ic,m,b,depth+1,touch==1?1:0);}

static string why;static bool bad(const string&s){why=s;return false;}
static bool check(const Cert&C){Ctx K;K.C=&C;
  K.Cm=Cf(C.k0);K.Cp=Cf(C.k1);K.L=C.u*lf(C.k0);K.H=C.v*Hf(C.k1);
  if(K.L.lo>=1||K.H.hi<=1)return true; bool ball=C.kind=="ball";
  if(C.hasr){if(C.r1.hi<K.L.lo)return true;K.L=imax(K.L,C.r0);}else if(C.kind=="axial")return bad("rs");
  K.cm=imax(imax(I(1),K.Cm),C.c0);K.cp=imin(C.v*K.Cp,C.c1);if(K.cm.lo>K.cp.hi)return true;
  // use thin outer values:  L lower, H upper, c-range outer, C outer
  K.L=I(K.L.lo);K.H=I(K.H.hi);K.cm=I(K.cm.lo);K.cp=I(K.cp.hi);K.Cm=I(K.Cm.lo);K.Cp=I(K.Cp.hi);if(ball)K.cm=I(1);
  K.zm=I((K.cm/K.H).lo);K.zp=I((K.cp/K.L).hi);
  I Vm=imin(K.cp/K.Cm,C.v)*sq(C.v)-I(1);K.K2=I((I(9)/I(4)*Vm).hi);K.s=C.s;int n=C.nx-1;const vector<I>&x=C.x;
  if(!(x[0].hi<=(inv(K.H)).lo&&x[n].lo>=(inv(K.L)).hi))return bad("grid");
  for(int i=0;i<n;i++)if(!(x[i].hi<x[i+1].lo))return bad("order");
  for(const char*a:{"D","E","F","B","tau","U1","U2","W1","W2","Z","th"})if(C.s.at(a).lo<0&&C.s.at(a).hi!=0)return bad(string("sign ")+a);
  for(const char*a:FN){if((int)C.f.at(a).size()!=n+1)return bad("len");if(string(a)!="psi")for(I t:C.f.at(a))if(t.lo<0&&t.hi!=0)return bad(string("sign ")+a);}
  int i1=-5;map<string,I>&s=K.s;auto F=[&](const char*a,int i){return C.f.at(a)[i];};
  if(ball){if(!(C.u.lo==1&&C.u.hi==1&&C.c0.hi<=1&&Cf(C.k0).hi<=1))return bad("ballbox");for(int i=0;i<=n;i++)if(x[i].lo==1&&x[i].hi==1)i1=i;if(i1<1||i1>n-1)return bad("node1");
    for(const char*a:{"y","Hx","mu","nu","beta","be0"})for(int i=i1-1;i<=i1+1;i++)if(F(a,i).lo!=0||F(a,i).hi!=0)return bad("ball zeros");
    for(const char*a:{"U1","U2","W2","O0"})if(C.s.at(a).lo!=0||C.s.at(a).hi!=0)return bad("ball zeros 2");if(!(s["th"].lo>0))return bad("theta");
    I o=I(1)-K.zm;s["hX0"]=-(F("eta",i1)-I(3)*F("b",i1)-F("a0",i1)-F("ga",i1)*o+I(2)*s["W1"])/I(3);
    s["hd0"]=-F("eta",i1)+I(3)*F("b",i1)+F("a0",i1)+F("ga",i1)*o;s["ht0"]=-F("psi",i1);}
  // spectral part
  vector<I>qj(162);I TT=s["T"]-s["tau"];
  for(int j=2;j<=160;j+=2){I r=I((j/2)%2?-1:1)/I(j+1);I lam(j*(j+2.0));I t=-(lam*r);
    I q=s["A"]+s["R"]*r+TT*t-s["D"]*sq(r)+s["E"]*r*t-s["F"]*sq(t)+s["B"]*lam;if(j==2)q=q-s["G"]+s["Z"]+I(2)*(s["P"]+s["Q"]*r+s["W"]*t);
    qj[j]=q-s["th"];if(!(qj[j].lo>=0))return bad("q_"+to_string(j));}
  I r=I(1)/I(161),lam(25920.0);I sig=s["B"]-s["F"]-iabs(TT)*r-s["D"]*sq(r)/lam-s["E"]*sq(r);
  if(!(sig.lo>=0))return bad("sigma");if(!((s["A"]-iabs(s["R"])*r+sig*lam-s["th"]).lo>=0))return bad("tail");
  // zonal gain
  K.GG[0]=K.GG[1]=I(0);
  if(C.kind=="axial"){I r0=C.r0,r1=C.r1;if(!(sig.lo>0&&(s["A"]-iabs(s["R"])*r-s["th"]).lo>=0))return bad("ax tail");
    if((C.w0.lo<0&&C.w0.hi!=0)||(C.w1.lo<0&&C.w1.hi!=0))return bad("w sign");
    vector<I>d(162,I(0));for(int j=2;j<=160;j+=2)d[j]=C.w0*I((j/2)%2?-1:1)-C.w1/I(j+1);
    bool anyb=false;for(I t:C.bq)if(t.lo!=0||t.hi!=0)anyb=true; if(anyb&&!(C.qy.lo>0))return bad("bq");
    int nb=C.bq.size();for(int i=1;i<=nb;i++){d[2*i]=d[2*i]+C.bq[i-1];if(i<nb)d[2*i]=d[2*i]-C.bq[i];}d[2]=d[2]+C.qy;
    // cube root of r1: smallest verified double upper bound
    double cr=cbrt(r1.hi);while(!((ipow(I(cr),3)).lo>=r1.hi))cr=up(cr);
    I g[2];for(int ic=0;ic<2;ic++){I c=ic?K.cp:K.cm;g[ic]=C.w0*(c/r1-I(1))+C.w1*(I(1)-(I(1)+I(2)*c)*I(cr)/I(3));}
    I H3=ipow(K.H,3),L3=ipow(K.L,3);I Ds=I(3)+I(12)*H3*(sq(K.H/K.L)-I(1))/(H3-L3);
    for(auto&w:C.wt){if(w.w.hi==0)continue;if(w.w.lo<0)return bad("wt sign");if(2*(w.p+w.q)>160)return bad("deg");auto c=sineSeries(w.p,w.q);int deg=2*(w.p+w.q);
      if(w.ty==4){for(int j=2;j<=deg;j+=2)d[j]=d[j]+w.w*c[j+1]/c[1];for(int ic=0;ic<2;ic++)g[ic]=g[ic]+w.w*(L3-I(1));}
      else if(w.ty==5){if(w.q<1)return bad("type5");auto e=cosSeries(w.p,w.q);I acc(0);for(int j=2;j<=deg;j+=2){acc=acc+I((double)j*j)*e[j];d[j]=d[j]+w.w*(Ds*c[j+1]/c[1]+acc/e[0]);}
        for(int ic=0;ic<2;ic++)g[ic]=g[ic]+w.w*(-Ds+(Ds-I(3))*L3);}
      else if(w.ty==7){for(int j=2;j<=deg;j+=2)d[j]=d[j]+w.w*c[j+1]/c[1]*I((j/2)%2?-1:1)/I(j+1);double be=beta7m1(w.p,w.q,r1,K.H);
        for(int ic=0;ic<2;ic++)g[ic]=g[ic]+w.w*((ic?K.cp:K.cm)/K.H*(I(1)+I(be))-I(1));}
      else return bad("type");}
    I cost(0);for(int j=2;j<=160;j+=2){if(!(qj[j].lo>0))return bad("ax q");cost=cost+sq(d[j])/qj[j];}
    for(I t:C.bq)if(t.hi!=0||t.lo!=0)cost=cost+sq(t)/C.qy;cost=cost+sq(C.w0+C.w1/I(163))/(I(324)*sig);
    for(int ic=0;ic<2;ic++)K.GG[ic]=I((I(2)*g[ic]-cost).lo);}
  // matrix M at the vertices, from the definition
  for(int i=0;i<n;i++){I h=x[i+1]-x[i];auto dv=[&](const char*a){return (F(a,i+1)-F(a,i))/h;};I db=dv("b"),dy=dv("y"),dN=dv("N"),dp=dv("psi");
    for(int e=i;e<=i+1;e++)for(int ic=0;ic<2;ic++)for(int iz=0;iz<2;iz++){I c=ic?K.cp:K.cm;I z=iz?c*x[e]:K.zm;I w=iz?I(0):c*x[e]-z;I d=z-I(1);
      I A=I(3)/ipow(x[e],4);I P=c*F("b",e)+db*w+dy+F("Hx",e)-s["B"]*sq(A);I Q=c*F("eta",e)+F("b",e)+dp-dN*d;I N=F("N",e)-I(2)*F("be0",e);
      if(!(P.lo>=0&&N.lo>=0&&(I(4)*P*N-sq(Q)).lo>=0))return bad("matrix M node "+to_string(e));}}
  if(!(s["G"].lo>0))return bad("G");
  for(int i=0;i<n;i++)for(int ic=0;ic<2;ic++){int touch=0;if(ball&&ic==0){if(i==i1)touch=-1;if(i==i1-1)touch=1;}
    // segment [x_i,x_{i+1}] : grid values are decimals, take the hull
    if(!cover(K,i,ic,x[i].lo,x[i+1].hi,0,touch))return bad("pointwise segment "+to_string(i)+" c"+to_string(ic));}
  return true;}

int main(int argc,char**argv){ifstream in(argv[1]);string tok;int n=0,ok=0;map<string,int>cnt;
  while(in>>tok){if(tok=="#"){string rest;getline(in,rest);continue;}Cert C;if(tok!="CERT"){fprintf(stderr,"format\n");return 2;}in>>C.id>>C.kind;string a[8];for(int i=0;i<8;i++)in>>a[i];
    C.k0=parse(a[0]);C.k1=parse(a[1]);C.u=parse(a[2]);C.v=parse(a[3]);C.c0=parse(a[4]);C.c1=parse(a[5]);C.hasr=a[6]!="none";if(C.hasr){C.r0=parse(a[6]);C.r1=parse(a[7]);}
    in>>C.nx;string t;for(int i=0;i<C.nx;i++){in>>t;C.x.push_back(parse(t));}
    for(const char*s:SN){in>>t;C.s[s]=parse(t);}for(const char*s:FN){vector<I>v;for(int i=0;i<C.nx;i++){in>>t;v.push_back(parse(t));}C.f[s]=v;}
    int hasax;in>>hasax;C.qy=I(0);if(hasax){in>>t;C.w0=parse(t);in>>t;C.w1=parse(t);in>>t;C.qy=parse(t);int nb;in>>nb;for(int i=0;i<nb;i++){in>>t;C.bq.push_back(parse(t));}int nw;in>>nw;
      for(int i=0;i<nw;i++){Cert::W w;in>>w.ty>>w.p>>w.q>>t;w.w=parse(t);C.wt.push_back(w);}}
    n++;long n0=nint_;why="";bool r=check(C);if(r){ok++;cnt[C.kind]++;}else printf("cert %s (%s) NOT verified: %s\n",C.id.c_str(),C.kind.c_str(),why.c_str());
    if(argc>2)printf("cert %s %s %s intervals %ld\n",C.id.c_str(),C.kind.c_str(),r?"ok":"FAILED",nint_-n0);fflush(stdout);}
  printf("verified %d of %d certificates (",ok,n);for(auto&p:cnt)printf(" %s %d",p.first.c_str(),p.second);printf(" ), %ld subintervals\n",nint_);return ok==n?0:1;}
