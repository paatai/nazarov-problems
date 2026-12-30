// Curated by Paata Ivanisvili
// Rigorous check (L) of the affine bounds of the directional moments: for every cell C in [C1,C2], s in [u,v] and every line (a,b) of the certificate, T_k(e)=K_k rho^(n+2k)(e) <= a c + b z(e).
// By the extremal profile (plateau of length al, then the (n-1)st root affine from 1 to e at distance 1) this is an inequality in the two variables (al,e) for s=u and s=v.
// compile: g++ -O2 -frounding-math -ffp-contract=off -o vl3 vl3.cpp ; usage: ./vl3 < certs.txt > vl.txt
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
struct Cert{ double lg,hg; bool sl; int nT; vector<int> dk; vector<vector<double>> dl; vector<vector<vector<double>>> Tm; int cov,n,k,p,nz,nf,G,npx,npb; double cell[4]; double c[2],r,R; vector<int> ex,px,pb; vector<double> cen,T0,T1,SG,QQ,lin,psi,bb,y0,xiz,xif,xg; double m3[2],m5[2],k0[2],N,gY[2],om,kg,psi0; vector<vector<double>> loc,u,l,fl; int isp; double sp[6]; bool near; } C;
static bool rd(double&x){ return scanf("%lf",&x)==1; }
static bool rv(vector<double>&v,int n){ v.resize(n); for(auto&x:v) if(!rd(x)) return false; return true; }
static bool ri(vector<int>&v,int n){ v.resize(n); for(auto&x:v) if(scanf("%d",&x)!=1) return false; return true; }
static bool readCert(){ int ch; while((ch=getchar())!=EOF){ if(ch=='#'){ while((ch=getchar())!=EOF&&ch!='\n'); } else if(ch>' '){ ungetc(ch,stdin); break; } }
  if(scanf("%d %d %d %d %d %d %d %d %d %d",&C.cov,&C.n,&C.k,&C.p,&C.nz,&C.nf,&C.G,&C.npx,&C.npb,&C.nT)!=10) return false; bool ok=true; for(int i=0;i<4;i++) ok=ok&&rd(C.cell[i]); ok=ok&&rd(C.c[0])&&rd(C.c[1])&&rd(C.r)&&rd(C.R)&&rd(C.lg)&&rd(C.hg); C.sl=(C.cov==3); if(C.sl) C.cov=1;
  ok=ok&&ri(C.ex,C.k)&&rv(C.cen,C.k)&&rv(C.T0,C.k*C.k)&&rv(C.T1,C.k*C.k)&&rv(C.SG,C.k*C.p)&&rv(C.QQ,C.p*C.p)&&rv(C.lin,2*(C.p+1)); for(int i=0;i<2;i++) ok=ok&&rd(C.m3[i]); for(int i=0;i<2;i++) ok=ok&&rd(C.m5[i]); for(int i=0;i<2;i++) ok=ok&&rd(C.k0[i]);
  ok=ok&&rd(C.N)&&rd(C.gY[0])&&rd(C.gY[1])&&rd(C.om)&&rd(C.kg)&&ri(C.px,C.npx)&&rd(C.psi0)&&rv(C.psi,C.npx)&&ri(C.pb,C.npb)&&rv(C.bb,C.npb)&&rv(C.y0,C.npb)&&rv(C.xiz,C.nz)&&rv(C.xif,C.nf)&&rv(C.xg,C.G+1);
  C.loc.assign(7,{}); for(auto&v:C.loc) ok=ok&&rv(v,C.G+1); C.u.assign(C.nz,{}); C.l.assign(C.nz,{}); C.fl.assign(C.nf,{}); for(auto&v:C.u) ok=ok&&rv(v,C.G+1); for(auto&v:C.l) ok=ok&&rv(v,C.G+1); for(auto&v:C.fl) ok=ok&&rv(v,C.G+1); C.dk.assign(C.nT,0); C.dl.assign(C.nT,{}); C.Tm.assign(C.nT,{}); for(int q=0;q<C.nT;q++){ int nl=0; ok=ok&&scanf("%d %d",&C.dk[q],&nl)==2; if(!ok) exit(3); ok=ok&&rv(C.dl[q],2*nl); C.Tm[q].assign(nl,{}); for(auto&v:C.Tm[q]) ok=ok&&rv(v,C.G+1); } C.near=(C.cov==2); C.isp=-5; if(C.near){ C.cov=0; ok=ok&&scanf("%d",&C.isp)==1; for(int i=0;i<6;i++) ok=ok&&rd(C.sp[i]); } if(!ok) exit(3); return true; }

struct Q{ I v,d[2],c; Q(){} Q(double x):v(x),c(x){} Q(const I&x):v(x),c(x){} };
static inline Q operator+(const Q&a,const Q&b){ Q r; r.v=a.v+b.v; r.c=a.c+b.c; for(int i=0;i<2;i++) r.d[i]=a.d[i]+b.d[i]; return r; }
static inline Q operator-(const Q&a,const Q&b){ Q r; r.v=a.v-b.v; r.c=a.c-b.c; for(int i=0;i<2;i++) r.d[i]=a.d[i]-b.d[i]; return r; }
static inline Q operator*(const Q&a,const Q&b){ Q r; r.v=a.v*b.v; r.c=a.c*b.c; for(int i=0;i<2;i++) r.d[i]=a.d[i]*b.v+a.v*b.d[i]; return r; }
static inline Q invQ(const Q&a){ Q r; r.v=inv(a.v); r.c=inv(a.c); I q=-(r.v*r.v); for(int i=0;i<2;i++) r.d[i]=q*a.d[i]; return r; }
static inline Q sqrtQ(const Q&a){ Q r; r.v=sqrtI(a.v); r.c=sqrtI(a.c); I q=inv(I(2.0)*r.v); for(int i=0;i<2;i++) r.d[i]=q*a.d[i]; return r; }
static Q ipow(const Q&x,int a){ Q r(1.0); for(int i=0;i<a;i++) r=r*x; return r; }
static double bin(int n,int k){ double r=1; for(int i=1;i<=k;i++) r=r*(n-k+i)/i; return r; } // exact for the small values used
static int n_; static I A0; static vector<vector<I>> cf; // cf[i][l]=C(l+i,i)/(n C(n+i,i))
static I w_n(int n){ I PI(3.141592653589793,3.1415926535897936); I w= n%2? I(2.0): PI*I(0.5); for(int j=(n%2?3:4);j<=n;j+=2) w=w*I((double)(j-1))/I((double)j); return w; }
static void setup(int n,int kmax){ n_=n; A0=w_n(n)*I(0.5); cf.assign(2*kmax+1,{}); for(int i=0;i<=2*kmax;i++){ cf[i].resize(n); I D=I((double)n)*I(bin(n+i,i)); for(int l=0;l<n;l++) cf[i][l]=I(bin(l+i,i))/D; } }
static Q Ii(int i,const Q&e){ Q s(cf[i][n_-1]); for(int l=n_-2;l>=0;l--) s=s*e+Q(cf[i][l]); return s; }
static Q Jj(int j,const Q&a,const vector<Q>&IE){ Q u=Q(1.0)-a; Q s(0.0); vector<Q> pa(j+1),pu(j+1); pa[0]=Q(1.0);pu[0]=Q(1.0); for(int i=1;i<=j;i++){ pa[i]=pa[i-1]*a; pu[i]=pu[i-1]*u; } for(int i=0;i<=j;i++) s=s+Q(bin(j,i))*(pa[j-i]*pu[i]*IE[i]); return pa[j]*a*Q(I(1.0)/I((double)(j+1)))+u*s; }
static long nb=0;
// slanted cells: q with I_0(q)=a0/C in [q1,q2], e=q*tau, plateau al=(I_0(q)-I_0(e))/(1-I_0(e)), h^2=r0^2 I_2(q)/J_2, T_k/c=(gamma_k/a0) h^(2k) J_2k; r0=r1 and r0=r2 suffice
static double I0d(double q){ double s=0; for(int l=n_-1;l>=0;l--) s=s*q+cf[0][l].h; return s; }
static I I0i(double q){ Q x(q); return Ii(0,x).v; }
static bool qrange(double C1,double C2,double&q1,double&q2){ for(int z=0;z<2;z++){ double C=z?C1:C2; I y=A0/I(C); double lo=0,hi=1; for(int t=0;t<70;t++){ double m=0.5*(lo+hi); if(I0d(m)<0.5*(y.lo()+y.hi())) lo=m; else hi=m; } if(z){ q2=min(1.0,hi+1e-13); if(!(q2==1.0||I0i(q2).lo()>=y.hi())) return false; } else { q1=max(0.0,lo-1e-13); if(!(q1==0.0||I0i(q1).hi()<=y.lo())) return false; } } return q1<=q2; }
static bool line3(int k,double al,double bl,double q1,double q2,double r1,double r2,double&worst){ I gam(1.0); for(int i=0;i<k;i++) gam=gam*(I(0.5*n_+1)+I((double)i))/(I(0.5)+I((double)i)); Q G(gam/A0); struct B{double a0,a1,e0,e1;int d;}; vector<B> st; st.push_back({q1,q2,0,1,0});
  while(!st.empty()){ B b=st.back(); st.pop_back(); nb++; double ma=0.5*(b.a0+b.a1),me=0.5*(b.e0+b.e1); Q q,t; q.v=I(b.a0,b.a1); q.c=I(ma); q.d[0]=I(1.0); t.v=I(b.e0,b.e1); t.c=I(me); t.d[1]=I(1.0); I DA=I(b.a0,b.a1)-I(ma),DE=I(b.e0,b.e1)-I(me);
    auto rg=[&](const Q&f){ I w=f.c+f.d[0]*DA+f.d[1]*DE; return fin(w)?meet(f.v,w):f.v; };
    Q e=q*t; vector<Q> IE(2*k+1); for(int i=0;i<=2*k;i++) IE[i]=Ii(i,e); Q a=(Ii(0,q)-IE[0])*invQ(Q(1.0)-IE[0]); Q J2=Jj(2,a,IE),Jk=Jj(2*k,a,IE); Q h2=Ii(2,q)*invQ(J2); Q ih=sqrtQ(invQ(h2)); Q T=G*ipow(h2,k)*Jk; bool good=true;
    for(double r:{r1,r2}){ Q F=Q(al)+Q(bl)*ih*Q(inv(I(r)))-ipow(Q(I(r)*I(r)),k)*T; double lo=rg(F).lo(); if(!(lo>0)){ good=false; break; } worst=min(worst,lo); }
    if(good) continue; if(b.d>60||nb>20000000){ printf("  FAIL k=%d line (%.6g,%.6g) near q=%.6f tau=%.6f\n",k,al,bl,ma,me); return false; }
    if((b.a1-b.a0)/(q2-q1+1e-300)>=(b.e1-b.e0)){ st.push_back({b.a0,ma,b.e0,b.e1,b.d+1}); st.push_back({ma,b.a1,b.e0,b.e1,b.d+1}); } else { st.push_back({b.a0,b.a1,b.e0,me,b.d+1}); st.push_back({b.a0,b.a1,me,b.e1,b.d+1}); } }
  return true; }
static bool line(int k,double al,double bl,double C1,double C2,double u,double v,double&worst){ I gam(1.0); for(int i=0;i<k;i++) gam=gam*(I(0.5*n_+1)+I((double)i))/(I(0.5)+I((double)i)); Q G(gam/A0); I J0lo=A0/I(C2),J0hi=A0/I(C1); struct B{double a0,a1,e0,e1;int d;}; vector<B> st; st.push_back({0,1,0,1,0});
  while(!st.empty()){ B b=st.back(); st.pop_back(); nb++; double ma=0.5*(b.a0+b.a1),me=0.5*(b.e0+b.e1); Q a,e; a.v=I(b.a0,b.a1); a.c=I(ma); a.d[0]=I(1.0); e.v=I(b.e0,b.e1); e.c=I(me); e.d[1]=I(1.0); I DA=I(b.a0,b.a1)-I(ma),DE=I(b.e0,b.e1)-I(me);
    auto rg=[&](const Q&q){ I w=q.c+q.d[0]*DA+q.d[1]*DE; return fin(w)?meet(q.v,w):q.v; };
    vector<Q> IE(2*k+1); for(int i=0;i<=2;i++) IE[i]=Ii(i,e); Q J0=Jj(0,a,IE); I r0=rg(J0); if(r0.hi()<J0lo.lo()||r0.lo()>J0hi.hi()) continue; for(int i=3;i<=2*k;i++) IE[i]=Ii(i,e); Q J2=Jj(2,a,IE),Jk=Jj(2*k,a,IE); Q W2=J0*invQ(Q((double)(n_+2))*J2); Q iW=sqrtQ(invQ(W2)); Q T=G*ipow(W2,k)*Jk; bool good=true;
    for(double s:{u,v}){ Q F=Q(al)+Q(bl)*iW*Q(inv(I(s)))-Q(I(s))*Q(0.0)-ipow(Q(I(s)*I(s)),k)*T; double lo=rg(F).lo(); if(!(lo>0)){ good=false; break; } worst=min(worst,lo); }
    if(good) continue; if(b.d>60||nb>20000000){ printf("  FAIL k=%d line (%.6g,%.6g) near plateau %.6f e=%.6f C=%.6f\n",k,al,bl,ma,me,0.5*(A0.lo()+A0.hi())/(0.5*(J0.c.lo()+J0.c.hi()))); return false; }
    if((b.a1-b.a0)>=(b.e1-b.e0)){ st.push_back({b.a0,ma,b.e0,b.e1,b.d+1}); st.push_back({ma,b.a1,b.e0,b.e1,b.d+1}); } else { st.push_back({b.a0,b.a1,b.e0,me,b.d+1}); st.push_back({b.a0,b.a1,me,b.e1,b.d+1}); } }
  return true; }
int main(){ int id=0,good=0; fesetround(FE_TONEAREST); printf("# Curated by Paata Ivanisvili\n"); while(readCert()){ fesetround(FE_UPWARD); bool ok=true; double worst=1e300; nb=0; int kmax=1; for(int k:C.dk) kmax=max(kmax,k); if(C.nT){ setup(C.n,kmax); if(!C.cov) ok=false; double q1=0,q2=0; if(C.sl&&ok) ok=qrange(C.cell[0],C.cell[1],q1,q2); for(int q=0;q<C.nT&&ok;q++) for(size_t j=0;j<C.Tm[q].size()&&ok;j++) ok=C.sl? line3(C.dk[q],C.dl[q][2*j],C.dl[q][2*j+1],q1,q2,C.cell[2],C.cell[3],worst) : line(C.dk[q],C.dl[q][2*j],C.dl[q][2*j+1],C.cell[0],C.cell[1],C.cell[2],C.cell[3],worst); } fesetround(FE_TONEAREST);
    printf("%d n=%d %s boxes=%ld slack=%.3e\n",id,C.n,ok?"L_VERIFIED":"L_FAILED",nb,worst); fflush(stdout); id++; good+=ok; } printf("certificates: %d, L verified: %d\n",id,good); return id==good?0:1; }
