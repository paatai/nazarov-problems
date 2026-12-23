// Planar lower bound (Lemma L of the report): for every bin [r0,r1] of rho0 in lower_table.txt (lines "r0 r1 c ell s") verify
//      A >= ell + s (rho0-c)      for all symmetric convex curves of perimeter 2 pi through (rho0,0) in the class of the report.
// For all h=rho(pi/2): find lambda >= 0 with  (i) 2 rho0 log(h/(2 rho0)) + lambda (pi-2 sqrt(rho0^2+h^2)) >= ell+s(rho0-c)  and
//      (ii) G(alpha,beta) >= 0 for alpha_P <= alpha <= beta <= alpha_V   (arcs with at most two vertices, on the circle of radius M(h); lambda<=2).
#include "iv.h"
#include <vector>
#include <cstring>
using namespace std;
long nbox=0,ncell=0,nfail=0; int maxd=0;
const double M0=1.2113633229846208;            // > sqrt(pi^2/4-1)  (checked below)
// lower bound for m(d): h=sqrt(pi^2/4-d^2), m=h sin(a) for any a in [0,pi/2] with a+cos(a) <= pi/(2h)
double m_low(double d){ I h2=0.25*sqr(PI)-sqr(I(d)); if(h2.lo()<=1.0) h2=I(max(1.0,h2.lo()),max(1.0,h2.hi())); I h=sqrti(h2), q=PI/(2.0*h); double lo=0,hi=1.5707963;
  for(int k=0;k<40;k++){ double m=.5*(lo+hi); I v=I(m)+cosi(I(m)); if(v.hi()<=q.lo()) lo=m; else hi=m; } if(lo<=0) return 0; I v=I(lo)+cosi(I(lo)); if(!(v.hi()<=q.lo())) return 0; return max(0.0,(h*sini(I(lo))).lo()); }
double D_low(double d){ double m=m_low(d); if(m<=0) return 0; I a=inv(sqr(I(d)))+inv(sqr(I(m))); return inv(sqrti(a)).lo(); }
// radius M with |W|<=M for all points W of the section if rho(pi/2)<=h1
double Mcap(double h1){ if(D_low(M0)<=h1) return M0; double lo=.6,hi=M0; for(int k=0;k<40;k++){ double m=.5*(lo+hi); if(D_low(m)>=h1) hi=m; else lo=m; } return hi; }
inline double LamLow(double a,double b){   // lower bound for the mean of 1/(a+t(b-a)), 0<=t<=1, a,b>0
  I s=2.0*inv(I(a)+I(b)); double v=s.lo(); if(fabs(a-b)>1e-3*(a+b)){ I q=(logi(I(max(a,b)))-logi(I(min(a,b))))/(I(max(a,b))-I(min(a,b))); v=max(v,q.lo()); } return v; }
struct Arc{ I r,h; double M,lam; I c; double aP,aV; };
double Glow(const Arc&A,double a0,double a1,double b0,double b1){
  I a(a0,a1),b(b0,b1), Ca=cosi(a),Sa=sini(a),Cb=cosi(b),Sb=sini(b), M(A.M); I Ya=M*Sa,Xa=M*Ca,Yb=M*Sb,Xb=M*Cb;
  I t1=A.r*logi(Ya/A.h); double db=b0-a1; I t2(0.0); if(db>0){ I sd=sini(I(min(db,3.14))); t2=I((sqr(M)*sd).lo())*I(LamLow(Ya.hi(),Yb.hi())); }
  I t3=I(max(0.0,Xb.lo()))*I(A.h.lo())*I(LamLow(Yb.hi(),A.h.lo()));
  I l1=sqrti(sqr(Xa-A.r)+sqr(Ya)), l3=sqrti(sqr(Xb)+sqr(Yb-A.h)); double dd=(I(b1)-I(a0)).hi(); I L=l1+2.0*(M*I(0.0,sini(I(0.5*max(dd,0.0))).hi()))+l3-A.c; return (t1+t2+t3-A.lam*L).lo(); }
bool posG(const Arc&A,double a0,double a1,double b0,double b1,int dep){
  if(b1<a0) return true; nbox++; double v=Glow(A,a0,a1,b0,b1); if(v>=0) return true; if(dep>=22){ return false; }
  if(a1-a0>=b1-b0){ double m=.5*(a0+a1); return posG(A,a0,m,b0,b1,dep+1)&&posG(A,m,a1,b0,b1,dep+1); } double m=.5*(b0+b1); return posG(A,a0,a1,b0,m,dep+1)&&posG(A,a0,a1,m,b1,dep+1); }
// enclosures of the angles where the circle leaves the strip between the lines through (-P0,V0) and (-V0,P0)
void angles(Arc&A){ // F_V(al)=M sin al - h(1+M cos al/r) is increasing: find al with F_V>=0 for all (r,h) in the cell ; F_P(al)=M sin al - h(M cos al/r-1) : find al with F_P<=0 for all (r,h)
  I M(A.M); double lo=0,hi=1.5707963; auto FV=[&](double al){ return (M*sini(I(al))-A.h*(I(1.0)+M*cosi(I(al))/A.r)).lo(); }; auto FP=[&](double al){ return (M*sini(I(al))-A.h*(M*cosi(I(al))/A.r-I(1.0))).hi(); };
  if(FV(hi)<0) A.aV=1.5707964; else { for(int k=0;k<40;k++){ double m=.5*(lo+hi); if(FV(m)>=0) hi=m; else lo=m; } A.aV=hi; }
  lo=1e-9; hi=1.5707963; if(FP(lo)>0) A.aP=1e-9; else { for(int k=0;k<40;k++){ double m=.5*(lo+hi); if(FP(m)<=0) lo=m; else hi=m; } A.aP=lo; } }
double c,ell,s;
I fval(const I&r,const I&h,double lam){ return 2.0*(r*logi(h/(2.0*r)))+lam*(PI-2.0*sqrti(sqr(r)+sqr(h)))-I(ell)-I(s)*(r-I(c)); }
bool cond1(double r0,double r1,double h0,double h1,double lam){ // centred form
  double rc=.5*(r0+r1),hc=.5*(h0+h1); I r(r0,r1),h(h0,h1); I f=fval(I(rc),I(hc),lam); I rt=sqrti(sqr(r)+sqr(h)); I dr=2.0*logi(h/(2.0*r))-I(2.0)-(2*lam)*(r/rt)-I(s), dh=2.0*(r/h)-(2*lam)*(h/rt);
  I v=f+dr*(r-I(rc))+dh*(h-I(hc)); return v.lo()>=0; }
bool cellok(double r0,double r1,double h0,double h1,int dep){
  ncell++; maxd=max(maxd,dep); I E=PI-2.0*sqrti(sqr(I(r0))+sqr(I(h0))); if(E.hi()<0) return true;                     // impossible: perimeter >= 4 sqrt(r^2+h^2)
  if(r0>1.0&&m_low(r0)>h1) return true;                                                                      // impossible: h >= m(rho0)
  { double Dl=D_low(min(r0,M0)); if(Dl>h1) return true; }
  double need=-1; for(int k=0;k<4;k++){ double rr=(k&1)?r1:r0,hh=(k&2)?h1:h0; double e=3.14159265358979-2*hypot(rr,hh); double q=ell+s*(rr-c)-2*rr*log(hh/(2*rr)); if(e>1e-3) need=max(need,q/e); }
  double lam=max(need,0.0); bool ok=cond1(r0,r1,h0,h1,lam); for(double dl:{.002,.008,.025}) if(!ok){ lam=max(need,0.0)+dl; ok=cond1(r0,r1,h0,h1,lam); }
  if(lam>2) ok=false;                                      // the reduction to at most two vertices on the circle needs lambda<=2
  if(ok&&lam>0){ Arc A; A.r=I(r0,r1); A.h=I(h0,h1); A.M=max(Mcap(h1),max(r1,h1)+.012); A.lam=lam; A.c=sqrti(sqr(A.r)+sqr(A.h)); angles(A); 
    int na=8; double w=(A.aV-A.aP)/na; for(int i=0;i<na&&ok;i++) for(int j=i;j<na&&ok;j++) ok=posG(A,A.aP+i*w,i==na-1?A.aV:A.aP+(i+1)*w,A.aP+j*w,j==na-1?A.aV:A.aP+(j+1)*w,0); }
  if(ok) return true; if(dep>=7){ nfail++; if(nfail<30) printf("FAIL rho0 [%.5f,%.5f] h [%.5f,%.5f] lam %.4f\n",r0,r1,h0,h1,lam); return false; }
  if((r1-r0)>=(h1-h0)){ double m=.5*(r0+r1); bool a=cellok(r0,m,h0,h1,dep+1); return cellok(m,r1,h0,h1,dep+1)&&a; } double m=.5*(h0+h1); bool a=cellok(r0,r1,h0,m,dep+1); return cellok(r0,r1,m,h1,dep+1)&&a; }
int main(int ac,char**av){ FILE*f=fopen(av[1],"r"); double r0,r1; double H0=.577; int k=0,i0=ac>2?atoi(av[2]):0,i1=ac>3?atoi(av[3]):100000; bool all=true; if(!f) return 1;
  vector<vector<double>> T; { double a,b,cc,e,ss; while(fscanf(f,"%lf %lf %lf %lf %lf",&a,&b,&cc,&e,&ss)==5) T.push_back({a,b,cc,e,ss}); } fclose(f); fesetround(FE_UPWARD);
  { I q=0.25*sqr(PI)-I(1.0); if(!(sqr(I(M0)).lo()>=q.hi())) { printf("M0 wrong\n"); return 1; } }
  for(auto&t:T){ if(k>=i0&&k<=i1){ r0=t[0]; r1=t[1]; c=t[2]; ell=t[3]; s=t[4]; double h0=min(H0,.577)-1e-9; double hm=sqrti(0.25*sqr(PI)-sqr(I(r0))).hi(); hm=min(hm,M0); int n=max(1,(int)ceil((hm-h0)/.01)); bool ok=true; long b0=nbox;
      for(int i=0;i<n;i++){ double a=h0+(hm-h0)*i/n,b= i==n-1? hm : h0+(hm-h0)*(i+1)/n; ok=cellok(r0,r1,a,b,0)&&ok; } all=all&&ok; if(!ok||k%10==0) printf("bin %d [%.5f,%.5f] ell %.4f %s boxes %ld\n",k,r0,r1,ell,ok?"ok":"NOT VERIFIED",nbox-b0),fflush(stdout); } k++; }
  printf("%s: %d bins, cells %ld, boxes %ld, depth %d, failures %ld\n",all?"VERIFIED":"NOT VERIFIED",k,ncell,nbox,maxd,nfail); return all?0:1; }
