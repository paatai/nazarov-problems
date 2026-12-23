// Curated by Paata Ivanisvili
// Verification of the computation for n = 5: Section 7 of the paper "The eighth Busemann-Petty problem in dimensions five and six".  Input: the output of convert5.py.
// Everything is done in interval arithmetic with double precision end points: IEEE operations followed by one step outward; log, exp, sin, cos widened by 8 steps.
// Certificates, inequality (5.5), are verified with Taylor forms of second order and bisection.  "(H)" is the inequality (5.7) with P = 0, and (6.2) for the cell near the ball; it is proved
// for all v = a and all x by bisection in a and the monotonicity of the left side in x; near (1,1) by Lemma 6.4.
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <iostream>
#include <functional>
#include <algorithm>
#include <map>
#include <cstdlib>
using namespace std;
static double dn(double x,int k=1){while(k--)x=nextafter(x,-INFINITY);return x;}
static double up(double x,int k=1){while(k--)x=nextafter(x,INFINITY);return x;}
struct I{double a,b;I(double x=0):a(x),b(x){}I(double x,double y):a(x),b(y){}};
inline I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
inline I operator-(I x){return I(-x.b,-x.a);}
inline I operator-(I x,I y){return x+(-y);}
inline I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
inline I operator/(I x,I y){if(y.a<=0&&y.b>=0){fprintf(stderr,"division by 0\n");exit(1);}double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
inline I sq(I x){if(x.a>=0)return I(max(0.0,dn(x.a*x.a)),up(x.b*x.b));if(x.b<=0)return sq(-x);double m=max(-x.a,x.b);return I(0,up(m*m));}
inline I Sqrt(I x){return I(dn(sqrt(x.a)),up(sqrt(x.b)));}
inline I Log(I x){return I(dn(log(x.a),8),up(log(x.b),8));}
inline I Exp(I x){return I(dn(exp(x.a),8),up(exp(x.b),8));}
I ipow(I x,int p){I r(1);I b=x;while(p){if(p&1)r=r*b;p>>=1;if(p)b=sq(b);}return r;}                              // x > 0
I root5(I x){double lo=pow(x.a,0.2),hi=pow(x.b,0.2);lo=dn(lo,40);hi=up(hi,40);if(!(ipow(I(lo),5).b<=x.a&&ipow(I(hi),5).a>=x.b)){fprintf(stderr,"root5\n");exit(1);}return I(lo,hi);}
static const I PI(dn(M_PI,2),up(M_PI,2));
struct T{I v,d,s;};
inline T C(I c){return T{c,I(0),I(0)};}
inline T operator+(T x,T y){return T{x.v+y.v,x.d+y.d,x.s+y.s};}
inline T operator-(T x,T y){return T{x.v-y.v,x.d-y.d,x.s-y.s};}
inline T operator*(T x,T y){return T{x.v*y.v,x.v*y.d+x.d*y.v,x.v*y.s+x.d*y.d+x.s*y.v};}
inline T operator*(I c,T x){return T{c*x.v,c*x.d,c*x.s};}
inline T sq(T x){return T{sq(x.v),I(2)*x.v*x.d,I(2)*x.v*x.s+sq(x.d)};}
T inv(T x){I u=I(1)/x.v;return T{u,-(x.d*sq(u)),(sq(x.d)*u-x.s)*sq(u)};}
T mono(I x,int p){if(p==0)return C(I(1));if(p==1)return T{x,I(1),I(0)};return T{ipow(x,p),I(p)*ipow(x,p-1),I(p*(p-1)/2)*ipow(x,p-2)};}
static const int PC[8]={1,3,4,6,8,12,20,40},PJ[6]={1,3,4,6,8,12};
static I CP[8],PHB,M5,Y5,EP[41];
static long NB=0,NA=0;
static bool positive(const function<T(I)>&g,double a,double b,const char*nm){
  if(!(a<=b))return true;vector<pair<double,double>> st;int N=16;for(int i=0;i<N;i++){double u=i?a+(b-a)*i/N:a,v=i<N-1?a+(b-a)*(i+1)/N:b;st.push_back({u,v});}
  while(!st.empty()){auto [u,v]=st.back();st.pop_back();NB++;I X(u,v);T s=g(X);if(s.v.a>0)continue;double m=0.5*(u+v);T c=g(I(m));I dx=X-I(m);
    if((c.v+s.d*dx).a>0||(c.v+c.d*dx+s.s*sq(dx)).a>0)continue;
    if(v-u<1e-9){printf("   %s: NOT PROVED near x = %.9f (value %g)\n",nm,m,c.v.a);return false;}
    st.push_back({u,m});st.push_back({m,v});}
  return true;}
// ---- constants for n = 5:  E|w_1|^p on S^4 = 3/((p+1)(p+3)) (density 3/4 (1-s^2));  kappa_4/kappa_5 = 15/16
static void constants(){
  for(int p=1;p<=40;p++)EP[p]=I(3)/I((p+1.0)*(p+3.0));
  for(int k=0;k<8;k++){int p=PC[k];I f(120);for(int i=1;i<=5;i++)f=f/I(p+i);I h=ipow(I(3),p/2);if(p&1)h=h*Sqrt(I(3));CP[k]=I(p+5)/(I(5)*EP[p])*f*h;}
  PHB=I(15)/(I(16)*Sqrt(I(7)));M5=I(8)/(I(3)*Sqrt(I(3)));Y5=I(16)*Sqrt(I(7))/(I(15)*Sqrt(I(12)));}
// ---- Lemma 3.1(e): for theta_i on a grid, a s >= FI[i] implies h/q >= CH[i]
static vector<double> FI,CH;
static I Ij(int j,I t){static const int b[5]={1,-4,6,-4,1};I s(0),p(1);for(int i=0;i<5;i++){s=s+I(b[i])*p/I(i+j+1);p=p*t;}return s;}
static void trap(){int K=20000;double mx=0,cm=0;for(int i=0;i<=K;i++){I t=I(i)/I(K);if(i==K)t=I(1);I a=Ij(0,t),b=Ij(2,t);I f=Sqrt(b/a)/(I(2)*a)/PHB,c=Sqrt(a/b);mx=max(mx,f.b);cm=max(cm,c.a);FI.push_back(mx);CH.push_back(cm);}}
static double chi(double y){int i=int(upper_bound(FI.begin(),FI.end(),y)-FI.begin())-1;return i>=0?max(CH[i],dn(sqrt(3.0))):dn(sqrt(3.0));}
// ---- Lemma 3.2(b): enclosures of Phi/phi_n and C_p on intervals for beta; I_p^beta increases with beta
static const int NBX=12000;static vector<I> PHX;static vector<I> CX[6];
static I Ip(int p,double b){I be(b),c=I(1)-be;I s=ipow(be,p+1)/I(p+1);if(b==0)s=I(0);I bin(1),t(0);for(int j=0;j<=p;j++){I f(24);for(int i=1;i<=5;i++)f=f/I(j+i);I u=bin*f*ipow(c,j);if(p-j>0)u=(b==0)?I(0):u*ipow(be,p-j);t=t+u;bin=bin*I(p-j)/I(j+1);}return s+c*t;}
static void joint(){vector<vector<I>> A(13);for(int p:{0,1,2,3,4,6,8,12})for(int i=0;i<=NBX;i++)A[p].push_back(Ip(p,double(i)/NBX));auto box=[&](int p,int i){return I(A[p][i].a,A[p][i+1].b);};
  for(int k=0;k<6;k++)CX[k].resize(NBX);PHX.resize(NBX);
  for(int i=0;i<NBX;i++){I i0=box(0,i),i2=box(2,i),q=Sqrt(i2/i0);PHX[i]=q/(I(2)*i0)/PHB;for(int k=0;k<6;k++){int p=PJ[k];I bp=EP[p]*I(5)/I(5+p)*ipow(Sqrt(I(7)),p);CX[k][i]=box(p,i)/i0/ipow(q,p)/bp;}}}
static bool jointok(int k,double K,double s){static map<pair<int,double>,double> seen;auto it=seen.find({k,K});if(it!=seen.end()&&it->second>=s)return true;
  static const double L[6]={6,6,6,14,30,120};int p=PJ[k];double best=1e9;auto val=[&](double l){double A=-1e9;for(int i=0;i<NBX;i++)A=max(A,p>2?(CX[k][i]-I(l)*PHX[i]).b:-(CX[k][i]+I(l)*PHX[i]).a);return (I(A)+I(l)*I(s)).b;};
  double lo=0,hi=L[k];for(int it2=0;it2<40;it2++){double u=lo+(hi-lo)/3,v=hi-(hi-lo)/3;double a=val(u),b=val(v);best=min(best,min(a,b));if(a<b)hi=v;else lo=u;if(best<=(p>2?K:-K))break;}
  bool ok=best<=(p>2?K:-K);if(ok)seen[{k,K}]=s;else printf("   constant of Lemma 3.2(b), p=%d K=%.6f s=%.5f: not proved (%.6f)\n",p,K,s,best);return ok;}
// ---- the inequality (H);  Gamma(a,z) = max over x >= z of a^{n+1}(1-x) + (1-x^{-n})/n
static I Gq(I a){return (I(1)+I(2)*a+I(3)*sq(a)+I(4)*a*sq(a)+I(5)*sq(sq(a)))/I(5);}                              // Gamma <= G = (a-1)^2 Gq(a)
// proves  Gamma(a, max(kh chi(a sl), x0)) <= C (a-1)^2 - g  for all a in [alo,ahi]
static bool gam_ok(double Cc,double g,double x0,double alo,double ahi,double sl,double kh){
  vector<pair<double,double>> st;for(int i=0;i<64;i++)st.push_back({alo+(ahi-alo)*i/64,i<63?alo+(ahi-alo)*(i+1)/64:ahi});
  while(!st.empty()){auto [u,v]=st.back();st.pop_back();NA++;I A(u,v);double x=max(dn(kh*dn(chi(dn(u*sl)))),x0);I d2=sq(A-I(1));
    I qq=I(Cc)-Gq(A);if(qq.a>=0&&(g<=0||(d2*qq-I(g)).a>=0))continue;                                              // by Gamma <= G; for g = 0 exact at a = 1
    if(dn(u*x)>=1){I X(x);I E=ipow(A,6)*(I(1)-X)+(I(1)-I(1)/ipow(X,5))/I(5);if((I(Cc)*d2-I(g)-E).a>=0)continue;}
    if(v-u<1e-9)return false;double m=0.5*(u+v);st.push_back({u,m});st.push_back({m,v});}
  return true;}
static bool table(double Cc,double g1,double g2,bool steps,const vector<double>&stp,double alo,double ahi,double sl,double kh){
  if(steps){for(size_t j=0;j<stp.size();j++){if(j&&stp[j]<stp[j-1])return false;if(!gam_ok(Cc,stp[j],j?1+0.02*j-1e-12:0.0,alo,ahi,sl,kh)){printf("   (H) step %zu\n",j);return false;}}return true;}
  if(!(Cc>3&&g1>=0&&g2>=0)||!gam_ok(Cc,0,0,alo,ahi,sl,kh)){printf("   (H) without gamma\n");return false;}
  // Lemma 6.4: C(a-1)^2 - Gamma(a,1+xi) >= xi^2 min(3(1-3/C)-7 xi, (C-3)/(1+xi)^2) for all a > 0, 0 <= xi <= 0.02
  for(int i=0;i<200;i++){I X(0.0001*i,0.0001*(i+1)+1e-18);I m1=I(3)*(I(1)-I(3)/I(Cc))-I(7)*X,m2=(I(Cc)-I(3))/sq(I(1)+X),g=I(g1)/(I(1)+I(g2)*X);if(!(m1.a>=g.b&&m2.a>=g.b)){printf("   (H) small xi\n");return false;}}
  double x=0.02;while(x<1.62){double y=x*1.004;I Y(y);double g=(I(g1)*sq(Y)/(I(1)+I(g2)*Y)).b;if(!gam_ok(Cc,g,dn(1+x,2),alo,ahi,sl,kh)){                          // smaller steps where needed
      bool ok=true;for(int i=0;i<16&&ok;i++){double x1=x+(y-x)*i/16,x2=x+(y-x)*(i+1)/16+1e-15;I Z(x2);ok=gam_ok(Cc,(I(g1)*sq(Z)/(I(1)+I(g2)*Z)).b,dn(1+x1,2),alo,ahi,sl,kh);}if(!ok){printf("   (H) xi = %.4f\n",x);return false;}}
    x=y;}
  return true;}
// ---- cells
typedef vector<double> V;
struct Cert{double m0,m1;V e;};
static double rd(){double x;if(!(cin>>x)){fprintf(stderr,"input\n");exit(1);}return x;}
static Cert rc(){Cert c;c.m0=rd();c.m1=rd();int k=int(rd());while(k--)c.e.push_back(rd());return c;}
struct Cell{double r,R;I la,lb,Na,Nb,r0,w1;V K;
  I w0(I x){I z=Sqrt(x+r0);return Sqrt(r0)*(I(2)/I(3)*z*sq(z)-I(2)*r0*z);}
  I d1(I x){return x*Sqrt(r0/(x+r0));}
  T om(I x){I p=w0(I(x.a)),q=w0(I(x.b));I dd=I(d1(I(x.a)).a,d1(I(x.b)).b);I s=Sqrt(r0)*(x+I(2)*r0)/(I(4)*(x+r0)*Sqrt(x+r0));return T{I(p.a,q.b)-w1,dd,s};}          // omega' = x (r/(r+x))^{1/2} increases
  Cell(double a,double b,double na,double nb,V k):la(a),lb(b),Na(na),K(k){Nb=nb<0?I(Sqrt(lb).b):I(nb);r=Sqrt(I(3)*la/I(7)).a;R=Sqrt(I(3)*lb).b;r0=I(r);w1=w0(I(1));}
  T H(int j,I x){I R2=sq(I(R));T x5=mono(x,5);if(j==0)return I(1)/R2*(mono(x,7)-lb*x5);if(j==1)return I(1)/R2*(la*x5-mono(x,7));if(j==2)return x5-C(Nb);if(j==3)return C(Na)-x5;
    int p;I c;if(j<12){p=PC[j-4];c=CP[j-4];}else{p=PJ[j-12];c=I(K[j-12]);}I l=p>2?lb:la;I lp=ipow(l,p/2);if(p&1)lp=lp*Sqrt(l);I Rp=ipow(I(R),p);T h=I(1)/Rp*(mono(x,p+5)-(c*lp)*x5);return p>2?h:I(-1)*h;}
  T rhs(const Cert&c,I x,const function<T(I)>*ex=0){int nh=K.empty()?12:18;if((int)c.e.size()!=nh+(ex?1:0)){fprintf(stderr,"length\n");exit(1);}T s=C(I(c.m0))+I(c.m1)*(mono(x,4)-C(I(1)));
    for(int j=0;j<(int)c.e.size();j++){if(c.e[j]<0){fprintf(stderr,"negative multiplier\n");exit(1);}if(c.e[j]>0)s=s+I(c.e[j])*(j<nh?H(j,x):(*ex)(x));}return s;}
  bool cert(const Cert&c,const function<T(I)>&f,const char*nm){return positive([&](I x){return rhs(c,x)-f(x);},r,R,nm);}
};
static T one(){return C(I(1));}
static T Uf(I x,I c,I k){T y=mono(x,4)-one(),z=y-c*(mono(x,7)-one())-C(k);return I(1)/I(64)*sq(y)+I(3)/I(64)*sq(z);}   // nu_4^2 = 1/64, nu_2^2 - nu_4^2 = 1/16 - 1/64 = 3/64
int main(){
  constants();trap();joint();printf("c_p:");for(int k=0;k<8;k++)printf(" %.6g",CP[k].b);printf("; M_5 = %.9f, Y_5 = %.9f, phi_n = %.9f; Lemma 3.1(e): chi up to %.6f, phi/phi_n up to %.6f\n",M5.b,Y5.a,PHB.a,CH.back(),FI.back());
  string tag,ty;long good=0,tot=0;map<pair<double,double>,vector<pair<double,double>>> cov;map<pair<double,double>,double> top;map<pair<double,double>,bool> full;double minF=9;int nF=0,nD=0,nE=0;bool all=true;
  while(cin>>tag){cin>>ty;double la=rd(),lb=rd(),Na=rd(),Nb=rd();V K;double k0=rd();if(k0!=-1){K.push_back(k0);for(int i=0;i<5;i++)K.push_back(rd());}
    Cell q(la,lb,Na,Nb,K);pair<double,double> key(la,lb);bool ok=true;tot++;double smax=(Sqrt(q.lb)/q.Na).b;
    if(!K.empty()){for(int k=0;k<6;k++)ok&=jointok(k,K[k],smax);ok&=K[0]>0;}
    if(ty=="empty"){Cert c=rc();ok&=c.m0<0&&q.cert(c,[](I){return C(I(0));},"empty");if(Nb<0)full[key]=true;else cov[key].push_back({Na,Nb});nE++;}
    else{
      Cert n1=rc();ok&=q.cert(n1,[](I x){return mono(x,5)-one()+C(I(1e-12));},"N1");I nplus=I(1)+I(n1.m0)-I(1e-12);double N1=min(nplus.b,q.Nb.b);   // E rho^5 <= 1 + m_0 - 1e-12
      if(ty=="ntop"){double t=rd();ok&=nplus.b<=t;top[key]=t;}
      else{
        Cert cb=rc(),cb1=rc();ok&=q.cert(cb,[&](I x){return I(-1)*q.om(x);},"b")&&q.cert(cb1,[&](I x){return q.om(x);},"b'");I b(cb.m0),bp(max(0.0,-cb1.m0)),bs=b+bp,bb=b*bp;ok&=b.a>=bp.b||bp.b==0;
        double alo=(Y5/I(smax)).a,sl=max(1.0,(Sqrt(q.la)/q.Nb).a),kh=(Sqrt(q.la/I(7))/root5(q.Nb)).a,ahi=min(M5.b,(M5*I(N1)/Sqrt(q.la)).b);double c0=root5(q.Nb).b;
        if(ty=="region"){
          double x0=rd(),eps=rd(),ep=rd(),c=rd(),cq=rd(),kap=rd(),Cc=rd(),g1=rd(),g2=rd();Cert fQ=rc(),fy=rc(),fs=rc(),v=rc();if(!(la==1.0&&Na==1.0&&Nb<0))ok=false;
          I X0(x0),Q0=ipow(X0,7)-I(1),y0=ipow(X0,4)-I(1),W0=q.w0(X0)-q.w1;
          auto far=[&](const Cert&t,const function<T(I)>&f){return positive([&](I x){return q.rhs(t,x);},q.r,x0,"far, below x0")&&positive([&](I x){return q.rhs(t,x)-f(x);},x0,q.R,"far, above x0");};
          bool o1=far(fQ,[&](I x){return mono(x,7)-one()-C(Q0);})&&far(fy,[&](I x){return mono(x,4)-one()-C(y0);})&&far(fs,[&](I){return one();});
          bool o2=q.cert(v,[&](I x){return Uf(x,I(cq),I(0));},"v");bool o3=table(Cc,g1,g2,false,{},alo,ahi,sl,kh);
          I BQ(fQ.m0),By(fy.m0),Bs(fs.m0);I s1=q.d1(I(1))/I(4);I b1=b+s1*By;I L=I(4)/I(5)*Log(I(N1))+I(Cc)*I(v.m0);I th=I((I(L.b)/(Exp(I(L.b))-I(1))).a);
          // Faber-Krahn: cap of angle be in S^4 with measure (2-3cos+cos^3)/4 >= B_sigma; first zero of J_1 > 3.8317 (J_1 > 0 on (0,3.8317]: alternating series, checked below)
          double be=0.25;I cb2;do{be+=0.0005;cb2=I(dn(cos(be),8),up(cos(be),8));}while(!(((I(2)-I(3)*cb2+cb2*sq(cb2))/I(4)).a>=Bs.b));
          I jz=I(3.8317);{I t=sq(jz)/I(4),s(0),u=jz/I(2);for(int k=0;k<30;k++){s=(k&1)?s-u:s+u;u=u*t/(I(k+1)*I(k+2));}if(!(s.a>0)){printf("   J_1(3.8317) sign\n");ok=false;}}
          I Lam=I((sq(jz/I(be))-I(2)).a);
          // kernel bound: c_5 = 8/(3 pi); int_0^t sin^2 = (t - sin t cos t)/2, int_0^t sin^3 = (2-3cos t+cos^3 t)/3, int_0^pi sin^3 = 4/3
          double kf=1e9;for(double t=0.05;t<1.5;t+=0.005){I s(dn(sin(t),8),up(sin(t),8)),co(dn(cos(t),8),up(cos(t),8));I A=(I(t)-s*co)/I(2),B=(I(2)-I(3)*co+co*sq(co))/I(3);I ym=ipow(I(q.R),4)-I(1)-y0;kf=min(kf,(I(8)/(I(3)*PI)*(By/s+I(2)*ym*(A-B/s)*I(3)/I(4))).b);}
          I E(eps),E1(ep),cc(c),ccq(cq),k1=(I(1)+I(1)/E)*I(14)*BQ;
          auto Fn=[&](I x){T w=q.om(x),y=mono(x,4)-one(),Q=mono(x,7)-one();T vol=I(1)/I(5)*(I(4)*mono(x,5)-I(5)*mono(x,4)+one());
            return th*(I(28)*(sq(w)-b1*(s1*y-w))-I(18)*(I(1)+E)*sq(w-cc*Q))-I(Cc)*(I(1)+E1)*(I(1)/I(64)*sq(y)+I(3)/I(64)*(I(1)+E)*sq(y-ccq*Q))-vol-I(kap)*sq(mono(x,1)-one());};
          auto Ff=[&](I x){T w=q.om(x),y=mono(x,4)-one(),Q=mono(x,7)-one();T vol=I(1)/I(5)*(I(4)*mono(x,5)-I(5)*mono(x,4)+one());T Qf=Q-C(Q0),yf=y-C(y0),wf=w-C(W0);T xi=I(1)/I(c0)*mono(x,1)-one();T gm=I(g1)*sq(xi)*inv(one()+I(g2)*xi);
            return th*(C(I(28)*sq(W0))-(I(28)*b1)*(s1*y-C(W0))-I(18)*(C((I(1)+E)*sq(W0-cc*Q0))+(k1*sq(cc))*Qf)+Lam*sq(wf))
                  -I(Cc)*((I(1)+E1)*(C(I(1)/I(64)*sq(y0)+I(3)/I(64)*(I(1)+E)*sq(y0-ccq*Q0))+(I(3)/I(64)*k1*sq(ccq))*Qf)+((I(1)+I(1)/E1)*I(kf))*yf)+gm-vol-I(kap)*sq(mono(x,1)-one());};
          double ms=1e9;for(int i=0;i<80;i++){I X(0.96+0.001*i-1e-12,0.961+0.001*i+1e-12);ms=min(ms,Fn(X).s.a);}T f1=Fn(I(1));
          bool o4=ms>0&&f1.v.a<=0&&f1.v.b>=0&&f1.d.a<=0&&f1.d.b>=0&&positive(Fn,q.r,0.961,"F small x")&&positive(Fn,1.039,x0,"F middle");bool o5=positive(Ff,x0,q.R,"F far");
          printf("region I, lambda <= %.4g: B_Q %.5f, B_y %.6f, B_sigma %.6f (%s); v (%s); (H) with C' = %.4f (%s); Lambda >= %.1f, kappa_f <= %.5f, theta >= %.5f; range [%.5f,%.5f]; (F-(x-1)^2/4)''/2 >= %.3f near 1, F > (x-1)^2/4 elsewhere (%s), far (%s)\n",lb,BQ.b,By.b,Bs.b,o1?"ok":"NO",o2?"ok":"NO",Cc,o3?"ok":"NO",Lam.a,kf,th.a,q.r,q.R,ms,o4?"ok":"NO",o5?"ok":"NO");
          ok=ok&&o1&&o2&&o3&&o4&&o5;full[key]=true;}
        else{
          double Cc=rd(),g1=rd(),g2=rd();bool steps=rd()>0;int ns=int(rd());V st;while(ns--)st.push_back(rd());V Tp;for(int i=0;i<4;i++)Tp.push_back(rd());Cert cT=rc();double Dp0=rd(),Dp1=rd();string s;cin>>s;bool hasD=s!="none";Cert cD;if(hasD){cD.m0=stod(s);cD.m1=rd();int k=int(rd());while(k--)cD.e.push_back(rd());}
          ok&=table(Cc,g1,g2,steps,st,alo,ahi,sl,kh);
          auto CU=[&](I x){return I(Cc)*Uf(x,I(Tp[2]),I(Tp[3]));};ok&=q.cert(cT,CU,"T");
          auto W=[&](I x,double c,double k){T w=q.om(x),z=w-I(c)*(mono(x,7)-one())-C(I(k));return I(28)*(sq(w)+bs*w+C(bb))-I(18)*sq(z);};
          double D1=0;if(hasD){ok&=q.cert(cD,[&](I x){return I(-1)*W(x,Dp0,Dp1);},"D1");D1=max(0.0,-cD.m0);}
          double DT=(Exp(I(4)/I(5)*Log(I(N1))+Log(I(1)+I(cT.m0)))-I(1)).b;string fin;cin>>fin;
          if(fin=="D"){ok&=D1>DT;nD++;}
          else{double th=rd(),al=rd(),N0=rd(),w0=rd(),c=rd(),k=rd(),cp=rd(),kp=rd();Cert cF=rc();ok&=cF.m0>0&&th>0&&N0>0&&w0>0;al-=1e-13;for(double D:{D1,DT})ok&=(Log(I(1)+I(D))-I(al)-I(th)*I(D)).a>=0;Cert neg=cF;neg.m0=-cF.m0;
            I sc=I(1)/(I(1)+I(w0));function<T(I)> ex=[&](I x){return CU(x)-C(I(cT.m0));};
            auto F0=[&](I x){return C(I(al))+I(th)*W(x,c,k)-I(4)/I(5)*(I(1)/I(N0)*mono(x,5)+C(Log(I(N0))-I(1)))-C(Log(I(1)+I(w0)))+sc*(C(I(w0))-I(Cc)*Uf(x,I(cp),I(kp)))+q.rhs(neg,x,&ex);};
            if(steps){double u=q.r;for(int j=1;j<=61&&u<q.R;j++){double e=j<61?c0*(1+0.02*j):q.R;if(e<=u)continue;e=min(e,q.R);double gs=st[j-1];/* x/c0 >= 1+0.02(j-1) on [u,e] for j > 1 */if(j>1&&!(u/c0>=1+0.02*(j-1)-1e-9))ok=false;double g=j>1?st[j-1]:st[0];(void)gs;ok&=positive([&](I x){return F0(x)+C(sc*I(g));},u,e,"F");u=e;}}
            else{ok&=positive(F0,q.r,min(c0,q.R),"F")&&(c0>=q.R||positive([&](I x){T xi=I(1)/I(c0)*mono(x,1)-one();return F0(x)+(sc*I(g1))*(sq(xi)*inv(one()+I(g2)*xi));},c0,q.R,"F with gamma"));}
            nF++;minF=min(minF,cF.m0);}
          cov[key].push_back({Na,Nb});}
      }}
    if(ok)good++;else{all=false;printf("FAILED: %s lambda [%.6f,%.6f] N [%.6f,%.6f]\n",ty.c_str(),la,lb,Na,Nb);}fflush(stdout);}
  // coverage of (lambda, N)
  double last=1.0;bool cv=true;map<pair<double,double>,int> keys;for(auto&t:full)keys[t.first]=1;for(auto&t:cov)keys[t.first]=1;
  for(auto&t:keys){auto k=t.first;if(k.first>last){cv=false;printf("GAP in lambda at %.17g\n",last);}last=max(last,k.second);if(full.count(k))continue;auto v=cov[k];sort(v.begin(),v.end());double n=1.0;for(auto&w:v){if(w.first>n){cv=false;printf("GAP in N\n");}n=max(n,w.second);}if(!top.count(k)||n<top[k]){cv=false;printf("N not covered\n");}}
  if(!(fma(3.0,last,-7.0)>=0))cv=false;                                             // sign of 3 last - 7, exact
  printf("%ld of %ld entries proved (%d with F, %d with D1 > D_T, %d empty); smallest E F: %.2e; coverage of 1 <= lambda <= 7/3 (up to %.16f) and of N: %s; %ld intervals in x, %ld in a\n",good,tot,nF,nD,nE,minF,last,cv?"complete":"NOT COMPLETE",NB,NA);
  printf(all&&cv?"ALL PROVED\n":"NOT PROVED\n");}
