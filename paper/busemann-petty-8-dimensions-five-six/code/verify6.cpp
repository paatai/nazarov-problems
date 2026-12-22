// Curated by Paata Ivanisvili
// Verification of the computation for n = 6, lambda >= 1.003: Section 7 of the paper "The eighth Busemann-Petty problem in dimensions five and six".  Input: the output of convert6.py.
// Interval arithmetic: IEEE double operations, every result is moved outward by |x| 2^-52 + 1e-300 (at least one unit in the last place); log, sin, cos, acos of the C library are widened by 8 units.
// A certificate (m_1, eta) for a function f gives  E f(rho) <= m_0 := sup over [r_0,R_0] of f - m_1 y - sum eta_j H_j;  this supremum is bounded from above by bisection with Taylor forms of second order.
// All other quantities (tables chi_*, gamma, P, g, A_p + l_p s, the caps, N_1, b, b', S, mu_j, T, D_1, alpha_0, F) are computed here; only the free parameters and the multipliers are read.
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <iostream>
#include <algorithm>
#include <map>
#include <array>
#include <cstdlib>
using namespace std;
typedef vector<double> V;
static inline double up(double x){return x+(fabs(x)*0x1p-52+1e-300);}
static inline double dn(double x){return x-(fabs(x)*0x1p-52+1e-300);}
[[noreturn]] static void die(const char*s){printf("ERROR: %s\n",s);exit(1);}
struct I{double a,b;I(double x=0):a(x),b(x){}I(double x,double y):a(x),b(y){}};
static inline I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
static inline I operator-(I x){return I(-x.b,-x.a);}
static inline I operator-(I x,I y){return I(dn(x.a-y.b),up(x.b-y.a));}
static inline I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline I operator/(I x,I y){if(y.a<=0&&y.b>=0)die("division by 0");double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline I sq(I x){if(x.a>=0)return I(max(0.0,dn(x.a*x.a)),up(x.b*x.b));if(x.b<=0)return I(max(0.0,dn(x.b*x.b)),up(x.a*x.a));double m=max(-x.a,x.b);return I(0,up(m*m));}
static inline I Sqrt(I x){if(x.a<0)die("sqrt");return I(max(0.0,dn(sqrt(x.a))),up(sqrt(x.b)));}
static double wid(double x,int s){for(int i=0;i<8;i++)x=s>0?up(x):dn(x);return x;}
static I Log(I x){if(x.a<=0)die("log");return I(wid(log(x.a),-1)-1e-300,wid(log(x.b),1));}
static inline I ipow(I x,int p){I r(1),b=x;while(p){if(p&1)r=r*b;p>>=1;if(p)b=sq(b);}return r;}                                 // x >= 0
static I root(I x,int k){double lo=pow(x.a,1.0/k),hi=pow(x.b,1.0/k);for(int i=0;i<4;i++){lo=wid(lo,-1);hi=wid(hi,1);}if(!(ipow(I(lo),k).b<=x.a&&ipow(I(hi),k).a>=x.b))die("root");return I(lo,hi);}
static const I PI(3.141592653589793,3.1415926535897936);
// ---- Taylor triples: value, first derivative, half of the second derivative
struct T{I v,d,s;};
static inline T C(I c){return T{c,I(0),I(0)};}
static inline T operator+(T x,T y){return T{x.v+y.v,x.d+y.d,x.s+y.s};}
static inline T operator-(T x,T y){return T{x.v-y.v,x.d-y.d,x.s-y.s};}
static inline T operator*(I c,T x){return T{c*x.v,c*x.d,c*x.s};}
static inline T operator*(T x,T y){return T{x.v*y.v,x.v*y.d+x.d*y.v,x.v*y.s+x.d*y.d+x.s*y.v};}
static inline T sq(T x){return T{sq(x.v),I(2)*x.v*x.d,I(2)*x.v*x.s+sq(x.d)};}
static const int n=6,m=5,NH=18;static long NB=0,NA=0;
static const int PC[8]={1,3,4,6,8,12,20,40},PJ[6]={1,3,4,6,8,12};
typedef map<int,I> Po;                                                                                                               // polynomial with interval coefficients
static void add(Po&p,int k,I c){auto it=p.find(k);if(it==p.end())p[k]=c;else it->second=it->second+c;}
static void add(Po&p,const Po&q,I s){for(auto&t:q)add(p,t.first,s*t.second);}
struct Pl{vector<pair<int,I>> c;Pl(){}Pl(const Po&p){for(auto&t:p)c.push_back(t);}
  T operator()(I x)const{T s=C(I(0));for(auto&t:c){int k=t.first;if(k==0){s.v=s.v+t.second;continue;}if(k==1){s.v=s.v+t.second*x;s.d=s.d+t.second;continue;}I p2=ipow(x,k-2),p1=p2*x;s.v=s.v+t.second*(p1*x);s.d=s.d+(I(k)*t.second)*p1;s.s=s.s+(I(k*(k-1)/2)*t.second)*p2;}return s;}};
// ---- upper bound of the supremum of f + const over pieces
struct Pc{double a,b,c;};
template<class Fn> static double sup(const Fn&f,vector<Pc> st,double tol,long&cnt,double goal=INFINITY,bool dep=false){                         // dep: the majorant f(.,X) used on a box X depends on X
  double best=-INFINITY,res=-INFINITY;vector<Pc> nx;vector<double> hi;
  while(!st.empty()){hi.assign(st.size(),0);for(size_t i=0;i<st.size();i++){auto&w=st[i];cnt++;double c=0.5*(w.a+w.b);I X(w.a,w.b),dx=X-I(c);T s=f(X,X),t=f(I(c),X);double h=min(s.v.b,min((t.v+s.d*dx).b,(t.v+t.d*dx+s.s*sq(dx)).b));hi[i]=up(h+w.c);best=max(best,(dep?f(I(c),I(c)).v.a:t.v.a)+w.c);}
    nx.clear();if(goal<INFINITY&&best>=goal)return INFINITY;double lim=goal<INFINITY?goal:best+tol;
    for(size_t i=0;i<st.size();i++){auto&w=st[i];if(hi[i]<lim||w.b-w.a<1e-12){res=max(res,hi[i]);continue;}double c=0.5*(w.a+w.b);nx.push_back({w.a,c,w.c});nx.push_back({c,w.b,w.c});}
    st.swap(nx);if(st.size()>4000000)die("too many boxes");}
  return res;}
// ---- constants
static I ghalf(int k){I r=(k&1)?Sqrt(PI):I(1);for(int j=(k&1)?1:2;j<k;j+=2)r=r*I(j)/I(2);return r;}                                 // Gamma(k/2)
static I kap(int k){I r=ipow(PI,k/2);if(k&1)r=r*Sqrt(PI);return r/ghalf(k+2);}
static I hp(I x,int p){I r=ipow(x,p/2);return (p&1)?r*Sqrt(x):r;}                                                                     // x^{p/2}
static I ep(int p){return ghalf(p+1)*ghalf(n)/(ghalf(1)*ghalf(n+p));}
static I CP[8],PHB,MN,YN;static const I NU2=I(1)/I(25),NU4=I(9)/I(1225);                                                          // (1/5)^2, (3/35)^2
static void constants(){PHB=kap(n-1)/kap(n)/Sqrt(I(n+2));MN=I(n)/Sqrt(I(2*(n+1)*(n+2)))/PHB;YN=I(1)/Sqrt(I(12))/PHB;for(int k=0;k<8;k++){int p=PC[k];I f(1);for(int i=1;i<=n;i++)f=f*I(i)/I(p+i);CP[k]=I(n+p)/(I(n)*ep(p))*f*hp(I(n+1)/I(2),p);}}
// ---- Lemma 3.1(e): a s >= FI[i] implies h/q >= CH[i]
static V FI,CH;static double R3;
static I Ij(int j,I t){I s(0),p(1),b(1);for(int i=0;i<=m;i++){s=s+b*p/I(i+j+1);p=p*t;b=-(b*I(m-i)/I(i+1));}return s;}
static void trap(){R3=dn(dn(sqrt(3.0)));int K=20000;double mx=0,cm=R3;for(int i=0;i<=K;i++){I t=i==K?I(1):I(i)/I(K),a=Ij(0,t),b=Ij(2,t),f=Sqrt(b/a)/(I(2)*a)/PHB,c=Sqrt(a/b);mx=max(mx,f.b);cm=max(cm,c.a);FI.push_back(mx);CH.push_back(cm);}}
static double chi(double y){int i=int(upper_bound(FI.begin(),FI.end(),y)-FI.begin())-1;return i>=0?CH[i]:R3;}
// ---- Lemma 3.2(b), constants A_p + l_p s: enclosures of Phi/phi_n and C_p on intervals for beta (I_p^beta increases with beta)
static const int NBX=16000;static vector<I> PHX,CX[6];
static I Jp(int p,double b){I be(b),c=I(1)-be,s=b==0?I(0):ipow(be,p+1)/I(p+1),t(0),bin(1);for(int j=0;j<=p;j++){I f(1);for(int i=1;i<=m;i++)f=f*I(i)/I(j+i);f=f/I(j+n);I u=bin*f*ipow(c,j);if(p-j>0)u=b==0?I(0):u*ipow(be,p-j);t=t+u;bin=bin*I(p-j)/I(j+1);}return s+c*t;}
static void joint(){map<int,vector<I>> A;for(int p:{0,1,2,3,4,6,8,12})for(int i=0;i<=NBX;i++)A[p].push_back(Jp(p,double(i)/NBX));auto bx=[&](int p,int i){return I(A[p][i].a,A[p][i+1].b);};
  for(int i=0;i<NBX;i++){I i0=bx(0,i),i2=bx(2,i),q=Sqrt(i2/i0);PHX.push_back(q/(I(2)*i0)/PHB);for(int k=0;k<6;k++){int p=PJ[k];CX[k].push_back(bx(p,i)/i0/ipow(q,p)/(ep(p)*I(n)/I(n+p)*hp(I(n+2),p)));}}}
static double jc(int k,double s){static map<pair<int,double>,double> mem;auto it=mem.find({k,s});if(it!=mem.end())return it->second;static const double L[6]={3,3,6,16,40,180};int p=PJ[k];double best=1e9;                       // p > 2: upper bound of E rho^{n+p}/(lambda^{p/2} N); p = 1: minus the lower bound
  auto val=[&](double l){double A=-1e9;for(int i=0;i<NBX;i++)A=max(A,p>2?(CX[k][i]-I(l)*PHX[i]).b:-(CX[k][i]+I(l)*PHX[i]).a);return (I(A)+I(l)*I(s)).b;};
  double lo=0,hi=L[k];for(int t=0;t<34;t++){double u=lo+(hi-lo)/3,v=hi-(hi-lo)/3,a=val(u),b=val(v);best=min(best,min(a,b));if(a<b)hi=v;else lo=u;}return mem[{k,s}]=best;}
// ---- caps of S^5: measure (12 b - 8 sin 2b + sin 4b)/(12 pi)
static I Sin(double x){double s=sin(x);return I(wid(s,-1)-1e-17,wid(s,1)+1e-17);}
static I cap(double b){I B(b);return (I(12)*B-I(8)*Sin(2*b)+Sin(4*b))/(I(12)*PI);}
static double levy(double mu,double th){double lo=0,hi=3.1415;for(int i=0;i<60;i++){double c=0.5*(lo+hi);if(cap(c).b<=mu)lo=c;else hi=c;}double r=dn(lo+th);return r>=3.1415?cap(3.1415).a:max(0.0,cap(r).a);}                     // lower bound of Lambda(mu, th)
// ---- input
static double rd(){double x;if(!(cin>>x))die("input");return x;}
struct Cert{double m1;V e;};struct Wt{int i,j;double w;};
static Cert rc(){Cert c;c.m1=rd();int k=int(rd());while(k--)c.e.push_back(rd());if(c.e.size()!=NH)die("length");for(double e:c.e)if(!(e>=0))die("negative multiplier");return c;}
static vector<Wt> rw(){int k=int(rd());vector<Wt> w(k);for(auto&t:w){t.i=int(rd());t.j=int(rd());t.w=rd();if(!(t.w>=0)||t.i<0||t.i>=60)die("weight");}return w;}
static Po YY(){Po p;p[m]=I(1);p[0]=I(-1);return p;}
struct Cap{double c,F;bool w;Pl g;};                                                                                                 // c L(g), g = (omega or 0) + polynomial; L(z) = z^2 for |z| <= F, 2F|z| - F^2 beyond
struct Cell{double la,lb,Na,Nb,r,R,sa,sb,r1,smax,smin,kh;Po H[NH];I w1c,sr;
  Cell(double la_,double lb_,double Na_,double Nb_,double rr):la(la_),lb(lb_),Na(Na_){I La(la),Lb(lb);Nb=min(Nb_,Sqrt(Lb).b);if(!(la>=1&&lb>la&&Na>0&&Nb>=Na))die("cell");
    r=Sqrt(I(3)*La/I(n+2)).a;R=Sqrt(I(n+1)*Lb/I(2)).b;sa=root(I(Na),n).a;sb=root(I(Nb),n).b;r1=max(rr*sa,r);smax=(Sqrt(Lb)/I(Na)).b;smin=max(1.0,(Sqrt(La)/I(Nb)).a);kh=(Sqrt(La/I(n+2))/I(sb)).a;
    I q=I(1)/sq(I(R));H[0][n+2]=q;H[0][n]=-(q*Lb);H[1][n]=q*La;H[1][n+2]=-q;H[2][n]=I(1);H[2][0]=-I(Nb);H[3][0]=I(Na);H[3][n]=I(-1);
    for(int j=4;j<NH;j++){int p=j<12?PC[j-4]:PJ[j-12];I c=j<12?CP[j-4]:p>2?I(jc(j-12,smax)):-I(jc(j-12,smax));I s=I(1)/ipow(I(R),p);if(p>2){H[j][n+p]=s;H[j][n]=-(s*c*hp(Lb,p));}else{H[j][n]=s*c*hp(La,p);H[j][n+p]=-s;}}
    sr=Sqrt(I(r1));w1c=I(0);w1c=om0(1.0);}
  I om0(double x)const{I X(x),r(r1),b=Sqrt(X+r),a=Sqrt(X);return sr*(a*b*(X*I(0.5)-r*I(0.75))+sq(r)*I(0.75)*Log((a+b)/sr))-w1c;}                      // omega(x) = int_1^x (r1 t^3/(r1+t))^{1/2} dt
  I d1(double x)const{I X(x);return Sqrt(I(r1)*ipow(X,3)/(I(r1)+X));}
  T om(I x)const{I lo=om0(x.a),hi=x.a==x.b?lo:om0(x.b),dl=d1(x.a),dh=x.a==x.b?dl:d1(x.b),d(dl.a,dh.b);return T{I(lo.a,hi.b),d,d*(I(2)*x+I(3)*I(r1))/(I(4)*x*(x+I(r1)))};}
  Po comb(const Cert&c)const{Po p;add(p,YY(),I(c.m1));for(int j=0;j<NH;j++)if(c.e[j]>0)add(p,H[j],I(c.e[j]));return p;}
};
static T capL(T g,double F){I z=g.v;double lo=z.a>0?z.a:z.b<0?-z.b:0,hi=max(-z.a,z.b);auto L=[&](double t){return t<=F?sq(I(t)):I(2)*I(F)*I(t)-sq(I(F));};I cl(max(-F,min(F,z.a)),max(-F,min(F,z.b)));I ind=hi<F?I(1):lo>F?I(0):I(0,1);return T{I(L(lo).a,L(hi).b),I(2)*cl*g.d,ind*sq(g.d)+I(2)*cl*g.s};}
struct Fun{const Cell*q;Pl P;bool w=false;I lin,sqc;vector<Cap> caps;                                                                   // P + lin omega + sqc omega^2 + sum c L(g)
  T operator()(I x,I)const{T s=P(x);T o=C(I(0));bool have=false;auto om=[&](){if(!have){o=q->om(x);have=true;}return o;};if(w){T z=om();s=s+lin*z+sqc*sq(z);}for(auto&c:caps){T g=c.g(x);if(c.w)g=g+om();s=s+I(c.c)*capL(g,c.F);}return s;}};
static vector<Pc> pieces(double a,double b,int k){vector<Pc> p;for(int i=0;i<k;i++)p.push_back({i?a+(b-a)*i/k:a,i<k-1?a+(b-a)*(i+1)/k:b,0});return p;}
static double bound(const Cell&q,const Cert&c,const Po&f,double tol,const vector<Pc>*pc=0,bool w=false,I lin=I(0),I sqc=I(0),vector<Cap> caps={},double goal=INFINITY){
  Fun F;F.q=&q;Po p=f;add(p,q.comb(c),I(-1));F.P=Pl(p);F.w=w;F.lin=lin;F.sqc=sqc;F.caps=caps;return sup(F,pc?*pc:pieces(q.r,q.R,64),tol,NB,goal);}
#ifndef PART_OF_REGION
int main(){
  constants();trap();joint();printf("n = 6: phi_n = %.9f, M_6 = %.9f, Y_6 = %.9f; c_p:",PHB.a,MN.b,YN.a);for(int k=0;k<8;k++)printf(" %.6g",CP[k].b);printf("; chi_* up to %.6f, phi/phi_n up to %.6f; constants of Lemma 3.2(b) at s = 1: ",CH.back(),FI.back());for(int k=0;k<6;k++)printf(" %.5f",PJ[k]>2?jc(k,1.0):-jc(k,1.0));printf("\n");
  string tag,ty;long tot=0,good=0,nE=0,nD=0,nF=0,nBr=0;double minF=9,minD=9;typedef pair<double,double> K2;map<K2,vector<K2>> cov;map<K2,K2> rng;map<K2,bool> full;
  while(cin>>tag){cin>>ty;int num=int(rd());double la=rd(),lb=rd(),Na=rd(),Nb=rd(),rr=rd();Cell q(la,lb,Na,Nb,rr);K2 key(la,lb);bool ok=true;tot++;Po xn;xn[n]=I(1);Po mxn;mxn[n]=I(-1);Po zero;
    if(ty=="range"){Cert c1=rc(),c0=rc();double N1=min(bound(q,c1,xn,1e-9),q.Nb),N0=max(1.0,-bound(q,c0,mxn,1e-9));if(Na!=1.0||Nb<q.Nb)ok=false;if(ok)rng[key]={N0,N1};good+=ok;continue;}
    if(ty=="empty"){Cert c=rc();ok=bound(q,c,zero,0,0,false,I(0),I(0),{},0.0)<0;if(ok){if(Na==1.0&&Nb>=q.Nb)full[key]=true;cov[key].push_back({Na,Nb});good++;}nE++;printf("%d empty lambda [%.6f,%.6f] N [%.6f,%.6f]: %s\n",num,la,lb,Na,q.Nb,ok?"ok":"NO");continue;}
    double dl=rd(),be=rd(),Cc=rd(),c=rd(),k=rd(),c2=rd(),k2=rd();if(!(dl>=0&&Cc>=0))die("majorant");Cert cN=rc(),cb=rc(),cbp=rc();vector<Cert> cS[2];for(int i=0;i<2;i++){int z=int(rd());while(z--)cS[i].push_back(rc());}
    int nl=int(rd());bool broad=nl>=0;map<int,pair<double,Cert>> lev;for(int i=0;i<nl;i++){int j=int(rd());double X=rd();lev[j]={X,rc()};}Cert cT=rc();vector<Wt> wT=rw();Cert cD=rc();string s;cin>>s;double th=0,w0=0,N0=0;Cert cF;vector<Wt> wF;bool hasF=s=="F";if(hasF){th=rd();w0=rd();N0=rd();cF=rc();wF=rw();}
    double N1=min(bound(q,cN,xn,1e-9),q.Nb);
    // ---- tables: gamma_j and P for the inequality (H), that is (5.7), a = v in [alo, ahi]
    double alo=(YN/I(q.smax)).a,ahi=min(MN.b,(MN*I(N1)/Sqrt(I(la))).b);Po M;M[0]=I(dl)-I(be)+I(Cc);M[1]=I(be)-I(2)*I(Cc);M[2]=I(Cc);
    auto Hh=[&](double a){return dn(q.kh*chi(dn(a*q.smin)));};V gam(61);
    for(int j=0;j<=60;j++){double yj=j?1+0.02*j:0;auto f=[&](I x,I X){double z=max(Hh(X.a),yj);Po p;for(auto&t:M)p[t.first]=-t.second;I Z(z);if(dn(X.a*z)>=1){add(p,n+1,I(1)-Z);add(p,0,(I(1)-I(1)/ipow(Z,n))/I(n));}                      // Gamma(a,z) for a z >= 1
        else{/* Gamma(a,z) <= Gamma(a,0) = G(a) */add(p,n+1,I(1));add(p,n,-(I(n+1)/I(n)));add(p,0,I(1)/I(n));}return Pl(p)(x);};
      double u=sup(f,pieces(alo,ahi,48),1e-9,NA,INFINITY,true);if(j==0&&!(u<=0)){ok=false;printf("  M is not a majorant: %g\n",u);}gam[j]=max(j?gam[j-1]:0.0,-u);}
    int NP=3000;double x0=(I(q.r)/I(q.sb)).a;V xs(NP+1),P(NP);for(int i=0;i<=NP;i++)xs[i]=i<NP?x0+(1-x0)*i/NP:1.0;
    for(int i=0;i<NP;i++){double x1=xs[i],x2=xs[i+1];double lim=up(x2/q.kh);double am=ahi;if(lim<R3)am=-1;else{int t=int(upper_bound(CH.begin(),CH.end(),lim)-CH.begin());if(t<(int)CH.size())am=min(ahi,up(FI[t]/q.smin));}                 // H^(a) <= x2 implies a <= am
      double p=1.0;if(am>alo){Po z=M;add(z,0,-(I(gam[0])+(I(1)-I(1)/ipow(I(x2),n))/I(n)));Pl zz(z);auto f=[&](I a,I){I i7=I(1)/ipow(a,n+1);T h{i7,-(I(n+1)*i7/a),I((n+1)*(n+2)/2)*i7/sq(a)};T v=zz(a)*h;return T{-v.v,-v.d,-v.s};};p=dn(-sup(f,pieces(alo,am,8),1e-8,NA)-up(1-x1));}
      else if(am>=0)p=0;P[i]=max(0.0,i?min(P[i-1],p):p);if(P[i]>50)die("P too large");}
    // ---- energy: b, b', S_omega, S_y
    double b=bound(q,cb,zero,1e-10,0,true,I(-1)),bp=max(0.0,-bound(q,cbp,zero,1e-10,0,true,I(1)));Po gw,gy;gw[n+2]=-I(c);gw[0]=I(c)-I(k);gy[m]=I(1);gy[n+2]=-I(c2);gy[0]=I(c2)-I(k2)-I(1);double FS[2];
    for(int i=0;i<2;i++){double S=0;if(cS[i].empty())die("no S");for(size_t t=0;t<cS[i].size();t++){Cap cp{1.0,t?up(Sqrt(I(20)).b*S):1e150,i==0,Pl(i?gy:gw)};double v=sqrt(max(bound(q,cS[i][t],zero,1e-11,0,false,I(0),I(0),{cp}),1e-14));v=up(up(v));S=t?min(S,v):v;}FS[i]=up(Sqrt(I(20)).b*S);}
    // ---- steps
    V Bj(61);for(int j=1;j<=60;j++)Bj[j]=up(q.sb*up(1+0.02*j));V brk={q.r,q.R};for(int j=1;j<=60;j++)if(Bj[j]>q.r&&Bj[j]<q.R)brk.push_back(Bj[j]);for(auto&t:lev){double X=t.second.first;if(X>q.r&&X<q.R)brk.push_back(X);}
    map<int,double> mu;for(auto&t:lev){double X=t.second.first;vector<Pc> pc;if(!(X>q.r&&X<q.R))die("level");for(auto&w:pieces(q.r,X,32))pc.push_back(w);for(auto&w:pieces(X,q.R,32))pc.push_back({w.a,w.b,1.0});mu[t.first]=min(1.0,max(1e-12,bound(q,t.second.second,zero,1e-9,&pc)));}
    // lower bound of E gamma(h/s_0) as a step function of rho: jumps (position, height) and the constant
    auto steps=[&](const vector<Wt>&w,double sc,double&c0){vector<pair<double,double>> J;V tt(60,0.0);for(auto&t:w){tt[t.i]=up(tt[t.i]+t.w);double y=Bj[t.i+1];if(t.j<0)J.push_back({y,t.w});else{if(!lev.count(t.j))die("level missing");double X=lev[t.j].first;if(!(X>y))die("X_j <= s_b y_i");double cq=up(y/X),a=acos(cq);a=cq<1?max(0.0,wid(a,-1)-1e-15):0;J.push_back({X,dn(dn(t.w*levy(mu[t.j],a))/mu[t.j])});}}
      double cum=0;c0=gam[0];for(int i=0;i<60;i++){cum=up(cum+up(tt[i]/sc));c0=min(c0,dn(gam[i+1]-cum));}return J;};                               // gamma >= c0 + sum_i (sum_j w_ij/sc) 1{x >= y_i}
    auto gl=[&](const vector<pair<double,double>>&J,double x){double s=0;for(auto&t:J)if(x>=t.first)s=dn(s+t.second);return s;};
    auto gplain=[&](double x){double g=gam[0];for(int j=1;j<=60;j++)if(x>=Bj[j])g=gam[j];return g;};
    sort(brk.begin(),brk.end());brk.erase(unique(brk.begin(),brk.end()),brk.end());vector<Pc> pT;double c0T=0;vector<pair<double,double>> JT;if(broad)JT=steps(wT,1.0,c0T);for(size_t i=0;i+1<brk.size();i++)for(auto&w:pieces(brk[i],brk[i+1],4))pT.push_back({w.a,w.b,broad?-dn(c0T+gl(JT,brk[i])):-gplain(brk[i])});
    I th4=NU2-NU4;Po y2;add(y2,2*m,I(1));add(y2,m,I(-2));add(y2,0,I(1));Po fT;add(fT,y2,I(Cc)*NU4);add(fT,0,I(dl));double Tt=bound(q,cT,fT,1e-10,&pT,false,I(0),I(0),{Cap{(I(Cc)*th4).b,FS[1],false,Pl(gy)}});
    // ---- Lemma 4.1: lower bounds of x^{n-1} g(x) on a grid
    V nd=brk;int KX=int((q.R-q.r)/1.0e-4)+1;for(int i=1;i<KX;i++)nd.push_back(q.r+(q.R-q.r)*i/KX);sort(nd.begin(),nd.end());nd.erase(unique(nd.begin(),nd.end()),nd.end());int LS=1600;V S(LS+1);double sm=up(up(q.R/q.r));for(int l=0;l<=LS;l++){double t=double(l)/LS;S[l]=l<LS?1+t*sqrt(t)*(sm-1):sm;}
    V zg(nd.size()-1);double dx=(1-x0)/NP;for(size_t i=0;i+1<nd.size();i++){double u=nd[i],v=nd[i+1],kk=up((I(q.r1)/(I(q.r1)+I(u))).b),sl=up(v/q.r),vs=up(v/q.sa),g=9,c1=0;for(int l=0;l<LS&&S[l]<=sl;l++){double s1=S[l],s2=S[l+1],cc=(s2-1)-kk*(s2*s2-1);double z=up(vs/s1),pz=0;if(z<=1){int t=int((z-x0)/dx);t=max(0,min(NP-1,t));while(t<NP-1&&xs[t+1]<z)t++;pz=P[t];}
        double val=min(c1,cc)+s1*pz;if(val<g)g=val;c1=cc;}g-=1e-12;/* rounding: a few operations with terms below 200 */zg[i]=g>=0?(I(g)*ipow(I(u),m)).a:(I(g)*ipow(I(v),m)).a;}
    // ---- D_1, D_T, F
    double bs=up(b+bp);I L4(4*(n+2)),bb=I(b)*I(bp);vector<Pc> pD;for(size_t i=0;i+1<nd.size();i++)pD.push_back({nd[i],nd[i+1],-zg[i]});Po fD;fD[0]=-(L4*I(dn((bb).a)));/* b b' >= lower bound */double D1=max(0.0,-bound(q,cD,fD,1e-8,&pD,true,-(L4*(I(b)+I(bp))),-L4,{Cap{2.0*n+8,FS[0],true,Pl(gw)}}));(void)bs;
    if(!(Tt>-0.5))die("T");I L=I(m)/I(n)*Log(I(N1))+Log(I(1)+I(Tt)),l1=Log(I(1)+I(D1));double DT=up(up(exp(L.b))*(1+1e-14)-1);
    if(l1.a>L.b){nD++;minD=min(minD,l1.a-L.b);if(broad)nBr++;}
    else if(!hasF){ok=false;printf("  D1 = %.8f <= D_T = %.8f and no certificate F\n",D1,DT);}
    else{if(!(th>0&&w0>-0.5&&N0>0))die("parameters");I al=l1-I(th)*I(D1),a2=Log(I(1)+I(DT))-I(th)*I(DT);double a0=min(al.a,a2.a);I sc=I(1)/(I(1)+I(w0));double c0F=0;vector<pair<double,double>> JF;if(broad)JF=steps(wF,sc.a,c0F);
      Po f;add(f,n,I(m)/(I(n)*I(N0)));add(f,y2,sc*I(Cc)*NU4);add(f,0,-I(a0)-I(th)*L4*bb+I(m)/I(n)*(Log(I(N0))-I(1))+Log(I(1)+I(w0))-sc*I(w0)+sc*I(dl));vector<Pc> pF;size_t t=0;for(size_t i=0;i+1<nd.size();i++){while(t+1<brk.size()&&brk[t+1]<=nd[i])t++;double g=broad?dn((sc*I(c0F)).a+gl(JF,brk[t])):(sc*I(gplain(brk[t]))).a;pF.push_back({nd[i],nd[i+1],-dn((I(th)*I(zg[i])).a+g)});}
      double z=bound(q,cF,f,1e-7,&pF,true,-(I(th)*L4*(I(b)+I(bp))),-(I(th)*L4),{Cap{(I(th)*I(2*n+8)).b,FS[0],true,Pl(gw)},Cap{(sc*I(Cc)*th4).b,FS[1],false,Pl(gy)}});if(!(z<0))ok=false;else{nF++;minF=min(minF,-z);if(broad)nBr++;}
      printf("%d F%s lambda [%.6f,%.6f] N [%.6f,%.6f]: N1 %.7f b %.6f b' %.6f S %.6f %.6f T %.7f D1 %.7f DT %.7f E F >= %.7f %s\n",num,broad?"b":"",la,lb,Na,q.Nb,N1,b,bp,FS[0]/sqrt(20.),FS[1]/sqrt(20.),Tt,D1,DT,-z,ok?"ok":"NO");}
    if(!hasF||l1.a>L.b)printf("%d D1%s lambda [%.6f,%.6f] N [%.6f,%.6f]: N1 %.7f b %.6f b' %.6f S %.6f %.6f T %.7f D1 %.7f > DT %.7f %s\n",num,broad?"b":"",la,lb,Na,q.Nb,N1,b,bp,FS[0]/sqrt(20.),FS[1]/sqrt(20.),Tt,D1,DT,ok?"ok":"NO");
    if(ok){good++;cov[key].push_back({Na,Nb});}else printf("FAILED: entry %d\n",num);fflush(stdout);}
  // ---- covering
  map<K2,int> ks;for(auto&t:rng)ks[t.first]=1;for(auto&t:full)ks[t.first]=1;bool cv=!ks.empty();double first=ks.empty()?9:ks.begin()->first.first,last=first;
  for(auto&t:ks){auto k=t.first;if(k.first>last){cv=false;printf("GAP in lambda after %.17g\n",last);}last=max(last,k.second);if(full.count(k))continue;auto v=cov[k];sort(v.begin(),v.end());double x=rng[k].first;if(v.empty()||v[0].first>x){cv=false;printf("GAP in N at the lower end, lambda %.9g\n",k.first);}else x=v[0].first;for(auto&w:v)if(w.first<=x)x=max(x,w.second);if(x<rng[k].second){cv=false;printf("GAP in N: lambda [%.9g,%.9g], N = %.17g < %.17g\n",k.first,k.second,x,rng[k].second);}}
  printf("%ld of %ld records proved: %ld cells with D_1 > D_T (smallest difference of the logarithms %.2e), %ld with E F > 0 (smallest bound %.2e), %ld empty; %ld of them with the broad effect; lambda from %.17g to %.17g, N covered: %s; %ld boxes in x, %ld in a\n",good,tot,nD,minD,nF,minF,nE,nBr,first,last,cv?"yes":"NO",NB,NA);
  printf(good==tot&&cv?"ALL PROVED\n":"NOT PROVED\n");}
#endif
