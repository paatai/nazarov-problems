// Curated by Paata Ivanisvili : is the middle level of [y2|l'|X|r'|y1] <= rho for all y2>=m2, y1>=m1, l'>=l, r'>=r ?  rigorous (iv=1)
// X>=max(m1,m2): corner (Lemma A, polarization). X<max(m1,m2): adaptive boxes, three bounds: position (Lemma G), closing one gap (W), containing set.
#include "ilev.hpp"
namespace dbl {
#include "their/lev3.h"
}
static bool IV; static long nev;
static double E(int n,const double*L,const double*G,int i){ nev++; if(IV) return lev_up(n,L,G,i); double w[4]; dbl::lev(n,L,G,w); return w[i]*(1+3e-5); }
static const double UP=1+4e-16,DN=1-4e-16;
static double pos(double z){ if(z>.5)z=.5; return 2*std::sqrt(z*(1-z)*UP)*(1+1e-15); }
static double W(double m,double g){ double L[2]={(1-m)*UP,m},G[1]={g}; return E(2,L,G,0); }   // long block, m<=1/2; decreasing in m, g
static double rho,l_,r_;
static bool box(double X1,double X2,double a,double b,int dep){ // X in [X1,X2], y1 in [a,b]
  double A2=(1-X1-a)+4e-16; if(pos((b+X2)*UP)<=rho||pos((A2+X2)*UP)<=rho) return true;
  double d=(X2-X1)*UP; double gl=l_,gr=r_; if(r_>=l_) gr=(r_-d)*DN; else gl=(l_-d)*DN; if(gl>0&&gr>0){ double L[3]={A2,X2,b},G[2]={gl,gr}; if(E(3,L,G,1)<=rho) return true; }
  if(dep<4||dep>9){ if(r_>0){ double m=b<=.5?a:(a>=.5?1-b:std::min(a,1-b)); if(m>0&&m<=.5&&W(m*DN,r_)<=rho) return true; } if(l_>0){ double lo2=1-X2-b,hi2=1-X1-a; double m=hi2<=.5?lo2:(lo2>=.5?1-hi2:std::min(lo2,1-hi2)); if(m>0&&m<=.5&&W(m*DN,l_)<=rho) return true; } }
  if(dep>26) return false; double gm=std::max(l_,r_); if((X2-X1)>.35*gm||(X2-X1)/X2*.5>(b-a)){ double c=.5*(X1+X2); return box(c,X2,a,b,dep+1)&&box(X1,c,a,b,dep+1); } double c=.5*(a+b); return box(X1,X2,a,c,dep+1)&&box(X1,X2,c,b,dep+1); }
// sup over 0<x<=mu of the level of the right block of [1-x|>=c|x] <= need ? (cells, containing sets)
static bool v2sup(double mu,double c,double need){ if(pos(mu)<=need) return true; double x2=mu,r=1.02; for(int t=0;t<300;t++){ { double L[2]={1.,x2},G[1]={c}; if(E(2,L,G,1)<=need) return true; }
    double x1=x2/r*DN; double L[2]={(1-x1)+4e-16,x2},G[1]={c}; if(E(2,L,G,1)>need){ if(r<1.0005) return false; r=1+(r-1)*.4; continue; } x2=x1; r=1+(r-1)*1.5; } return false; }
extern "C" int corner_ok(double m2,double m1,double l,double r,double rh,int iv){ IV=iv; if(r<=0||m1<=0) return W(m2,l)<=rh&&v2sup(std::min(m2,.5),l,rh); double L[3]={m2,(1-m1-m2)+4e-16,m1},G[2]={l,r}; return E(3,L,G,1)<=rh; }
extern "C" int region_ok(double m2,double m1,double l,double r,double rh,int iv){ if(r<=0||m1<=0) return 1; IV=iv; rho=rh;l_=l;r_=r; double ms=std::max(m1,m2); if(1-m1-m2<ms) ms=1-m1-m2; return box(0,ms+4e-16,m1,(1-m2)*UP,0); }
extern "C" long evals(){ return nev; }
