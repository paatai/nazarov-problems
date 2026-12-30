// Curated by Paata Ivanisvili
// (F1): half disc with the diameter [-1,1], density r^2; M0(a) = sup of the mean of a s+sqrt(1-a^2) r over the convex sets that contain [-1,1].
// Claim: M0(a) <= 0.689641-0.1 a^2 for 0.07<=a<=0.5, and <= 0.689641-0.085 a^2 for 0.5<=a<=1.
// Method: nodes a_i=sin(al_i). M0 is the restriction of a sublinear function of (a,eta), so between two nodes at the angle d it is at most
// max(M0(a_i),M0(a_{i+1}))/cos(d/2). So it suffices that M0(a_i), M0(a_{i+1}) <= cos(d/2) (0.689641-k a_{i+1}^2) for each i.
#include "chord.h"
#include <cstdio>
static bool node(D al,D lam){ Seg g; g.sq=I(-1.);g.sp=I(1.);g.e=I(0.);g.un=I(sin(al));g.nn=I(0.);g.n3=I(cos(al)); return cellOK(g,1.5707963267948966,1.5707963267948966,lam,2000); }
int main(){ struct{D a,b,k;} P[2]={{.07,.5,.1},{.5,1.,.085}}; for(auto&p:P){ D x=asin(p.a)-1e-9,X=asin(p.b)+1e-9; long n=0; D mind=9; while(x<X){ D d=2e-2; for(;;){ D y=min(X,x+d),s=min(1.,sin(y)+1e-12),lam=cos(.5*(y-x)+1e-9)*(.689641-p.k*s*s)-1e-12; if(node(x,lam)&&node(y,lam)) break; d*=.5; if(d<1e-6){ printf("FAIL at a=%.6f\n",sin(x)); return 1; } } mind=min(mind,d); n++; x=min(X,x+d); if(x>=X) break; } printf("constant %.3f on [%.2f,%.2f]: proved, %ld intervals, shortest %.1e\n",p.k,p.a,p.b,n,mind); } }
