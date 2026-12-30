// Curated by Paata Ivanisvili
// certificate format 4 (covariance position, cells in the coordinates C, r0=s L0(C)): reader and structural checks
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
#include <string>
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
enum { ETA=0,LAM,GAM,MU,BETA,B4,ZC,YU,YL,NLOC };
struct Cert{ int n,k,p,nz,nf,G,npx,npb,nT; double cell[4],c[2],r,R,lg,hg,hs,q0,q1; vector<int> ex,px,pb,dk; vector<double> cen,T0,T1,SG,QQ,lin,psi,bb,y0,xiz,xif,xg; double m3[2],m5[2],k0[2],N,gY[2],om,kg,pYY,pY1,p11,tj,yb[4],psi0; vector<vector<double>> loc,u,l,fl,dl,W; vector<vector<vector<double>>> Tm; };
static Cert C;
static bool rd(double&x){ return scanf("%lf",&x)==1&&isfinite(x); }
static bool rv(vector<double>&v,int n){ v.resize(n); for(auto&x:v) if(!rd(x)) return false; return true; }
static bool ri(vector<int>&v,int n){ v.resize(n); for(auto&x:v) if(scanf("%d",&x)!=1) return false; return true; }
static bool readCert(){ int ch; while((ch=getchar())!=EOF){ if(ch=='#'){ while((ch=getchar())!=EOF&&ch!='\n'); } else if(ch>' '){ ungetc(ch,stdin); break; } }
  int f; if(scanf("%d %d %d %d %d %d %d %d %d %d",&f,&C.n,&C.k,&C.p,&C.nz,&C.nf,&C.G,&C.npx,&C.npb,&C.nT)!=10) return false; if(f!=4||C.k<2||C.k>40||C.p<3||C.p>40||C.G<1||C.G>5000) exit(3); bool ok=true;
  for(double&q:C.cell) ok=ok&&rd(q); ok=ok&&rd(C.c[0])&&rd(C.c[1])&&rd(C.r)&&rd(C.R)&&rd(C.lg)&&rd(C.hg)&&rd(C.hs)&&rd(C.q0)&&rd(C.q1);
  ok=ok&&ri(C.ex,C.k)&&rv(C.cen,C.k)&&rv(C.T0,C.k*C.k)&&rv(C.T1,C.k*C.k)&&rv(C.SG,C.k*C.p)&&rv(C.QQ,C.p*C.p)&&rv(C.lin,2*(C.p+1)); for(double&q:C.m3) ok=ok&&rd(q); for(double&q:C.m5) ok=ok&&rd(q); for(double&q:C.k0) ok=ok&&rd(q);
  ok=ok&&rd(C.N)&&rd(C.gY[0])&&rd(C.gY[1])&&rd(C.om)&&rd(C.kg)&&rd(C.pYY)&&rd(C.pY1)&&rd(C.p11)&&rd(C.tj); for(double&q:C.yb) ok=ok&&rd(q);
  ok=ok&&ri(C.px,C.npx)&&rd(C.psi0)&&rv(C.psi,C.npx)&&ri(C.pb,C.npb)&&rv(C.bb,C.npb)&&rv(C.y0,C.npb)&&rv(C.xiz,C.nz)&&rv(C.xif,C.nf)&&rv(C.xg,C.G+1);
  C.loc.assign(NLOC,{}); C.u.assign(C.nz,{}); C.l.assign(C.nz,{}); C.fl.assign(C.nf,{}); for(auto*L:{&C.loc,&C.u,&C.l,&C.fl}) for(auto&v:*L) ok=ok&&rv(v,C.G+1);
  C.dk.assign(C.nT,0); C.dl.assign(C.nT,{}); C.W.assign(C.nT,{}); C.Tm.assign(C.nT,{}); for(int q=0;q<C.nT;q++){ int nl=0; ok=ok&&scanf("%d %d",&C.dk[q],&nl)==2; if(!ok) exit(3); ok=ok&&rv(C.dl[q],2*nl)&&rv(C.W[q],C.k+1); C.Tm[q].assign(nl,{}); for(auto&v:C.Tm[q]) ok=ok&&rv(v,C.G+1); }
  if(!ok) exit(3); return true; }
static bool nonneg(const vector<vector<double>>&L){ for(auto&v:L)for(double q:v) if(!(q>=0)) return false; return true; }
static bool structure(){ int k=C.k,p=C.p; if(C.n<7||C.ex[0]!=C.n-1||C.ex[1]!=C.n+2||C.cen[0]!=1.0||!(C.N>0)||!(C.r>0&&C.r<C.R)||!(C.c[0]<C.c[1])||!(C.c[0]>=1)||!(C.om>=0)||!(C.kg>=0)||!(C.q0>=0)||!(C.q1>=0)||!(C.lg<=C.hg)||!(C.hs>=1)) return false;
  if(p!=3+C.nz+C.nf||k<2+C.nT) return false; for(int q=0;q<C.nT;q++){ if(C.dk[q]<2||C.ex[k-C.nT+q]!=C.n+2*C.dk[q]) return false; if(!nonneg(C.Tm[q])) return false; }
  for(int i=0;i<k;i++)for(int j=0;j<k;j++) if(C.T0[i*k+j]!=C.T0[j*k+i]||C.T1[i*k+j]!=C.T1[j*k+i]) return false; for(int i=0;i<p;i++)for(int j=0;j<p;j++) if(C.QQ[i*p+j]!=C.QQ[j*p+i]) return false;
  if(C.SG[1*p+2]!=0) return false; if(!nonneg(C.loc)||!nonneg(C.u)||!nonneg(C.l)||!nonneg(C.fl)) return false; if(!(C.pYY>=0&&C.p11>=0)) return false; { I d=I(C.pYY)*I(C.p11)-I(C.pY1)*I(C.pY1); if(!(d.lo()>=0)&&!(C.pYY==0&&C.pY1==0)) return false; }
  for(double q:C.xiz) if(!(q>0&&q<1)) return false; for(double q:C.xif) if(!(q>0&&q<1)) return false; for(int i=0;i<C.G;i++) if(!(C.xg[i]<C.xg[i+1])) return false; if(!(C.xg[0]>0)) return false; return true; }
