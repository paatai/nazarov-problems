// Curated by Paata Ivanisvili
// Rigorous check (L), format 4: for every slanted cell C in [C1,C2], r0=s L0(C) in [r1,r2] and every line (a,b) of the certificate, T_k(e)=K_k rho^(n+2k)(e) <= a c + b z(e).
// By the extremal profile (plateau of length al, then the (n-1)st root affine) this is an inequality in the two variables (q,tau) for r0=r1 and r0=r2.
// compile: g++ -O2 -frounding-math -ffp-contract=off -o vl4 vl4.cpp ; usage: ./vl4 < certs.txt
#include "fmt4.h"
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
// all lines (a_j,b_j) of one order k at once: every box is evaluated once, only the lines that are not yet verified are passed on to its halves
static bool lines3(int k,const vector<double>&dl,double q1,double q2,double r1,double r2,double&worst){ I gam(1.0); for(int i=0;i<k;i++) gam=gam*(I(0.5*n_+1)+I((double)i))/(I(0.5)+I((double)i)); Q G(gam/A0); int nl=dl.size()/2; vector<int> all(nl); for(int j=0;j<nl;j++) all[j]=j; struct B{double a0,a1,e0,e1;int d;vector<int> L;}; vector<B> st; st.push_back({q1,q2,0,1,0,all});
  while(!st.empty()){ B b=st.back(); st.pop_back(); nb++; double ma=0.5*(b.a0+b.a1),me=0.5*(b.e0+b.e1); Q q,t; q.v=I(b.a0,b.a1); q.c=I(ma); q.d[0]=I(1.0); t.v=I(b.e0,b.e1); t.c=I(me); t.d[1]=I(1.0); I DA=I(b.a0,b.a1)-I(ma),DE=I(b.e0,b.e1)-I(me);
    auto rg=[&](const Q&f){ I w=f.c+f.d[0]*DA+f.d[1]*DE; return fin(w)?meet(f.v,w):f.v; };
    Q e=q*t; vector<Q> IE(2*k+1); for(int i=0;i<=2*k;i++) IE[i]=Ii(i,e); Q a=(Ii(0,q)-IE[0])*invQ(Q(1.0)-IE[0]); Q J2=Jj(2,a,IE),Jk=Jj(2*k,a,IE); Q h2=Ii(2,q)*invQ(J2); Q ih=sqrtQ(invQ(h2)); Q T=G*ipow(h2,k)*Jk; vector<int> rest; Q ir[2],Tr[2]; double rr[2]={r1,r2}; for(int z=0;z<2;z++){ ir[z]=ih*Q(inv(I(rr[z]))); Tr[z]=ipow(Q(I(rr[z])*I(rr[z])),k)*T; }
    for(int j:b.L){ bool good=true; for(int z=0;z<2;z++){ Q F=Q(dl[2*j])+Q(dl[2*j+1])*ir[z]-Tr[z]; double lo=rg(F).lo(); if(!(lo>0)){ good=false; break; } worst=min(worst,lo); } if(!good) rest.push_back(j); }
    if(rest.empty()) continue; if(b.d>60||nb>20000000){ printf("  FAIL k=%d line %d near q=%.6f tau=%.6f\n",k,rest[0],ma,me); return false; }
    if((b.a1-b.a0)/(q2-q1+1e-300)>=(b.e1-b.e0)){ st.push_back({b.a0,ma,b.e0,b.e1,b.d+1,rest}); st.push_back({ma,b.a1,b.e0,b.e1,b.d+1,rest}); } else { st.push_back({b.a0,b.a1,b.e0,me,b.d+1,rest}); st.push_back({b.a0,b.a1,me,b.e1,b.d+1,rest}); } }
  return true; }
int main(){ int id=0,good=0; fesetround(FE_TONEAREST); printf("# Curated by Paata Ivanisvili\n"); while(readCert()){ fesetround(FE_UPWARD); bool ok=structure(); double worst=1e300; nb=0; int kmax=2; for(int k:C.dk) kmax=max(kmax,k); if(C.nT&&ok){ setup(C.n,kmax); double q1=0,q2=0; ok=qrange(C.cell[0],C.cell[1],q1,q2); for(int q=0;q<C.nT&&ok;q++) ok=lines3(C.dk[q],C.dl[q],q1,q2,C.cell[2],C.cell[3],worst); } fesetround(FE_TONEAREST);
    printf("%d n=%d %s boxes=%ld slack=%.3e\n",id,C.n,ok?"L_VERIFIED":"L_FAILED",nb,worst); fflush(stdout); id++; good+=ok; } printf("certificates: %d, L verified: %d\n",id,good); return id==good?0:1; }
