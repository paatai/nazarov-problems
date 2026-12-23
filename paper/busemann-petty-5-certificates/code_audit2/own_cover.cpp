// Curated by Paata Ivanisvili
// Paper audit 2: own proof of Proposition 5.2 (covering of all parameters (c,v,w)), written from the text of the paper only.
// Adaptive division of the region 1<=c<=((n+1)(n+2)/6)^(1/2), 1<=v<=((n+2)/3)^(1/2), 0<=w<=(n-1)/3 (Section 5.6); reasons for "empty": (E1), (E2) of Section 5.4.
// With x=1-s: I(1-st) = (1/n) sum_{k<n} x^k and V_sharp = sum_{k<n} (k+1)(k+2) x^k / ((n+1)(n+2) sum_{k<n} x^k)  (Bernstein expansion of (1-st)^(n-1)).
// Usage: own_cover < certs_nN.txt      Intervals: "to nearest", then widened.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <iostream>
#include <sstream>
#include <algorithm>
#include <set>
using namespace std;
static inline double dn(double x){return x-(fabs(x)*0x1p-52+0x1p-1060);}
static inline double up(double x){return x+(fabs(x)*0x1p-52+0x1p-1060);}
struct I{double a,b; I(double x=0):a(x),b(x){} I(double x,double y):a(x),b(y){}};
static I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
static I operator-(I x,I y){return I(dn(x.a-y.b),up(x.b-y.a));}
static I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,s=x.b*y.a,t=x.b*y.b;return I(dn(min(min(p,q),min(s,t))),up(max(max(p,q),max(s,t))));}
static I inv(I x){if(!(x.a>0||x.b<0)){fprintf(stderr,"division by zero\n");exit(3);}return I(dn(1/x.b),up(1/x.a));}
static I operator/(I x,I y){return x*inv(y);}
static I isqrt(I x){return I(max(0.,dn(sqrt(max(x.a,0.)))),up(sqrt(max(x.b,0.))));}
static I pw(I x,int k){I r(1);while(k--)r=r*x;return r;}
struct Ce{double c1,c2,r,R;}; static vector<Ce> L; static int n; static I W; static long cells,byE1,byE2,cov; static set<int> used; static double bigR;
static I Iofx(double x){I s(0),p(1);for(int k=0;k<n;k++){s=s+p;p=p*I(x);}return s/I(n);}
static double Vsharp(double Iu){ // upper bound of V_sharp(I) for all I<=Iu
  if(Iu>=1)return up(1./3); double lo=0,hi=1;for(int it=0;it<60;it++){double x=.5*(lo+hi);if(Iofx(x).a>=Iu)hi=x;else lo=x;} // I(hi)>=Iu is proved (I(1)=1)
  I s(0),t(0),p(1);for(int k=0;k<n;k++){s=s+p;t=t+p*I((double)(k+1)*(k+2));p=p*I(hi);} return (t/(s*I((double)(n+1)*(n+2)))).b;}
static double Vflat(double Il){ // lower bound of V_flat(I) for all I>=Il
  double a=((I(n)*I(Il)-I(1))/I(n-1)).a; a=min(1.,max(0.,a)); I A(a),o=I(1)-A,N(n),N1(n+1),N2(n+2); I J=A*A*A/I(3)+o*(A*A/N+I(2)*A*o/(N*N1)+I(2)*o*o/(N*N1*N2)); return (J/(A+o/N)).a;}
static bool rec(double c1,double c2,double v1,double v2,double w1,double w2,int dep){
  cells++; I In=W*I(v1)/(I(2)*I(c2)), Im=W*I(v2)/(I(2)*I(c1)); double Il=max(In.a,(I(1)/I(n)).a), Iu=min(Im.b,1.); 
  if(In.a>1||Im.b<(I(1)/I(n)).a){byE1++;return true;} if(v1>pw(I(c2),n).b){byE1++;return true;}
  I r0=isqrt((I(1)+I(w1))*I(v1)*I(v1)/(I(n+2)*I(Vsharp(Iu)))), R0=isqrt((I(1)+I(w2))*I(v2)*I(v2)/(I(n+2)*I(Vflat(Il)))); double r=r0.a,R=R0.b;
  if(r>1||R<c1){byE1++;return true;}
  for(size_t k=0;k<L.size();k++)if(L[k].c1<=c1&&L[k].c2>=c2&&L[k].r<=r&&L[k].R>=R){cov++;used.insert(k+1);bigR=max(bigR,R/r);return true;}
  { double lo=1e-3,hi=1; auto G=[&](double x){return pow(x,n)+(1-pow(x,n-1))/(pow(R,n-1)-pow(x,n-1))*(pow(R,n)-pow(x,n));}; if(R>1){for(int it=0;it<45;it++){double x=.5*(lo+hi);if(G(x)>v2)lo=x;else hi=x;} double xi=lo; if(xi<R){
      I x(xi),Q(R),d1=pw(Q,n-1)-pw(x,n-1),dN=pw(Q,n)-pw(x,n),d2=pw(Q,n+2)-pw(x,n+2),k=I(1)/I(n-1); I C=(d2-I(n+2)*pw(x,3)*k*d1)/(dN-I(n)*x*k*d1); I B=(I(n+2)*pw(x,3)-I(n)*x*C)*k; I A=pw(x,n+2)-B*pw(x,n-1)-C*pw(x,n);
      if(C.a>0&&((I(1)+I(w1))*pw(I(v1),3)).a>(A+B+C*I(v2)).b){byE2++;return true;} } } }
  if(dep>46){printf("open cell c [%.17g,%.17g] v [%.9g,%.9g] w [%.9g,%.9g]: r0 %.9g R0 %.9g\n",c1,c2,v1,v2,w1,w2,r,R);return false;}
  double dv=(v2-v1)*2,dw=(w2-w1); if(dv>=dw){double m=.5*(v1+v2);return rec(c1,c2,v1,m,w1,w2,dep+1)&&rec(c1,c2,m,v2,w1,w2,dep+1);} double m=.5*(w1+w2);return rec(c1,c2,v1,v2,w1,m,dep+1)&&rec(c1,c2,v1,v2,m,w2,dep+1);}
int main(){ string all,line;while(getline(cin,line)){if(!line.empty()&&line[0]=='#')continue;all+=line+"\n";} stringstream ss(all); auto num=[&](){string s;ss>>s;return strtod(s.c_str(),nullptr);}; int f,e,a,b,m;
  while(ss>>n>>f>>e>>a>>b>>m){Ce c;c.c1=num();c.c2=num();c.r=num();c.R=num();for(int i=0;i<4+32+8+6+3*a+2*b+3*m;i++)num();L.push_back(c);}
  W=n%2?I(2):I(0x1.921fb54442d18p+0,0x1.921fb54442d19p+0); for(int k=n%2?3:4;k<=n;k+=2)W=W*I(k-1)/I(k); // kappa_n/kappa_{n-1}; pi/2 lies between the two printed neighbours
  vector<double> cb={1.}; double ce=isqrt(I((double)(n+1)*(n+2))/I(6)).b,cm=1; for(auto&c:L){cb.push_back(c.c1);cb.push_back(c.c2);cm=max(cm,c.c2);} for(double x=cm;x<ce;){x=min(ce,x+.04);cb.push_back(x);} sort(cb.begin(),cb.end());cb.erase(unique(cb.begin(),cb.end()),cb.end());
  double ve=isqrt(I(n+2)/I(3)).b,we=up((n-1)/3.); bool ok=true; for(size_t i=0;i+1<cb.size()&&ok;i++)ok=rec(cb[i],cb[i+1],1,ve,0,we,0);
  printf("n = %d: %zu sets of multipliers, c from 1 to %.4f in %zu intervals, cells %ld, empty by (E1) %ld, by (E2) %ld, covered %ld, sets used %zu, last c2 %.4f: %s\n",n,L.size(),ce,cb.size()-1,cells,byE1,byE2,cov,used.size(),cm,ok?"ALL COVERED":"NOT COVERED"); return ok?0:1;}
