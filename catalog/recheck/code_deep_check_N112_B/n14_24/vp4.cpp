// Curated by Paata Ivanisvili
// Rigorous check of the pointwise condition (P) for format 4: for i=0,1 the quadratic form -B_i(x;1,d,t,Y,v) is positive definite for all x in [xg_0,xg_G], b>=0, y0>=0, sum_j tau_kj>=W_k  (interval arithmetic, directed rounding).
// compile: g++ -O2 -frounding-math -ffp-contract=off -o vp4 vp4.cpp ; usage: ./vp4 [maxboxes] < certs.txt
#include "fmt4.h"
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
static long nbox=0; static double worst=1e300; static double dgu=0;
// returns 1 if verified, 0 if undecided
static int boxcheck(double xl,double xu,int seg){ int n=C.n,m=n-1,k=C.k,p=C.p,nT=C.nT,ke=k-nT; double xm=0.5*(xl+xu); if(xm<xl)xm=xl; if(xm>xu)xm=xu; DX=I(xl,xu)-I(xm); T x; x.v=I(xl,xu); x.d=I(1.0); x.c=I(xm); T one(1.0);
  T xi=invT(x); auto P=[&](int a){ return a>=0? powT(xi,a): powT(x,-a); }; // x^(-a)
  T f=P(m), rn=P(n), gg=P(n+2); vector<T> F(k),g(k),dg(k); for(int i=0;i<k;i++){ F[i]=P(C.ex[i]); g[i]=F[i]-T(C.cen[i]); dg[i]=(double)(-C.ex[i])*(F[i]*xi); }
  T Rx=T(C.R)*x, rx=T(C.r)*x; T S=T((double)(n-3))+2.0*(Rx*Rx); T w1=one+f+C.q0*(f*f), wl=one+f, we=one+P((n-1)/2)+C.q1*f;
  // b_- = c0/J, J=min(R, r^2 x+sqrt((R^2-r^2)(1-r^2x^2)))
  T bm,Jt; { T q=one-rx*rx; I RR=I(C.R)*I(C.R)-I(C.r)*I(C.r); T J; if(q.v.lo()>1e-4){ J=T(C.r)*rx+sqrtT(T(RR)*q); } else { I qv=q.v; if(qv.m>0) qv.m=0; if(qv.h<0) qv.h=0; I s=sqrtI(RR*qv); I jv=I(C.r)*rx.v+s; J.v=jv; J.c=jv; J.d=I(-INFINITY,INFINITY); I qc=q.c; if(qc.m>0) qc.m=0; if(qc.h<0) qc.h=0; J.c=I(C.r)*rx.c+sqrtI(RR*qc); }
    bm=T(C.c[0])/J; Jt=J; T b2=T(C.c[0])/T(C.R); if(!(J.v.hi()<=C.R)){ bm=b2; Jt=T(C.R); } /* b2 is always a valid lower bound */ }
  T tt=(x-T(C.xg[seg]))/(T(I(C.xg[seg+1])-I(C.xg[seg]))); { if(tt.v.m>0) tt.v.m=0; if(tt.v.h>1) tt.v.h=1; if(tt.c.m>0) tt.c.m=0; if(tt.c.h>1) tt.c.h=1; }
  auto L=[&](const vector<double>&a,const T&w){ if(a[seg]==0&&a[seg+1]==0) return T(0.0); T q=T(a[seg])+T(I(a[seg+1])-I(a[seg]))*tt; if(q.v.m>0) q.v.m=0; if(q.c.m>0) q.c.m=0; return q*w; };
  T eta=L(C.loc[ETA],we),lam=L(C.loc[LAM],w1),gam=L(C.loc[GAM],w1),mu=L(C.loc[MU],w1),be=L(C.loc[BETA],wl)/S,b4=L(C.loc[B4],wl)/T((double)m),zc=L(C.loc[ZC],w1),yu=L(C.loc[YU],wl),yl=L(C.loc[YL],wl);
  T psi(C.psi0),dpsi(0.0),b(0.0),db(0.0),y(0.0),dy(0.0); for(int i=0;i<C.npx;i++){ T q=P(C.px[i]); psi=psi+C.psi[i]*q; dpsi=dpsi+((double)(-C.px[i]))*(C.psi[i]*(q*xi)); } for(int i=0;i<C.npb;i++){ T q=P(C.pb[i]); T dq=((double)(-C.pb[i]))*(q*xi); b=b+C.bb[i]*q; db=db+C.bb[i]*dq; y=y+C.y0[i]*q; dy=dy+C.y0[i]*dq; }
  if(range(b).lo()<0||range(y).lo()<0) return 0;
  vector<vector<T>> tau(nT); for(int q=0;q<nT;q++){ T s=-T(C.W[q][0]); for(int i=0;i<k;i++) if(C.W[q][i+1]!=0) s=s-C.W[q][i+1]*g[i]; for(auto&v:C.Tm[q]){ tau[q].push_back(L(v,w1)); s=s+tau[q].back(); } if(range(s).lo()<0) return 0; }
  T T1y(0.0); for(int i=0;i<k;i++){ T s(0.0); for(int j=0;j<k;j++) s=s+C.T1[i*k+j]*dg[j]; T1y=T1y+s*dg[i]; }
  // gradient part: y=|grad x|^2, zeta=|grad z|^2, s=grad x.grad z >= z(cx-z)/c
  vector<T> H; H.push_back(T(0.0)); T Ne=T(C.N)+zc-2.0*b4; if(!(range(Ne).lo()>0)) return 0; { I q=range(Ne); Ne.v=meet(Ne.v,q); } for(int i=0;i<2;i++) for(int z=0;z<2;z++){ T w= z? T(0.0): T(C.c[i])*x-bm; T a=dpsi+b+C.c[i]*eta; H.push_back(T1y-(db*w+C.c[i]*b+dy)+a*a/(4.0*Ne)); }
  T hx=T(inv(I(C.r)*I(C.r)))-x*x; T ob=one-bm; I kap=I((double)(n+1))/I((double)(n+3))*I((double)(n+8))/I((double)(n+2))*I(C.hs); T y4=P(n+4), qz=Rx*Rx-one;
  for(int i=0;i<2;i++){ double c=C.c[i]; T cx=c*x,w0=cx-one; T M(0.0); for(int a=0;a<k;a++){ T s(0.0); for(int j=0;j<k;j++) s=s+C.T0[a*k+j]*g[j]; M=M+s*g[a]; }
    M=M+C.lin[i]*(f-one)-C.m3[i]*rn-C.m5[i]*gg+T(C.k0[i])+T(I(C.kg)*(I(dgu)*I(dgu)))+((double)m)*(x*(b*w0+y))-eta*w0+lam*w0+gam*ob*w0+mu*(one-T(c)/Jt)+be*S+(double)m*b4+zc*qz;
    M=M+C.p11*(T(kap)*gg-y4)+yu*T(I(C.yb[0])+I(C.yb[1])*I(c))-yl*T(I(C.yb[2])+I(C.yb[3])*I(c));
    vector<T> e(p); for(int j=0;j<p;j++){ T s=T(I(0.5)*I(C.lin[(j+1)*2+i])); for(int a=0;a<k;a++) if(C.SG[a*p+j]!=0) s=s+C.SG[a*p+j]*g[a]; e[j]=s; }
    e[0]=e[0]+0.5*(gam*(w0-ob)-((double)m)*(x*b)-eta*(cx-T(2.0))-lam+mu+be*S)+(double)m*b4+zc*qz; e[1]=e[1]+0.5*(psi-be-b4); e[2]=e[2]+C.gY[i]*g[1]-C.pY1*y4+0.5*(yl-yu);
    for(int j=0;j<C.nz;j++){ T uj=L(C.u[j],wl),lj=L(C.l[j],wl); M=M+uj*(cx/T(C.xiz[j])-one)+lj*T(I(1.0)-I(c)/I(C.R)); e[3+j]=e[3+j]+0.5*(lj-uj); }
    for(int j=0;j<C.nf;j++){ T fj=L(C.fl[j],wl); T low; double q=C.xif[j]; if(rx.v.hi()<q-1e-9){ T den=q*rx+sqrtT(one-rx*rx)*T(sqrtI(I(1.0)-I(q)*I(q))); low=powT(T(C.r)/den,m); } else low=powT(T(C.r),m); M=M+fj*(one-low); e[3+C.nz+j]=e[3+C.nz+j]+0.5*fj; }
    for(int q=0;q<nT;q++){ int iD=ke+q; M=M-C.W[q][0]*F[iD]; for(int a=1;a<k;a++) if(C.W[q][a+1]!=0) M=M-T(I(C.cen[iD])*I(C.W[q][a+1]))*g[a]; for(size_t j=0;j<tau[q].size();j++){ double al=C.dl[q][2*j],bl=C.dl[q][2*j+1]; M=M+tau[q][j]*T(I(al)*I(c)+I(bl)); e[0]=e[0]+0.5*(bl*tau[q][j]); } }
    vector<T> A(p*p); for(int a=0;a<p;a++)for(int j=0;j<p;j++) A[a*p+j]=T(C.QQ[a*p+j]); A[0]=A[0]+eta-gam+(double)m*b4+zc*qz; T dt=0.5*(-T(C.N)-b4); A[1]=A[1]+dt; A[p]=A[p]+dt; A[2*p+2]=A[2*p+2]-C.om*gg-C.pYY*y4;
    // form -B: M00=-M, e->-e, A->-A. Cholesky factor of the centre (floating point), then interval verification
    vector<double> Ac(p*p),Lc(p*p,0.0),Li(p*p,0.0),ec(p),yv(p); for(int a=0;a<p*p;a++) Ac[a]=-0.5*(A[a].c.lo()+A[a].c.hi()); for(int a=0;a<p;a++) ec[a]=-0.5*(e[a].c.lo()+e[a].c.hi());
    for(int a=0;a<p;a++)for(int j=0;j<=a;j++){ double s=Ac[a*p+j]; for(int q=0;q<j;q++) s-=Lc[a*p+q]*Lc[j*p+q]; if(a==j){ if(!(s>0)) return 0; Lc[a*p+a]=sqrt(s);} else Lc[a*p+j]=s/Lc[j*p+j]; }
    for(int a=0;a<p;a++){ Li[a*p+a]=1/Lc[a*p+a]; for(int j=0;j<a;j++){ double s=0; for(int q=j;q<a;q++) s-=Lc[a*p+q]*Li[q*p+j]; Li[a*p+j]=s/Lc[a*p+a]; } }
    { vector<double> h(p); for(int a=0;a<p;a++){ double s=0; for(int j=0;j<=a;j++) s+=Li[a*p+j]*ec[j]; h[a]=s; } for(int a=0;a<p;a++){ double s=0; for(int q=a;q<p;q++) s+=Li[q*p+a]*h[q]; yv[a]=s; } }
    vector<I> AI(p*p); for(int a=0;a<p*p;a++) AI[a]=-range(A[a]);
    vector<I> B1(p*p),W(p*p); for(int a=0;a<p;a++)for(int j=0;j<p;j++){ I s(0.0); for(int q=0;q<=a;q++) s=s+I(Li[a*p+q])*AI[q*p+j]; B1[a*p+j]=s; } for(int a=0;a<p;a++)for(int j=0;j<p;j++){ I s(0.0); for(int q=0;q<=j;q++) s=s+B1[a*p+q]*I(Li[j*p+q]); W[a*p+j]=s; }
    double del=1e300; for(int a=0;a<p;a++){ double s=0; for(int j=0;j<p;j++) if(j!=a) s+=max(fabs(W[a*p+j].lo()),fabs(W[a*p+j].hi())); double q=-(s-W[a*p+a].lo()); if(!(q>0.05)) return 0; del=min(del,q); } if(!(del>0.05)) return 0;
    double rr=0; { vector<I> rho(p); for(int a=0;a<p;a++){ T s=-e[a]; for(int j=0;j<p;j++) s=s+yv[j]*A[a*p+j]; rho[a]=range(s); } for(int a=0;a<p;a++){ I s(0.0); for(int j=0;j<=a;j++) s=s+I(Li[a*p+j])*rho[j]; double q=max(fabs(s.lo()),fabs(s.hi())); if(!isfinite(q)) return 0; rr=rr+q*q; } rr=rr/del; }
    T q=-M; for(int a=0;a<p;a++) q=q+(2.0*yv[a])*e[a]; for(int a=0;a<p;a++)for(int j=0;j<p;j++){ T s=yv[j]*A[a*p+j]; q=q-yv[a]*s; }
    for(auto&h:H){ T s=q-h*hx; double lo=range(s).lo(); double val=-(rr-lo); if(!(val>0)) return 0; worst=min(worst,val/w1.v.hi()); } }
  return 1; }
static bool run(double xl,double xu,int seg,long maxb){ vector<pair<double,double>> st; st.push_back({xl,xu}); while(!st.empty()){ auto q=st.back(); st.pop_back(); if(++nbox>maxb) { printf("  too many boxes, x in [%.6f,%.6f]\n",q.first,q.second); return false; } if(boxcheck(q.first,q.second,seg)) continue; double md=0.5*(q.first+q.second); if(!(q.second-q.first>1e-9)){ printf("  FAIL near x=%.8f (rho=%.5f)\n",md,1/md); return false; } st.push_back({md,q.second}); st.push_back({q.first,md}); } return true; }
int main(int argc,char**argv){ long maxb=argc>1?atol(argv[1]):2000000; int id=0,good=0; fesetround(FE_UPWARD); volatile double a1=1.0,a3=3.0; I t=I(a1)/I(a3); if(!(t.lo()<t.hi())) { printf("directed rounding does not work\n"); return 4; } fesetround(FE_TONEAREST); printf("# Curated by Paata Ivanisvili\n");
  while(readCert()){ fesetround(FE_UPWARD); nbox=0; worst=1e300; bool ok=structure(); if(!ok) printf("  structure fails\n");
    { I hi=I(C.hg)-I(C.cen[1]),lo=I(C.cen[1])-I(C.lg); dgu=max(hi.hi(),lo.hi()); if(dgu<0) dgu=0; }   // |E rho^(n+2)-cen_1|<=dgu as lg<=E rho^(n+2)<=hg
    for(int s=0;s<C.G&&ok;s++) ok=run(C.xg[s],C.xg[s+1],s,maxb); fesetround(FE_TONEAREST);
    printf("%d sl4 n=%d cell=[%.17g,%.17g,%.17g,%.17g] c=[%.17g,%.17g] r=%.17g R=%.17g g=[%.17g,%.17g] hs=%.17g x=[%.17g,%.17g] : %s boxes=%ld margin=%.3e\n",id,C.n,C.cell[0],C.cell[1],C.cell[2],C.cell[3],C.c[0],C.c[1],C.r,C.R,C.lg,C.hg,C.hs,C.xg[0],C.xg[C.G],ok?"P_VERIFIED":"P_FAILED",nbox,worst); fflush(stdout); id++; good+=ok; }
  printf("certificates: %d, P verified: %d\n",id,good); return id==good?0:1; }
