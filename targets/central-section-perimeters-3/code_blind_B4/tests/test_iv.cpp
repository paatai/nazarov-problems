// tests: (1) interval operations against __float128, (2) jets of kernels()/locals() against finite differences
#define main main_verify
#include "verify_point.cpp"
#undef main
#include <quadmath.h>
#include <random>
int main(int ac,char**av){ fesetround(FE_TONEAREST); mt19937_64 rg(7); uniform_real_distribution<double> U(-3,3),U1(0.05,3); long bad=0; const long NT=2000000;
  for(long t=0;t<NT;t++){ double a=U(rg),b=U(rg),c=U(rg),d=U(rg); if(a>b) swap(a,b); if(c>d) swap(c,d); double s=(U(rg)+3)/6,q=(U(rg)+3)/6; double x=min(b,max(a,a+s*(b-a))),y=min(d,max(c,c+q*(d-c)));
    fesetround(FE_UPWARD); I A(a,b),B(c,d); I r1=A+B,r2=A-B,r3=A*B,r5=sqr(A); double lo4=0,hi4=0,ls=0,hs=0; bool dv=(c>0||d<0); if(dv){ I r4=A/B; lo4=r4.lo();hi4=r4.hi(); } if(a>0){ I r=sqrti(A); ls=r.lo();hs=r.hi(); } fesetround(FE_TONEAREST);
    auto in=[&](double lo,double hi,__float128 v){ if(!((__float128)lo<=v&&v<=(__float128)hi)) bad++; }; __float128 X=x,Y=y;
    in(r1.lo(),r1.hi(),X+Y); in(r2.lo(),r2.hi(),X-Y); in(r3.lo(),r3.hi(),X*Y); in(r5.lo(),r5.hi(),X*X); if(dv) in(lo4,hi4,X/Y); if(a>0) in(ls,hs,sqrtq(X)); }
  for(long t=0;t<300000;t++){ double a=U1(rg),b=a+.3*U1(rg),x=a+(b-a)*(U(rg)+3)/6; x=min(b,max(a,x)); if(b>3.14) continue; fesetround(FE_UPWARD); I A(a,b); I l=logi(A),s=sini(A),c=cosi(A); fesetround(FE_TONEAREST); __float128 X=x; if(!(l.lo()<=logq(X)&&logq(X)<=l.hi())) bad++; if(!(s.lo()<=sinq(X)&&sinq(X)<=s.hi())) bad++; if(!(c.lo()<=cosq(X)&&cosq(X)<=c.hi())) bad++; }
  printf("interval operations: %ld trials, %ld violations\n",NT,bad);
  fesetround(FE_UPWARD); readcert(av[1]); fesetround(FE_TONEAREST); uniform_real_distribution<double> R(.6,1.2),X(.05,1.6),P(0,1.57); double worst=0;
  auto K=[&](double r,double x,double p,double*o){ fesetround(FE_UPWARD); I g[5]; kernels<I>(I(r),I(x),I(cos(p)),I(sin(p)),g); I l[4]; locals<I>(I(r),I(x),l); fesetround(FE_TONEAREST); for(int k=0;k<5;k++) o[k]=.5*(g[k].lo()+g[k].hi()); for(int k=0;k<4;k++) o[5+k]=.5*(l[k].lo()+l[k].hi()); };
  for(int t=0;t<3000;t++){ double r=R(rg),x=X(rg),p=P(rg),h=1e-4; J RR,XX,C,S; fesetround(FE_UPWARD); RR.v=I(r);RR.r=I(1.0);XX.v=I(x);XX.x=I(1.0); C.v=I(cos(p));S.v=I(sin(p));C.p=-S.v;S.p=C.v; J g[5],l[4]; kernels<J>(RR,XX,C,S,g); locals<J>(RR,XX,l); fesetround(FE_TONEAREST);
    double a[9],b[9],pp[9],pm[9],mp[9],mm[9]; auto md=[](const I&v){return .5*(v.lo()+v.hi());};
    auto cmp=[&](double u,double v,const char*n,int k){ double e=fabs(u-v)/(1+fabs(u)); if(e>worst){ worst=e; if(e>1e-4) printf("  deviation %s %d at %f %f %f: %.8f %.8f\n",n,k,r,x,p,u,v);} };
    K(r+h,x,p,a);K(r-h,x,p,b); for(int k=0;k<5;k++) cmp((a[k]-b[k])/(2*h),md(g[k].r),"g_r",k); for(int k=0;k<4;k++) cmp((a[5+k]-b[5+k])/(2*h),md(l[k].r),"l_r",k);
    K(r,x+h,p,a);K(r,x-h,p,b); for(int k=0;k<5;k++) cmp((a[k]-b[k])/(2*h),md(g[k].x),"g_x",k); for(int k=0;k<4;k++) cmp((a[5+k]-b[5+k])/(2*h),md(l[k].x),"l_x",k);
    K(r+h,x,p+h,pp);K(r+h,x,p-h,pm);K(r-h,x,p+h,mp);K(r-h,x,p-h,mm); for(int k=0;k<5;k++) cmp((pp[k]-pm[k]-mp[k]+mm[k])/(4*h*h),md(g[k].pr),"g_pr",k);
    K(r,x+h,p+h,pp);K(r,x+h,p-h,pm);K(r,x-h,p+h,mp);K(r,x-h,p-h,mm); for(int k=0;k<5;k++) cmp((pp[k]-pm[k]-mp[k]+mm[k])/(4*h*h),md(g[k].px),"g_px",k); }
  printf("jets against finite differences: largest relative deviation %.2e\n",worst); return bad!=0; }
