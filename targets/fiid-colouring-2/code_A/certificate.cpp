// Curated by Paata Ivanisvili
//
// Certificate for the condition (C) of Theorem 1 (contraction along the largest solution), for the explicit two-phase rule.
//   usage:  certificate d q thresholds_file parameters_file [grid_file]
// The parameters file is written by phase1.py.
// The thresholds file contains J and then the integers 1000*c_1,...,1000*c_J.
// All inequalities that are claimed are checked in interval arithmetic: every operation in double precision (rounding to
// nearest) is followed by a step to the next double number in the outward direction. Approximations found without error
// control are used only as candidates. Compile:  g++ -O2 -ffp-contract=off -o certificate certificate.cpp
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;

static inline double up(double x){ return nextafter(x, INFINITY); }
static inline double dn(double x){ return nextafter(x,-INFINITY); }

// intervals; "N" means that the product is only used for intervals of nonnegative numbers
struct Iv{ double lo,hi; Iv(double x=0):lo(x),hi(x){} Iv(double a,double b):lo(a),hi(b){} };
static inline Iv operator+(Iv a,Iv b){ double l=dn(a.lo+b.lo); if(a.lo>=0&&b.lo>=0&&l<0) l=0; double h=a.hi+b.hi; return Iv(l,h==0?0:up(h)); }  // a sum of doubles that is 0 in rounding to nearest is exact
static inline Iv operator-(Iv a,Iv b){ return Iv(dn(a.lo-b.hi),up(a.hi-b.lo)); }
static inline Iv operator*(Iv a,Iv b){ if(a.lo<0||b.lo<0){ fprintf(stderr,"negative factor\n"); exit(1);} return Iv(max(0.0,dn(a.lo*b.lo)),(a.hi==0||b.hi==0)?0:up(a.hi*b.hi)); }
static inline Iv operator/(Iv a,Iv b){ if(a.lo<0||b.lo<=0){ fprintf(stderr,"bad division\n"); exit(1);} return Iv(max(0.0,dn(a.lo/b.hi)),a.hi==0?0:up(a.hi/b.lo)); }
static inline Iv clip(Iv a){ return Iv(max(a.lo,0.0),a.hi); }          // for numbers known to be nonnegative
static inline double clip(double a){ return a; }

// first order Taylor polynomials (value, derivative in one direction)
template<class T> struct Du{ T a,b; Du(double x=0):a(x),b(0.0){} Du(T x,T y):a(x),b(y){} };
template<class T> Du<T> operator+(Du<T> x,Du<T> y){ return Du<T>(x.a+y.a,x.b+y.b); }
template<class T> Du<T> operator*(Du<T> x,Du<T> y){ return Du<T>(x.a*y.a,x.a*y.b+x.b*y.a); }
template<class T> struct Lift{ static T f(const T&x){ return x; } };
template<class T> struct Lift<Du<T>>{ static Du<T> f(const T&x){ return Du<T>(x,T(0.0)); } };

int d,q,J; double Cb[24][24];
vector<int> thr;                                      // thresholds in thousandths
// parameters of phase 1 for a scalar type T
template<class T> struct Par{ vector<vector<T>> pi,co,w; vector<T> al,ga,be,dl,a,P,phi,nrm; };
static int clampthr(int c,int i){ int z=c-1000*i; return z<0?0:(z>1000?1000:z); }

template<class T> T powr(T x,int n){ T r(1.0); for(int i=0;i<n;i++) r=r*x; return r; }
// x^m-y^m for x=y+z, as a polynomial with nonnegative coefficients in y and z
template<class S> S dpow(S y,S z,int m){ S r(0.0); if(m==0) return r; S x=y+z; vector<S> px(m),py(m); px[0]=S(1.0);py[0]=S(1.0); for(int i=1;i<m;i++){px[i]=px[i-1]*x;py[i]=py[i-1]*y;} for(int i=0;i<m;i++) r=r+px[i]*py[m-1-i]; return z*r; }

// numbers of phase 1: enclosures computed by phase1.py; w[n][i]=P(v in A_n, degree i), v seen from a neighbour u that is
// available and not activated; P[n]=sum_i w[n][i]; al: activated; ga: activated and joins I; be: activated and blocked;
// dl: not activated, but a child joins I; a: still available
static double rd(FILE*f){ char b[64]; if(fscanf(f,"%63s",b)!=1){ fprintf(stderr,"parameter file too short\n"); exit(1);} return strtod(b,0); }
void readpar(const char*name,Par<Iv>&p,Par<double>&m){ FILE*f=fopen(name,"r"); if(!f){ fprintf(stderr,"no parameter file\n"); exit(1);} p.pi.assign(J+1,vector<Iv>(d+1,Iv(0.0))); p.co=p.pi; p.w=p.pi; p.al.assign(J+1,Iv(0.0)); p.ga=p.be=p.dl=p.a=p.al; p.P.assign(J+1,Iv(1.0)); p.w[0][d]=Iv(1.0);
  auto g=[&](){ double l=rd(f),h=rd(f); if(!(0<=l&&l<=h)){ fprintf(stderr,"bad enclosure\n"); exit(1);} return Iv(l,h); };
  for(int n=1;n<=J;n++){ for(int i=0;i<=d;i++){ int z=clampthr(thr[n],i); p.pi[n][i]=Iv((double)z)/Iv(1000.0); p.co[n][i]=Iv((double)(1000-z))/Iv(1000.0); } p.al[n]=g();p.ga[n]=g();p.be[n]=g();p.dl[n]=g();p.a[n]=g();p.P[n]=g(); for(int i=1;i<=d;i++) p.w[n][i]=g(); } fclose(f);
  auto mv=[](const vector<Iv>&x){ vector<double> y; for(Iv z:x) y.push_back((z.lo+z.hi)/2); return y; }; auto mm=[&](const vector<vector<Iv>>&x){ vector<vector<double>> y; for(auto&z:x) y.push_back(mv(z)); return y; };
  m.pi=mm(p.pi);m.co=mm(p.co);m.w=mm(p.w);m.al=mv(p.al);m.ga=mv(p.ga);m.be=mv(p.be);m.dl=mv(p.dl);m.a=mv(p.a);m.P=mv(p.P); }

// classes: 4(n-1)+0: a_n, +1: b_n, +2: c_n, +3: d_n; last: L.   out = unnormalised generating functions at the point y
template<class T,class S> void gen(const Par<T>&p,const vector<S>&y,vector<S>&out,bool unit){ int N=4*J+1; out.assign(N,S(0.0)); auto L=[&](const T&x){ return Lift<S>::f(x); };
  vector<vector<S>> W(J+1,vector<S>(d+1,S(0.0))),B(J+1,vector<S>(d+1,S(0.0))); W[0][d]=S(1.0); vector<S> e(J+1),g(J+1),m(J+1),z(J+1);
  for(int n=1;n<=J;n++){ int c=4*(n-1); S h= unit? S(1.0): L(clip(T(1.0)-p.phi[n]))+L(p.phi[n])*y[c+3];
    e[n]=L(p.dl[n])*y[c]+L(p.be[n])*y[c+1];           // deleted child, v not activated
    g[n]=L(p.a[n])*h+e[n];                            // child that did not join, v not activated, v deleted in round n
    m[n]=L(p.a[n])*h+L(p.dl[n])*y[c];                 // child not activated, v activated and blocked
    z[n]=L(p.al[n])*y[c+2];                           // child activated, v activated
    vector<S> pa(d+1,S(1.0)),pe(d+1,S(1.0)); for(int i=1;i<=d;i++){pa[i]=pa[i-1]*L(p.a[n]);pe[i]=pe[i-1]*e[n];}
    for(int i=1;i<=d;i++) if(clampthr(thr[n],i)<1000) for(int k=1;k<=i;k++) W[n][k]=W[n][k]+W[n-1][i]*L(p.co[n][i]*T(Cb[i-1][k-1]))*pa[k-1]*pe[i-k]; }
  { S yl=y[4*J]; vector<S> pl(d+1,S(1.0)); for(int i=1;i<=d;i++) pl[i]=pl[i-1]*yl; for(int i=0;i<=d;i++) B[J][i]=pl[i]; for(int i=1;i<=d;i++) out[4*J]=out[4*J]+W[J][i]*pl[i-1]; }
  for(int n=J;n>=1;n--){ int c=4*(n-1); for(int i=1;i<=d;i++) out[c+3]=out[c+3]+W[n][i]*B[n][i-1];
    vector<S> pa(d+1,S(1.0)),pe(d+1,S(1.0)); for(int i=1;i<=d;i++){pa[i]=pa[i-1]*L(p.a[n]);pe[i]=pe[i-1]*e[n];}
    for(int i=0;i<=d;i++){ int th=clampthr(thr[n],i); S jn(0.0),bl(0.0),j1(0.0),b1(0.0); S t(0.0);
      if(th<1000){ jn=dpow(g[n],L(p.ga[n]),i); if(i>=1) j1=dpow(g[n],L(p.ga[n]),i-1); S s(0.0); for(int k=0;k<=i;k++) s=s+L(T(Cb[i][k]))*pa[k]*pe[i-k]*B[n][k]; t=t+L(p.co[n][i])*(jn+s); if(i>=1) out[c]=out[c]+W[n-1][i]*L(p.co[n][i])*j1; }
      if(th>0){ bl=dpow(m[n],z[n],i); t=t+L(p.pi[n][i])*bl; if(i>=1){ b1=dpow(m[n],z[n],i-1); out[c+1]=out[c+1]+W[n-1][i]*L(p.pi[n][i])*b1; out[c+2]=out[c+2]+W[n-1][i]*L(p.pi[n][i])*powr(m[n]+z[n],i-1); } }
      B[n-1][i]=t; } } }
template<class T> void normalise(Par<T>&p){ int N=4*J+1; p.phi.assign(J+1,T(0.0)); vector<T> y(N,T(1.0)),o; gen<T,T>(p,y,o,true); p.nrm=o; for(int n=1;n<=J;n++) p.phi[n]=o[4*(n-1)+3]/p.P[n]; }

vector<char> dead;      // classes of probability zero (they do not occur; their components are not used)
// G(x,t) = (1-t) sum_j (-1)^j (j-1) C(q,j) Phi( r (1-j/q+(j/q)x) ), r=(1-t)^3.  Positive and negative terms are kept apart.
template<class T,class S> void GG(const Par<T>&p,const vector<S>&x,T s,vector<S>&pos,vector<S>&neg){ int N=4*J+1; pos.assign(N,S(0.0));neg.assign(N,S(0.0)); T r=s*s*s; auto L=[&](const T&u){ return Lift<S>::f(u); };
  for(int j=2;j<=q;j++){ vector<S> y(N),o; T c1=T((double)(q-j))/T((double)q)*r, c2=T((double)j)/T((double)q)*r; for(int i=0;i<N;i++) y[i]=L(c1)+L(c2)*x[i]; gen<T,S>(p,y,o,false); T cf=T((j-1)*Cb[q][j])*s; for(int i=0;i<N;i++) if(!dead[i]){ S v=L(cf/p.nrm[i])*o[i]; if(j%2==0) pos[i]=pos[i]+v; else neg[i]=neg[i]+v; } } }

int main(int argc,char**argv){ d=atoi(argv[1]); q=atoi(argv[2]); FILE*f=fopen(argv[3],"r"); if(fscanf(f,"%d",&J)!=1) return 1; thr.assign(J+1,0); for(int n=1;n<=J;n++) if(fscanf(f,"%d",&thr[n])!=1) return 1; fclose(f);
  for(int i=0;i<24;i++){ Cb[i][0]=1; for(int j=1;j<=i;j++) Cb[i][j]=Cb[i-1][j-1]+(j<=i-1?Cb[i-1][j]:0); }
  int N=4*J+1; Par<double> P; Par<Iv> Q; readpar(argv[4],Q,P); normalise(P); normalise(Q); dead.assign(N,0); int nd=0; for(int i=0;i<N;i++) if(Q.nrm[i].hi==0){ dead[i]=1; nd++; }
  double wid=0,mn=1; for(int i=0;i<N;i++) if(!dead[i]){ wid=max(wid,(Q.nrm[i].hi-Q.nrm[i].lo)/Q.nrm[i].lo); mn=min(mn,Q.nrm[i].lo); } printf("d=%d q=%d J=%d, %d classes with positive probability (%d classes do not occur); largest relative width of the class weights %.2e, smallest weight %.2e\n",d,q,J,N-nd,nd,wid,mn);
  typedef Du<double> DD; typedef Du<Iv> DI;
  auto G=[&](const vector<double>&x,double t,vector<double>&o){ vector<double> a,b; GG<double,double>(P,x,1-t,a,b); o.resize(N); for(int i=0;i<N;i++) o[i]=a[i]-b[i]; };
  auto MV=[&](const vector<double>&x,double t,const vector<double>&v,vector<double>&o){ vector<DD> X(N),a,b; for(int i=0;i<N;i++) X[i]=DD(x[i],v[i]); GG<double,DD>(P,X,1-t,a,b); o.resize(N); for(int i=0;i<N;i++) o[i]=a[i].b-b[i].b; };
  auto solve=[&](vector<double>&x,double t){ vector<double> o; for(int it=0;it<4000;it++){ G(x,t,o); double e=0; for(int i=0;i<N;i++) e=max(e,fabs(o[i]-x[i])); x=o; if(e<1e-13) break; } };
  auto perron=[&](const vector<double>&x,double t,vector<double>&v){ vector<double> o; for(int it=0;it<4000;it++){ MV(x,t,v,o); double e=0; for(int i=0;i<N;i++){ o[i]+=1; e=max(e,fabs(o[i]-v[i])/o[i]); } v=o; if(e<1e-4) break; if(v[0]>1e9) break; } };
  const double eps=1e-7; double t=0; vector<double> x(N,1.0),v(N,1.0); vector<double> Xup(N,1.0); // Xup >= x(t)
  double dt=1e-4; int steps=0,tries=0; double worst=0,tw=0,vmax=0; bool done=false; vector<double> grid(1,0.0);
  while(!done){ perron(x,t,v); vector<double> x1,v1,lo(N),hi(N); double t1=t+dt; bool ok=false; double kap=0; bool last=false;
    while(!ok){ tries++; t1=t+dt; last=(t1>=1); if(last){ t1=1; for(int i=0;i<N;i++){lo[i]=0;hi[i]=1;} } else { x1=x; solve(x1,t1); v1=v; perron(x1,t1,v1); for(int i=0;i<N;i++){ lo[i]=max(0.0,x1[i]-eps*v1[i]); hi[i]=min(1.0,x1[i]+eps*v1[i]); } }
      // (i) M(x,s)v <= kappa v for all x in [lo,Xup], s in [t,t1]
      vector<DI> X(N),a,b; bool good=true; for(int i=0;i<N;i++){ if(lo[i]>Xup[i]) good=false; X[i]=DI(Iv(lo[i],max(lo[i],Xup[i])),Iv(v[i])); }
      Iv s(last?0.0:dn(1-t1),up(1-t)); kap=0; if(good){ GG<Iv,DI>(Q,X,s,a,b); for(int i=0;i<N;i++) if(!dead[i]){ double u=up(up(a[i].b.hi-b[i].b.lo)/v[i]); kap=max(kap,u); } if(!(kap<0.995)) good=false; }
      // (ii) lo is a subsolution and hi is a supersolution at time t1
      if(good&&!last){ vector<Iv> Y(N),a2,b2; Iv s1(dn(1-t1),up(1-t1)); for(int i=0;i<N;i++) Y[i]=Iv(lo[i]); GG<Iv,Iv>(Q,Y,s1,a2,b2); for(int i=0;i<N;i++) if(!dead[i]&&!(dn(a2[i].lo-b2[i].hi)>=lo[i])) good=false; for(int i=0;i<N;i++) Y[i]=Iv(hi[i]); GG<Iv,Iv>(Q,Y,s1,a2,b2); for(int i=0;i<N;i++) if(!dead[i]&&!(up(a2[i].hi-b2[i].lo)<=hi[i])) good=false; for(int i=0;i<N;i++) if(hi[i]>Xup[i]) hi[i]=Xup[i]; }
      if(good) ok=true; else { dt*=0.6; if(dt<1e-9){ printf("FAILED at t=%.8f (kappa %.6f)\n",t,kap); return 1; } } }
    steps++; if(kap>worst){worst=kap;tw=t;} for(int i=0;i<N;i++) vmax=max(vmax,v[i]); if(steps%100==0||last) printf("step %d: t in [%.6f,%.6f], kappa %.5f, largest component of v %.1f, x(a_1) in [%.5f,%.5f]\n",steps,t,t1,kap,*max_element(v.begin(),v.end()),lo[0],Xup[0]); fflush(stdout);
    grid.push_back(t1); if(last) done=true; else { t=t1; x=x1; v=v1; Xup=hi; dt*=1.25; } }
  printf("VERIFIED for all t in [0,1): %d intervals (%d trials), largest kappa %.6f near t=%.5f, largest component of v %.1f\n",steps,tries,worst,tw,vmax); if(argc>5){ FILE*o=fopen(argv[5],"w"); for(double z:grid) fprintf(o,"%.17g\n",z); fclose(o); } }
