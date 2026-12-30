// Curated by Paata Ivanisvili
// N121, hostile audit of Theorem 10 (d=7): OWN verification of the five-variable inequality of Section 11.4 in interval arithmetic
// (rounding mode "upward" for all operations, an interval is stored as (-lo,hi)); quadrature formulas different from thm10_check.cpp.
//   variables c in [c0(t),1], 0<=t<=T, 0<=y<=1, 0<=h<=1, 0<=mu<=gamma U; n=6, d=7, gamma_7=5/16, theta(vartheta)=1/16.
//   To show: for every point of the domain LB(U) > U, where M >= LB(rho), rho <= U and LB' < 1 (so M > rho).
// Formulas:
//  (F) for the eigenvalues A1>=A2>=0 of C:  int_0^{pi/2} sin p < max{K cos p, e cos p + sqrt(a sin^2 p - V cos^2 p)_+} > dp
//      = K/2 + (1/2) < a/sqrt(a+V) * arctan( sqrt(a+V)/(K-e) ) >,  a = A2+(A1-A2)cos^2 psi, < > = mean over psi in [0,pi/2];
//      the function of a is concave, so the chord in a on every psi-cell is a lower bound (tables T_Q, T_OM). One eigenvalue (A2=0) gives J_kappa and A.
//  (G) sqrt(R sin^2 p - V cos^2 p) is concave in p where it is real (V>=0): the trapezoidal rule is a lower bound.
//  (P) polar coordinates: A_T(tau0) = (1/2) int w(p) P3(tau0/cos p) dp + tail, P3(X)=P(|G_3|<=X), w = max(c cos p, sqrt(sin^2 p-theta)_+).
//  (L) Lambda(m,a,k) >= a P3(X)+sqrt(2/pi) k (1-exp(-X^2/2)) + m (1-P3(X)) for every X>=0.
// usage: own_t10 T1 T2 nt threads   |  own_t10 point c t y h mu
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cstdint>
#include <vector>
#include <thread>
#include <atomic>
#include <mutex>
#include <algorithm>
#include "tables.h"
#pragma STDC FENV_ACCESS ON
using std::max; using std::min; using std::vector;
struct I{double m,h;};                                   // the interval [-m,h]
static inline I mk(double lo,double hi){return {-lo,hi};}
static inline I pt(double x){return {-x,x};}
static inline I tb(const D2&x){return {-x.lo,x.hi};}
static inline double LO(I a){return -a.m;}
static inline double HI(I a){return a.h;}
static inline I operator+(I a,I b){return {a.m+b.m,a.h+b.h};}
static inline I operator-(I a,I b){return {a.m+b.h,a.h+b.m};}
static inline I operator*(I a,I b){double al=-a.m,ah=a.h,bl=-b.m,bh=b.h; double h=max(max(al*bl,al*bh),max(ah*bl,ah*bh)); double nl=a.m,nh=-ah; double m=max(max(nl*bl,nl*bh),max(nh*bl,nh*bh)); return {m,h};}
static inline I operator/(I a,I b){double al=-a.m,ah=a.h,bl=-b.m,bh=b.h; if(!(bl>0)){fprintf(stderr,"division\n");abort();} double nl=a.m; (void)al; return {max(nl/bl,nl/bh),max(ah/bl,ah/bh)};}
static inline double pred(double x){ if(x<=0)return -1e-300; int64_t k; memcpy(&k,&x,8); k--; memcpy(&x,&k,8); return x;}
static inline I Sqrt(I a){double l=-a.m,h=a.h; double r=l>0?max(0.,pred(sqrt(l))):0.; return {-r,h>0?sqrt(h):0.};}
static inline I Rat(double p,double q){return pt(p)/pt(q);}
static inline I sq(I a){return a*a;}
// lower bound of arctan(num/den), num>=0, den>=0 (num, den: use lo of num, hi of den)
static double atanlo(double num,double den){
  if(num<=0)return 0; if(den<=0)return T_AT[NA].lo*2*(1-1e-15)<1.5707963267948966?1.5707963267948966:1.5707963267948966; // pi/2 rounded down
  if(num<=den){ double x=LO(pt(num)/pt(den)); if(x<0)x=0; if(x>=1)return T_AT[NA].lo; int i=(int)(x*NA); if(i>=NA)i=NA-1; while(i>0&&(double)i/NA>x)i--; I l=(pt(x)-pt((double)i/NA))*pt((double)NA); if(LO(l)<0||HI(l)>1+1e-9){fprintf(stderr,"atan %g\n",x);abort();}
    I a=pt(T_AT[i].lo),b=pt(T_AT[i+1].lo); return LO(a+(b-a)*mk(max(0.,LO(l)),LO(l)>0?LO(l):0.)); }
  double z=HI(pt(den)/pt(num)); int j=(int)(z*NA+.5); if(j>NA)j=NA; I zj=pt((double)j/NA); I up=mk(T_AT[j].hi,T_AT[j].hi)+(pt(z)-zj)/(pt(1)+zj*zj); return LO(tb(K_PI2[0])-pt(HI(up)));
}
// (F): lower bound of K/2+(1/2)<...>;  A1>=A2>=0, V>=0 (upper), Kl = lower bound of K, Kp = upper bound of K-e (the bound decreases in ... see text: K and e enter through e and K-e)
static double Hmean(double A1,double A2,double V,double Kl,double Kp){
  if(A2<0)A2=0; double s=0; I dA=pt(A1)-pt(A2);        // s = -(lower bound of the sum)
  for(int i=0;i<=N1;i++){ I a=pt(A2)+mk(max(0.,LO(dA)),max(0.,LO(dA)))*tb(T_Q[i]); double al=max(0.,LO(a)); if(al<=0)continue; I r=Sqrt(pt(al)+pt(V)); double at=atanlo(LO(r),Kp); double f=LO(pt(al)/pt(HI(r))*pt(at)); if(f>0)s+=(-T_OM[i].lo)*f; }
  I S={s,0}; return LO(pt(.5)*(pt(Kl)+pt(LO(S))));
}
struct Box{double ca,cb,ta,tb,ya,yb,ha,hb,ma,mb;};
// ---- second half: J_kappa and H_kappa(s) (sL<0: no restriction of the eigenvalue)
static double second(const Box&b,double k,double s2){
  I K=pt(k),t=pt(b.tb),h2=sq(pt(b.hb)); double R2,V;
  { // R^2 = 1-k^2h^2t^2 - t(1+kt) y + (kt+k^2h^2t^2) y^2, convex in y; tangent at y0
    double y0=b.yb; if(k>0&&b.tb>0){double ys=(1+k*b.tb)/(2*k*(1+k*b.hb*b.hb*b.tb)); y0=min(max(ys,b.ya),b.yb);}
    I c2=K*t+K*K*h2*t*t,c1=t*(pt(1)+K*t),Y=pt(y0); I g=pt(1)-K*K*h2*t*t-c1*Y+c2*Y*Y,gp=pt(2)*c2*Y-c1; I e1=gp*(pt(b.ya)-Y),e2=gp*(pt(b.yb)-Y); R2=LO(g+pt(min(LO(e1),LO(e2)))); if(R2<0)R2=0; }
  { double y0=b.yb; if(k>0)y0=min(max(1/(2*k),b.ya),b.yb); I Y=pt(y0),f=t*(pt(1)+K*t); I g=f*Y*(pt(1)-K*Y),gp=f*(pt(1)-pt(2)*K*Y); I e1=gp*(pt(b.ya)-Y),e2=gp*(pt(b.yb)-Y); V=HI(g+pt(max(HI(e1),HI(e2)))); if(V<0)V=0; }
  if(R2<=0)return LO(pt(.5)*pt(b.ta));
  double L=R2; if(s2>0){ double L0=HI((pt(1)+K*t)*pt(s2)*(pt(1)-pt(b.ta)*pt(b.ya))); L=min(R2,L0); L=max(L,HI(pt(.5)*pt(R2))); }
  double A2=max(0.,LO(pt(R2)-pt(L)));
  double Kp=max(0.,HI(pt(b.ta)*(pt(1)-K*pt(b.ya))));
  return Hmean(L,A2,V,b.ta,Kp);
}
// ---- first half, one direction: A (tau0=infinity), H(c;s)
static double first_H(double c,double th,double s){ double al=LO(pt(1)-pt(th)); if(al<=0)return LO(pt(.5)*pt(c)); if(s>=1)return Hmean(al,0,th,c,c); double A1=LO(pt(s)*pt(al)),A2=LO((pt(1)-pt(s))*pt(al)); return Hmean(A1,A2,th,c,c); }
static double AT(double c,double th,double e1,double bv){
  static thread_local double f[N2+1]; static thread_local bool ps[N2+1];
  for(int i=0;i<=N2;i++){double z=LO(tb(T_S2[i])-pt(th)); ps[i]=z>=0; f[i]=z>0?LO(Sqrt(pt(z))):0;}
  double Xs=(c>bv)?e1/(c-bv):8; int g0=(int)(Xs*HG+.5); if(g0>NG-1)g0=NG-1; if(g0<0)g0=0; double best=0;
  for(int j=0;j<NT0;j++){ double s=0; if(j>0)for(int i=0;i<N2;i++){int q=j*N2+i; double u=(-c)*T_WC[q].lo; if(ps[i]){double v=(-f[i])*T_W0[q].lo+(-f[i+1])*T_W1[q].lo; if(v<u)u=v;} s+=u;}
    int g=max(g0,2*j); I tail=tb(K_SPI2[0])*(pt(bv)*(tb(T_PHI[2*j])-tb(T_PHI[g]))+pt(e1)*(tb(T_CPHI[g])-tb(T_CPHI[2*j]))+pt(c)*tb(T_PHI[g]));
    best=max(best,LO(pt(.5)*mk(-s,-s)+tail)); }
  return best; }
static double Dlow(const Box&b,double th){ if(!(b.yb>0))return 0; I q2=pt(1)-sq(pt(b.yb)); double Q=max(0.,LO(q2)),q=LO(Sqrt(pt(Q))); double R=max(0.,LO(sq(pt(b.ha))*pt(b.ta)*pt(Q)/pt(b.yb)));
  I co=pt(.5)*(pt(b.ca)+pt(b.ya)),si=pt(.5)*(pt(b.ha)*pt(q)-Sqrt(pt(1)-sq(pt(b.ta)))/pt(6)); si=mk(LO(si),LO(si)); double s=0,fp=0; bool pp=false;
  for(int i=0;i<=N2;i++){ double z=LO(pt(R)*tb(T_S2[i])-pt(th)*tb(T_C2[i])); bool p=z>=0; double f=z>0?LO(Sqrt(pt(z))):0; if(i>0){ double u=LO(pt(b.ca)*tb(T_DS[i-1])); u=max(u,LO(co*tb(T_DS[i-1])+si*tb(T_DC[i-1]))); if(pp)u=max(u,LO(pt(.5)*tb(T_DPHI[0])*(pt(fp)+pt(f)))); s+=-u;} fp=f;pp=p; }
  return LO(pt(.5)*mk(-s,-s)); }
static double C1(double c,double th,double e2,double bv,double s){ double al=LO(pt(1)-pt(th)); if(al<0)al=0; double R=LO(pt(s)*pt(al)); double S=0,fp=0; bool pp=false; I r2=tb(K_S2PI[0])*pt(e2)*tb(T_DPHI[0]); double S2P=.7978845608028654;
  for(int i=0;i<=N2;i++){ double z=LO(pt(R)*tb(T_S2[i])-pt(th)*tb(T_C2[i])); bool p=z>=0; double f=z>0?LO(Sqrt(pt(z))):0; if(i>0){ double u=LO(pt(c)*tb(T_DS[i-1])); if(pp)u=max(u,LO(pt(.5)*tb(T_DPHI[0])*(pt(fp)+pt(f)))); double a=LO(pt(bv)*tb(T_DS[i-1]));
        double D=u-a; int g; double w=T_DPHI[0].lo; if(D<=e2*w/8)g=NG-1; else {g=(int)(e2*w/D*HG+.5); if(g>NG-1)g=NG-1;} (void)S2P;
        I P=tb(T_P3[g]); double v=LO(pt(a)*mk(P.m>0?0:-P.m,-P.m)+r2*tb(T_EG[g])+pt(u)*(pt(1)-pt(HI(P)))); S+=-v;} fp=f;pp=p; }
  return LO(pt(.5)*mk(-S,-S)); }
static double Uup(const Box&b){ I n=pt(6),five=pt(5); double zb=HI((n*pt(b.cb)-pt(b.ta))/five),za=LO((n*pt(b.ca)-pt(b.tb))/five); if(za<0)za=0;
  double x=min(LO((n*pt(b.ca)-pt(b.ta))*pt(b.ta)),LO((n*pt(b.ca)-pt(b.tb))*pt(b.tb))); double u1=HI(pt(zb)+pt(b.mb)/five),u3=HI(pt(zb)*Rat(16,15));
  auto conc=[&](I g,I Cs,double cst)->double{ // max over mu in [ma,mb] of cst - g mu^2 + Cs mu/4 (concave): tangent at m0
     double m0=min(max(HI(Cs)/(8*HI(g)),b.ma),b.mb); I m=pt(m0),val=pt(cst)-g*m*m+Rat(1,4)*pt(HI(Cs))*m,dv=Rat(1,4)*pt(HI(Cs))-pt(2)*g*m; I e1=dv*(pt(b.ma)-m),e2=dv*(pt(b.mb)-m); return HI(val+pt(max(HI(e1),HI(e2)))); };
  double q1=conc(pt(1),pt(1),HI(pt(1)-Rat(1,4)*(pt(1)+pt(x)/pt(7))));
  I B=pt(zb)*Rat(5,7),Ba=pt(za)*Rat(5,7); I l2=pt(1)+B*B+pt(2)*B*pt(b.tb),l=Sqrt(l2),K0=Rat(8,7)*l-(pt(1)+B*pt(b.tb))/l,Cs=Sqrt(pt(1)+K0*K0)+Rat(1,28); I l2a=pt(1)+Ba*Ba+pt(2)*Ba*pt(b.ta);
  double q2=conc(Rat(5,7),Cs,HI(pt(1)-Rat(1,4)*(pt(1)+pt(x)/pt(7))-l2a/pt(49)));
  double q=min(q1,q2); double u2=q>0?HI(Rat(7,5)*Sqrt(pt(q))):0; return min(u1,min(u2,u3)); }
static double c0lo(double t){return LO((pt(5)*Rat(15,16)+pt(t))/pt(6));}
static const double KS[5]={0,.25,.5,.75,1.};
struct Stat{long nb=0,ok=0,triv=0,plain=0,cases=0;double worst=9;int maxdep=0;};
static bool sig(const Box&b,double U,double s1,double s2,double F0,double S0,double th,double e2,double bv,int dep,double&ex){
  double f=F0,g=S0; if(s1>0)f=max(f,C1(b.ca,th,e2,bv,s1)); if(LO(pt(f)+pt(g))<=U){ if(s2<1){f=max(f,first_H(b.ca,th,max(s2,.5))); for(int i=0;i<5&&LO(pt(f)+pt(g))<=U;i++)g=max(g,second(b,KS[i],max(s2,.5)));} }
  double r=LO(pt(f)+pt(g)); if(r>U){ex=min(ex,r-U);return true;} if(dep>=7){ex=min(ex,r-U);return false;}
  double m=s1==0&&s2>=1?.875:.5*(max(s1,.5)+s2); if(s1==0&&s2<=.5){ex=min(ex,r-U);return false;} return sig(b,U,m,s2,F0,S0,th,e2,bv,dep+1,ex)&&sig(b,U,s1,m,F0,S0,th,e2,bv,dep+1,ex); }
static bool test(const Box&b,double&ex,Stat&st,bool full=false){ double U=Uup(b); ex=1; if(U<1){st.triv++;return true;} if(b.ma>HI(Rat(5,16)*pt(U))){st.triv++;return true;}
  double bv=LO(Sqrt(sq(Rat(5,7)*pt(U))-sq(pt(b.mb)/pt(7)))); double th=min(1.,HI(pt(b.tb)*pt(b.yb))); double e1=LO(tb(K_EPS1[0])*pt(b.ma)),e2=LO(tb(K_EPS2[0])*pt(b.ma)); if(e1<0)e1=0; if(e2<0)e2=0;
  double S2=0; for(double k:KS)S2=max(S2,second(b,k,-1)); double F=first_H(b.ca,th,1); if(LO(pt(F)+pt(S2))<=U)F=max(F,AT(b.ca,th,e1,bv)); double FD=F; if(LO(pt(F)+pt(S2))<=U)FD=max(F,Dlow(b,th)); double r=LO(pt(FD)+pt(S2)); ex=r-U; if(r>U){st.plain++;return true;}
  double e=9; if(sig(b,U,0,1,FD,S2,th,e2,bv,0,e)){ex=max(ex,e);st.cases++;return true;} ex=max(ex,e); return false; }
static double margin(const double*v){ Box b={v[0],v[0],v[1],v[1],v[2],v[2],v[3],v[3],v[4],v[4]}; double U=Uup(b); if(U<1||v[4]>.3125*U||v[0]<c0lo(v[1])||v[0]>1)return 9; double bv=sqrt(25*U*U/49-v[4]*v[4]/49),th=min(1.,v[1]*v[2]),e1=K_EPS1[0].lo*v[4],e2=K_EPS2[0].lo*v[4];
  double S2=0; for(double k:KS)S2=max(S2,second(b,k,-1)); double F=max(first_H(v[0],th,1),AT(v[0],th,e1,bv)); double r1=max(F,Dlow(b,th))+S2-U,r2=9; for(int i=0;i<=50;i++){double s=.5+.01*i; double f=max(F,max(C1(v[0],th,e2,bv,s),first_H(v[0],th,s))),g=S2; for(double k:KS)g=max(g,second(b,k,s)); r2=min(r2,f+g-U);} return max(r1,r2); }
static int search(int nth,int N,double tmax){ std::mutex mu; vector<std::thread> th; double B=9,X[5]; for(int w=0;w<nth;w++)th.emplace_back([&,w](){ fesetround(FE_UPWARD); uint64_t s=88172645463325252ull*(w+3); auto R=[&](){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*0x1p-53;};
   for(int it=0;it<N;it++){ double v[5],m=9; do{v[1]=R()*tmax; if(R()<.5)v[1]*=.2; v[0]=c0lo(v[1])+(1-c0lo(v[1]))*(1-R()*R());v[2]=R();v[3]=R();v[4]=.38*R();m=margin(v);}while(m>8); double st=.1; while(st>2e-4){ bool imp=false; for(int k=0;k<12;k++){double u[5]; for(int i=0;i<5;i++)u[i]=v[i]+st*(2*R()-1)*(R()<.6); u[0]=min(1.,u[0]); u[1]=max(0.,min(tmax,u[1])); for(int i=2;i<4;i++)u[i]=max(0.,min(1.,u[i])); u[4]=max(0.,u[4]); double q=margin(u); if(q<m){m=q;memcpy(v,u,40);imp=true;}} if(!imp)st*=.6; }
     std::lock_guard<std::mutex> g(mu); if(m<B){B=m;memcpy(X,v,40); printf("margin %.6f at c=%.5f t=%.5f y=%.5f h=%.5f mu=%.5f\n",B,X[0],X[1],X[2],X[3],X[4]);fflush(stdout);} } }); for(auto&x:th)x.join(); return 0; }
int main(int ac,char**av){ fesetround(FE_UPWARD);
  if(ac>1&&!strcmp(av[1],"search"))return search(atoi(av[2]),atoi(av[3]),atof(av[4]));
  if(ac>1&&!strcmp(av[1],"point")){ Box b; double v[5]; for(int i=0;i<5;i++)v[i]=atof(av[2+i]); b={v[0],v[0],v[1],v[1],v[2],v[2],v[3],v[3],v[4],v[4]}; Stat st; double ex; bool r=test(b,ex,st); double U=Uup(b),th=v[1]*v[2],bv=sqrt(25*U*U/49-v[4]*v[4]/49);
    printf("U=%.6f rho-range zeta=%.5f c0=%.5f\n",U,(6*v[0]-v[1])/5,c0lo(v[1])); for(double k:KS)printf(" J(%.2f)=%.6f",k,second(b,k,-1)); printf("\n A=%.6f AT=%.6f D=%.6f\n",first_H(v[0],th,1),AT(v[0],th,K_EPS1[0].lo*v[4],bv),Dlow(b,th));
    for(double s=.5;s<=1.0001;s+=.05){double s_=min(s,1.);printf(" s=%.2f C1=%.6f H=%.6f",s_,C1(v[0],th,K_EPS2[0].lo*v[4],bv,s_),first_H(v[0],th,s_)); for(double k:KS)printf(" Hk(%.2f)=%.6f",k,second(b,k,s_)); printf("\n");} printf("verified %d excess %.6f\n",r,ex); return 0; }
  double T1=atof(av[1]),T2=atof(av[2]); int nt=atoi(av[3]),nth=atoi(av[4]); vector<Box> root; double mumax=.4001; // mu <= (5/16)U, U <= (16/15)*1.2 = 1.28
  for(int i=0;i<nt;i++){double a=i==0?T1:T1+(T2-T1)*i/nt,e=i==nt-1?T2:T1+(T2-T1)*(i+1)/nt; double cl=c0lo(a); for(int j=0;j<6;j++)for(int p=0;p<4;p++)for(int r=0;r<8;r++){ Box b; b.ca=j==0?cl:cl+(1-cl)*j/6; b.cb=j==5?1:cl+(1-cl)*(j+1)/6; b.ta=a;b.tb=e; b.ya=p/4.;b.yb=(p+1)/4.; b.ha=0;b.hb=1; b.ma=r==0?0:mumax*r/8; b.mb=mumax*(r+1)/8; root.push_back(b);} }
  std::atomic<size_t> nx(0); std::atomic<int> open(0); std::mutex mu; Stat T; vector<std::thread> th;
  for(int w=0;w<nth;w++)th.emplace_back([&](){ fesetround(FE_UPWARD); Stat s; size_t i; vector<Box> st; while((i=nx++)<root.size()&&open<20){ st.push_back(root[i]); while(!st.empty()&&open<20){ Box b=st.back(); st.pop_back(); s.nb++; if(b.cb<c0lo(b.ta))continue; double ex; if(test(b,ex,s)){s.ok++; s.worst=min(s.worst,ex);continue;}
          double wc=(b.cb-b.ca)*1.6,wt=(b.tb-b.ta)*1.1,wy=(b.yb-b.ya)*(.03+.6*b.tb),wh=(b.hb-b.ha)*.3*b.tb,wm=(b.mb-b.ma)*1.0,W=max(max(max(wc,wt),max(wy,wh)),wm); if(W<2e-4){open++; std::lock_guard<std::mutex> g(mu); printf("OPEN c=%.5f t=%.5f y=%.5f h=%.5f mu=%.5f ex=%.2e\n",b.ca,b.ta,b.ya,b.ha,b.ma,ex); continue;}
          Box x=b,z=b; if(W==wc)x.cb=z.ca=(b.ca+b.cb)/2; else if(W==wt)x.tb=z.ta=(b.ta+b.tb)/2; else if(W==wm)x.mb=z.ma=(b.ma+b.mb)/2; else if(W==wy)x.yb=z.ya=(b.ya+b.yb)/2; else x.hb=z.ha=(b.ha+b.hb)/2; st.push_back(x); st.push_back(z);} }
      std::lock_guard<std::mutex> g(mu); T.nb+=s.nb;T.ok+=s.ok;T.triv+=s.triv;T.plain+=s.plain;T.cases+=s.cases;T.worst=min(T.worst,s.worst); });
  for(auto&x:th)x.join();
  printf("d=7, %.17g<=t<=%.17g: boxes %ld, closed %ld (outside the domain %ld, by the first inequality %ld, by the cases in sigma %ld), OPEN %d, smallest excess %.2e  %s\n",T1,T2,T.nb,T.ok,T.triv,T.plain,T.cases,(int)open,T.worst,open==0?"VERIFIED":"NOT VERIFIED"); return open>0; }
