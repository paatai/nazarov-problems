// Curated by Paata Ivanisvili
// Hostile audit A, own verification of the computation of constructor_A.md (n = 3, 4, 5).  No code of the constructor is used; input: convert.py.
// Double precision intervals: IEEE operations followed by one step outward.  Everything, also the constant C of Lemma 5 and Lemma 3, is proved in interval arithmetic.
// Certificates: Taylor forms of second order and bisection in t (x = t^2 for odd n, x = t for n = 4).  Near the ball: f(1) = f'(1) = 0 holds identically, and f'' > 0 is proved near t = 1.
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <iostream>
#include <functional>
#include <algorithm>
#include <cstdlib>
using namespace std;
typedef vector<double> V;
static double dn(double x,int k=1){while(k--)x=nextafter(x,-INFINITY);return x;}
static double up(double x,int k=1){while(k--)x=nextafter(x,INFINITY);return x;}
struct I{double a,b;I(double x=0):a(x),b(x){}I(double x,double y):a(x),b(y){}};
inline I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
inline I operator-(I x){return I(-x.b,-x.a);}
inline I operator-(I x,I y){return x+(-y);}
inline I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
[[noreturn]] static void die(const char*s){printf("ERROR: %s\n",s);exit(1);}
inline I operator/(I x,I y){if(y.a<=0&&y.b>=0)die("division by 0");double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
inline I sq(I x){if(x.a>=0)return I(max(0.0,dn(x.a*x.a)),up(x.b*x.b));if(x.b<=0)return sq(-x);double m=max(-x.a,x.b);return I(0,up(m*m));}
inline I Sqrt(I x){if(x.a<0)die("sqrt");return I(max(0.0,dn(sqrt(x.a))),up(sqrt(x.b)));}
I ipow(I x,int p){I r(1),b=x;while(p){if(p&1)r=r*b;p>>=1;if(p)b=sq(b);}return r;}                              // x >= 0
I root(I x,int n){double lo=dn(pow(x.a,1.0/n),40),hi=up(pow(x.b,1.0/n),40);if(!(ipow(I(lo),n).b<=x.a&&ipow(I(hi),n).a>=x.b))die("root");return I(lo,hi);}
static const I PI(3.141592653589793,3.1415926535897936);
struct T{I v,d,s;};                                                                                              // value, first derivative, half of the second derivative
inline T C(I c){return T{c,I(0),I(0)};}
inline T operator+(T x,T y){return T{x.v+y.v,x.d+y.d,x.s+y.s};}
inline T operator-(T x,T y){return T{x.v-y.v,x.d-y.d,x.s-y.s};}
inline T operator*(I c,T x){return T{c*x.v,c*x.d,c*x.s};}
inline T operator*(T x,T y){return T{x.v*y.v,x.v*y.d+x.d*y.v,x.v*y.s+x.d*y.d+x.s*y.v};}
inline T sq(T x){return T{sq(x.v),I(2)*x.v*x.d,I(2)*x.v*x.s+sq(x.d)};}
static T tp(I t,int p){if(p==0)return C(I(1));if(p==1)return T{t,I(1),I(0)};return T{ipow(t,p),I(p)*ipow(t,p-1),I(p*(p-1)/2)*ipow(t,p-2)};}
static int n,m,G;static long NX=0,NA=0;static I PHB,MN,YN,TH;
static T x2(I t,int k2){return tp(t,G*k2/2);}                                                                   // x^{k2/2}
static T xp(I t,int k){return x2(t,2*k);}
static T one(){return C(I(1));}
static T Y(I t){return xp(t,m)-one();}
static T Q(I t){return xp(t,n+2)-one();}
static T F(I t){return x2(t,n-2);}
static bool positive(const function<T(I)>&g,double a,double b){
  vector<pair<double,double>> st;int N=16;for(int i=0;i<N;i++)st.push_back({i?a+(b-a)*i/N:a,i<N-1?a+(b-a)*(i+1)/N:b});
  while(!st.empty()){auto [u,v]=st.back();st.pop_back();NX++;I X(u,v);T s=g(X);if(s.v.a>0)continue;double w=0.5*(u+v);T c=g(I(w));I dx=X-I(w);
    if((c.v+s.d*dx).a>0||(c.v+c.d*dx+s.s*sq(dx)).a>0)continue;if(v-u<1e-9)return false;st.push_back({u,w});st.push_back({w,v});}
  return true;}
// ---- constants.  Gamma(k/2) for integers k by the recursion from Gamma(1/2), Gamma(1)
static I ghalf(int k){I r=(k&1)?Sqrt(PI):I(1);for(int j=(k&1)?1:2;j<k;j+=2)r=r*I(j)/I(2);return r;}
static I kap(int k){I r=ipow(PI,k/2);if(k&1)r=r*Sqrt(PI);return r/ghalf(k+2);}
static I hp(I x,int p){I r=ipow(x,p/2);return (p&1)?r*Sqrt(x):r;}                                                // x^{p/2}
static I ep(int p){return ghalf(p+1)*ghalf(n)/(ghalf(1)*ghalf(n+p));}
static const int PC[8]={1,3,4,6,8,12,20,40};static I CP[8];
static void constants(){m=n-1;G=(n&1)?2:1;TH=I(n-2)/I(n);PHB=kap(n-1)/kap(n)/Sqrt(I(n+2));MN=I(n)/Sqrt(I(2*(n+1)*(n+2)))/PHB;YN=I(1)/Sqrt(I(12))/PHB;
  for(int k=0;k<8;k++){int p=PC[k];I f(1);for(int i=1;i<=n;i++)f=f*I(i)/I(p+i);CP[k]=I(n+p)/(I(n)*ep(p))*f*hp(I(n+1)/I(2),p);}}
// ---- Lemma 2
static V FI,CH;
static I Ij(int j,I t){I s(0),p(1),b(1);for(int i=0;i<=m;i++){s=s+b*p/I(i+j+1);p=p*t;b=-(b*I(m-i)/I(i+1));}return s;}
static void trap(){int K=20000;double mx=0,cm=0;for(int i=0;i<=K;i++){I t=i==K?I(1):I(i)/I(K),a=Ij(0,t),b=Ij(2,t),f=Sqrt(b/a)/(I(2)*a)/PHB,c=Sqrt(a/b);mx=max(mx,f.b);cm=max(cm,c.a);FI.push_back(mx);CH.push_back(cm);}}
static double chi(double y){int i=int(upper_bound(FI.begin(),FI.end(),y)-FI.begin())-1;double r3=dn(sqrt(3.0),2);return i>=0?max(CH[i],r3):r3;}
// ---- Lemma 3 (n = 5).  J_p increases with beta; boxes for beta
static I Jp(int p,double b){I be(b),c=I(1)-be,s=b==0?I(0):ipow(be,p+1)/I(p+1),t(0),bin(1);for(int j=0;j<=p;j++){I f(1);for(int i=1;i<=m;i++)f=f*I(i)/I(j+i);f=f/I(j+n);I u=bin*f*ipow(c,j);if(p-j>0)u=b==0?I(0):u*ipow(be,p-j);t=t+u;bin=bin*I(p-j)/I(j+1);}return s+c*t;}
struct JC{int p;vector<pair<double,double>> L;};static vector<JC> JO;
static bool jointcheck(){const int N=12000;bool ok=true;auto tab=[&](int p){vector<I> r;for(int i=0;i<=N;i++)r.push_back(Jp(p,double(i)/N));return r;};if(JO.empty())return true;auto j0=tab(0),j2=tab(2);
  for(auto&c:JO){auto jp=tab(c.p);I bp=ep(c.p)*I(n)/I(n+c.p)*hp(I(n+2),c.p);for(auto&w:c.L){double mx=-1e9;for(int i=0;i<N;i++){auto bx=[&](vector<I>&j){return I(j[i].a,j[i+1].b);};I a=bx(j0),b=bx(j2),q=Sqrt(b/a),Ph=q/(I(2)*a)/PHB,Cp=bx(jp)/a/ipow(q,c.p)/bp;
        mx=max(mx,(c.p>2?Cp-I(w.second)*Ph:-Cp-I(w.second)*Ph).b);}
      bool o=mx<=w.first&&w.second>=0;printf("  Lemma 3, p = %d: l = %.4g, A = %.6f: %s C_p - l Phi/phi_B <= %.6f  %s\n",c.p,w.second,c.p>2?w.first:-w.first,c.p>2?"":"-",mx,o?"ok":"NO");ok&=o;}}
  return ok;}
// ---- the constant C:  Gamma(a, kh chi(a sl)) <= C (a-1)^2 for all a in [alo, ahi]
static I GG(I y){return ipow(y,n-2)*ipow(I(1)+sq(y),3)/(I(2)*(I(n-1)+I(n+1)*sq(y)));}
static double ystar(double a,bool upper){double b=pow(a,n+1),y=1/a;for(int i=0;i<80;i++)y-=(b*(pow(y,n-1)+pow(y,n+1))-2)/(b*((n-1)*pow(y,n-2)+(n+1)*pow(y,n)));y*=upper?1+1e-12:1-1e-12;
  I w=ipow(I(a),n+1)*(ipow(I(y),n-1)+ipow(I(y),n+1));if(upper?!(w.a>=2):!(w.b<=2))die("y_*");return y;}
static I gs(I a){I s(0),p(1);for(int j=0;j<=n;j++){s=s+p;p=p*a;}return s;}
static I br(I b,I y){return b*(I(1)/y-y)+I(2)/I(n)*(I(1)-I(1)/ipow(y,n));}
static bool Cok(double Cc,double alo,double ahi,double sl,double kh){if(!(alo<1&&ahi>1&&Cc>0))return false;vector<pair<double,double>> st;for(int i=0;i<64;i++){st.push_back({i?alo+(1-alo)*i/64:alo,i<63?alo+(1-alo)*(i+1)/64:1.0});st.push_back({i?1+(ahi-1)*i/64:1.0,i<63?1+(ahi-1)*(i+1)/64:ahi});}
  while(!st.empty()){auto [u,v]=st.back();st.pop_back();NA++;double yu=ystar(u,true);I A(u,v);
    I c0=v<=1?I(0.5)*GG(I(yu))*sq(gs(I(v))):sq(gs(I(v)))/I(n);if(c0.b<=Cc)continue;                             // Lemma 1
    double x=dn(kh*dn(chi(dn(u*sl))));I d2=I(Cc)*sq(A-I(1)),b=ipow(A,n+1);
    if(x>=yu){if((d2-br(b,I(x))).a>=0)continue;}                                                                // y_*(a) <= y_*(u) <= x: Gamma is the value at x
    else{I y(ystar(v,false),yu);if((d2-br(b,y)).a>=0)continue;}                                                  // Gamma(a,x) <= Gamma(a,0) = value at y_*(a)
    if(v-u<1e-9)return false;double w=0.5*(u+v);st.push_back({u,w});st.push_back({w,v});}
  return true;}
// ---- cells
static double rd(){double x;if(!(cin>>x))die("input");return x;}
struct Cert{double m0,m1;V e;};
static Cert rc(){Cert c;c.m0=rd();c.m1=rd();int k=int(rd());while(k--)c.e.push_back(rd());return c;}
struct Cell{I la,lb,Na,Nb,R;double t0,t1,smax;V K;
  Cell(double a,double b,double na,double nb):la(a),lb(b),Na(na){Nb=nb<0?Sqrt(lb):I(nb);I r=Sqrt(I(3)*la/I(n+2));R=Sqrt(I(n+1)*lb/I(2));t0=G==2?Sqrt(r).a:r.a;t1=G==2?Sqrt(R).b:R.b;smax=(Sqrt(lb)/Na).b;
    for(auto&c:JO){double k=1e9;for(auto&w:c.L)k=min(k,(I(w.first)+I(w.second)*I(smax)).b);K.push_back(k);}}
  T H(int j,I t){T xn=xp(t,n);if(j==0)return xp(t,n+2)-lb*xn;if(j==1)return la*xn-xp(t,n+2);if(j==2)return xn-C(Nb);if(j==3)return C(Na)-xn;
    int p;I c;if(j<12){p=PC[j-4];c=CP[j-4];}else{p=JO[j-12].p;c=p>2?I(K[j-12]):-I(K[j-12]);}
    if(p>2)return I(1)/ipow(R,p)*(xp(t,n+p)-(c*hp(lb,p))*xn);return (c*hp(la,p))*xn-xp(t,n+p);}
  bool cert(const Cert&c,const function<T(I)>&f){if(c.e.size()!=12&&c.e.size()!=12+JO.size())die("length");for(double e:c.e)if(!(e>=0))die("negative multiplier");
    return positive([&](I t){T s=f(t)-C(I(c.m0))-I(c.m1)*Y(t);for(size_t j=0;j<c.e.size();j++)if(c.e[j]>0)s=s+I(c.e[j])*H(int(j),t);return s;},t0,t1);}
};
int main(){string tag;cin>>tag;n=int(rd());constants();int nj=int(rd());while(nj--){JC c;c.p=int(rd());int k=int(rd());while(k--){double A=rd(),l=rd();c.L.push_back({A,l});}JO.push_back(c);}
  trap();printf("n = %d: phi_B = %.9f, M_n = %.9f, Y_n = %.9f, theta = %.6f; c_p:",n,PHB.a,MN.b,YN.a,TH.a);for(int k=0;k<8;k++)printf(" %.6g",CP[k].b);printf("; Lemma 2: chi up to %.6f, phi/phi_B up to %.6f\n",CH.back(),FI.back());
  bool all=jointcheck();if(!all)printf("  Lemma 3 FAILED\n");
  long cnt[3]={0,0,0},tot=0,good=0;double mF=9,mE=9,room=9;struct Bx{double a,b,c,d;};vector<Bx> bx;
  while(cin>>tag){string ty;cin>>ty;double la=rd(),lb=rd(),Na=rd(),Nb=rd(),Cc=rd();Cell q(la,lb,Na,Nb);tot++;bool ok=true;bx.push_back({la,lb,Na,Nb});
    if(ty=="empty"){Cert c=rc();ok=c.m0>=0&&q.cert(c,[](I){return C(I(0));});mE=min(mE,c.m0);cnt[0]++;}
    else{Cert cb=rc();bool o1=q.cert(cb,F)&&cb.m0<=1;double sl=max(1.0,(Sqrt(q.la)/q.Nb).a),kh=(Sqrt(q.la/I(n+2))/root(q.Nb,n)).a,alo=(YN/I(q.smax)).a,ahi=(MN/I(sl)).b;bool o2=Cok(Cc,alo,ahi,sl,kh);
      double fc=1;while(fc>0.5&&Cok(Cc*(fc-0.002),alo,ahi,sl,kh))fc-=0.002;room=min(room,1-fc);
      I E4=I(4)/I((n-2)*(n-2)),L4(4*(n+2)),dL(2*n+8),n2=I(1)/I(m*m),n4=I(9)/I(m*m*(n+1)*(n+1)),B(cb.m0),cu=ipow(root(q.Nb,n),n-2)*I(Cc);
      auto body=[&](I t,I c,I k,I c2,I k2){T f1=F(t),y=Y(t),QQ=Q(t);return xp(t,n-2)+E4*(L4*(xp(t,n-2)-(I(1)+B)*f1+C(B))-dL*sq(f1-c*QQ-C(k)))-cu*(n4*sq(y)+(n2-n4)*sq(y-c2*QQ-C(k2)));};
      if(ty=="near"){double eps=rd(),c=rd(),c2=rd();I m1=-(I(8*(n+2))*(I(1)-B)/I((n-1)*(n-2)));bool o3=Na==1.0&&Nb<0&&eps>0;
        auto f=[&](I t){return body(t,I(c),I(1),I(c2),I(0))-one()-TH*(xp(t,n)-one())+m1*Y(t)-I(eps)*sq(xp(t,1)-one());};
        T f1=f(I(1));o3&=f1.v.a<=0&&f1.v.b>=0&&f1.d.a<=0&&f1.d.b>=0;double ms=1e9;for(int i=0;i<200;i++){I t(0.98+0.0002*i-1e-12,0.9802+0.0002*i+1e-12);ms=min(ms,f(t).s.a);}o3&=ms>0;
        if(q.t0<0.981)o3&=positive(f,q.t0,0.981);o3&=positive(f,1.019,q.t1);cnt[1]++;ok=o1&&o2&&o3;
        printf("  near: lambda in [%.6f,%.6f]: 1 - B1 = %.5f %s; C = %.4f %s (still true for %.3f C); F + m1 y >= %.2g (x-1)^2 %s (half second derivative in t >= %.3f near t = 1)\n",la,lb,1-cb.m0,o1?"ok":"NO",Cc,o2?"ok":"NO",fc,eps,o3?"ok":"NO",ms);
      }else{double c=rd(),k=rd(),c2=rd(),k2=rd(),N0=rd();Cert cF=rc();I nr=root(I(N0),n),nt=ipow(nr,n-2);
        bool o3=N0>0&&cF.m0>0&&q.cert(cF,[&](I t){return body(t,I(c),I(k),I(c2),I(k2))-C((I(1)-TH)*nt)-(TH*nt/I(N0))*xp(t,n);});cnt[2]++;mF=min(mF,cF.m0);ok=o1&&o2&&o3;
        if(!ok)printf("  parts: B1 %d, C %d, F %d\n",o1,o2,o3);}}
    if(ok)good++;else{all=false;printf("  FAILED: %s lambda [%.9g,%.9g] N [%.9g,%.9g]\n",ty.c_str(),la,lb,Na,Nb);}}
  // covering of 1 <= lambda <= (n+2)/3, 1 <= N <= sqrt(lambda), without tolerances
  V e;for(auto&b:bx){e.push_back(b.a);e.push_back(b.b);}sort(e.begin(),e.end());e.erase(unique(e.begin(),e.end()),e.end());I top=(n+2)%3?I(n+2)/I(3):I((n+2)/3);bool cv=!e.empty()&&e.front()<=1&&e.back()>=top.b;
  for(size_t i=0;i+1<e.size();i++){double u=e[i],v=e[i+1];if(u>top.b)break;vector<pair<double,double>> s;for(auto&b:bx)if(b.a<=u&&b.b>=v)s.push_back({b.c,b.d<0?1e300:b.d});sort(s.begin(),s.end());double cur=1;for(auto&w:s)if(w.first<=cur)cur=max(cur,w.second);if(!(cur>=Sqrt(I(v)).b)){cv=false;printf("  NOT COVERED: lambda in [%.17g,%.17g], N > %.17g\n",u,v,cur);}}
  printf("n = %d: %ld of %ld cells proved (near the ball %ld, empty %ld, with E F > 0 %ld; smallest m_0: %.3g for E F, %.3g for empty cells); covering %s; all constants C stay true with the factor %.3f; %ld intervals in t, %ld in a\n",n,good,tot,cnt[1],cnt[0],cnt[2],cnt[2]?mF:0.0,cnt[0]?mE:0.0,cv?"complete":"NOT COMPLETE",1-room,NX,NA);
  printf(all&&cv&&good==tot?"n = %d: ALL PROVED\n":"n = %d: NOT PROVED\n",n);}
