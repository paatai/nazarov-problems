// Curated by Paata Ivanisvili
// Hostile audit A, own verifier for the case n = 4 (Section 6-7 of constructor_A.md).  No code of the constructor is used.
// Interval arithmetic in double precision: IEEE operations (round to nearest) followed by one step of nextafter outward; log, exp, asinh are widened by 8 steps.
// Input (stdin), made from the certificate file by convert.py:
//   R1 l1 c c' ; 3 certificates          CELL la lb c k c' k' ; 4 certificates          NO la lb ; 1 certificate
// a certificate is  m0 m1 e_0 ... e_9 ; meaning: f(x) <= m0 + m1 (x^3-1) + sum e_j H_j(x) on the range,
//   H_0 = (x^6 - lb x^4)/R^2, H_1 = (la x^4 - x^6)/R^2, H_j = x^4 ((x/R)^p - c_p lb^{p/2}/R^p) (p = 3,4,6,8,12,20,40), with opposite sign and la for p = 1.
// Every inequality g > 0 is proved by bisection with second order Taylor forms (value, first and second derivative in interval arithmetic).
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <iostream>
#include <functional>
#include <algorithm>
#include <cstdlib>
using namespace std;
static double dn(double x,int k=1){while(k--)x=nextafter(x,-INFINITY);return x;}
static double up(double x,int k=1){while(k--)x=nextafter(x,INFINITY);return x;}
struct I{double a,b;I(double x=0):a(x),b(x){}I(double x,double y):a(x),b(y){}};
I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
I operator-(I x){return I(-x.b,-x.a);}
I operator-(I x,I y){return x+(-y);}
I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
I operator/(I x,I y){if(y.a<=0&&y.b>=0){fprintf(stderr,"division by 0\n");exit(1);}double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
I sq(I x){if(x.a>=0)return I(max(0.0,dn(x.a*x.a)),up(x.b*x.b));if(x.b<=0)return sq(-x);double m=max(-x.a,x.b);return I(0,up(m*m));}
I Sqrt(I x){return I(dn(sqrt(x.a)),up(sqrt(x.b)));}
I Log(I x){return I(dn(log(x.a),8),up(log(x.b),8));}
I Exp(I x){return I(dn(exp(x.a),8),up(exp(x.b),8));}
I Asinh(I x){return I(dn(asinh(x.a),8),up(asinh(x.b),8));}
I ipow(I x,int p){I r(1);I b=x;while(p){if(p&1)r=r*b;p>>=1;if(p)b=sq(b);}return r;}      // x > 0
static const I PI(dn(M_PI,2),up(M_PI,2));
// Taylor triple: value, f', f''/2 on an interval
struct T{I v,d,s;};
T C(I c){return T{c,I(0),I(0)};}
T operator+(T x,T y){return T{x.v+y.v,x.d+y.d,x.s+y.s};}
T operator-(T x,T y){return T{x.v-y.v,x.d-y.d,x.s-y.s};}
T operator*(T x,T y){return T{x.v*y.v,x.v*y.d+x.d*y.v,x.v*y.s+x.d*y.d+x.s*y.v};}
T operator*(I c,T x){return T{c*x.v,c*x.d,c*x.s};}
T sq(T x){return T{sq(x.v),I(2)*x.v*x.d,I(2)*x.v*x.s+sq(x.d)};}
T mono(I x,int p){if(p==0)return C(I(1));if(p==1)return T{x,I(1),I(0)};return T{ipow(x,p),I(p)*ipow(x,p-1),I(p*(p-1)/2)*ipow(x,p-2)};}
static const int PS[8]={1,3,4,6,8,12,20,40};
static I CP[8],M4;
static void constants(){
  // e_p = E|<w,u>|^p on S^3: density (2/pi) sqrt(1-s^2);  even p = 2m: Catalan(m)/4^m;  p = 1: 4/(3 pi), p = 3: 8/(15 pi)
  for(int k=0;k<8;k++){int p=PS[k];I e;
    if(p==1)e=I(4)/(I(3)*PI);else if(p==3)e=I(8)/(I(15)*PI);
    else{int m=p/2;e=I(1);for(int i=1;i<=m;i++)e=e*I(m+i)/I(i);e=e/I(m+1);for(int i=0;i<m;i++)e=e/I(4);}    // binomial(2m,m)/((m+1)4^m)
    I f(24);for(int i=1;i<=4;i++)f=f/I(p+i);                                                                      // p! 4!/(p+4)!
    I h=ipow(I(2.5),p/2);if(p&1)h=h*Sqrt(I(2.5));
    CP[k]=I(p+4)/(I(4)*e)*f*h;}
  M4=I(3)*PI/I(8)*I(4)/Sqrt(I(10));
}
struct Cell{
  I la,lb;double r,R,w1a,w1b;I w1;
  Cell(double a,double b):la(a),lb(b){r=Sqrt(la/I(2)).a;R=Sqrt(lb*I(5)/I(2)).b;w1=om0(I(1));}
  I om0(I x){I r0(r);return Sqrt(r0)*(Sqrt(x*(x+r0))-r0*Asinh(Sqrt(x/r0)));}
  I omv(I x){I u=om0(I(x.a)),v=om0(I(x.b));return I(u.a,v.b)-w1;}                                               // omega is increasing
  I om1(I x){I r0(r);return Sqrt(r0/(I(1)+r0/x));}
  T om(I x){I d=om1(x);I r0(r);return T{omv(x),d,d*r0/(I(4)*x*(r0+x))};}
  T H(int j,I x){
    I R2=sq(I(R));
    if(j==0)return (I(1)/R2)*(mono(x,6)-lb*mono(x,4));
    if(j==1)return (I(1)/R2)*(la*mono(x,4)-mono(x,6));
    int p=PS[j-2];I Rp=ipow(I(R),p);I l=p>2?lb:la;I lp=ipow(l,p/2);if(p&1)lp=lp*Sqrt(l);
    T h=(I(1)/Rp)*(mono(x,p+4)-(CP[j-2]*lp)*mono(x,4));
    return p>2?h:I(-1)*h;}
};
static long CNT=0;static double MINW=1;
static bool positive(function<T(I)> g,double a,double b){
  vector<pair<double,double>> st{{a,b}};
  while(!st.empty()){auto [u,v]=st.back();st.pop_back();CNT++;
    I X(u,v);T s=g(X);if(s.v.a>0)continue;
    double m=0.5*(u+v);T c=g(I(m));I dx=X-I(m);
    I e1=c.v+s.d*dx;if(e1.a>0)continue;
    I e2=c.v+c.d*dx+s.s*sq(dx);if(e2.a>0)continue;
    if(v-u<1e-7){fprintf(stderr,"not proved near %.8f: value %g\n",m,c.v.a);return false;}
    MINW=min(MINW,(v-u)/2);st.push_back({u,m});st.push_back({m,v});}
  return true;}
typedef vector<double> V;
static T rhs(Cell&q,const V&c,I x){T s=C(I(c[0]))+I(c[1])*(mono(x,3)-C(I(1)));for(int j=0;j<10;j++){if(c[2+j]<0){fprintf(stderr,"negative multiplier\n");exit(1);}if(c[2+j]>0)s=s+I(c[2+j])*q.H(j,x);}return s;}
static bool cert(Cell&q,const V&c,function<T(I)> f){return positive([&](I x){return rhs(q,c,x)-f(x);},q.r,q.R);}
static V readc(){V c(12);for(auto&t:c)if(!(cin>>t)){fprintf(stderr,"input\n");exit(1);}return c;}
static T one(){return C(I(1));}
struct Bd{I N1,v,B,Cs,cs;bool ok;};
static Bd bounds(Cell&q,I cc,I kk,const V&c1,const V&c2,const V&c3){
  Bd b;b.ok=cert(q,c1,[&](I x){return mono(x,4)-one();});
  auto U=[&](I x){T y=mono(x,3)-one();T z=y-cc*(mono(x,6)-one())-C(kk);return (I(1)/I(25))*sq(y)+(I(16)/I(225))*sq(z);};
  b.ok=b.ok&&cert(q,c2,U);b.ok=b.ok&&cert(q,c3,[&](I x){return I(-1)*q.om(x);});
  b.N1=I(1)+I(c1[0]);b.v=I(c2[0]);b.B=I(c3[0]);
  double as=min(M4.b,(M4*b.N1/Sqrt(q.la)).b);I A(as);b.Cs=I(((I(1)+I(2)*A+I(3)*sq(A)+I(4)*A*sq(A))/I(4)).b);
  I Tt=I((I(3)/I(4)*Log(b.N1)+b.Cs*b.v).b);b.cs=I((Tt/(Exp(Tt)-I(1))).a);
  return b;}
static T Ffun(Cell&q,Bd&b,I c,I k,I cc,I kk,I x,bool near1){
  T o=q.om(x),y=mono(x,3)-one(),Q=mono(x,6)-one();
  T lin=near1?(I(-1)*((q.om1(I(1))/I(3))*y-o)):o;                                                               // B*omega or -B*W
  T A=sq(o)+b.B*lin;T z=o-c*Q-C(k);T z2=y-cc*Q-C(kk);
  T U=(I(1)/I(25))*sq(y)+(I(16)/I(225))*sq(z2);
  T vol=(I(1)/I(4))*(I(3)*(mono(x,4)-one())-I(4)*y);
  return b.cs*(I(24)*A-I(16)*sq(z))-b.Cs*U-vol;}
int main(){
  constants();printf("c_p:");for(int k=0;k<8;k++)printf(" %d:[%.10g,%.10g]",PS[k],CP[k].a,CP[k].b);printf("  M_4 in [%.12f,%.12f]\n",M4.a,M4.b);
  string s;double last=-1;int nc=0,nn=0;bool all=true;double mn=1;double first=-1;
  while(cin>>s){
    if(s=="R1"){double l1,c,cc;cin>>l1>>c>>cc;V a=readc(),b=readc(),d=readc();Cell q(1.0,l1);Bd B=bounds(q,I(cc),I(0),a,b,d);
      auto G=[&](I x){T x1=mono(x,1)-one();return Ffun(q,B,I(c),I(0),I(cc),I(0),x,true)-I(0.5)*sq(x1);};
      // G(1) = G'(1) = 0 (algebra, checked by hand); G'' > 0 on [0.95,1.05]; G > 0 on the rest
      bool ok=B.ok;double lo=1e9;for(int i=0;i<100;i++){I X(0.95+0.001*i-1e-12,0.951+0.001*i+1e-12);T g=G(X);lo=min(lo,g.s.a);if(!(g.s.a>0))ok=false;}
      T g1=G(I(1));if(!(g1.v.a<=0&&g1.v.b>=0&&g1.d.a<=0&&g1.d.b>=0))ok=false;
      ok=ok&&positive(G,q.r,0.951)&&positive(G,1.049,q.R);all=all&&ok;last=l1;first=1.0;
      printf("region I [1,%.6g]: range [%.6f,%.6f], N1 %.6f, C* %.5f, c* %.5f, B %.6f, G''/2 >= %.4f near 1: %s\n",l1,q.r,q.R,B.N1.b,B.Cs.b,B.cs.a,B.B.b,lo,ok?"PROVED":"FAILED");}
    else if(s=="CELL"){double la,lb,c,k,cc,kk;cin>>la>>lb>>c>>k>>cc>>kk;V a=readc(),b=readc(),d=readc(),e=readc();if(la!=last){printf("GAP at %.17g\n",la);all=false;}last=lb;
      Cell q(la,lb);Bd B=bounds(q,I(cc),I(kk),a,b,d);bool ok=B.ok&&e[0]<0;
      ok=ok&&cert(q,e,[&](I x){return I(-1)*Ffun(q,B,I(c),I(k),I(cc),I(kk),x,false);});all=all&&ok;nc++;mn=min(mn,-e[0]);
      printf("cell [%.6f,%.6f]: N1 %.5f, C* %.4f, c* %.4f, B %.5f, E F >= %.6f: %s\n",la,lb,B.N1.b,B.Cs.b,B.cs.a,B.B.b,-e[0],ok?"PROVED":"FAILED");}
    else if(s=="NO"){double la,lb;cin>>la>>lb;V e=readc();if(la!=last){printf("GAP at %.17g\n",la);all=false;}last=lb;Cell q(la,lb);
      bool ok=e[0]<0&&cert(q,e,[&](I x){return C(I(0));});all=all&&ok;nn++;printf("cell [%.6f,%.6f]: no body: %s\n",la,lb,ok?"PROVED":"FAILED");}
  }
  if(first!=1.0||last!=2.0)all=false;
  printf("%s: lambda in [%.4g,%.4g], %d cells, %d empty cells, min m = %.6f, %ld intervals, shortest %.1e\n",all?"ALL PROVED":"NOT PROVED",first,last,nc,nn,mn,CNT,MINW);
}
