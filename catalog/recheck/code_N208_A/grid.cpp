// all pairs of the grid 2^-13: certified sign of G by enclosures where G is not tiny; reports min of G/(y-x)^2
#include "iv.hpp"
#include <vector>
int main(){ Fun F; const int M=1<<13, N=2*M; std::vector<double> l(N+1),u(N+1); for(int i=0;i<=N;i++){ double x=(double)i/N; Iv v=(4L*i<=N)?F.L(x):((2L*i<=N)?F.Q(Iv(x)):F.J(x)); l[i]=std::max(0.0,v.lo); u[i]=v.hi; }
 double r=(F.r2-Iv(1.0)).lo; long pairs=0,cert=0,unc=0; double mr=1e9; int mi=0,mj=0; 
 for(int i=1;i<=M;i++) for(int j=i+1;j<=M;j++){ double d=(double)(j-i)/M, by=l[2*j]; double g=std::max(dn(std::sqrt(dn(d*d+dn(by*by)))),dn(d+dn(r*by))); g=dn(dn(g+l[2*i])-2*u[i+j]); pairs++; if(g>0) cert++; else unc++; double q=g/(d*d); if(q<mr){mr=q;mi=i;mj=j;} }
 printf("pairs (x>0,x<y) on grid 2^-13: %ld, G>0 certified: %ld, not certified: %ld; min lower bound of G/(y-x)^2 = %.4g at x=%.6f y=%.6f\n",pairs,cert,unc,mr,(double)mi/M,(double)mj/M);
 // F_c''(u)=2(J'(c+u)^2-J'(c-u)^2)+8-4 gamma J(c)/J(c-u) on a grid
 double g0=0.5*(F.gamma.lo+F.gamma.hi), m=1e9,mc=0,mu=0; const int K=2048; auto mid=[](Iv a){return 0.5*(a.lo+a.hi);};
 for(int a=K/2;a<K;a++) for(int b=0;a+b<K&&a-b>=K/2;b++){ double c=(double)a/K,uu=(double)b/K; double jp=mid(F.dJ(c+uu)),jm=mid(F.dJ(c-uu)); double v=2*(jp*jp-jm*jm)+8-4*g0*mid(F.J(c))/mid(F.J(c-uu)); if(v<m){m=v;mc=c;mu=uu;} }
 printf("min of F_c''(u) on the grid 1/2048: %.6g at c=%.5f u=%.5f\n",m,mc,mu); }
