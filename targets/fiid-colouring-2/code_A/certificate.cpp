// Curated by Paata Ivanisvili
//
// Certificate for condition (C) of Theorem 2 in constructor_A.md, for given thresholds (Proposition 3 there).
//
//   usage:    certificate d q thresholds_file parameters_file [grid_file]
//   compile:  g++ -O2 -ffp-contract=off -o certificate certificate.cpp
//
// thresholds_file: J and then the integers 1000 c_1, ..., 1000 c_J.
// parameters_file: enclosures of the numbers of phase 1, written by phase1.py.
//
// Arithmetic. All claimed inequalities are checked with intervals of double numbers. Every operation is done in rounding
// to nearest and then moved to the next double number in the outward direction. Approximations found without error
// control (functions with "double" only) serve as candidates; nothing is assumed about them.
//
// What is checked, for a grid 0=t_0<t_1<...<t_K=1, vectors v>0 and vectors lo, hi, top (see Section 6 of constructor_A.md):
//   (i)   D_xG(x,s)v <= kappa v  with kappa <= 0.995, for all s in [t_k,t_{k+1}] and all x with lo <= x <= top,
//         where top is the upper bound of the solution at t_k (top=1 for k=0);
//   (ii)  G(lo,t_{k+1}) >= lo   and   G(hi,t_{k+1}) <= hi   (not for the last interval, where lo=0);
// then min(hi,top) is the new vector top.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<double> Vd;

[[noreturn]] static void fail(const char*s){ fprintf(stderr,"%s\n",s); exit(1); }

// ---------- interval arithmetic ----------
static inline double up(double x){ return nextafter(x, INFINITY); }
static inline double dn(double x){ return nextafter(x,-INFINITY); }
struct Iv{ double lo,hi; Iv(double x=0):lo(x),hi(x){} Iv(double a,double b):lo(a),hi(b){} };
static inline Iv operator+(Iv a,Iv b){                          // a sum of doubles whose rounded value is 0 is exactly 0
  double l=dn(a.lo+b.lo), h=a.hi+b.hi; if(a.lo>=0&&b.lo>=0&&l<0) l=0; return Iv(l,h==0?0:up(h)); }
static inline Iv operator-(Iv a,Iv b){ return Iv(dn(a.lo-b.hi),up(a.hi-b.lo)); }
static inline Iv operator*(Iv a,Iv b){                          // only for intervals of nonnegative numbers
  if(a.lo<0||b.lo<0) fail("negative factor");
  return Iv(max(0.0,dn(a.lo*b.lo)),(a.hi==0||b.hi==0)?0:up(a.hi*b.hi)); }
static inline Iv operator/(Iv a,Iv b){
  if(a.lo<0||b.lo<=0) fail("bad division");
  return Iv(max(0.0,dn(a.lo/b.hi)),a.hi==0?0:up(a.hi/b.lo)); }
static inline Iv clip(Iv a){ return Iv(max(a.lo,0.0),a.hi); }   // for numbers that are known to be nonnegative
static inline double clip(double a){ return a; }

// ---------- value and derivative in one direction ----------
template<class T> struct Du{ T a,b; Du(double x=0):a(x),b(0.0){} Du(T x,T y):a(x),b(y){} };
template<class T> Du<T> operator+(Du<T> x,Du<T> y){ return Du<T>(x.a+y.a,x.b+y.b); }
template<class T> Du<T> operator*(Du<T> x,Du<T> y){ return Du<T>(x.a*y.a,x.a*y.b+x.b*y.a); }
template<class S> struct Lift{ template<class T> static S f(const T&x){ return x; } };
template<class T> struct Lift<Du<T>>{ static Du<T> f(const T&x){ return Du<T>(x,T(0.0)); } };

// ---------- data ----------
static int d,q,J,N;                // N=4J+1 classes: index 4(n-1)+0,1,2,3 for a_n, b_n, c_n, d_n; index 4J for L
static double Cb[24][24];          // binomial coefficients
static vector<int> thr;            // 1000 c_n
static vector<char> dead;          // classes of probability zero; they do not occur and their components are not used
template<class T> struct Par{      // pi: activation probability, co=1-pi, w=p_n(i), P=P_n, phi: probability to lie in F (class d_n)
  vector<vector<T>> pi,co,w; vector<T> al,ga,be,dl,si,P,phi,nrm; };
static int clampthr(int c,int i){ return min(1000,max(0,c-1000*i)); }
static void header(FILE*f){ int c=fgetc(f); if(c=='#'){ while(c!='\n'&&c!=EOF) c=fgetc(f); } else ungetc(c,f); }   // skips a first line that starts with #
static double readnumber(FILE*f){ char b[64]; if(fscanf(f,"%63s",b)!=1) fail("parameter file too short"); return strtod(b,0); }

static void readpar(const char*name,Par<Iv>&p){
  FILE*f=fopen(name,"r"); if(!f) fail("no parameter file"); header(f);
  auto g=[&](){ double l=readnumber(f),h=readnumber(f); if(!(0<=l&&l<=h)) fail("bad enclosure"); return Iv(l,h); };
  p.pi.assign(J+1,vector<Iv>(d+1,Iv(0.0))); p.co=p.pi; p.w=p.pi; p.al.assign(J+1,Iv(0.0)); p.ga=p.be=p.dl=p.si=p.al; p.P.assign(J+1,Iv(1.0));
  p.w[0][d]=Iv(1.0);
  for(int n=1;n<=J;n++){
    for(int i=0;i<=d;i++){ int z=clampthr(thr[n],i); p.pi[n][i]=Iv((double)z)/Iv(1000.0); p.co[n][i]=Iv((double)(1000-z))/Iv(1000.0); }
    p.al[n]=g(); p.ga[n]=g(); p.be[n]=g(); p.dl[n]=g(); p.si[n]=g(); p.P[n]=g(); for(int i=1;i<=d;i++) p.w[n][i]=g(); }
  fclose(f); }
static void midpoints(const Par<Iv>&p,Par<double>&m){
  auto mv=[](const vector<Iv>&x){ Vd y; for(Iv z:x) y.push_back((z.lo+z.hi)/2); return y; };
  auto mm=[&](const vector<vector<Iv>>&x){ vector<Vd> y; for(auto&z:x) y.push_back(mv(z)); return y; };
  m.pi=mm(p.pi); m.co=mm(p.co); m.w=mm(p.w); m.al=mv(p.al); m.ga=mv(p.ga); m.be=mv(p.be); m.dl=mv(p.dl); m.si=mv(p.si); m.P=mv(p.P); }

// ---------- generating functions of Section 3 ----------
template<class S> static vector<S> powers(S x,int n){ vector<S> r(n+1,S(1.0)); for(int i=1;i<=n;i++) r[i]=r[i-1]*x; return r; }
// (y+z)^m-y^m = z * sum_{i<m} (y+z)^i y^{m-1-i}
template<class S> static S dpow(const vector<S>&pyz,const vector<S>&py,S z,int m){ S r(0.0); for(int i=0;i<m;i++) r=r+pyz[i]*py[m-1-i]; return z*r; }

// out[kappa] = \hat F_kappa(y). If unit is true, all h_n are 1 (this is the case y=1, before the numbers phi_n are known).
template<class T,class S> static void gen(const Par<T>&p,const vector<S>&y,vector<S>&out,bool unit){
  auto L=[&](const T&x){ return Lift<S>::f(x); };
  out.assign(N,S(0.0)); vector<vector<S>> W(J+1,vector<S>(d+1,S(0.0))),B(J+1,vector<S>(d+1,S(0.0))); vector<S> e(J+1),h(J+1); W[0][d]=S(1.0);
  for(int n=1;n<=J;n++){ int c=4*(n-1);
    h[n]= unit? S(1.0) : L(clip(T(1.0)-p.phi[n]))+L(p.phi[n])*y[c+3];
    e[n]=L(p.dl[n])*y[c]+L(p.be[n])*y[c+1];
    vector<S> ps=powers(L(p.si[n]),d),pe=powers(e[n],d);
    for(int i=1;i<=d;i++) if(clampthr(thr[n],i)<1000) for(int k=1;k<=i;k++)
      W[n][k]=W[n][k]+W[n-1][i]*L(p.co[n][i]*T(Cb[i-1][k-1]))*ps[k-1]*pe[i-k]; }
  vector<S> pl=powers(y[4*J],d); for(int i=0;i<=d;i++) B[J][i]=pl[i]; for(int i=1;i<=d;i++) out[4*J]=out[4*J]+W[J][i]*pl[i-1];
  for(int n=J;n>=1;n--){ int c=4*(n-1);
    for(int i=1;i<=d;i++) out[c+3]=out[c+3]+W[n][i]*B[n][i-1];                                        // class d_n
    S g=L(p.si[n])*h[n]+e[n], m=L(p.si[n])*h[n]+L(p.dl[n])*y[c], z=L(p.al[n])*y[c+2], ga=L(p.ga[n]);
    vector<S> pg=powers(g,d),pgg=powers(g+ga,d),pm=powers(m,d),pmz=powers(m+z,d),ps=powers(L(p.si[n]),d),pe=powers(e[n],d);
    for(int i=0;i<=d;i++){ int th=clampthr(thr[n],i); S t(0.0);
      if(th<1000){ S s=dpow(pgg,pg,ga,i); for(int k=0;k<=i;k++) s=s+L(T(Cb[i][k]))*ps[k]*pe[i-k]*B[n][k]; t=t+L(p.co[n][i])*s;
        if(i>=1) out[c]=out[c]+W[n-1][i]*L(p.co[n][i])*dpow(pgg,pg,ga,i-1); }                         // class a_n
      if(th>0){ t=t+L(p.pi[n][i])*dpow(pmz,pm,z,i);
        if(i>=1){ out[c+1]=out[c+1]+W[n-1][i]*L(p.pi[n][i])*dpow(pmz,pm,z,i-1);                       // class b_n
                  out[c+2]=out[c+2]+W[n-1][i]*L(p.pi[n][i])*pmz[i-1]; } }                             // class c_n
      B[n-1][i]=t; } } }
template<class T> static void normalise(Par<T>&p){ p.phi.assign(J+1,T(0.0)); vector<T> y(N,T(1.0)); gen<T,T>(p,y,p.nrm,true); for(int n=1;n<=J;n++) p.phi[n]=p.nrm[4*(n-1)+3]/p.P[n]; }

// G(x,t)=(1-t) sum_{j=2}^q (-1)^j (j-1) C(q,j) Phi(r(1-j/q+(j/q)x)), r=(1-t)^3, s=1-t; pos and neg: sums over even and odd j
template<class T,class S> static void evalG(const Par<T>&p,const vector<S>&x,T s,vector<S>&pos,vector<S>&neg){
  auto L=[&](const T&u){ return Lift<S>::f(u); }; pos.assign(N,S(0.0)); neg.assign(N,S(0.0)); T r=s*s*s;
  for(int j=2;j<=q;j++){ vector<S> y(N),o; T c1=T((double)(q-j))/T((double)q)*r, c2=T((double)j)/T((double)q)*r;
    for(int i=0;i<N;i++) y[i]=L(c1)+L(c2)*x[i];
    gen<T,S>(p,y,o,false); T cf=T((j-1)*Cb[q][j])*s;
    for(int i=0;i<N;i++) if(!dead[i]){ S v=L(cf/p.nrm[i])*o[i]; if(j%2==0) pos[i]=pos[i]+v; else neg[i]=neg[i]+v; } } }

int main(int argc,char**argv){
  if(argc<5) fail("usage: certificate d q thresholds_file parameters_file [grid_file]");
  d=atoi(argv[1]); q=atoi(argv[2]); 
  FILE*f=fopen(argv[3],"r"); if(!f) fail("no thresholds file");
  header(f); if(fscanf(f,"%d",&J)!=1) fail("thresholds");
  thr.assign(J+1,0); for(int n=1;n<=J;n++){ if(fscanf(f,"%d",&thr[n])!=1) fail("thresholds"); }
  fclose(f);
  for(int i=0;i<24;i++){ Cb[i][0]=1; for(int j=1;j<=i;j++) Cb[i][j]=Cb[i-1][j-1]+(j<=i-1?Cb[i-1][j]:0); }
  N=4*J+1; Par<Iv> Q; Par<double> P; readpar(argv[4],Q); midpoints(Q,P); normalise(Q); normalise(P);
  dead.assign(N,0); int nd=0; double wid=0,mn=1; for(int i=0;i<N;i++){ if(Q.nrm[i].hi==0){ dead[i]=1; nd++; } else { if(!(Q.nrm[i].lo>0)) fail("weight not decided"); wid=max(wid,(Q.nrm[i].hi-Q.nrm[i].lo)/Q.nrm[i].lo); mn=min(mn,Q.nrm[i].lo); } }
  puts("Curated by Paata Ivanisvili");
  printf("d=%d q=%d J=%d: %d classes, %d of them with probability zero; smallest other weight %.2e, relative width at most %.1e\n",d,q,J,N,nd,mn,wid);

  // candidates (no error control)
  typedef Du<double> DD; typedef Du<Iv> DI;
  auto G=[&](const Vd&x,double t,Vd&o){ Vd a,b; evalG<double,double>(P,x,1-t,a,b); o.resize(N); for(int i=0;i<N;i++) o[i]=a[i]-b[i]; };
  auto solve=[&](Vd&x,double t){ Vd o; for(int it=0;it<4000;it++){ G(x,t,o); double e=0; for(int i=0;i<N;i++) e=max(e,fabs(o[i]-x[i])); x=o; if(e<1e-13) break; } };
  auto weights=[&](const Vd&x,double t,Vd&v){           // v = 1 + D_xG(x,t) v
    for(int it=0;it<4000;it++){ vector<DD> X(N),a,b; for(int i=0;i<N;i++) X[i]=DD(x[i],v[i]); evalG<double,DD>(P,X,1-t,a,b);
      double e=0; for(int i=0;i<N;i++){ double z=1+a[i].b-b[i].b; e=max(e,fabs(z-v[i])/z); v[i]=z; } if(e<1e-4) break; } };

  const double eps=1e-7, KAPPA=0.995; double t=0,dt=1e-4,worst=0,tw=0,vmax=0; Vd x(N,1.0),v(N,1.0),top(N,1.0),grid(1,0.0); int steps=0,trials=0; bool last=false;
  while(!last){
    weights(x,t,v); for(int i=0;i<N;i++) if(!(v[i]>0)) fail("weights");
    for(;;){ trials++; double t1=t+dt; last=(t1>=1); if(last) t1=1; Vd x1=x,v1=v,lo(N,0.0),hi(N,1.0); bool good=true;
      if(!last){ solve(x1,t1); weights(x1,t1,v1); for(int i=0;i<N;i++){ lo[i]=max(0.0,x1[i]-eps*v1[i]); hi[i]=min(1.0,x1[i]+eps*v1[i]); } }
      for(int i=0;i<N;i++) if(!dead[i]&&!(lo[i]<=top[i]&&lo[i]<=hi[i])) good=false;
      double kap=0;
      if(good){ vector<DI> X(N),a,b; for(int i=0;i<N;i++) X[i]= dead[i]? DI(Iv(0.0),Iv(0.0)) : DI(Iv(lo[i],top[i]),Iv(v[i]));       // (i)
        evalG<Iv,DI>(Q,X,Iv(last?0.0:dn(1-t1),up(1-t)),a,b); for(int i=0;i<N;i++) if(!dead[i]) kap=max(kap,up(up(a[i].b.hi-b[i].b.lo)/v[i])); good=(kap<=KAPPA); }
      if(good&&!last){ vector<Iv> Y(N),a,b; Iv s(dn(1-t1),up(1-t1));                                                               // (ii)
        for(int i=0;i<N;i++){ Y[i]=Iv(lo[i]); }
        evalG<Iv,Iv>(Q,Y,s,a,b); for(int i=0;i<N;i++) if(!dead[i]&&!(dn(a[i].lo-b[i].hi)>=lo[i])) good=false;
        for(int i=0;i<N;i++){ Y[i]=Iv(hi[i]); }
        evalG<Iv,Iv>(Q,Y,s,a,b); for(int i=0;i<N;i++) if(!dead[i]&&!(up(a[i].hi-b[i].lo)<=hi[i])) good=false; }
      if(!good){ dt*=0.6; if(dt<1e-9){ printf("NOT VERIFIED: stopped at t=%.8f\n",t); return 1; } continue; }
      steps++; if(kap>worst){ worst=kap; tw=t; } double vm=*max_element(v.begin(),v.end()); vmax=max(vmax,vm);
      if(steps%20==0||last){ printf("  interval %3d: [%.6f,%.6f]  kappa %.5f  max v %.1f  component a_1 of the box [%.5f,%.5f]\n",steps,t,t1,kap,vm,lo[0],top[0]); fflush(stdout); }
      grid.push_back(t1); if(!last){ t=t1; x=x1; v=v1; for(int i=0;i<N;i++) top[i]=min(hi[i],top[i]); dt*=1.25; } break; } }
  printf("VERIFIED: (i) and (ii) hold on %d intervals that cover [0,1); largest kappa %.6f (at t=%.6f); max v %.1f; %d trials\n",steps,worst,tw,vmax,trials);
  if(argc>5){ FILE*o=fopen(argv[5],"w"); fprintf(o,"# Curated by Paata Ivanisvili\n"); for(double z:grid) fprintf(o,"%.17g\n",z); fclose(o); }
  return 0; }
