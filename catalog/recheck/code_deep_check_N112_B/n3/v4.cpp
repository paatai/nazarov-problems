// Curated by Paata Ivanisvili
// F4: functions of x, of y and Z=c*y-1; quadratic in c, three Bernstein points in c.
// Rigorous verification of the certificates for n=3 (interval arithmetic in double precision, rounding mode upward, intervals stored as (-lo,hi)).
// See notes_n3.md for the inequalities.  usage: v4 certs.txt [v]
// compile: g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o v4 v4.cpp
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <string>
#include <vector>
#include <fstream>
#include <sstream>
#include <map>
#include <algorithm>
#include <array>
#include <emmintrin.h>
using namespace std;
struct alignas(16) I{union{__m128d v;struct{double n,h;};}; I(double a=0):v(_mm_set_pd(a,-a)){} I(double lo,double hi):v(_mm_set_pd(hi,-lo)){} explicit I(__m128d w):v(w){} double lo()const{return -n;} double hi()const{return h;} double mid()const{return .5*(h-n);}};
static inline double mx(double a,double b){return a>b?a:b;}
static inline I mk(double n,double h){return I(_mm_set_pd(h,n));}
#define SW(w) _mm_shuffle_pd(w,w,1)
static inline I operator+(I a,I b){return I(_mm_add_pd(a.v,b.v));} static inline I operator-(I a,I b){return I(_mm_add_pd(a.v,SW(b.v)));} static inline I operator-(I a){return I(SW(a.v));}
// product with (-lo,hi)-pairs: the maximum of the four rounded-up products in each half
static inline I operator*(I a,I b){const __m128d sg=_mm_set1_pd(-0.0);__m128d an=_mm_unpacklo_pd(a.v,a.v),ah=_mm_unpackhi_pd(a.v,a.v),bn=_mm_unpacklo_pd(b.v,b.v),bh=_mm_unpackhi_pd(b.v,b.v);
  __m128d p1=_mm_mul_pd(a.v,bh),p2=_mm_mul_pd(SW(a.v),bn),p3=_mm_mul_pd(_mm_xor_pd(an,sg),b.v),p4=_mm_mul_pd(_mm_xor_pd(ah,sg),SW(b.v));return I(_mm_max_pd(_mm_max_pd(p1,p2),_mm_max_pd(p3,p4)));}
static inline I inv(I a){if(!(a.n<0||a.h<0)){fprintf(stderr,"division by an interval containing 0\n");exit(3);}return mk((-1.0)/a.h,(-1.0)/a.n);} // [1/h,1/lo]: -1/h rounded up ; 1/lo = -1/n
static inline I operator/(I a,I b){return a*inv(b);} 
static inline I sq(I a){double l=mx(a.n,a.h);double m=0;if(a.n<0)m=-a.n;else if(a.h<0)m=-a.h;return mk((-m)*m,l*l);}
static inline I isqrt(I a){double hi=sqrt(a.h);double lo=a.n<0?sqrt(-a.n):0;/* rounded up: correct */ if(lo>0)lo=nextafter(lo,0.0);return I(lo,hi);}
static inline I hull(I a,I b){return mk(mx(a.n,b.n),mx(a.h,b.h));}
static inline I imin(I a,I b){return I(min(a.lo(),b.lo()),min(a.hi(),b.hi()));} static inline I imax(I a,I b){return I(max(a.lo(),b.lo()),max(a.hi(),b.hi()));}
static inline double mag(I a){return mx(a.n,a.h);}
static I parse1(string s){{size_t p=s.find('.');if(p!=string::npos&&s.find_first_not_of('0',p+1)==string::npos)s=s.substr(0,p);} /* '1.0' is the integer 1 */ double v=strtod(s.c_str(),nullptr);if(v==floor(v)&&fabs(v)<1e15&&s.find_first_of(".e")==string::npos)return I(v);return I(nextafter(nextafter(v,-INFINITY),-INFINITY),nextafter(nextafter(v,INFINITY),INFINITY));}
static I parse(const string&s){size_t p=s.find('/');if(p==string::npos)return parse1(s);return parse1(s.substr(0,p))/parse1(s.substr(p+1));}
// automatic differentiation with K first derivatives
template<int K>struct A{I v;array<I,K>d;A(I x=I(0)):v(x){for(auto&t:d)t=I(0);} A(double x):A(I(x)){} static A var(I x,int k){A r(x);r.d[k]=I(1);return r;}};
template<int K>static inline A<K> operator+(const A<K>&a,const A<K>&b){A<K>r;r.v=a.v+b.v;for(int i=0;i<K;i++)r.d[i]=a.d[i]+b.d[i];return r;}
template<int K>static inline A<K> operator-(const A<K>&a,const A<K>&b){A<K>r;r.v=a.v-b.v;for(int i=0;i<K;i++)r.d[i]=a.d[i]-b.d[i];return r;}
template<int K>static inline A<K> operator*(const A<K>&a,const A<K>&b){A<K>r;r.v=a.v*b.v;for(int i=0;i<K;i++)r.d[i]=a.d[i]*b.v+a.v*b.d[i];return r;}
template<int K>static inline A<K> operator*(I c,const A<K>&b){A<K>r;r.v=c*b.v;for(int i=0;i<K;i++)r.d[i]=c*b.d[i];return r;}
template<int K>static inline A<K> recip(const A<K>&a){A<K>r;r.v=inv(a.v);I m=-sq(r.v);for(int i=0;i<K;i++)r.d[i]=m*a.d[i];return r;}
// Taylor numbers of order 2 in one variable: v + d t + s t^2
struct T2{I v,d,s;T2(I x=I(0)):v(x),d(0),s(0){} T2(double x):T2(I(x)){} T2(I a,I b,I c):v(a),d(b),s(c){}};
static inline T2 operator+(T2 a,T2 b){return T2(a.v+b.v,a.d+b.d,a.s+b.s);} static inline T2 operator-(T2 a,T2 b){return T2(a.v-b.v,a.d-b.d,a.s-b.s);} 
static inline T2 operator*(T2 a,T2 b){return T2(a.v*b.v,a.v*b.d+a.d*b.v,a.v*b.s+a.d*b.d+a.s*b.v);} static inline T2 operator*(I c,T2 b){return T2(c*b.v,c*b.d,c*b.s);} 
static inline T2 recip(T2 a){I y=inv(a.v);I y1=-(a.d*y*y);return T2(y,y1,-(a.s*y+a.d*y1)*y);}
static inline I operator*(double c,I b){return I(c)*b;} static inline I recip(I a){return inv(a);} 
template<class N>static N pw(N x,int n){N r(1.0);while(n>0){if(n&1)r=r*x;x=x*x;n>>=1;}return r;}

struct Tri{int i,j,k;I c;};                       // term c*l1^i l2^j l3^k (multinomial included)
struct Cert{string id,kind;I k0,k1,u,v,a,b,m0,d0,gb,e0,e1,thV;bool hase1;int dc,d1,d2;map<string,I>s;vector<Tri>P1[3],P2[3];vector<I>cv;int nx,ny,nm=0;vector<I>t0,t1,mu,nu;struct Ax{char kind;I val,al,be;vector<pair<I,I>>eb;};vector<Ax>ax;};
// full list of functions: 0..nx-1 x-type (X,U,C3,C4), nx..nx+ny-1 y-type (T,S3) and then nm mixed functions 10^(i+j)(x-1)^i(y-1/m0)^j, (i,j)=11,21,12,22, then Z, then G
static const int MI[4]={1,2,1,2},MJ[4]={1,1,2,2};static const double MK[4]={100,1000,1000,10000};
static const char*LN[]={"mX0","mX1","mZ0","mZ1","m3","m5","k0","nuG","n1","n2","a1","a2"};

// a priori functions
static I I0f(I k){return I(1)-k+sq(k)/I(3);} static I I2f(I k){return I(1)/I(3)-k/I(2)+sq(k)/I(5);} static I J2f(I k){I b=(I(3)*I0f(k)-I(1))/I(2),g=I(1)-b;return b*b*b/I(3)+g*(sq(b)/I(3)+b*g/I(6)+sq(g)/I(30));}
static I lf(I k){return isqrt(I0f(k)/(I(5)*I2f(k)));} static I Hf(I k){return isqrt(I0f(k)/(I(5)*J2f(k)));} static I Cf(I k){return I(2)/(I(3)*I0f(k));}
static I g1f(I t){return t+inv(I(1)+t);} static I j1f(I t){return (t+I(.5))/sq(I(1)+t);} 

struct Ctx{const Cert*C;I a,b,D;I L,H,c0,c1,Am,Ap,Vm,Vp;map<string,I>s;
  // copies for speed
  vector<I>t0,t1,mu;int nx,ny,nf,nm;I mX,mX1,mZ0,mZ1,g1c,g2c,g2d,dc,m3,m5,k0,n1,n2,a1,a2,e0,e1,m0,m02,d0,gb;int nb;vector<array<int,2>>bas;};

template<class N>struct XY{N P0,B,Cp,Cq;};
template<class N>static void poly(const vector<Tri>&P,const N*p1,const N*p2,const N*p3,N&v,N&g1,N&g2,N&g3){v=N(0.0);g1=N(0.0);g2=N(0.0);g3=N(0.0);
  for(auto&t:P){if(t.c.h==0)continue;N b23=p2[t.j]*p3[t.k];N c1=t.c*p1[t.i];v=v+c1*b23;if(t.i)g1=g1+(I(t.i)*t.c)*(p1[t.i-1]*b23);if(t.j)g2=g2+I(t.j)*(c1*(p2[t.j-1]*p3[t.k]));if(t.k)g3=g3+I(t.k)*(c1*(p2[t.j]*p3[t.k-1]));}}
// G and its partial derivatives; ball basis: G = (w/D) P[0] + ((x-1)/D)^2 P[1] + ((y-1)/D)^2 P[2] ; otherwise G=P[0]
template<class N>static void Gev(const Ctx&K,const vector<Tri>*P,bool ball,const N&x,const N&y,const N&w,const N*p1,const N*p2,const N*p3,N&G,N&Gx,N&Gy){I iD=inv(K.D);N v,a,b,c;poly(P[0],p1,p2,p3,v,a,b,c);N vx=iD*(b-a),vy=iD*(c-b);
  if(!ball){G=v;Gx=vx;Gy=vy;return;}
  N W=iD*w;G=W*v;Gx=W*vx+iD*v;Gy=W*vy-iD*v;N one(1.0);N u=iD*(x-one),z=iD*(y-one);
  poly(P[1],p1,p2,p3,v,a,b,c);vx=iD*(b-a);vy=iD*(c-b);N u2=u*u;G=G+u2*v;Gx=Gx+u2*vx+(I(2)*iD)*(u*v);Gy=Gy+u2*vy;
  poly(P[2],p1,p2,p3,v,a,b,c);vx=iD*(b-a);vy=iD*(c-b);N z2=z*z;G=G+z2*v;Gx=Gx+z2*vx;Gy=Gy+z2*vy+(I(2)*iD)*(z*v);}
template<class N>static XY<N> evXY(const Ctx&K,const N&x,const N&w){const Cert&C=*K.C;bool ball=C.kind=="ball";N one(1.0);N y=x-w;N r=recip(x),h=recip(y);N r2=r*r,r3=r2*r;const I two(2);
  int nx=K.nx,ny=K.ny,n1_=nx+ny+1,n0=n1_+1,nm=K.nm;N f[14],d[14],e[14];N u=x-one;f[0]=r2-one;d[0]=I(-2)*r3;f[1]=u+I(.5)*f[0];d[1]=one-r3;if(nx>2){N u2=u*u;f[2]=I(100)*(u2*u);d[2]=I(300)*u2;if(nx>3){f[3]=I(1000)*(u2*u2);d[3]=I(4000)*(u2*u);}}
  N h2=h*h;f[nx]=h-N(I(2)*K.m0)+K.m02*y;d[nx]=N(K.m02)-h2;if(ny-nm>1){N v=y-N(inv(K.m0));N v2=v*v;f[nx+1]=I(100)*(v2*v);d[nx+1]=I(300)*v2;}
  if(nm){N v=y-N(inv(K.m0));for(int m=0;m<nm;m++){int i=MI[m],j=MJ[m],q=nx+ny-nm+m;I k(MK[m]);N a=pw(u,i-1),b=pw(v,j-1);f[q]=k*(a*u*(b*v));d[q]=(k*I(i))*(a*(b*v));e[q]=(k*I(j))*(a*u*b);}} // d: derivative in x, e: derivative in y
  f[nx+ny]=K.g1c*y-one;d[nx+ny]=N(K.g1c);f[n1_]=r3*r2-N(K.gb);
  XY<N>R;N P(0.0);int k=0;for(int i=0;i<n0;i++){N t(0.0);for(int j=i;j<n0;j++,k++)t=t+(i==j?K.t0[k]:two*K.t0[k])*f[j];P=P+f[i]*t;}
  P=P+(K.t0[k-3]*K.g2d)*(y*y); /* T0_ZZ (c^2)-part */ P=P+(K.mX+K.mX1*K.dc)*f[0]+K.mZ0*f[nx+ny]+K.mZ1*((K.g2c-K.c0*K.g1c)*y-N(K.dc))+K.m3*(r3-one)+K.m5*(r3*r2-one)+N(K.k0)+K.a1*(x*x)+K.a2*h2;for(int i=0;i<nx+ny-1;i++)P=P+K.mu[i]*f[i+1];
  if(ball||C.kind=="sect"){N X2=f[0]*f[0];P=P+K.n1*(one-y-K.e0*X2);if(C.hase1)P=P+K.n2*(K.e1*X2-one+y);else if(K.n2.h!=0||K.n2.n!=0){fprintf(stderr,"n2 without e1\n");exit(3);}if(ball)P=P+(C.hase1?C.thV*X2:C.thV*(one-y));}
  N B(0.0),Cp(0.0),Cq(0.0);k=0;int y0=nx,y1=nx+ny-nm,y2=nx+ny; // x-type: [0,nx), y-type: [y0,y1) and Z=y2, mixed: [y1,y2)
  for(int i=0;i<n1_;i++){N tx(0.0),ty(0.0);bool ax=false,ay=false;for(int j=i;j<n1_;j++,k++){I c=i==j?K.t1[k]:two*K.t1[k];if(j<nx){tx=tx+c*d[j];ax=true;}else if(j>=y1&&j<y2){tx=tx+c*d[j];ty=ty+c*e[j];ax=ay=true;}else{ty=ty+c*d[j];ay=true;}}
    if(i<nx){if(ax)Cp=Cp+d[i]*tx;if(ay)B=B+d[i]*ty;}else if(i>=y0&&i<y1||i==y2){if(ay)Cq=Cq+d[i]*ty;if(ax)B=B+d[i]*tx;}else{if(ax){Cp=Cp+d[i]*tx;B=B+e[i]*tx;}if(ay){B=B+d[i]*ty;Cq=Cq+e[i]*ty;}}}
  R.B=B;R.Cp=Cp-N(I(.5)*K.a1);R.Cq=Cq+N(K.t1[k-1]*K.g2d)-(I(.5)*K.a2)*(h2*h2);
  int dm=max(C.d1,C.d2);N iDb(K.b),iDa(K.a);I iD=inv(K.D);N l1=iD*(iDb-x),l2=iD*w,l3=iD*(y-iDa);N p1[12],p2[12],p3[12];p1[0]=p2[0]=p3[0]=one;for(int i=1;i<=dm;i++){p1[i]=p1[i-1]*l1;p2[i]=p2[i-1]*l2;p3[i]=p3[i-1]*l3;}
  N g,gx,gy;Gev(K,C.P1,ball,x,y,w,p1,p2,p3,g,gx,gy);P=P+two*(x*g);R.Cp=R.Cp-gx;R.B=R.B-gy;
  Gev(K,C.P2,ball,x,y,w,p1,p2,p3,g,gx,gy);P=P+two*(y*g);R.B=R.B+gx;R.Cq=R.Cq+gy+two*(h*g);R.P0=P;return R;}
// polynomials phi=sum c_ij (6(F-1))^i (6(R-1))^j with partial derivatives
template<class N>static void phi(const Ctx&K,int fam,const N&F,const N&R,N&v,N&v1,N&v2){v=N(0.0);v1=N(0.0);v2=N(0.0);N one(1.0);N f=I(6)*(F-one),r=I(6)*(R-one);int d=K.C->dc;N pf[8],pr[8];pf[0]=pr[0]=one;for(int i=1;i<=d;i++){pf[i]=pf[i-1]*f;pr[i]=pr[i-1]*r;}
  for(int n=0;n<K.nb;n++){I c=K.C->cv[fam*K.nb+n];if(c.h==0&&c.n==0)continue;int i=K.bas[n][0],j=K.bas[n][1];v=v+c*(pf[i]*pr[j]);if(i)v1=v1+(I(6*i)*c)*(pf[i-1]*pr[j]);if(j)v2=v2+(I(6*j)*c)*(pf[i]*pr[j-1]);}}
template<class N>static N NX(const Ctx&K,const N&x,const N&R,const N&w){ // w=R^2-x^2
  N v,v1,v2;N ix=recip(x);N ix3=ix*ix*ix;phi(K,0,x,R,v,v1,v2);N s=(I(2)*(x*x)-w)*v-x*(w*v1);phi(K,1,x,R,v,v1,v2);s=s+I(4)*(x*(w*v))-w*(w*v1);
  N h=recip(R),Rh=ix;N wh=Rh*Rh-h*h;phi(K,2,h,Rh,v,v1,v2);s=s-(R*ix3)*(I(2)*v+wh*(v2*x));return s-K.a2*(R*ix3);}
template<class N>static N NY(const Ctx&K,const N&y,const N&S){N h=recip(y),Rh=recip(S);N w=Rh*Rh-h*h;N v,v1,v2;phi(K,2,h,Rh,v,v1,v2);N s=(I(2)*(h*h)-w)*v-h*(w*v1);phi(K,3,h,Rh,v,v1,v2);s=s+I(4)*(h*(w*v))-w*(w*v1);
  N y3=y*y*y;N wx=y*y-S*S;phi(K,0,S,y,v,v1,v2);s=s-(Rh*y3)*(I(2)*v+wx*(v2*h));return s-K.a1*(y3*Rh);}
template<class N>static void meas(const Ctx&K,const N&x,const N&R,N&cP,N&cD){N a,a1,a2,b,b1,b2;phi(K,0,x,R,a,a1,a2);phi(K,1,x,R,b,b1,b2);N iR=recip(R),ix=recip(x);N w=R*R-x*x;N h=iR,Rh=ix;N wh=Rh*Rh-h*h;N p,p1,p2,q,q1,q2;phi(K,2,h,Rh,p,p1,p2);phi(K,3,h,Rh,q,q1,q2);
  N ix2=ix*ix,iR2=iR*iR;cP=a1+b+(ix2*ix2*iR2)*(h*(p2*x)+I(3)*q+wh*(q2*x));cD=(x*iR)*a2+I(3)*b+w*(b2*iR)+(ix2*iR2*iR2)*(p1+q);}

static string why;static bool bad(const string&s){why=s;return false;}
static bool prog=getenv("PROG")!=nullptr;
// ------------- axial certificates for min rho and max h (Lemma R of notes_n3.md) -------------
// 'F': no nonball of the cell has min rho in [L,val];  'T': none has max h in [val,H].   0 <= <v^2 rho^3-rho^5>+al<rho^2-1>+be<rho^5 P2>+-sum b_i(int_0^eps_i X dt)-sum b_i Z_i < 0 is shown impossible
static bool axial(const Cert::Ax&A,double L,double H,I v,double c0,double c1){bool F=A.kind=='F';I r=A.val;if(!(r.lo()>L&&r.hi()<H))return false;I c(F?c0:c1),iH=inv(I(H)),one(1);double sum=0;const int M=400,N=4000,NR=80;vector<double>br;
  I s2=F?sq(I(H))-sq(r):inv(sq(I(L)))-inv(sq(r));I s=isqrt(s2);
  for(auto&q:A.eb){I e=q.first,b=q.second;if(b.lo()<0||e.lo()<=0||e.hi()>=1)return false;I sg2=one-sq(e);if(F&&!((sg2*sq(I(H))).lo()>=sq(r).hi()))return false;I Z(0);
    for(int j=0;j<M;j++){I w=e*I(j)/I(M);I t=isqrt(sg2+sq(w));I f=F?c/(r*t+s*isqrt(sq(e)-sq(w)))-one:one-c/(r*t);Z=Z+I(f.lo());} // f is increasing in w: lower sum
    sum=(I(sum)-b*Z*e/I(M)).hi();br.push_back(e.lo());br.push_back(e.hi());}
  for(int i=0;i<=N;i++)br.push_back(double(i)/N);sort(br.begin(),br.end());br.erase(unique(br.begin(),br.end()),br.end());I v2=sq(v);
  for(size_t i=0;i+1<br.size();i++){double ta=br[i],tb=br[i+1];I t(ta,tb);I P2=(I(3)*sq(t)-one)/I(2);I l(0);for(auto&q:A.eb){if(tb<=q.first.lo())l=l+q.second;else if(ta<q.first.hi())l=l+I(0,q.second.hi());}if(!F)l=-l;
    double lo=L,hi=H;if(F){if(ta>0)hi=min(H,(r/I(ta)).hi());}else if((I(ta)*r).lo()>=L){I q=I(ta)/r+s*isqrt(one-sq(I(ta)));lo=max(L,inv(q).lo());}if(hi<lo)continue;
    double best=-1e300;I k2=A.al+l,k5=A.be*P2-one;for(int m=0;m<NR;m++){double a=lo+(hi-lo)*m/NR,b=m==NR-1?hi:lo+(hi-lo)*(m+1)/NR;I R(a,b),Rm(.5*(a+b));I R2=sq(R);auto g=[&](I x){I x2=sq(x);return x2*x*(v2+k5*x2)+k2*(x2-one);};I d=R*(I(3)*v2*R+I(5)*k5*R2*R+I(2)*k2);double h=mx(b-.5*(a+b),.5*(a+b)-a);best=max(best,(g(Rm)+I(mag(d))*I(h)).hi());}
    sum=(I(sum)+I(best)*(I(tb)-I(ta))).hi();}
  return sum<0;}
// positive definiteness of a symmetric interval matrix (elimination)
static bool pd(vector<vector<I>>M){int n=M.size();for(int k=0;k<n;k++){if(!(M[k][k].lo()>0))return false;for(int i=k+1;i<n;i++)for(int j=k+1;j<n;j++)M[i][j]=M[i][j]-M[i][k]*M[k][j]/M[k][k];}return true;}

static bool measure_ok(const Ctx&K,I x,I t,int dep){ // x in [a,b], R=x+t(b-x)
  auto f=[&](I X,I T_,A<2>&p,A<2>&q){A<2>x_=A<2>::var(X,0),t_=A<2>::var(T_,1);A<2>R=x_+t_*(A<2>(K.b)-x_);meas(K,x_,R,p,q);};
  A<2>p,q,pc,qc;f(x,t,p,q);double xm=x.mid(),tm=t.mid();f(I(xm),I(tm),pc,qc);double hx=mx(x.h-xm,xm+x.n),ht=mx(t.h-tm,tm+t.n);
  auto lb=[&](A<2>&c,A<2>&w){I v=c.v-I(mag(w.d[0]))*I(hx)-I(mag(w.d[1]))*I(ht);return max(v.lo(),w.v.lo());};
  if(lb(pc,p)>=0&&lb(qc,q)>=0)return true;if(dep>24)return false;
  if(mx(mag(p.d[0]),mag(q.d[0]))*hx>mx(mag(p.d[1]),mag(q.d[1]))*ht)return measure_ok(K,I(x.lo(),xm),t,dep+1)&&measure_ok(K,I(xm,x.hi()),t,dep+1);
  return measure_ok(K,x,I(t.lo(),tm),dep+1)&&measure_ok(K,x,I(tm,t.hi()),dep+1);}

// ------------- pointwise part -------------
static string where;static char wh[300]="";static long ncell=0,nsub=0,ntot=0;static bool ballpt=false;static double worst=-1e300;static double tlim=1e18;
struct Loc{double th,et,vw,vex;};
typedef A<2> N2;
static int NC=1;static const Ctx*KC[3]; // the Bernstein points in c that are treated together (NX,NY and the cells do not depend on c)
struct CellD{double x0,x1,o0,o1,xm,om,hx,ho;N2 x,y,w;XY<N2>c[3];I xc,wc,yc;XY<I>cc[3];};
static void mkcell(const Ctx&K,double x0,double x1,double o0,double o1,CellD&D){D.x0=x0;D.x1=x1;D.o0=o0;D.o1=o1;D.xm=.5*(x0+x1);D.om=.5*(o0+o1);D.hx=mx(x1-D.xm,D.xm-x0);D.ho=mx(o1-D.om,D.om-o0);
  D.x=N2::var(I(x0,x1),0);N2 o=N2::var(I(o0,o1),1);D.w=o*(D.x-N2(K.a));D.y=D.x-D.w;D.xc=I(D.xm);D.wc=I(D.om)*(D.xc-K.a);D.yc=D.xc-D.wc;for(int i=0;i<NC;i++){D.c[i]=evXY<N2>(*KC[i],D.x,D.w);D.cc[i]=evXY<I>(*KC[i],D.xc,D.wc);}}
// double precision evaluation at the centre of a cell for (rho,sigma) in a block; used only to choose th (contact) and et (ratio)
static double PT[11],PE[11];static bool pinit=[]{for(int i=0;i<11;i++){PT[i]=1e-3*pow(3,i);PE[i]=pow(2.25,i-5);}return true;}();
static int choose(const Ctx&K,const CellD&D,double r0,double r1,double s0,double s1,Loc*Ls){double x=D.xm,y=D.yc.mid(),a=K.a.lo(),b=K.b.hi();const int M=6;double yw=y*D.wc.mid(),nx[M],p2[M],ny[M],q2[M];int worstc=0;
  for(int i=0;i<M;i++){double t=i/(M-1.0);double u=r0==0?t*t:t,v=s0==0?t*t:t;double R=x+(r0+(r1-r0)*u)*(b-x),S=y-(s0+(s1-s0)*v)*(y-a);nx[i]=NX<I>(K,I(x),I(R),I(R*R-x*x)).mid();p2[i]=max(0.0,R*R-x*x);ny[i]=NY<I>(K,I(y),I(S)).mid();q2[i]=max(0.0,y*y*y*y/(S*S)-y*y);}
  for(int c=0;c<NC;c++){double P0=D.cc[c].P0.mid(),B=D.cc[c].B.mid(),Cp=D.cc[c].Cp.mid(),Cq=D.cc[c].Cq.mid();Loc L{0,1,1e300,-1e300};
    for(int i=0;i<M;i++)for(int j=0;j<M;j++){double PQ=sqrt(p2[i]*q2[j]);if(PQ<yw*(1-1e-9)&&!(i==M-1&&j==M-1))continue;L.vex=max(L.vex,P0+nx[i]+Cp*p2[i]+ny[j]+Cq*q2[j]+(B>0?B*PQ:B*yw));}
    auto val=[&](double th,double et){double be=fabs(B+th);double W1=et*be/2,W=be/(2*et);double fp=-1e300,fq=-1e300;for(int i=0;i<M;i++){fp=max(fp,nx[i]+(Cp+W1)*p2[i]);fq=max(fq,ny[i]+(Cq+W)*q2[i]);}return P0-th*yw+fp+fq;};
    double sc=fabs(B)+fabs(Cp)+fabs(Cq)+1e-9,base=max(0.0,-B);for(int i=-1;i<10;i++){double th=i<0?base:base+sc*PT[i];for(int j=0;j<11;j++){double et=PE[j];double v=val(th,et);if(v<L.vw){L.vw=v;L.th=th;L.et=et;}}}
    double f1=3,f2=2.25;for(int r=0;r<6;r++){f1=sqrt(f1);f2=sqrt(f2);for(int a_=0;a_<2;a_++)for(int g=0;g<2;g++){double f=a_?f2:f1;if(g)f=1/f;Loc n=L;if(a_)n.et*=f;else n.th=base+(L.th-base)*f;double v=val(n.th,n.et);if(v<L.vw){L.vw=v;L.th=n.th;L.et=n.et;}}}
    Ls[c]=L;if(L.vw-.35*L.vex>Ls[worstc].vw-.35*Ls[worstc].vex)worstc=c;}
  return worstc;}
struct Pc{double t0,t1,val[3],e[3];I d0[3],d1[3];};
// second order bound of f on [t0,t1]: f(tm+h)<=c.v+c.d h+s h^2, s in g.s
static void second(double&val,double&e,const T2&g,const T2&c,double ht){double Sh=g.s.hi(),ad=mag(c.d);I h(ht);double v;if(Sh<0){v=(c.v+sq(I(ad))/(I(4)*I(-Sh))).hi();if(ad>=(I(-2*Sh)*h).hi())v=min(v,(c.v+I(ad)*h+I(Sh)*h*h).hi());}else v=(c.v+I(ad)*h+I(Sh)*h*h).hi();
  if(v<val){val=v;e=min(e,((I(Sh)-I(g.s.lo()))*h*h).hi());}}
static Pc evp(const Ctx&K,const CellD&D,const I*W1,double t0,double t1,double etol){Pc s;s.t0=t0;s.t1=t1;nsub++;double tm=.5*(t0+t1),ht=mx(t1-tm,tm-t0);N2 xM=N2::var(D.x.v,0);N2 t=N2::var(I(t0,t1),1);N2 dl=t*(N2(K.b)-xM);N2 R=xM+dl;N2 P2=dl*(I(2)*xM+dl);N2 N=NX<N2>(K,xM,R,P2); // jets in (x,t)
  I dc=I(tm)*(K.b-D.xc);I Rc=D.xc+dc;I P2c=dc*(I(2)*D.xc+dc);I Nc=NX<I>(K,D.xc,Rc,P2c);bool sec=false;T2 n1,n0,p1,p0;auto F=[&](I tt,T2&n,T2&p){T2 t_(tt,I(1),I(0));T2 x(D.xc);T2 dl=(K.b-D.xc)*t_;T2 R=x+dl;p=dl*(I(2)*x+dl);n=NX<T2>(K,x,R,p);};
  for(int i=0;i<NC;i++){I c=D.c[i].Cp.v+W1[i],C=D.cc[i].Cp+W1[i];s.e[i]=(I(mag(N.d[1]+c*P2.d[1]))*I(ht)).hi();s.val[i]=(Nc+C*P2c+I(s.e[i])).hi();s.d0[i]=N.d[0]+c*P2.d[0]+D.c[i].Cp.d[0]*P2.v;s.d1[i]=D.c[i].Cp.d[1]*P2.v;
    if(s.e[i]>etol){if(!sec){F(I(t0,t1),n1,p1);F(I(tm),n0,p0);sec=true;}second(s.val[i],s.e[i],n1+C*p1,n0+C*p0,ht);}}return s;}
static Pc evq(const Ctx&K,const CellD&D,const I*W,double t0,double t1,double etol){Pc s;s.t0=t0;s.t1=t1;nsub++;double tm=.5*(t0+t1),ht=mx(t1-tm,tm-t0);N2 yM=N2::var(D.y.v,0);N2 t=N2::var(I(t0,t1),1);N2 dl=t*(yM-N2(K.a));N2 Sx=yM-dl;N2 iS=recip(Sx);N2 Q2=(yM*yM)*(dl*((I(2)*yM-dl)*(iS*iS)));N2 N=NY<N2>(K,yM,Sx); // jets in (y,t); y depends on (x,omega)
  I dc=I(tm)*(D.yc-K.a);I Sc=D.yc-dc;I Q2c=sq(D.yc)*dc*(I(2)*D.yc-dc)/sq(Sc);I Nc=NY<I>(K,D.yc,Sc);bool sec=false;T2 n1,n0,p1,p0;auto F=[&](I tt,T2&n,T2&p){T2 t_(tt,I(1),I(0));T2 y(D.yc);T2 dl=(D.yc-K.a)*t_;T2 S=y-dl;T2 iS=recip(S);p=(y*y)*(dl*((I(2)*y-dl)*(iS*iS)));n=NY<T2>(K,y,S);};
  for(int i=0;i<NC;i++){I c=D.c[i].Cq.v+W[i],C=D.cc[i].Cq+W[i];I gy=N.d[0]+c*Q2.d[0];s.e[i]=(I(mag(N.d[1]+c*Q2.d[1]))*I(ht)).hi();s.val[i]=(Nc+C*Q2c+I(s.e[i])).hi();s.d0[i]=gy*D.y.d[0]+D.c[i].Cq.d[0]*Q2.v;s.d1[i]=gy*D.y.d[1]+D.c[i].Cq.d[1]*Q2.v;
    if(s.e[i]>etol){if(!sec){F(I(t0,t1),n1,p1);F(I(tm),n0,p0);sec=true;}second(s.val[i],s.e[i],n1+C*p1,n0+C*p0,ht);}}return s;}
// Phi<0 for (x,omega) in the cell and (rho,sigma) in the block.  returns 1 proved, 0 split the cell in x, -1 split the cell in omega, -2 give up
static int block(const Ctx&K,const CellD&D,double r0,double r1,double s0,double s1,int bd){
  { // the block is empty when |p||q|<y w for all its points
    I X=D.x.v,Y=D.y.v,R=X+I(r1)*(K.b-X),S=Y-I(s1)*(Y-K.a);I P2=sq(R)-sq(X),Q2=sq(sq(Y))/sq(S)-sq(Y);I yw=Y*D.w.v;if(yw.lo()>0&&(P2*Q2).hi()<(sq(yw)).lo())return 1;}
  Loc Ls[3];Loc L=Ls[choose(K,D,r0,r1,s0,s1,Ls)];
  bool weak=false,neg=true;double vmax=-1e300;for(int c=0;c<NC;c++){const Loc&l=Ls[c];vmax=max(vmax,l.vex);neg=neg&&l.vex<0;weak=weak||((l.vw>=0||l.vw>.35*l.vex)&&l.vw-l.vex>1e-3*fabs(l.vex));}
  if(neg&&bd<9&&weak){ // Cauchy with one ratio is too weak on this block: split it
    double lr=r1-r0,ls=s1-s0;if(lr>=ls){double m=r0==0?r1*.4:.5*(r0+r1);int a=block(K,D,r0,m,s0,s1,bd+1);if(a!=1)return a;return block(K,D,m,r1,s0,s1,bd+1);}
    double m=s0==0?s1*.4:.5*(s0+s1);int a=block(K,D,r0,r1,s0,m,bd+1);if(a!=1)return a;return block(K,D,r0,r1,m,s1,bd+1);}
  double th[3];I W1[3],W[3];for(int c=0;c<NC;c++){I Bc=D.cc[c].B;const N2&B=D.c[c].B;th[c]=Ls[c].th;double Bh=min((Bc+I(mag(B.d[0]))*I(D.hx)+I(mag(B.d[1]))*I(D.ho)).hi(),B.v.hi()),Bl=max((Bc-I(mag(B.d[0]))*I(D.hx)-I(mag(B.d[1]))*I(D.ho)).lo(),B.v.lo());
    double be=max(fabs((I(Bh)+I(th[c])).hi()),fabs((I(Bl)+I(th[c])).lo()));W1[c]=I(Ls[c].et)*I(be)*I(.5);W[c]=I(be)/(I(2)*I(Ls[c].et));}
  N2 Z[3];I Zc[3];for(int c=0;c<NC;c++){Z[c]=D.c[c].P0-I(th[c])*(D.y*D.w);Zc[c]=D.cc[c].P0-I(th[c])*(D.yc*D.wc);}
  double etol=.15*fabs(vmax)+1e-300,hx=D.hx,ho=D.ho;vector<Pc>sp,sq_;for(int i=0;i<3;i++){sp.push_back(evp(K,D,W1,r0+(r1-r0)*i/3,i==2?r1:r0+(r1-r0)*(i+1)/3,etol));sq_.push_back(evq(K,D,W,s0+(s1-s0)*i/3,i==2?s1:s0+(s1-s0)*(i+1)/3,etol));}
  for(int round=0;round<70;round++){double wv=-1e300;int bi=-1,bj=-1,bc=0;
    // max over pairs of val_i+val_j+|d0|hx+|d1|ho = max over the four signs of separate maxima; every operation is rounded upward
    for(int c=0;c<NC;c++)for(int g=0;g<4;g++){auto lin=[&](const I&a,const I&b){return (g&1?a.n:a.h)*hx+(g&2?b.n:b.h)*ho;};double U=-1e300,T=-1e300;int ui=0,tj=0;
      for(size_t i=0;i<sp.size();i++){double u=sp[i].val[c]+lin(sp[i].d0[c],sp[i].d1[c]);if(u>U){U=u;ui=i;}}for(size_t j=0;j<sq_.size();j++){double u=sq_[j].val[c]+lin(sq_[j].d0[c],sq_[j].d1[c]);if(u>T){T=u;tj=j;}}
      double v=Zc[c].h+lin(Z[c].d[0],Z[c].d[1]);v=v+U;v=v+T;if(v>wv){wv=v;bi=ui;bj=tj;bc=c;}}
    if(wv<0){if(wv>worst)worst=wv;return 1;}
    const Pc&p=sp[bi];const Pc&q=sq_[bj];double wx=mag(Z[bc].d[0]+p.d0[bc]+q.d0[bc])*hx,wo=mag(Z[bc].d[1]+p.d1[bc]+q.d1[bc])*ho;
    if(D.hx<1e-9||round==69)snprintf(wh,300,"wv %.3g wx %.2g wo %.2g rho[%.4f,%.4f] sig[%.4f,%.4f] vex %.3g vw %.3g th %.3g et %.3g e %.2g %.2g",wv,wx,wo,p.t0,p.t1,q.t0,q.t1,L.vex,L.vw,L.th,L.et,p.e[bc],q.e[bc]);
    // width of the (x,omega)-derivative caused by a long (rho,sigma)-interval also counts as an error of that interval
    auto wd=[&](const Pc&s,double len){return len>3*D.hx?.5*((s.d0[bc].h+s.d0[bc].n)*D.hx+(s.d1[bc].h+s.d1[bc].n)*D.ho):0.0;};
    double e1=max(p.e[bc],wd(p,(p.t1-p.t0)*(K.b.h-D.xm))),e2=max(q.e[bc],wd(q,(q.t1-q.t0)*(D.yc.mid()-K.a.lo()))),cen=wv-p.e[bc]-q.e[bc]-wx-wo;
    if(mx(e1,e2)*2.0>mx(wx,wo)&&round<69&&cen<0){if(e1>=e2){Pc s=p;double m=.5*(s.t0+s.t1);sp[bi]=evp(K,D,W1,s.t0,m,etol);sp.push_back(evp(K,D,W1,m,s.t1,etol));}else{Pc s=q;double m=.5*(s.t0+s.t1);sq_[bj]=evq(K,D,W,s.t0,m,etol);sq_.push_back(evq(K,D,W,m,s.t1,etol));}continue;}
    return wx>=wo?0:-1;}
  return D.hx>D.ho*.1?0:-1;}
static bool special(const Ctx&K,double x0,double x1,double o1){ // cell [x0,x1] x [0,o1] containing the ball point (x=1, omega=0); shows Phi<=0 with equality only at the ball
  CellD D;mkcell(K,x0,x1,0,o1,D);I X=D.x.v,Y=D.y.v;
  // diagonal function d(x)=P0(x,0)+NX(x,x)+NY(x,x): d(1)=d'(1)=0 by the choice of mX, d''<0
  {T2 xt(X,I(1),I(0));T2 zero(0.0);XY<T2>e=evXY<T2>(K,xt,zero);T2 d=e.P0+NX<T2>(K,xt,xt,zero)+NY<T2>(K,xt,xt);if(!(d.s.hi()<0))return false;}
  double sc=mag(D.c[0].B.v)+mag(D.c[0].Cp.v)+mag(D.c[0].Cq.v);double Bm=D.c[0].B.v.mid();
  auto slp=[&](double t0,double t1){I R=X+I(t0,t1)*(K.b-X);typedef A<1>M;M Rv=M::var(R,0);M xv(X);M nx=NX<M>(K,xv,Rv,Rv*Rv-xv*xv);return (nx.d[0]/(I(2)*R)+D.c[0].Cp.v).hi();}; // derivative with respect to |p|^2
  auto slq=[&](double t0,double t1){I S=Y-I(t0,t1)*(Y-K.a);typedef A<1>M;M Sv=M::var(S,0);M yv(Y);M ny=NY<M>(K,yv,Sv);return (D.c[0].Cq.v-ny.d[0]*S*S*S/(I(2)*sq(sq(Y)))).hi();};
  for(int k=0;k<7;k++){double t1=pow(2.0,-2-k);double a=-slp(0,t1),b=-slq(0,t1);if(!(a>0&&b>0))continue; // on [0,t1]^2: slopes <= -a, -b
    // need th with |B+th|<=2 sqrt(ab) and dZ/domega<0, Z=P0-th y w+NX(x,x)+NY(y,y)
    double lim=(I(2)*isqrt(I(a)*I(b))).lo()*(1-1e-12);
    for(int tr=0;tr<40;tr++){double th=max(0.0,-Bm)+(tr==0?0:sc*1e-3*pow(1.3,tr-1));if(!(mag(D.c[0].B.v+I(th))<=lim))continue;N2 Z=D.c[0].P0-I(th)*(D.y*D.w)+NX<N2>(K,D.x,D.x,N2(0.0))+NY<N2>(K,D.y,D.y);if(!(Z.d[1].hi()<0))continue;
      // rest of the (rho,sigma) square by the general method
      if(block(K,D,t1,1,0,1,0)==1&&block(K,D,0,t1,t1,1,0)==1)return true;return false;}}
  return false;}
static bool cell(const Ctx&K,double x0,double x1,double o0,double o1,int dep){ncell++;if(prog&&ncell%1000==0)fprintf(stderr,"%ld %ld x %.6f %.6f om %.5f %.5f\n",ncell,nsub,x0,x1,o0,o1);
  if(ballpt&&o0==0&&x0<=1&&x1>=1&&x1-x0<=.03){if(special(K,x0,x1,o1))return true;}
  CellD D;mkcell(K,x0,x1,o0,o1,D);double rl=0,sl=0; // admissible points have |p||q|>=y w; hence |p|^2>=(yw)^2/max|q|^2 and |q|^2>=(yw)^2/max|p|^2: lower bounds for rho and sigma
  {I X=D.x.v,Y=D.y.v,yw=Y*D.w.v,one(1);if(yw.lo()>0){I xl(X.lo()),xh(X.hi()),yl(Y.lo()),yh(Y.hi());I P2m=sq(K.b)-sq(xl),Q2m=sq(yh)*(sq(yh/K.a)-one);if(P2m.lo()>0&&Q2m.lo()>0){I p(((sq(I(yw.lo())))/Q2m).lo()),q((sq(I(yw.lo()))/P2m).lo());
    rl=((p/(isqrt(sq(xh)+p)+xh))/(K.b-xl)).lo(); // (sqrt(x^2+p)-x)/(b-x), numerator decreasing in x
    if(q.hi()<yl.lo()*yl.lo()*.99&&(yh-K.a).lo()>0)sl=((yh*(one-yh/isqrt(sq(yh)+q)))/(yh-K.a)).lo(); // (y-y^2/sqrt(y^2+q))/(y-a), numerator decreasing in y for q<=y^2
    if(rl>1||sl>1)return true;rl=max(0.0,min(rl*(1-1e-12),1.0));sl=max(0.0,min(sl*(1-1e-12),1.0));}}}
  int r=block(K,D,rl,1,sl,1,0);if(r==1)return true;if(r==-2||dep>44||ncell>3e6){char q[200];snprintf(q,200," cell x[%.9f,%.9f] om[%.3g,%.3g] dep %d r %d ncell %ld: %s",x0,x1,o0,o1,dep,r,ncell,wh);where=q;return false;}double xm=D.xm,om=D.om;
  if(ballpt&&o0==0&&x0<=1&&x1>=1){ // keep the shape of cells at the ball point: split both ways
    if(!(x0==1||x1==1))return cell(K,x0,1,o0,o1,dep+1)&&cell(K,1,x1,o0,o1,dep+1);if((o1-o0)*.1>(x1-x0)*(x1-x0)*4)r=-1;else r=0;}
  if(r==0)return cell(K,x0,xm,o0,o1,dep+1)&&cell(K,xm,x1,o0,o1,dep+1);
  return cell(K,x0,x1,o0,om,dep+1)&&cell(K,x0,x1,om,o1,dep+1);}

static bool check(const Cert&C,bool verb){Ctx K;K.C=&C;bool ball=C.kind=="ball";
  // range of k: c=C(k)A, A in [Am,Ap], c in [c0,c1] (c>=1; sector: e0 V<=1-1/c<=e1 V); values of k with C(k)A outside [c0,c1] are removed
  bool sect=C.kind=="sect";if((ball||sect)&&(C.e0.lo()<0||(C.hase1&&C.e1.lo()<C.e0.hi())))return bad("sector");
  I kl=C.k0,kr=C.k1,L,H;double c0=1,c1=1,Lx=0,Hx=1e9;size_t nax=0;for(int it=0;;it++){if(!(kl.lo()<kr.hi()))return true;
    if(Hf(kr).hi()<=1)return true; // for a nonball s<max rho<=s*H_0(k)
    L=C.u*lf(kl);H=C.v*Hf(kr);L=I(max(L.lo(),Lx));H=I(min(H.hi(),Hx));if(L.lo()>=1||H.hi()<=1)return true;
    I sm=sq(C.u)-I(1),sp=sq(C.v)-I(1);I dm=g1f(H)-sm*j1f(H),dp=g1f(L)-sp*j1f(L);if(!(dm.lo()>0&&dp.lo()>0))return bad("Vbox denominators");
    K.Vm=I(max(0.0,(sm/dm).lo()));K.Vp=I((sp/dp).hi());if(K.Vm.lo()>K.Vp.hi())return true;K.Am=I((I(1)+j1f(H)*K.Vm).lo());K.Ap=I((I(1)+j1f(L)*K.Vp).hi());c0=max(1.0,(Cf(kl)*K.Am).lo());c1=(Cf(kr)*K.Ap).hi();
    if(sect){I t=I(1)-C.e0*K.Vm;if(t.lo()>.5)c0=max(c0,inv(t).lo());}
    if((ball||sect)&&C.hase1){I t=I(1)-C.e1*K.Vp;if(t.lo()>.5)c1=min(c1,inv(t).hi());}
    if(c1<c0)return true;
    if(it>=4&&(it-4)%4==0){if(nax>=C.ax.size())break;auto&A=C.ax[nax++];if(!axial(A,L.lo(),H.hi(),C.v,c0,c1))return bad("axial certificate "+to_string(nax));if(A.kind=='F')Lx=max(Lx,A.val.lo());else Hx=min(Hx,A.val.hi());continue;}
    auto root=[&](double val,double A_){double q=2*A_/(3*val),d=1-4*(1-q)/3;return 1.5*(1-sqrt(d>0?d:0));}; // C(k)A=val (approximate; the inequality is checked below)
    double k=root(c0,K.Ap.hi())-1e-7;if(k>kl.lo()&&k<1&&(Cf(I(k))*K.Ap).hi()<c0)kl=I(k);
    k=root(c1,K.Am.lo())+1e-7;if(k<kr.hi()&&k>0&&(Cf(I(k))*K.Am).lo()>c1)kr=I(k);}
  if(C.kind=="empty")return bad("not empty");
  K.c0=I(ball?1.0:c0);K.c1=I(c1);
  K.L=L;K.H=H;K.a=C.a;K.b=C.b;{bool okb=(C.b*L).lo()>=1,oka=(C.a*H).hi()<=1;if(!okb){I r=inv(C.b);I F1=I(1)-I(8)/I(3)*r+I(2)*sq(r)-sq(sq(r))/I(3);okb=r.hi()<1&&F1.lo()>=K.Vp.hi();}
    if(!oka){I t=K.c1*C.a;if(t.hi()<1&&t.lo()>.5){I e=I(1)-t;I ln(0),pe=e;for(int k=1;k<16;k++){ln=ln-pe/I(k);pe=pe*e;}ln=ln-I(0,(pe/(I(16)*t)).hi());I F2=I(1)-sq(t)+I(2)*t*ln;oka=F2.lo()>=(I(9)/I(64)*K.Vp+I(7)/I(64)*I(5)*sq(I(.75)*H*K.Vp)).hi();}}
    if(!(oka&&okb))return bad("a,b");L=I(max(L.lo(),inv(C.b).lo()));H=I(min(H.hi(),inv(C.a).hi()));K.L=L;K.H=H;}K.D=C.b-C.a;
  for(auto*P:{C.P1,C.P2})for(int q=0;q<3;q++)for(auto&t:P[q])if(t.c.lo()<0&&t.c.hi()!=0)return bad("sign G");
  map<string,I>s=C.s;if(s["n1"].lo()<0||s["n2"].lo()<0)return bad("sign n");
  K.t0=C.t0;K.t1=C.t1;K.mu=C.mu;K.nx=C.nx;K.ny=C.ny;K.nm=C.nm;K.mX=s["mX0"];K.mX1=s["mX1"];K.mZ0=s["mZ0"];K.mZ1=s["mZ1"];K.m3=s["m3"];K.m5=s["m5"];K.k0=s["k0"];K.n1=s["n1"];K.n2=s["n2"];K.a1=s["a1"];K.a2=s["a2"];K.e0=C.e0;K.e1=C.e1;K.m0=C.m0;K.m02=sq(C.m0);K.d0=C.d0;K.gb=C.gb;
  for(int i=0;i<=C.dc;i++)for(int j=0;j<=C.dc-i;j++)K.bas.push_back({i,j});K.nb=K.bas.size();if((int)C.cv.size()!=4*K.nb)return bad("cv size");
  // -------- spectral part --------
  int nx=C.nx,ny=C.ny,n1=nx+ny+1,n0=n1+1,nr=nx+ny+1;if((int)C.t0.size()!=n0*(n0+1)/2||(int)C.t1.size()!=n1*(n1+1)/2||(int)C.mu.size()!=nx+ny-1)return bad("sizes");
  if(nx<2||nx>4||C.nm<0||C.nm>4||ny-C.nm<1||ny-C.nm>2)return bad("function list");int ix[14][14],iy[14][14],n_=0;for(int i=0;i<n0;i++)for(int j=i;j<n0;j++)ix[i][j]=ix[j][i]=n_++;n_=0;for(int i=0;i<n1;i++)for(int j=i;j<n1;j++)iy[i][j]=iy[j][i]=n_++;const int iyy=nx+ny,iG=n0-1;
  auto mat=[&](I xi,I xi2,I lam,I w0)->vector<vector<I>>{ // w0*T0+lam*T1 in the coordinates (x-type, y-type, G); y=xi*X
    auto rd=[&](int p){return p==iyy?0:(p==iG?nr-1:p);};vector<vector<I>>M(nr,vector<I>(nr,I(0)));
    auto ad=[&](int p,int q,I c){int i=rd(p),j=rd(q);I f=(p==iyy&&q==iyy)?xi2:((p==iyy||q==iyy)?xi:I(1));I v=c*f;if(p==q)M[i][i]=M[i][i]+v;else if(i==j)M[i][i]=M[i][i]+I(2)*v;else{M[i][j]=M[i][j]+v;M[j][i]=M[j][i]+v;}};
    for(int p=0;p<n0;p++)for(int q=p;q<n0;q++)ad(p,q,w0*K.t0[ix[p][q]]);for(int p=0;p<n1;p++)for(int q=p;q<n1;q++)ad(p,q,lam*K.t1[iy[p][q]]);return M;};
  I z0=inv(K.c1),z1=inv(K.c0);I r(1);const int J=400;
  for(int j=2;j<=J;j+=2){r=-(r*I(j-1)/I(j));I lam((double)j*(j+1));auto M=mat(r,sq(r),lam,I(1));if(j==2){M.pop_back();for(auto&q:M)q.pop_back();}if(!pd(M))return bad("spectral matrix j="+to_string(j));}
  {double xb=mag(r);I Lam((double)(J+2)*(J+3));I gg=K.t0[ix[iG][iG]];if(!(gg.lo()>0))return bad("T0_GG");
   I tp[3][2]={{I(-xb),sq(I(xb))},{I(0),-sq(I(xb))},{I(xb),sq(I(xb))}};
   for(auto&t:tp)for(int e=0;e<2;e++){I tau=e?inv(Lam):I(0);auto M=mat(t[0],t[1],I(1),tau);
     // T1red + tau*(T0red - g g'/T0_GG), g=T0 column of G in reduced coordinates; g_0=p+q xi, (p+q xi)^2 = p^2+2pq xi+q^2 xi^2 : affine in (xi,xi^2) and in tau
     vector<vector<I>>B(nr-1,vector<I>(nr-1));I p=K.t0[ix[0][iG]],q=K.t0[ix[iyy][iG]],ig=inv(gg);auto gc=[&](int i){return i==0?p+q*t[0]:K.t0[ix[i][iG]];};
     for(int i=0;i<nr-1;i++)for(int k=0;k<nr-1;k++){I g2=(i==0&&k==0)?sq(p)+I(2)*p*q*t[0]+sq(q)*t[1]:gc(i)*gc(k);B[i][k]=M[i][k]-tau*ig*g2;}if(!pd(B))return bad("tail");}}
  // -------- degree zero and parameters --------
  auto Bf=[&](I t){return (t+I(2))/(I(2)*t*sq(I(1)+t));};
  I zc=z1-z0; // range of 1/c
  // <T>=m0^2<h(y-1/m0)^2> <= m0^2 H (V/4+ (1/c-1/m0)^2)
  double dz=mx(mag(z0-inv(K.m0)),mag(z1-inv(K.m0)));double Tb=(sq(K.m0)*H*(K.Vp*I(.25)*sq(z1)+sq(I(dz)))).hi();
  auto T0=[&](int p,int q){return K.t0[ix[p][q]];};
  I Y2=K.Vp*I(.25)*sq(z1)+sq(I(dz));if(ball)Y2=C.hase1?K.Vp*(I(.25)+I(dz)*K.e1):I(dz)*(inv(I(4)*K.e0)+I(dz)); // <(y-1/m0)^2>
  I Vx=ball&&!C.hase1?I(dz)*inv(K.e0):K.Vp; // bound for V (in the last ball sector V<=(1-1/c)/e0)
    // ranges [lo,hi] of the unknown means: x-type f<=q X^2, y-type f<=q (y-1/m0)^2 (monotone quotients, checked by hand)
    vector<I>lo_,hi_;I xa=K.a,xb_=K.b;auto c3=[&](I x){return I(100)*(x-I(1))*sq(sq(x))/sq(x+I(1));};auto c4=[&](I x){return I(1000)*sq((x-I(1))*sq(x)/(x+I(1)));};if(nx>2&&!(xa.lo()>.77))return bad("range of x");
    for(int i=1;i<nx+ny;i++){I l(0),h_(0);if(i==1){h_=Bf(inv(xb_))*Vx;}else if(i==2&&nx>2){l=c3(xa)*Vx;h_=c3(xb_)*Vx;}else if(i==3&&nx>3){h_=I(max(c4(xa).hi(),c4(xb_).hi()))*Vx;}else if(i==nx){h_=sq(K.m0)*inv(xa)*Y2;}
      else if(i>=nx+ny-C.nm){int m=i-(nx+ny-C.nm);I im=inv(K.m0);double mx_=mx(mag(xa-I(1)),mag(xb_-I(1))),my_=mx(mag(xa-im),mag(xb_-im)); // |mean|<=k max|x-1|^(i-1) max|y-1/m0|^(j-1) sqrt(<(x-1)^2><(y-1/m0)^2>), (x-1)^2<=b^4/(1+b)^2 X^2
        h_=I(MK[m])*(MI[m]>1?I(mx_):I(1))*(MJ[m]>1?I(my_):I(1))*isqrt(Vx*sq(sq(xb_))/sq(I(1)+xb_)*Y2);l=-h_;}else{l=I(100)*(xa-inv(K.m0))*Y2;h_=I(100)*(xb_-inv(K.m0))*Y2;}
      lo_.push_back(I(min(0.0,l.lo())));hi_.push_back(I(max(0.0,h_.hi())));}
    for(auto&t:C.nu)if(t.lo()<0&&t.hi()!=0)return bad("sign nu");
  if(!ball){
    // for fixed means the rest is affine in (A,s^2A); at every vertex: matrix in (1,means) positive definite after subtracting sum nu (m-lo)(hi-m)
    for(I A_:{K.Am,K.Ap})for(I s2:{sq(C.u),sq(C.v)}){I G5=s2*A_,mG_=G5-K.gb;int k=nx+ny-1;vector<vector<I>>M(k+1,vector<I>(k+1));M[0][0]=K.m3*(A_-I(1))+K.m5*(G5-I(1))+K.k0;
      for(int i=0;i<k;i++){M[0][0]=M[0][0]+C.nu[i]*lo_[i]*hi_[i];M[0][i+1]=M[i+1][0]=I(.5)*K.mu[i]+T0(i+1,iG)*mG_-I(.5)*C.nu[i]*(lo_[i]+hi_[i]);for(int j=0;j<k;j++)M[i+1][j+1]=T0(i+1,j+1);M[i+1][i+1]=M[i+1][i+1]+C.nu[i];}
      if(!pd(M))return bad("parameter vertex");}
  }else{
    if(!(C.m0.lo()==1&&C.m0.hi()==1&&C.gb.lo()==1&&C.gb.hi()==1))return bad("ball constants");for(const char*q:{"m3","m5","k0"})if(s[q].lo()!=0||s[q].hi()!=0)return bad("ball linear terms");for(auto&t:C.mu)if(t.lo()!=0||t.hi()!=0)return bad("ball mu");if(C.P1[1].empty())return bad("ball basis");if(s["nuG"].lo()<0)return bad("nuG");
    // T0 on (means,G)+diag(nu) positive definite: m'T0m >= -sum nu m^2 >= -cost*V   (last sector: >= -cost*(1-1/c))
    int k=nx+ny-1;vector<vector<I>>M(k+1,vector<I>(k+1));auto id=[&](int i){return i<k?i+1:iG;};for(int i=0;i<=k;i++){for(int j=0;j<=k;j++)M[i][j]=T0(id(i),id(j));M[i][i]=M[i][i]+(i<k?C.nu[i]:s["nuG"]);}if(!pd(M))return bad("T0 on the means");
    I cost(0);for(int i=0;i<k;i++){I m=I(max(mag(lo_[i]),mag(hi_[i])));cost=cost+C.nu[i]*sq(m);}I mg=(j1f(L)+g1f(H))*Vx;cost=cost+s["nuG"]*sq(mg);cost=cost/(C.hase1?K.Vp:I(dz)); // m_f <= m*(V/Vp) resp. m*(1-1/c)/dz
    if(!((C.thV-cost).lo()>0))return bad("thV");
    // mX from d/du Phi(1+u,1+u,1+u,1+u)=0
    K.g1c=I(1);K.g2c=I(1);K.g2d=I(0);K.dc=I(0);K.mX=I(0);T2 xt(I(1),I(1),I(0)),zero(0.0);XY<T2>e=evXY<T2>(K,xt,zero);T2 d=e.P0+NX<T2>(K,xt,xt,zero)+NY<T2>(K,xt,xt);K.mX=I(.5)*d.d; // X'(1)=-2
    if(mag(d.v)>1e-9)return bad("value at the ball");
    if(mag(K.mX-s["mX0"])>1e-3)return bad("mX differs");
  }
  // -------- curvature measures --------
  for(int i=0;i<8;i++){double p=C.a.lo()+(C.b.hi()-C.a.lo())*i/8,q=C.a.lo()+(C.b.hi()-C.a.lo())*(i+1)/8;for(int j=0;j<4;j++)if(!measure_ok(K,I(p,q),I(j/4.0,(j+1)/4.0),0))return bad("measure");}
  // -------- pointwise part --------
  ncell=nsub=ntot=0;worst=-1e300;double A0=C.a.lo(),B0=C.b.hi();int NXc=16,NO=8;vector<double>gx;for(int i=0;i<=NXc;i++)gx.push_back(i==NXc?B0:A0+(B0-A0)*i/NXc);
  if(ball){gx.clear();double r0=.012;gx={A0};int m=8;for(int i=1;i<m;i++)gx.push_back(A0+(1-r0-A0)*i/m);gx.push_back(1-r0);gx.push_back(1+r0);for(int i=1;i<m;i++)gx.push_back(1+r0+(B0-1-r0)*i/m);gx.push_back(B0);}
  int ncp=(K.c1-K.c0).hi()>0?3:1;Ctx KK[3];for(int cp=0;cp<ncp;cp++){Ctx&k=KK[cp];k=K;k.g1c=cp==0?K.c0:(cp==1?I(.5)*(K.c0+K.c1):K.c1);k.g2c=cp==0?sq(K.c0):(cp==1?K.c0*K.c1:sq(K.c1));k.g2d=cp==1?-(I(.25)*sq(K.c1-K.c0)):I(0);k.dc=cp==0?I(0):(cp==1?I(.5)*(K.c1-K.c0):K.c1-K.c0);}
  // ball certificates: c=1 alone (double zero at the ball), then the other two points; otherwise all points together
  for(int gr=0;gr<(ball&&ncp>1?2:1);gr++){int f=gr;NC=ball?(gr?2:1):ncp;for(int i=0;i<NC;i++)KC[i]=&KK[f+i];ballpt=ball&&gr==0;ncell=0;
  for(size_t i=0;i+1<gx.size();i++)for(int j=0;j<NO;j++){double o0=j?pow(2.0,j-NO):0.0,o1=pow(2.0,j+1-NO);if(!cell(KK[f],gx[i],gx[i+1],o0,o1,0))return bad("pointwise c-group "+to_string(gr)+" x in ["+to_string(gx[i])+","+to_string(gx[i+1])+"] omega "+to_string(o0)+where);}ntot+=ncell;}
  if(verb)printf("   cells %ld subintervals %ld worst %.3e\n",ntot,nsub,worst);return true;}

int main(int argc,char**argv){fesetround(FE_UPWARD);bool verb=argc>2;ifstream in(argv[1]);string t;int n=0,ok=0;
  while(in>>t){if(t[0]=='#'){string r;getline(in,r);continue;}if(t!="CERT"){fprintf(stderr,"format\n");return 2;}Cert C;auto rd=[&](){string q;in>>q;return parse(q);};in>>C.id>>C.kind;C.k0=rd();C.k1=rd();C.u=rd();C.v=rd();
    if(C.kind=="empty"){n++;why="";bool r=check(C,verb);if(r)ok++;printf("cert %s empty %s %s\n",C.id.c_str(),r?"ok":"FAILED",why.c_str());continue;}C.a=rd();C.b=rd();C.m0=rd();C.d0=rd();C.gb=rd();in>>C.dc>>C.d1>>C.d2;C.e0=rd();string q;in>>q;C.hase1=q!="none";C.e1=C.hase1?parse(q):I(0);C.thV=rd();
    {string ln;getline(in,ln);getline(in,ln);istringstream ls(ln);ls>>C.nx>>C.ny;if(!(ls>>C.nm))C.nm=0;C.ny+=C.nm;}{int n1=C.nx+C.ny+1,n0=n1+1;for(int i=0;i<n0*(n0+1)/2;i++)C.t0.push_back(rd());for(int i=0;i<n1*(n1+1)/2;i++)C.t1.push_back(rd());for(int i=0;i<C.nx+C.ny-1;i++)C.mu.push_back(rd());for(int i=0;i<C.nx+C.ny-1;i++)C.nu.push_back(rd());}for(auto s:LN)C.s[s]=rd();
    auto fac=[](int m){double r=1;for(int i=2;i<=m;i++)r*=i;return r;};for(int g=0;g<2;g++){int m;in>>m;for(int i=0;i<m;i++){int part;Tri T_;in>>part>>T_.i>>T_.j>>T_.k;I c=rd();T_.c=c*I(fac(T_.i+T_.j+T_.k)/(fac(T_.i)*fac(T_.j)*fac(T_.k)));(g?C.P2:C.P1)[part].push_back(T_);}}
    int m;in>>m;for(int i=0;i<m;i++)C.cv.push_back(rd());
    {auto pos=in.tellg();string w;if(in>>w&&w=="AX"){int na;in>>na;for(int i=0;i<na;i++){Cert::Ax A;string kd;int q_;in>>kd;A.kind=kd[0];A.val=rd();A.al=rd();A.be=rd();in>>q_;for(int j=0;j<q_;j++){I e=rd(),b=rd();A.eb.push_back({e,b});}C.ax.push_back(A);}}else{in.clear();in.seekg(pos);}}
    n++;why="";bool r=check(C,verb);if(r)ok++;printf("cert %s %s %s %s\n",C.id.c_str(),C.kind.c_str(),r?"ok":"FAILED",why.c_str());fflush(stdout);}
  printf("verified %d of %d\n",ok,n);return ok==n?0:1;}
