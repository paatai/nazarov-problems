// Curated by Paata Ivanisvili
// Third reading of the second proof (blind_reconstruction_A.md, Lemma 6): proves all inequalities for the numbers that are PRINTED in its two tables.  Own code.
// Double precision intervals with outward rounding; forward differentiation (value, first, second derivative / 2); bisection.  Input: output of tables.py.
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
static bool BAD=false;                                       // set if an interval operation is not defined; then the piece is bisected
I operator/(I x,I y){if(y.a<=0&&y.b>=0){BAD=true;return I(-1e300,1e300);}double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
I sq(I x){if(x.a>=0)return I(max(0.0,dn(x.a*x.a)),up(x.b*x.b));if(x.b<=0)return sq(-x);double m=max(-x.a,x.b);return I(0,up(m*m));}
I Sqrt(I x){return I(dn(sqrt(x.a)),up(sqrt(x.b)));}
I Log(I x){if(x.a<=0){BAD=true;return I(-1e300,1e300);}return I(dn(log(x.a),8),up(log(x.b),8));}
I Asinh(I x){return I(dn(asinh(x.a),8),up(asinh(x.b),8));}
I ipow(I x,int p){I r(1);I b=x;while(p){if(p&1)r=r*b;p>>=1;if(p)b=sq(b);}return r;}
static const I PI(dn(M_PI,2),up(M_PI,2));
struct T{I v,d,s;};
T C(I c){return T{c,I(0),I(0)};}
T operator+(T x,T y){return T{x.v+y.v,x.d+y.d,x.s+y.s};}
T operator-(T x,T y){return T{x.v-y.v,x.d-y.d,x.s-y.s};}
T operator*(T x,T y){return T{x.v*y.v,x.v*y.d+x.d*y.v,x.v*y.s+x.d*y.d+x.s*y.v};}
T operator*(I c,T x){return T{c*x.v,c*x.d,c*x.s};}
T sq(T x){return T{sq(x.v),I(2)*x.v*x.d,I(2)*x.v*x.s+sq(x.d)};}
T inv(T x){I u=I(1)/x.v;return T{u,-(x.d*sq(u)),(sq(x.d)*u-x.s)*sq(u)};}
T Log(T x){I u=I(1)/x.v;return T{Log(x.v),x.d*u,x.s*u-I(0.5)*sq(x.d*u)};}
T mono(I x,int p){if(p==0)return C(I(1));if(p==1)return T{x,I(1),I(0)};return T{ipow(x,p),I(p)*ipow(x,p-1),I(p*(p-1)/2)*ipow(x,p-2)};}
static I dec(const string&s){double x=strtod(s.c_str(),0);return I(dn(x),up(x));}                                // contains the decimal number
static I rd(){string s;if(!(cin>>s)){fprintf(stderr,"input\n");exit(1);}return dec(s);}
static long CNT=0;
static bool positive(function<T(I)> g,double a,double b,const char*nm){
  vector<pair<double,double>> st{{a,b}};
  while(!st.empty()){auto [u,v]=st.back();st.pop_back();CNT++;I X(u,v);BAD=false;T s=g(X);bool bad=BAD;if(!bad&&s.v.a>0)continue;double m=0.5*(u+v);BAD=false;T c=g(I(m));I dx=X-I(m);if(BAD){fprintf(stderr,"%s: undefined at %g\n",nm,m);return false;}
    if(!bad)if((c.v+s.d*dx).a>0||(c.v+c.d*dx+s.s*sq(dx)).a>0)continue;
    if(v-u<1e-8){fprintf(stderr,"%s: not proved near %.8f, value %g\n",nm,m,c.v.a);return false;}
    st.push_back({u,m});st.push_back({m,v});}
  return true;}
int main(){
  BAD=false;I B=I(3)*PI/I(8)*Sqrt(I(8)/I(5));int k=0;bool all=true;double last=0.5;I R1,first;string s1;
  auto one=[](){return C(I(1));};
  while(cin>>s1){
    R1=dec(s1);I R2=rd();if(!(R1.a<=last&&fabs(0.5*(R1.a+R1.b)-last)<1e-12)){printf("GAP\n");all=false;}last=0.5*(R2.a+R2.b);
    I ka=rd(),Qb=rd(),A=rd(),Cc=rd(),kk=rd(),k0=rd(),d=rd(),d0=rd(),M0=rd(),mu=rd(),b=rd();
    I M4=rd(),m1=rd(),m2=rd(),m3=rd(),Qb2=rd(),q1=rd(),q2=rd(),q3=rd(),v=rd(),c=rd(),c0=rd(),v1=rd(),v2=rd(),v3=rd(),zm=rd(),A1=rd(),C1=rd(),Dm=rd();
    for(I t:{m2,m3,q2,q3,v2,v3,b})if(t.b<0){printf("sign\n");all=false;}
    I r1=Sqrt(R1);double lo=r1.a,hi=Sqrt(I(5)*R2).b;
    auto w0=[&](I x){return Sqrt(r1)*(Sqrt(x*(x+r1))-r1*Asinh(Sqrt(x/r1)));};I w1=w0(I(1));
    auto dW=[&](I x){return Sqrt(r1/(I(1)+r1/x));};
    auto W=[&](I x){I p=w0(I(x.a)),q=w0(I(x.b));I dd=dW(x);return T{I(p.a,q.b)-w1,dd,dd*r1/(I(4)*x*(r1+x))};};
    I a=dW(I(1));auto y=[&](I x){return mono(x,3)-one();};auto X6=[&](I x){return mono(x,6)-one();};
    auto Q=[&](I x){return (a/I(3))*y(x)-W(x);};auto G1=[&](I x){return mono(x,6)-(I(2)*R2)*mono(x,4);};auto G2=[&](I x){return (I(2)*R1)*mono(x,4)-mono(x,6);};
    auto rh=[&](I x,I m,I al,I b1,I b2){return C(m)+al*y(x)+b1*G1(x)+b2*G2(x);};
    auto Uf=[&](I x,I cc,I cc0){return (I(1)/I(25))*sq(y(x))+(I(16)/I(225))*sq(y(x)-cc*X6(x)-C(cc0));};
    bool ok=positive([&](I x){return rh(x,M4,m1,m2,m3)-mono(x,4);},lo,hi,"M");
    ok&=positive([&](I x){return rh(x,Qb2,q1,q2,q3)-Q(x);},lo,hi,"Q");
    ok&=positive([&](I x){return rh(x,v,v1,v2,v3)-Uf(x,c,c0);},lo,hi,"V");
    I zz=B*(M4/Sqrt(I(2)*R1));double zu=min(B.b,zz.b);if(!(zu<=zm.a)){fprintf(stderr,"z %g %g\n",zu,zm.a);ok=false;}
    I ld=Log(I(1)+Dm);if(!(ld.a>=(I(0.75)*Log(M4)+A1+C1*v).b)){fprintf(stderr,"kappa1 %g %g\n",ld.a,(I(0.75)*Log(M4)+A1+C1*v).b);ok=false;}if(!(ka.a>0&&ka.b<=(ld/Dm).a)){fprintf(stderr,"kappa2\n");ok=false;}
    auto F=[&](I x){T w=W(x);return ka*(I(24)*sq(w)-(I(24)*Qb)*Q(x)-I(16)*sq(w-kk*X6(x)-C(k0)))-I(0.75)*((I(1)/M0)*mono(x,4)-C(I(1)-Log(M0)))-C(A)-Cc*Uf(x,d,d0)-mu*y(x)+b*G2(x);};
    if(k==0){I t=zm-I(1);I j=I(2.5)+I(5)*t+I(3.75)*sq(t)+t*sq(t);double js=min(j.b,((I(1)+I(2)*zm+I(3)*sq(zm)+I(4)*zm*sq(zm))/I(4)).b);
      if(!(Cc.a>=js-1e-3&&C1.a>=js-1e-3))ok=false;if(!(Cc.a>=j.a)) fprintf(stderr,"note: C = %.6f against j(z_m-1) = %.6f\n",Cc.a,j.b);if(!(Cc.a>=j.b&&C1.a>=j.b)){fprintf(stderr,"j: C %.7f < %.7f\n",Cc.a,j.b);ok=false;}
      auto G=[&](I x){return F(x)-I(0.5)*sq(mono(x,1)-one());};double mn=1e9;for(int i=0;i<100;i++){I X(0.95+0.001*i-1e-12,0.951+0.001*i+1e-12);T g=G(X);mn=min(mn,g.s.a);}
      if(!(mn>0))ok=false;ok&=positive(G,lo,0.951,"F1")&&positive(G,1.049,hi,"F1");
      printf("cell %2d [%.4f,%.4f]: (F-(x-1)^2/2)''/2 >= %.3f near 1: %s\n",k+1,R1.b,R2.b,mn,ok?"PROVED":"FAILED");}
    else{
      auto J=[&](I p,I AA,I CC){T P=T{p,I(1),I(0)};T q=C(I(1))-P;T iq=inv(q);T z0=(C(I(1))-zm*P)*iq;if(z0.v.a<0)z0.v.a=0;T z2=sq(z0),z4=sq(z2);
        T J1=Log(ipow(zm,5)*P+q*(z4*z0))-I(1.25)*Log(ipow(zm,4)*P+q*z4);return C(AA)+(CC*sq(zm-I(1)))*(P*iq)-J1;};
      double pm=(I(1)/zm).b;ok&=positive([&](I p){return J(p,A,Cc);},0,pm,"J")&&positive([&](I p){return J(p,A1,C1);},0,pm,"J'");
      ok&=positive(F,lo,hi,"F");printf("cell %2d [%.4f,%.4f]: %s\n",k+1,R1.b,R2.b,ok?"PROVED":"FAILED");}
    all=all&&ok;k++;}
  BAD=false;
  I rt2=Sqrt(I(2)),rt5=Sqrt(I(5));I u=(I(75)+I(5)*rt5)/(I(152)*rt2);                                             // lambda^{-3/2} >= (75*2^{-3/2} + (5/2)^{3/2})/76
  double Rm=0.5*exp(-2.0/3*log(u.a))*(1+1e-14);printf("R_max <= %.6f, cells end at %.4f\n%s, %d cells, %ld boxes\n",Rm,last,all&&k==20&&Rm<last?"ALL PROVED":"NOT PROVED",k,CNT);}
