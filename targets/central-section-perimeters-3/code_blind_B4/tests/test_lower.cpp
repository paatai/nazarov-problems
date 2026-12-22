// test of verify_lower.cpp: on random rectangles the certified lower bound of G is compared with G at random points (quadruple precision); the same for fval, m(d), D(d), M(h)
#define main main_lower
#include "verify_lower.cpp"
#undef main
#include <quadmath.h>
#include <random>
typedef __float128 Q; const Q PIQ=M_PIq;
Q LamQ(Q a,Q b){ if(fabsq(a-b)<1e-18Q*(a+b)) return 2/(a+b); return (logq(b)-logq(a))/(b-a); }
Q GQ(Q r,Q h,Q M,Q lam,Q a,Q b){ Q Za=M*cosq(a),Ya=M*sinq(a),Zb=M*cosq(b),Yb=M*sinq(b); return r*logq(Ya/h)+M*M*sinq(b-a)*LamQ(Ya,Yb)+Zb*h*LamQ(Yb,h)-lam*(hypotq(Za-r,Ya)+2*M*sinq((b-a)/2)+hypotq(Zb,Yb-h)-hypotq(r,h)); }
Q mQ(Q d){ Q h=sqrtq(PIQ*PIQ/4-d*d),lo=0,hi=PIQ/2; for(int k=0;k<110;k++){ Q m=(lo+hi)/2; if(m+cosq(m)<PIQ/(2*h)) lo=m; else hi=m; } return h*sinq(lo); }
Q DQ(Q d){ Q m=mQ(d); return 1/sqrtq(1/(d*d)+1/(m*m)); }
int main(){ mt19937_64 rg(3); uniform_real_distribution<double> U(0,1); long bad=0,n=0; double gap=0;
  for(int t=0;t<200000;t++){ double r0=.577+.62*U(rg),w=.005*U(rg),h0=.577+.6*U(rg),v=.01*U(rg),M=max(r0+w,h0+v)+.012+.1*U(rg),lam=2*U(rg); double a0=.02+1.4*U(rg),da=.05*U(rg)*U(rg),b0=a0+(1.55-a0)*U(rg),db=.05*U(rg)*U(rg); if(b0+db>1.57||a0+da>1.57) continue;
    fesetround(FE_UPWARD); Arc A; A.r=I(r0,r0+w); A.h=I(h0,h0+v); A.M=M; A.lam=lam; A.c=sqrti(sqr(A.r)+sqr(A.h)); double lo=Glow(A,a0,a0+da,b0,b0+db); fesetround(FE_TONEAREST);
    for(int k=0;k<4;k++){ Q r=r0+(Q)w*U(rg),h=h0+(Q)v*U(rg),a=a0+(Q)da*U(rg),b=b0+(Q)db*U(rg); if(b<a) continue; Q g=GQ(r,h,M,lam,a,b); n++; if(!((Q)lo<=g)) bad++; gap=max(gap,(double)(g-lo)); } }
  printf("G: %ld comparisons, %ld violations, largest gap %.3f\n",n,bad,gap); bad=0; double g2=0,g3=0;
  for(int t=0;t<3000;t++){ double d=.6+.611*U(rg); fesetround(FE_UPWARD); double m=m_low(d),D=D_low(d),h=.45+.4*U(rg),Mc=Mcap(h); fesetround(FE_TONEAREST); Q mq=mQ(d),Dq=DQ(d); if(!((Q)m<=mq)||!((Q)D<=Dq)) bad++; g2=max(g2,(double)(mq-m)); 
    if(Mc<M0){ if(!(DQ(Mc)>=(Q)h)) bad++; g3=max(g3,(double)(DQ(Mc)-h)); } }
  printf("m, D, M(h): %ld violations, largest gaps %.1e %.1e\n",bad,g2,g3); return 0; }
