// Curated by Paata Ivanisvili
// Rigorous check of the pointwise condition (P): for i=0,1 the quadratic form -B_i(x;1,d,t,Y,v) is positive definite for all x in [xg_0,xg_G]  (interval arithmetic, directed rounding).
// compile: g++ -O2 -frounding-math -ffp-contract=off -o vp3 vp3.cpp ; usage: ./vp3 < certs.txt > vp.txt
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
#include <string>
#include <cstring>
using namespace std;
// interval [-m,h]; rounding mode upward during the whole verification
struct I{ double m,h; I():m(0),h(0){} I(double x):m(-x),h(x){} I(double lo,double hi):m(-lo),h(hi){} double lo()const{return -m;} double hi()const{return h;} };
static inline I operator+(const I&a,const I&b){ I r; r.m=a.m+b.m; r.h=a.h+b.h; return r; }
static inline I operator-(const I&a){ I r; r.m=a.h; r.h=a.m; return r; }
static inline I operator-(const I&a,const I&b){ I r; r.m=a.m+b.h; r.h=a.h+b.m; return r; }
static inline I operator*(const I&a,const I&b){ double al=-a.m,bl=-b.m; I r; r.h=max(max(a.h*b.h,al*bl),max(a.h*bl,al*b.h)); r.m=max(max((-a.h)*b.h,a.m*bl),max((-a.h)*bl,a.m*b.h)); return r; }
static inline I inv(const I&a){ if(!(a.lo()>0||a.hi()<0)) return I(-INFINITY,INFINITY); I r; r.h=1.0/a.lo(); r.m=(-1.0)/a.hi(); return r; }
static inline I operator/(const I&a,const I&b){ return a*inv(b); }
static inline double sqdn(double x){ double s=sqrt(x); /*rounded up*/ s=nextafter(nextafter(s,-1.0),-1.0); return s<0?0:s; }
static inline I sqrtI(const I&a){ double l=max(a.lo(),0.0),u=max(a.hi(),0.0); I r; r.h=sqrt(u); r.m=-sqdn(l); return r; }
static inline I meet(const I&a,const I&b){ I r; r.m=min(a.m,b.m); r.h=min(a.h,b.h); return r; }
static inline bool fin(const I&a){ return isfinite(a.m)&&isfinite(a.h); }
// function of x on a box: v = range, d = range of the derivative, c = value at the centre
struct T{ I v,d,c; T(){} T(double x):v(x),d(0.0),c(x){} T(const I&x):v(x),d(0.0),c(x){} };
static inline T operator+(const T&a,const T&b){ T r; r.v=a.v+b.v; r.d=a.d+b.d; r.c=a.c+b.c; return r; }
static inline T operator-(const T&a,const T&b){ T r; r.v=a.v-b.v; r.d=a.d-b.d; r.c=a.c-b.c; return r; }
static inline T operator-(const T&a){ T r; r.v=-a.v; r.d=-a.d; r.c=-a.c; return r; }
static inline T operator*(const T&a,const T&b){ T r; r.v=a.v*b.v; r.d=a.d*b.v+a.v*b.d; r.c=a.c*b.c; return r; }
static inline T operator*(double s,const T&b){ I a(s); T r; r.v=a*b.v; r.d=a*b.d; r.c=a*b.c; return r; }
static inline T invT(const T&a){ T r; r.v=inv(a.v); r.d=-(r.v*r.v*a.d); r.c=inv(a.c); return r; }
static inline T operator/(const T&a,const T&b){ return a*invT(b); }
static inline T sqrtT(const T&a){ T r; r.v=sqrtI(a.v); r.c=sqrtI(a.c); r.d=a.d/(I(2.0)*r.v); return r; }
static T powT(const T&x,int a){ if(a<0) return invT(powT(x,-a)); T r(1.0),b=x; bool first=true; while(a){ if(a&1){ if(first){r=b;first=false;} else r=r*b; } a>>=1; if(a) b=b*b; } return r; }
static I DX; // X - centre
static inline I range(const T&a){ I q=a.c+a.d*DX; if(!fin(q)) return a.v; return meet(a.v,q); }
struct Cert{ double lg,hg; bool sl; int nT; vector<int> dk; vector<vector<double>> dl; vector<vector<vector<double>>> Tm; int cov,n,k,p,nz,nf,G,npx,npb; double cell[4]; double c[2],r,R; vector<int> ex,px,pb; vector<double> cen,T0,T1,SG,QQ,lin,psi,bb,y0,xiz,xif,xg; double m3[2],m5[2],k0[2],N,gY[2],om,kg,psi0; vector<vector<double>> loc,u,l,fl; int isp; double sp[6]; bool near; vector<I> L0i; } C;
static bool rd(double&x){ return scanf("%lf",&x)==1; }
static bool rv(vector<double>&v,int n){ v.resize(n); for(auto&x:v) if(!rd(x)) return false; return true; }
static bool ri(vector<int>&v,int n){ v.resize(n); for(auto&x:v) if(scanf("%d",&x)!=1) return false; return true; }
static bool readCert(){ int ch; while((ch=getchar())!=EOF){ if(ch=='#'){ while((ch=getchar())!=EOF&&ch!='\n'); } else if(ch>' '){ ungetc(ch,stdin); break; } }
  if(scanf("%d %d %d %d %d %d %d %d %d %d",&C.cov,&C.n,&C.k,&C.p,&C.nz,&C.nf,&C.G,&C.npx,&C.npb,&C.nT)!=10) return false; bool ok=true; for(int i=0;i<4;i++) ok=ok&&rd(C.cell[i]); ok=ok&&rd(C.c[0])&&rd(C.c[1])&&rd(C.r)&&rd(C.R)&&rd(C.lg)&&rd(C.hg); C.sl=(C.cov==3); if(C.sl) C.cov=1;
  ok=ok&&ri(C.ex,C.k)&&rv(C.cen,C.k)&&rv(C.T0,C.k*C.k)&&rv(C.T1,C.k*C.k)&&rv(C.SG,C.k*C.p)&&rv(C.QQ,C.p*C.p)&&rv(C.lin,2*(C.p+1)); for(int i=0;i<2;i++) ok=ok&&rd(C.m3[i]); for(int i=0;i<2;i++) ok=ok&&rd(C.m5[i]); for(int i=0;i<2;i++) ok=ok&&rd(C.k0[i]);
  ok=ok&&rd(C.N)&&rd(C.gY[0])&&rd(C.gY[1])&&rd(C.om)&&rd(C.kg)&&ri(C.px,C.npx)&&rd(C.psi0)&&rv(C.psi,C.npx)&&ri(C.pb,C.npb)&&rv(C.bb,C.npb)&&rv(C.y0,C.npb)&&rv(C.xiz,C.nz)&&rv(C.xif,C.nf)&&rv(C.xg,C.G+1);
  C.loc.assign(7,{}); for(auto&v:C.loc) ok=ok&&rv(v,C.G+1); C.u.assign(C.nz,{}); C.l.assign(C.nz,{}); C.fl.assign(C.nf,{}); for(auto&v:C.u) ok=ok&&rv(v,C.G+1); for(auto&v:C.l) ok=ok&&rv(v,C.G+1); for(auto&v:C.fl) ok=ok&&rv(v,C.G+1); C.dk.assign(C.nT,0); C.dl.assign(C.nT,{}); C.Tm.assign(C.nT,{}); for(int q=0;q<C.nT;q++){ int nl=0; ok=ok&&scanf("%d %d",&C.dk[q],&nl)==2; if(!ok) exit(3); ok=ok&&rv(C.dl[q],2*nl); C.Tm[q].assign(nl,{}); for(auto&v:C.Tm[q]) ok=ok&&rv(v,C.G+1); } C.near=(C.cov==2); C.isp=-5; if(C.near){ C.cov=0; ok=ok&&scanf("%d",&C.isp)==1; for(int i=0;i<6;i++) ok=ok&&rd(C.sp[i]); } if(!ok) exit(3); return true; }
static bool structure(){ if(C.near){ if(C.c[0]!=1||!(C.c[1]>1)||C.isp<1||C.isp+1>C.G||C.xg[C.isp]!=1.0||!(C.m3[0]<=0)||C.k0[0]!=C.m3[0]) return false; for(double q:C.cen) if(q!=1.0) return false; for(double q:C.y0) if(q!=0) return false; for(int a:C.ex) if(a<=0) return false; } if(C.n<7||C.k<2||C.ex[0]!=C.n-1||C.ex[1]!=C.n+2||C.cen[0]!=1.0||!(C.N>0)||!(C.r>0&&C.r<C.R)||!(C.c[0]<=C.c[1])||!(C.c[0]>=1)||!(C.om>=0)||!(C.kg>=0)) return false; if(!C.cov&&(C.om!=0||C.kg!=0||C.gY[0]!=0||C.gY[1]!=0||C.m5[0]!=0||C.m5[1]!=0)) return false;
  int k=C.k,p=C.p; if(p!=2+(C.cov?1:0)+C.nz+C.nf+C.nT) return false; if(C.nT>0&&!C.cov) return false; if(k<2+C.nT) return false; for(int q=0;q<C.nT;q++){ if(C.dk[q]<2||C.ex[k-C.nT+q]!=C.n+2*C.dk[q]) return false; for(auto&v:C.Tm[q])for(double w:v) if(!(w>=0)) return false; } for(int i=0;i<k;i++)for(int j=0;j<k;j++) if(C.T0[i*k+j]!=C.T0[j*k+i]||C.T1[i*k+j]!=C.T1[j*k+i]) return false; for(int i=0;i<p;i++)for(int j=0;j<p;j++) if(C.QQ[i*p+j]!=C.QQ[j*p+i]) return false;
  if(C.cov&&C.SG[1*p+2]!=0) return false; for(auto&v:C.loc)for(double q:v) if(!(q>=0)) return false; for(auto&v:C.u)for(double q:v) if(!(q>=0)) return false; for(auto&v:C.l)for(double q:v) if(!(q>=0)) return false; for(auto&v:C.fl)for(double q:v) if(!(q>=0)) return false;
  for(double q:C.xiz) if(!(q>0&&q<1)) return false; for(double q:C.xif) if(!(q>0&&q<1)) return false; for(int i=0;i<C.G;i++) if(!(C.xg[i]<C.xg[i+1])) return false; return true; }
// lin coefficients as intervals; near the ball the coefficients at c=1 are defined by lin_d=m b(1)-eta1+lam1, m lin_0=lin_d+n m3, the others 0; psi0=-sum psi
static vector<I> LN[2]; static I PS0;
static void prep(){ int p=C.p; for(int i=0;i<2;i++){ LN[i].assign(p+1,I(0.0)); for(int j=0;j<=p;j++) LN[i][j]=I(C.lin[j*2+i]); } PS0=I(C.psi0); if(C.near){ I b1(0.0),s(0.0); for(double q:C.bb) b1=b1+I(q); for(double q:C.psi) s=s+I(q); PS0=-s; I ld=I((double)(C.n-1))*b1-I(C.sp[0])+I(C.sp[1]); for(int j=0;j<=p;j++) LN[0][j]=I(0.0); LN[0][1]=ld; LN[0][0]=(ld+I((double)C.n)*I(C.m3[0]))/I((double)(C.n-1)); } }
static long nbox=0; static double worst=1e300; static double dgu=0;
// positivity of b and y0 on the box is checked too. returns 1 if verified, 0 if undecided
static int boxcheck(double xl,double xu,int seg){ int n=C.n,m=n-1,k=C.k,p=C.p; double xm=0.5*(xl+xu); if(xm<xl)xm=xl; if(xm>xu)xm=xu; DX=I(xl,xu)-I(xm); T x; x.v=I(xl,xu); x.d=I(1.0); x.c=I(xm); T one(1.0);
  T xi=invT(x); auto P=[&](int a){ return a>=0? powT(xi,a): powT(x,-a); }; // x^(-a)
  T f=P(m), rn=P(n), gg=P(n+2); vector<T> g(k),dg(k); for(int i=0;i<k;i++){ T q=P(C.ex[i]); g[i]=q-T(C.cen[i]); dg[i]=(double)(-C.ex[i])*(q*xi); }
  T Rx=T(C.R)*x, rx=T(C.r)*x; T S=T((double)(n-3))+2.0*(Rx*Rx); T w1=one+f;
  // b_- = c0/J, J=min(R, r^2 x+sqrt((R^2-r^2)(1-r^2x^2)))
  T bm,Jt; { T q=one-rx*rx; I RR=I(C.R)*I(C.R)-I(C.r)*I(C.r); T J; if(q.v.lo()>1e-4){ J=T(C.r)*rx+sqrtT(T(RR)*q); } else { I qv=q.v; if(qv.m>0) qv.m=0; if(qv.h<0) qv.h=0; I s=sqrtI(RR*qv); I jv=I(C.r)*rx.v+s; J.v=jv; J.c=jv; J.d=I(-INFINITY,INFINITY); I qc=q.c; if(qc.m>0) qc.m=0; if(qc.h<0) qc.h=0; J.c=I(C.r)*rx.c+sqrtI(RR*qc); }
    bm=T(C.c[0])/J; Jt=J; T b2=T(C.c[0])/T(C.R); if(!(J.v.hi()<=C.R)){ bm=b2; Jt=T(C.R); } /* b2 is always a valid lower bound */ }
  T tt=(x-T(C.xg[seg]))/(T(I(C.xg[seg+1])-I(C.xg[seg]))); { if(tt.v.m>0) tt.v.m=0; if(tt.v.h>1) tt.v.h=1; if(tt.c.m>0) tt.c.m=0; if(tt.c.h>1) tt.c.h=1; }
  auto L=[&](const vector<double>&a){ T q=T(a[seg])+T(I(a[seg+1])-I(a[seg]))*tt; if(q.v.m>0) q.v.m=0; if(q.c.m>0) q.c.m=0; return q*w1; };
  bool spec=C.near&&(seg==C.isp-1||seg==C.isp); T ux=x-one; if(spec){ if(seg==C.isp-1){ if(ux.v.h>0) ux.v.h=0; } else if(ux.v.m>0) ux.v.m=0; }
  auto Z=[&](const T&q){ return spec? T(0.0):q; };
  T Si=invT(S); T eta=L(C.loc[0]),lam=L(C.loc[1]),gam=L(C.loc[2]),mu=L(C.loc[3]),be=L(C.loc[4])*Si,be2=L(C.loc[5])*Si,be3=L(C.loc[6])*Si; if(spec){ int sd=seg==C.isp?1:0; eta=T(C.sp[0])+C.sp[2+sd]*ux; lam=T(C.sp[1])+C.sp[4+sd]*ux; if(eta.v.lo()<0||lam.v.lo()<0) return 0; gam=mu=be=be2=be3=T(0.0); }
  T psi(PS0),dpsi(0.0),b(0.0),db(0.0),y(0.0),dy(0.0); for(int i=0;i<C.npx;i++){ T q=P(C.px[i]); psi=psi+C.psi[i]*q; dpsi=dpsi+((double)(-C.px[i]))*(C.psi[i]*(q*xi)); } for(int i=0;i<C.npb;i++){ T q=P(C.pb[i]); T dq=((double)(-C.pb[i]))*(q*xi); b=b+C.bb[i]*q; db=db+C.bb[i]*dq; y=y+C.y0[i]*q; dy=dy+C.y0[i]*dq; }
  if(range(b).lo()<0||range(y).lo()<0) return 0;
  T T1y(0.0); for(int i=0;i<k;i++){ T s(0.0); for(int j=0;j<k;j++) s=s+C.T1[i*k+j]*dg[j]; T1y=T1y+s*dg[i]; }
  vector<T> H; H.push_back(T(0.0)); I N4=I(4.0)*I(C.N); for(int i=0;i<2;i++) for(int z=0;z<2;z++){ if(i==1&&C.c[1]==C.c[0]) continue; T w= z? T(0.0): T(C.c[i])*x-bm; T a=dpsi+b+C.c[i]*eta; H.push_back(T1y-(db*w+C.c[i]*b+dy)+a*a/T(N4)); }
  if(spec){ for(auto&h:H) if(range(h).hi()>0) return 0; H.resize(1); }
  T hx=T(inv(I(C.r)*I(C.r)))-x*x; T ob=one-bm; int iv=C.cov?3:2;
  for(int i=0;i<2;i++){ if(i==1&&C.c[1]==C.c[0]) break; double c=C.c[i]; T cx=c*x,w0=cx-one; T M(0.0); for(int a=0;a<k;a++){ T s(0.0); for(int j=0;j<k;j++) s=s+C.T0[a*k+j]*g[j]; M=M+s*g[a]; }
    M=M+T(LN[i][0])*(f-one)-C.m3[i]*rn-C.m5[i]*gg+T(C.k0[i])+T(I(C.kg)*(I(dgu)*I(dgu)))+((double)m)*(x*(b*w0+y))-eta*w0+lam*w0+gam*ob*w0+mu*(one-T(c)/Jt)+be*S+be2*S*w0+be3*S*ob;
    vector<T> e(p); for(int j=0;j<p;j++){ T s=T(LN[i][j+1]*I(0.5)); for(int a=0;a<k;a++) if(C.SG[a*p+j]!=0) s=s+C.SG[a*p+j]*g[a]; e[j]=s; }
    e[0]=e[0]+0.5*(gam*(w0-ob)-((double)m)*(x*b)-eta*(cx-T(2.0))-lam+mu+be*S+be2*(S*w0-S)+be3*(S*ob+S)); e[1]=e[1]+0.5*(psi-be-be2*w0-be3*ob); if(C.cov) e[2]=e[2]+C.gY[i]*g[1];
    for(int j=0;j<C.nz;j++){ T uj=Z(L(C.u[j])),lj=Z(L(C.l[j])); M=M+uj*(cx/T(C.xiz[j])-one)+lj*T(I(1.0)-I(c)/I(C.R)); e[iv+j]=e[iv+j]+0.5*(lj-uj); }
    for(int j=0;j<C.nf;j++){ T fj=Z(L(C.fl[j])); T low; double q=C.xif[j]; if(rx.v.hi()<q-1e-9){ T den=q*rx+sqrtT(one-rx*rx)*T(sqrtI(I(1.0)-I(q)*I(q))); low=powT(T(C.r)/den,m); } else low=powT(T(C.r),m); M=M+fj*(one-low); e[iv+C.nz+j]=e[iv+C.nz+j]+0.5*fj; }
    for(int q=0;q<C.nT;q++){ int jT=p-C.nT+q,iD=k-C.nT+q; M=M-T(LN[i][jT+1])*g[iD]; for(size_t j=0;j<C.Tm[q].size();j++){ T t=L(C.Tm[q][j]); double al=C.dl[q][2*j],bl=C.dl[q][2*j+1]; M=M+t*T(I(al)*I(c)+I(bl)-I(C.cen[iD])); e[0]=e[0]+0.5*(bl*t); e[jT]=e[jT]-0.5*t; } }
    if(spec&&i==0){ // c=1: first row and column divided by u=x-1 (exact division)
      auto dq=[&](int a){ T s(0.0); if(a>0){ T q=xi; for(int j=1;j<=a;j++){ s=s-q; q=q*xi; } } else if(a<0){ T q(1.0); for(int j=0;j<-a;j++){ s=s+q; q=q*x; } } return s; }; // (x^-a-1)/u
      auto dq2=[&](int a){ T s(0.0),q=xi; for(int j=1;j<=a;j++){ s=s+((double)(a+1-j))*q; q=q*xi; } return s; };  // (x^-a-1+a u)/u^2, a>0
      int sd=seg==C.isp?1:0; T es(C.sp[2+sd]),ls(C.sp[4+sd]); vector<T> gq(k); for(int a=0;a<k;a++) gq[a]=dq(C.ex[a]); T xb(0.0); for(int a=0;a<C.npb;a++) xb=xb+C.bb[a]*dq(C.pb[a]-1); T ps(0.0); for(int a=0;a<C.npx;a++) ps=ps+C.psi[a]*dq(C.px[a]);
      M=T(LN[0][0])*dq2(m)-C.m3[0]*dq2(n)+((double)m)*xb-es+ls; for(int a=0;a<k;a++){ T s(0.0); for(int j=0;j<k;j++) s=s+C.T0[a*k+j]*gq[j]; M=M+s*gq[a]; }
      for(int j=0;j<p;j++){ T s(0.0); for(int a=0;a<k;a++) if(C.SG[a*p+j]!=0) s=s+C.SG[a*p+j]*gq[a]; e[j]=s; } e[0]=e[0]+0.5*(es-((double)m)*xb-eta-ls); e[1]=e[1]+0.5*ps; }
    vector<T> A(p*p); for(int a=0;a<p;a++)for(int j=0;j<p;j++) A[a*p+j]=T(C.QQ[a*p+j]); A[0]=A[0]+eta-gam-be2*S+be3*S; T dt=0.5*(be2-be3-T(C.N)); A[1]=A[1]+dt; A[p]=A[p]+dt; if(C.cov) A[2*p+2]=A[2*p+2]-C.om*gg;
    // form -B: M00=-M, e->-e, A->-A. Cholesky factor of the centre (floating point), then interval verification
    vector<double> Ac(p*p),Lc(p*p,0.0),Li(p*p,0.0),ec(p),yv(p); for(int a=0;a<p*p;a++) Ac[a]=-0.5*(A[a].c.lo()+A[a].c.hi()); for(int a=0;a<p;a++) ec[a]=-0.5*(e[a].c.lo()+e[a].c.hi());
    for(int a=0;a<p;a++)for(int j=0;j<=a;j++){ double s=Ac[a*p+j]; for(int q=0;q<j;q++) s-=Lc[a*p+q]*Lc[j*p+q]; if(a==j){ if(!(s>0)) return 0; Lc[a*p+a]=sqrt(s);} else Lc[a*p+j]=s/Lc[j*p+j]; }
    for(int a=0;a<p;a++){ Li[a*p+a]=1/Lc[a*p+a]; for(int j=0;j<a;j++){ double s=0; for(int q=j;q<a;q++) s-=Lc[a*p+q]*Li[q*p+j]; Li[a*p+j]=s/Lc[a*p+a]; } }
    // y = A^{-1} e
    { vector<double> h(p); for(int a=0;a<p;a++){ double s=0; for(int j=0;j<=a;j++) s+=Li[a*p+j]*ec[j]; h[a]=s; } for(int a=0;a<p;a++){ double s=0; for(int q=a;q<p;q++) s+=Li[q*p+a]*h[q]; yv[a]=s; } }
    vector<I> AI(p*p); for(int a=0;a<p*p;a++) AI[a]=-range(A[a]);
    // W=Li*A*Li^T
    vector<I> B1(p*p),W(p*p); for(int a=0;a<p;a++)for(int j=0;j<p;j++){ I s(0.0); for(int q=0;q<=a;q++) s=s+I(Li[a*p+q])*AI[q*p+j]; B1[a*p+j]=s; } for(int a=0;a<p;a++)for(int j=0;j<p;j++){ I s(0.0); for(int q=0;q<=j;q++) s=s+B1[a*p+q]*I(Li[j*p+q]); W[a*p+j]=s; }
    double del=1e300; for(int a=0;a<p;a++){ double s=0; for(int j=0;j<p;j++) if(j!=a) s+=max(fabs(W[a*p+j].lo()),fabs(W[a*p+j].hi())); double q=-(s-W[a*p+a].lo()); if(!(q>0.05)) return 0; del=min(del,q); } if(!(del>0.05)) return 0;
    // residual rho=e-Ay (with signs: e'=-e, A'=-A): rho = -e + A y
    double rr=0; { vector<I> rho(p); for(int a=0;a<p;a++){ T s=-e[a]; for(int j=0;j<p;j++) s=s+yv[j]*A[a*p+j]; rho[a]=range(s); } I s2(0.0); for(int a=0;a<p;a++){ I s(0.0); for(int j=0;j<=a;j++) s=s+I(Li[a*p+j])*rho[j]; double q=max(fabs(s.lo()),fabs(s.hi())); if(!isfinite(q)) return 0; rr=rr+q*q; } rr=rr/del; }
    // q = M00' - 2 y.e' + y'A'y with M00'=-M, e'=-e, A'=-A
    T q=-M; for(int a=0;a<p;a++) q=q+(2.0*yv[a])*e[a]; for(int a=0;a<p;a++)for(int j=0;j<p;j++){ T s=yv[j]*A[a*p+j]; q=q-yv[a]*s; }
    for(auto&h:H){ T s=q-h*hx; double lo=range(s).lo(); double val=-(rr-lo); if(!(val>0)) return 0; double sc=1+f.v.hi(); worst=min(worst,val/(sc*sc)); } }
  return 1; }
static bool run(double xl,double xu,int seg,long maxb){ vector<pair<double,double>> st; st.push_back({xl,xu}); while(!st.empty()){ auto q=st.back(); st.pop_back(); if(++nbox>maxb) { printf("  too many boxes, x in [%.6f,%.6f]\n",q.first,q.second); return false; } if(boxcheck(q.first,q.second,seg)) continue; double md=0.5*(q.first+q.second); if(!(q.second-q.first>1e-9)){ printf("  FAIL near x=%.8f (rho=%.5f)\n",md,1/md); return false; } st.push_back({md,q.second}); st.push_back({q.first,md}); } return true; }
int main(int argc,char**argv){ long maxb=argc>1?atol(argv[1]):2000000; int id=0,good=0; fesetround(FE_UPWARD); volatile double a1=1.0,a3=3.0; I t=I(a1)/I(a3); if(!(t.lo()<t.hi())) { printf("directed rounding does not work\n"); return 4; } fesetround(FE_TONEAREST); printf("# Curated by Paata Ivanisvili\n");
  while(readCert()){ fesetround(FE_UPWARD); nbox=0; worst=1e300; prep(); bool ok=structure(); if(!ok) printf("  structure fails\n");
    if(C.cov){ I hi=I(C.hg)-I(C.cen[1]),lo=I(C.cen[1])-I(C.lg); dgu=max(hi.hi(),lo.hi()); if(dgu<0) dgu=0; }   // |E rho^(n+2)-cen_1|<=dgu as lg<=E rho^(n+2)<=hg
    for(int s=0;s<C.G&&ok;s++) ok=run(C.xg[s],C.xg[s+1],s,maxb); fesetround(FE_TONEAREST);
    printf("%d %s n=%d cell=[%.17g,%.17g,%.17g,%.17g] c=[%.17g,%.17g] r=%.17g R=%.17g g=[%.17g,%.17g] x=[%.17g,%.17g] : %s boxes=%ld margin=%.3e\n",id,C.near?"near":(C.sl?"sl":(C.cov?"cov":"bal")),C.n,C.cell[0],C.cell[1],C.cell[2],C.cell[3],C.c[0],C.c[1],C.r,C.R,C.lg,C.hg,C.xg[0],C.xg[C.G],ok?"P_VERIFIED":"P_FAILED",nbox,worst); fflush(stdout); id++; good+=ok; }
  printf("certificates: %d, P verified: %d\n",id,good); return id==good?0:1; }
