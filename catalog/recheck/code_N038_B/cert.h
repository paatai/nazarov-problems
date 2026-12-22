// Interval verification routines (reader B). Directed rounding. Compile with -frounding-math, no -ffast-math.
// All abscissae are dyadic rationals with few bits, hence exact in double arithmetic.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;
typedef vector<double> V;
struct RUp{int o;RUp(){o=fegetround();fesetround(FE_UPWARD);} ~RUp(){fesetround(o);}};
struct RDn{int o;RDn(){o=fegetround();fesetround(FE_DOWNWARD);} ~RDn(){fesetround(o);}};
struct RNr{int o;RNr(){o=fegetround();fesetround(FE_TONEAREST);} ~RNr(){fesetround(o);}};
// digit e=(i,j): shift = A1*i + A2*j with (A1,A2)=(u,3-u) (lag=0) or (3-w,w) (lag=1, w=3/(1+4t)); affine in the parameter
struct Law{ double lo[9],hi[9]; }; // lower and upper bounds of the weights p_e
struct Sh{ double a[9],b[9]; };    // min and max of the shift over the parameter interval
static const int DI[9]={-1,-1,-1,0,0,0,1,1,1}, DJ[9]={-1,0,1,-1,0,1,-1,0,1};
inline double shiftv(int e,double u,int lag){ int i=DI[e],j=DJ[e]; return lag? (3.0*i+(j-i)*u) : (3.0*j+(i-j)*u); }
inline Sh shifts(double ua,double ub,int lag){ Sh s; for(int e=0;e<9;e++){ double x=shiftv(e,ua,lag),y=shiftv(e,ub,lag); s.a[e]=min(x,y); s.b[e]=max(x,y);} return s; }
// weights: class zero, anti, half, diag given as rational num/den
inline void setlaw(Law&L,double zn,double zd,double an,double ad,double hn,double hd,double dn,double dd){
  volatile double n,d; 
  for(int e=0;e<9;e++){ int i=DI[e],j=DJ[e]; if(i==0&&j==0){n=zn;d=zd;} else if(i==0||j==0){n=hn;d=hd;} else if(i==j){n=dn;d=dd;} else {n=an;d=ad;}
    { RDn r; volatile double q=n/d; L.lo[e]=q; } { RUp r; volatile double q=n/d; L.hi[e]=q; } } }
// nearest-mode iterate for constructing test functions (no rigor needed)
inline double evn(const V&f,int n,double y,bool closed){ y=fabs(y); if(closed? y>1: y>=1) return 0; double z=y*n; int k=(int)z; if(k>=n) return f[n]; double fr=z-k; return (1-fr)*f[k]+fr*f[k+1]; }
inline void iter(const V&f,V&g,int n,const Law&L,double u,int lag,bool closed){ g.assign(n+1,0.0); double s[9],p[9]; for(int e=0;e<9;e++){s[e]=shiftv(e,u,lag);p[e]=2*(L.lo[e]+L.hi[e]);}
  for(int k=0;k<=n;k++){ double x=(double)k/n,t=0; for(int e=0;e<9;e++) t+=p[e]*evn(f,n,4*x+s[e],closed); g[k]=t; } if(!closed) g[n]=0; }
// ---- rigorous part. g given by values at knots k/Ng, k=0..Ng (even function). 
struct G{ int Ng; V full; // full[k+Ng], k=-Ng..Ng
  void set(const V&g){ Ng=g.size()-1; full.resize(2*Ng+1); for(int k=0;k<=Ng;k++){full[Ng+k]=g[k];full[Ng-k]=g[k];} }
  // value by linear interpolation at y (|y|<=1), in current rounding mode (all terms nonnegative)
  inline double at(double y) const { double z=y*Ng; double fl=floor(z); int k=(int)fl; double fr=z-fl; if(k>=Ng) return full[2*Ng]; if(fr==0) return full[k+Ng]; return (1-fr)*full[k+Ng]+fr*full[k+1+Ng]; } };
// lower bound of g on [lo,hi] (0 if the interval leaves (-1,1)); rounding mode must be DOWNWARD
inline double gmin(const G&g,double lo,double hi){ if(lo<=-1||hi>=1) return 0; double m=min(g.at(lo),g.at(hi)); int a=(int)floor(lo*g.Ng)+1,b=(int)ceil(hi*g.Ng)-1; for(int k=a;k<=b;k++) m=min(m,g.full[k+g.Ng]); return m; }
// upper bound of g on [lo,hi] intersected with [-1,1]; rounding mode must be UPWARD
inline double gmax(const G&g,double lo,double hi){ if(hi<-1||lo>1) return 0; lo=max(lo,-1.0);hi=min(hi,1.0); double m=max(g.at(lo),g.at(hi)); int a=(int)floor(lo*g.Ng)+1,b=(int)ceil(hi*g.Ng)-1; for(int k=a;k<=b;k++) m=max(m,g.full[k+g.Ng]); return m; }
// Rbar[c] >= sup g/L_u g on cell c=[c/Nx,(c+1)/Nx], g vanishing exactly at |x|=1, Nx>=4Ng, Nx/Ng power of two
inline bool Rbar(const G&g,const Law&L,const Sh&s,int Nx,V&R){ R.assign(Nx,0); int Ng=g.Ng; if(Nx%(4*Ng)) {printf("bad grid\n");exit(1);} 
  if(g.full[2*Ng]!=0) {printf("g(1)!=0\n");exit(1);} for(int k=0;k<Ng;k++) if(!(g.full[Ng+k]>0)) return false;
  V den(Nx); double h=1.0/Nx; int q=3*(Nx/4);
  { RDn r; for(int c=0;c<q;c++){ double xa=c*h,xb=(c+1)*h; volatile double t=0; for(int e=0;e<9;e++){ double lo=4*xa+s.a[e],hi=4*xb+s.b[e]; if(lo<=-1||hi>=1) continue; volatile double z=4*L.lo[e]*gmin(g,lo,hi); t=t+z; } den[c]=t; } }
  { RUp r; for(int c=0;c<q;c++){ double xa=c*h,xb=(c+1)*h; if(!(den[c]>0)) return false; volatile double z=max(g.at(xa),g.at(xb)); R[c]=z/den[c]; } }
  // |x|>=3/4: only the shift -3 (digit (-1,-1), e=0) is active; g(x) and g(4x-3) are affine on the cell; the quotient of affine functions is monotone
  int B=Nx/Ng; for(int c=q;c<Nx;c++){ double best=0; for(int w=0;w<2;w++){ int k=c+w; if(k==Nx){ RUp r; volatile double z=16*L.lo[0]; z=1.0/z; best=max(best,(double)z); continue; }
        double num,dn; { RUp r; num=g.at(k*h); } { RDn r; double y=4.0*(k*h)-3; volatile double z=4*L.lo[0]*g.at(y); dn=z; } if(!(dn>0)) { if(c==q&&w==0&&0) continue; return false; } { RUp r; volatile double z=num/dn; best=max(best,(double)z);} }
    R[c]=best; } (void)B; return true; }
// Sbar[c] >= sup L_u g/g on cell c ; g>0 on the closed interval, 0 outside
inline bool Sbar(const G&g,const Law&L,const Sh&s,int Nx,V&S){ S.assign(Nx,0); double h=1.0/Nx; V num(Nx);
  { RUp r; for(int c=0;c<Nx;c++){ double xa=c*h,xb=(c+1)*h; volatile double t=0; for(int e=0;e<9;e++){ double lo=4*xa+s.a[e],hi=4*xb+s.b[e]; if(lo>1||hi<-1) continue; volatile double z=4*L.hi[e]*gmax(g,lo,hi); t=t+z; } num[c]=t; } }
  V lo(Nx); { RDn r; for(int c=0;c<Nx;c++){ double xa=c*h,xb=(c+1)*h; double m=min(g.at(xa),g.at(xb)); int a=(int)floor(xa*g.Ng)+1,b=(int)ceil(xb*g.Ng)-1; for(int k=a;k<=b;k++) m=min(m,g.full[k+g.Ng]); lo[c]=m; if(!(m>0)) return false; } }
  { RUp r; for(int c=0;c<Nx;c++){ volatile double z=num[c]/lo[c]; S[c]=z; } } return true; }
// dual iteration: b_{j+1}(y) = sum_e p_e * max_{x in ((y-s_e)/4)} b_j(x) M(x)^kap ; returns true if sup b_n <= lam^n for some n<=nmax. rate: best (sup b_n)^{1/n}
inline bool dual(const V&M,int kap,const Law&L,const Sh&s,double lam,int nmax,double&rate,int&nused){ int Nx=M.size(); V P(Nx),b(Nx,1.0),A(2*Nx),bn(Nx); double h=1.0/Nx; RUp r;
  for(int c=0;c<Nx;c++){ volatile double z=1; for(int i=0;i<kap;i++) z=z*M[c]; P[c]=z; }
  vector<int> dummy; rate=1e300; 
  // precompute index ranges: x in [(ya-s.b)/4,(yb-s.a)/4]
  double lamn=1; // lower bound of lam^n
  for(int n=1;n<=nmax;n++){
    for(int c=0;c<Nx;c++){ volatile double z=b[c]*P[c]; A[Nx+c]=z; A[Nx-1-c]=z; }
    double sup=0;
    for(int c=0;c<Nx;c++){ double ya=c*h,yb=(c+1)*h; double t=0; for(int e=0;e<9;e++){ double lo=(ya-s.b[e])/4,hi=(yb-s.a[e])/4; int a=(int)floor(lo*Nx),z=(int)ceil(hi*Nx)-1; if(a<-Nx||z>=Nx){printf("range\n");exit(1);} double m=0; for(int k=a;k<=z;k++) m=max(m,A[k+Nx]); t+=L.hi[e]*m; } bn[c]=t; if(t>sup)sup=t; }
    b.swap(bn); { RDn q; volatile double z=lamn*lam; lamn=z; }
    double rt; { RNr q; rt=pow(sup,1.0/n);} if(rt<rate){rate=rt;nused=n;} if(sup<=lamn){ nused=n; return true; } if(sup>1e200) return false; }
  return false; }
