// Curated by Paata Ivanisvili
// Independent rigorous check of the facts (F0)-(F7) of constructor_A3.md (N121, Theorem 10), written by the auditor.
// Interval arithmetic in double precision: every result of + - * / sqrt is widened by one ulp, exp, log1p, atan by 4 ulp.
// Method.  With om = (n-1) T r0, X = r0 x, p(y) = (1-et y)^{1/et}, et = 1/(d-2), n = d-1, be = r0^2 = 1/h^2-1, e1 = d be/2:
//   Dd(om) := -n d E(s)/(h^d c^{n-1}) = b - int_{xs}^{x1} p(om x) G(x) dx,   int_0^1 G = 1.
// Dividing by om^2 with the two exact identities Dd(0) = Dd'(0) = 0 gives a formula without singularity at om = 0:
//   Dd/om^2 = Q1 - Q2 + Q3 + Q4       (see audit_hostile_A3.md, Section 3).
// Q1..Q4 contain only monotone elementary functions and integrals over [0,1]; the integrals are enclosed by first order Riemann sums.
// No derivative of E is used.  The program verifies Dd/om^2 > 0 or Dd > 0 on cells that cover the whole range of om.
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
static inline double dn(double x){return nextafter(x,-INFINITY);} static inline double up(double x){return nextafter(x,INFINITY);}
struct I{double a,b; I():a(0),b(0){} I(double x):a(x),b(x){} I(double x,double y):a(x),b(y){}};
static inline I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
static inline I operator-(I x,I y){return I(dn(x.a-y.b),up(x.b-y.a));}
static inline I operator-(I x){return I(-x.b,-x.a);}
static inline I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline I operator/(I x,I y){if(!(y.a>0||y.b<0)){printf("division by an interval containing 0\n");exit(2);} double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline double dn4(double x){for(int i=0;i<4;i++)x=dn(x);return x;} static inline double up4(double x){for(int i=0;i<4;i++)x=up(x);return x;}
static inline I Sqrt(I x){return I(dn(sqrt(max(x.a,0.0))),up(sqrt(x.b)));}
static inline I Exp(I x){return I(max(0.0,dn4(exp(x.a))),up4(exp(x.b)));}
static inline I Log1p(I x){return I(dn4(log1p(x.a)),up4(log1p(x.b)));}
static inline I Atan(I x){return I(dn4(atan(x.a)),up4(atan(x.b)));}
static inline I Sq(I x){double m=max(fabs(x.a),fabs(x.b)),l=(x.a<=0&&x.b>=0)?0.0:min(fabs(x.a),fabs(x.b));return I(max(0.0,dn(l*l)),up(m*m));}
static inline I hull(I x,I y){return I(min(x.a,y.a),max(x.b,y.b));}
static inline I cut0(I x){return I(max(x.a,0.0),max(x.b,0.0));}
// ---- monotone auxiliary functions, evaluated at the ends of the intervals
static inline I lamP(double u){ if(fabs(u)<1e-8) return I(1-1e-8,1+1e-8); return Log1p(I(u))/I(u);}        // log(1+u)/u, decreasing
static inline I lam(I u){return I(lamP(u.b).a,lamP(u.a).b);}
static inline I LamP(double u){ if(fabs(u)<1e-8) return I(1-1e-8,1+1e-8); return -Log1p(I(-u))/I(u);}       // -log(1-u)/u, increasing
static inline I Lam(I u){return I(LamP(u.a).a,LamP(u.b).b);}
static const double TINY=1e-3;
static inline double small_dn(double y){return fabs(y)<TINY?-TINY:y;} static inline double small_up(double y){return fabs(y)<TINY?TINY:y;}
static inline I Lam1P(double u){return (LamP(u)-I(1))/I(u);}                                            // increasing, |u|>=TINY
static inline I Lam1(I u){return I(Lam1P(small_dn(u.a)).a,Lam1P(small_up(u.b)).b);}
static inline I E2P(double y){return (Exp(I(y))-I(1)-I(y))/Sq(I(y));}                                    // increasing
static inline I E2(I y){return I(E2P(small_dn(y.a)).a,E2P(small_up(y.b)).b);}
static inline I pP(double y,double et){return Exp(-(I(y)*Lam(I(et)*I(y))));}                              // (1-et y)^{1/et}, decreasing in y and in et
static inline I pf(I y,I et){return I(pP(y.b,et.b).a,pP(y.a,et.a).b);}
static inline I qP(double y,double et){return (pP(y,et)-I(1)+I(y))/Sq(I(y));}                            // (p-1+y)/y^2, decreasing in y (et<=1/2) and in et
static inline I qf(I y,I et){ if(et.a==1&&et.b==1) return I(0); return I(max(0.0,qP(small_up(y.b),et.b).a),qP(small_dn(y.a),et.a).b);}
static inline I p1f(I y,I et){ // (1-p)/y for y>=0, decreasing in y, increasing in et, <=1
  double yb=max(y.b,TINY); I lo=(I(1)-pP(yb,et.a))/I(yb); double hi=1; if(y.a>=TINY){I h=(I(1)-pP(y.a,et.b))/I(y.a); hi=min(1.0,h.b);} return I(max(0.0,lo.a),hi);}
struct Par{ I e1,be,et,dinv,K; I A,SA,h; I nu,Cs,g0,I1; bool thin; int d; };
static inline I theta(const Par&q,I Y){ // 2/(sqrtA sqrtB (sqrtA+sqrtB)) exp(e1 (1-Y) l),  l = lam(u)/B, u = be(1-Y)/B
  I B=I(1)+q.be*Y; I SB=Sqrt(B); I u=q.be*(I(1)-Y)/B; I l=lam(u)/B; return I(2)/(q.SA*SB*(q.SA+SB))*Exp(q.e1*(I(1)-Y)*l);}
static inline I Gf(const Par&q,I x){I Y=Sq(x); return I(1.5)*q.K*(I(1)-Y)*theta(q,Y);}
template<class F> I integ(F f,int N){I s(0); double x0=0; for(int k=0;k<N;k++){double x1=(k==N-1)?1.0:(double)(k+1)/N; s=s+f(I(x0,x1))*(I(x1)-I(x0)); x0=x1;} return s;}
void finish(Par&q,int N){ // constants that follow from e1,be,et,(K)
  q.A=I(1)+q.be; q.SA=Sqrt(q.A); q.h=I(1)/q.SA;
  if(!q.thin){ I J=integ([&](I x){I Y=Sq(x);return (I(1)-Y)*theta(q,Y);},N); q.K=I(2)/(I(3)*J);} 
  q.nu=(I(1)+q.et)*I(2)*q.e1/(I(3)*q.K); q.g0=Gf(q,I(0)); q.I1=integ([&](I x){return x*Gf(q,x);},N);
  I C=(I(1)+q.et+q.nu*q.SA-q.I1)/q.g0; 
  if(q.thin){ // rho from (2.2): kap = (1/n - h^n(1-sqrt(1-h^2))/d)/(1-h)
    int d=q.d,n=d-1; I lh=-(I(0.5)*Log1p(q.be)); I hn=Exp(I(n)*lh); I S=Sqrt(q.be)/q.SA; I omh=q.be/(q.A+q.SA); // 1-h = (A-sqrtA)/A... = be/(A+sqrtA)
    I kap=(I(1)/I(n)-hn*(I(1)-S)/I(d))/omh; I rho=kap-I(1); I C2=rho/(I(n-1)*q.be);
    if(C2.b<C.a||C2.a>C.b){printf("inconsistent C_*\n");exit(3);} C=C2; }
  q.Cs=C;}
struct Geo{I T,c,s,vs,m,x1sq,x1; bool empty;};
Geo geo(const Par&q,I om){Geo g; g.T=q.nu*om; g.c=I(1)/Sqrt(I(1)+Sq(g.T)); g.s=g.T*g.c; I soe=(I(1)+q.et)*I(2)/(I(3)*q.K)*g.c; // s/(e1 om)
  g.vs=soe*om*q.be*q.SA*I(0.5); I w=I(1)-g.vs; g.m=soe*q.A*q.SA*(I(1)-g.vs*I(0.5))/(w*w); g.x1sq=I(1)+g.m*om; g.empty=g.x1sq.b<0; g.x1=Sqrt(cut0(g.x1sq)); return g;}
I Ddirect(const Par&q,I om,int N,int mode){ // mode 0: start xs = Cs om;  mode 1: start -1  (F7)
  Geo g=geo(q,om); I xs=mode?I(-1):q.Cs*om; I y1=om*g.x1; I ey=q.et*y1; if(ey.b>=1) return I(-1,1);
  // b = c (1-vs)^d (1-et y1)^{n},  n = 1+1/et
  I lb=-(g.s*q.SA*Lam(g.vs)); I b=g.c*Exp(lb)*(I(1)-ey)*pf(y1,q.et); I len=g.x1-xs;
  I J=len*integ([&](I t){I x=xs+len*t; return pf(om*x,q.et)*Gf(q,x);},N); return b-J;}
I Dquot(const Par&q,I om,int N){
  Geo g=geo(q,om); I x1=g.x1; I ey=q.et*om*x1; if(ey.b>=1||g.x1sq.a<=0) return I(-1,1);
  I nT=Sq(g.T); I la=lam(nT); I L=q.nu*q.nu*om*la*I(0.5)+q.nu*g.c*q.SA*Lam(g.vs)+(I(1)+q.et)*x1*Lam(ey);
  I Q1=-(q.nu*q.nu*la*I(0.5))+q.nu*q.SA*q.nu*g.c*(g.s/(I(1)+g.c)-g.c*Lam1(g.vs)*q.dinv*q.SA)-(I(1)+q.et)*(g.m/(I(1)+x1)+q.et*Sq(x1)*Lam1(ey))+Sq(L)*E2(-(om*L));
  I Q2=integ([&](I x){return Sq(x)*qf(om*x,q.et)*Gf(q,x);},N);
  I M=g.m/(I(1)+x1), dl=x1-I(1); I Q3=Sq(M)*integ([&](I t){I xi=I(1)+dl*t; return t*(I(2)+dl*t)*I(1.5)*q.K*theta(q,Sq(xi))*pf(om*xi,q.et);},N);
  I om2=Sq(om); I a1=integ([&](I t){I X=q.Cs*om*t; return t*p1f(q.Cs*om2*t,q.et)*Gf(q,X);},N/4);
  I a2=integ([&](I t){I Y=Sq(q.Cs*om*t); I Bm=I(1)+q.be*Y; I SB=Sqrt(Bm); I Ga=(q.SA+I(1))/(SB*(q.SA+SB))*Exp(-(q.e1*Y*lam(q.be*Y)));
     I at0=q.e1+q.be*I(0.5)+q.be/(I(2)*(q.SA+I(1))); I aty=Ga*((q.e1+q.be*I(0.5))/Bm+q.be/(I(2)*SB*(q.SA+SB))); I mv(min(aty.a,at0.a),at0.b); if(Y.a>0.01){I e=(I(1)-Ga)/Y; mv=I(max(mv.a,e.a),min(mv.b,e.b));} return Sq(t)*(Ga+mv);},N/4);
  I Q4=-(q.Cs*q.Cs*om*a1)-q.Cs*q.Cs*q.Cs*om*q.g0*a2; return Q1-Q2+Q3+Q4;}
struct Res{bool ok; double mq,md; long cells;};
bool cellok(const Par&q,double lo,double hi,int N,int mode,int depth,Res&r){ I om(lo,hi); Geo g=geo(q,om); if(g.empty) return true; 
  if(mode==0&&(q.Cs*om).a>1) return true; if(mode==0&&(q.Cs*om).b<-1) return true;
  bool ok=false; if(mode==0&&fabs(lo)<=1.3&&fabs(hi)<=1.3){I v=Dquot(q,om,N); if(v.a>0){ok=true; r.mq=min(r.mq,v.a);}}
  if(!ok&&(lo>0.2||hi<-0.2||mode)){I v=Ddirect(q,om,N,mode); if(v.a>0){ok=true; r.md=min(r.md,v.a);}}
  if(ok){r.cells++; return true;} if(depth==0){printf("  cell not decided: om in [%.6f,%.6f]\n",lo,hi); return false;}
  double m=0.5*(lo+hi); return cellok(q,lo,m,N,mode,depth-1,r)&&cellok(q,m,hi,N,mode,depth-1,r);}
Res runF6(const Par&q,double h0,int N,int depth){Res r{true,9,9,0}; double lim=3.0/ max(q.Cs.a,0.05);
  for(int sg=1;sg>=-1;sg-=2) for(long k=0;;k++){double a=k*h0,b=(k+1)*h0; if(sg>0&&(q.Cs*I(a)).a>1) break; if(sg<0){Geo g=geo(q,I(-b,-a)); if(g.empty) break; if((q.Cs*I(a)).a>1) break;}
     if(a>lim){printf("range\n"); r.ok=false; return r;} if(!cellok(q,sg>0?a:-b,sg>0?b:-a,N,0,depth,r)){r.ok=false; return r;}} return r;}
// ---- thin parameters for a given d: be from the equation (2.1), with the stable recursion for int_0^a cos^m
I eq21(int d,double be){ int n=d-1; I A=I(1)+I(be), SA=Sqrt(A), co=I(1)/SA, si=Sqrt(I(be))/SA; I c0=Atan(Sqrt(I(be))), c1=si; // C_0, C_1
  vector<I> C(d); C[0]=c0; if(d>1) C[1]=c1; I pw=co; for(int m=2;m<=n;m++){ C[m]=(si*pw+I(m-1)*C[m-2])/I(m); pw=pw*co; } // pw = cos^{m-1}
  return I(n)*I(d)*(C[n]-co*C[d-2])-Exp(-(I(d)*I(0.5)*Log1p(I(be))));}
Par thinpar(int d,int N){Par q; q.thin=true; q.d=d; double lo=1e-9,hi=2*1.6/d; if(!(eq21(d,lo).b<0)||!(eq21(d,hi).a>0)){printf("bracket %d\n",d);exit(4);} // increasing in be
  for(int i=0;i<200;i++){double m=0.5*(lo+hi); I v=eq21(d,m); if(v.b<0) lo=m; else if(v.a>0) hi=m; else break;}
  double w=(hi-lo); double l2=lo,h2=hi; // shrink from both sides as far as the sign is certain
  double mid=0.5*(lo+hi); for(int i=0;i<60;i++){double m=0.5*(l2+mid); if(eq21(d,m).b<0) l2=m; else break;} for(int i=0;i<60;i++){double m=0.5*(h2+mid); if(eq21(d,m).a>0) h2=m; else break;}
  (void)w; q.be=I(l2,h2); q.e1=I(d)*q.be*I(0.5); q.et=I(1)/I(d-2); if(d==3) q.et=I(1); q.dinv=I(1)/I(d); int n=d-1; q.K=I(n)*I(d)*q.be*Sqrt(q.be)/I(3); finish(q,N); return q;}
bool facts(const Par&q,bool&need7,double*out){ int d=q.d,n=d-1; I h=q.h; I omh=q.be/(q.A+q.SA); I eps=I(d)*omh; I rho=q.Cs*I(n-1)*q.be, kap=I(1)+rho; I t=Sqrt(q.be)/rho; I smax=t/Sqrt(I(1)+Sq(t)); I gam=I(d)*h/I(d+1);
  bool ok=rho.a>0&&eps.b<h.a&&eps.b<0.9; ok=ok&&(kap*Sq(eps)).b<1&&q.be.b<rho.a&&(kap*Sq(h)).a>1&&smax.b<gam.a; int M=400; for(int k=0;k<M&&ok;k++){I s(smax.b*k/M,k==M-1?smax.b:up(smax.b*(k+1)/M)); I T2=Sq(s)/(I(1)-Sq(s)); I ts=I(1)/Sqrt(I(1)+Sq(rho)*T2);
    ok=ok&&(kap*s*I(d)*(ts-h)).b<(I(1)-kap*Sq(s)).a&&(I(n)*ts).b<(I(d)*h-s).a;} need7=!(smax.a>eps.b); out[0]=eps.a;out[1]=rho.a;out[2]=smax.a; return ok;}
int main(int argc,char**argv){ int d0=argc>1?atoi(argv[1]):3,d1=argc>2?atoi(argv[2]):400; int D0=argc>3?atoi(argv[3]):300; 
  bool all=true; long tot=0; double mq=9,md=9;
  for(int d=d0;d<=d1;d++){ int N=d<6?1500:600; Par q=thinpar(d,N); bool n7; double o[3]; bool f=facts(q,n7,o); Res r=runF6(q,d<6?0.01:0.02,N,12); bool w=true; Res r7{true,9,9,0};
    if(n7){ // -eps <= s <= -smax: om between the zero of x1^2 and -1/Cs
      double a=-1/q.Cs.b; a=up(up(a)); double st=0.002; for(int k=0;;k++){double hi=a-k*st,lo=a-(k+1)*st; Geo g=geo(q,I(lo,hi)); if(g.empty) break; if(!cellok(q,lo,hi,1500,1,12,r7)){w=false;break;} if(k>5000){w=false;break;}} }
    bool ok=f&&r.ok&&w; all=all&&ok; tot+=r.cells+r7.cells; mq=min(mq,r.mq); md=min(md,min(r.md,r7.md));
    if(d<=12||d%100==0||!ok) printf("d %d eps %.8f rho %.8f smax %.8f  K %.6f C* %.6f  F0-F5 %d  F6 %d (min quot %.4f, min direct %.5f, cells %ld)  F7 %s%s\n",d,o[0],o[1],o[2],q.K.a,q.Cs.a,f,r.ok,r.mq,r.md,r.cells,n7?(w?"checked ok":"FAILED"):"empty",n7?"":"") ,fflush(stdout); }
  if(d1>=d0) printf("d from %d to %d: %s; %ld cells; smallest quotient bound %.4f, smallest direct bound %.5f\n",d0,d1,all?"ALL VERIFIED":"FAILED",tot,mq,md);
  if(D0>0){ // all d >= D0 at once.  bound for eps from (6.1) of constructor_A.md: (2/3) e^{3/2} sqrt(1+h0) (d-1)/sqrt d > h0, h0 = 1-e/d
    double e=0; for(e=0.02;e<0.5;e+=0.0005){I h0=I(1)-I(e)/I(D0); I l=I(2)/I(3)*I(e)*Sqrt(I(e))*Sqrt(I(1)+h0)*I(D0-1)/Sqrt(I(D0)); if(l.a>1) break;}
    I hh=I(1)-I(e)/I(D0); double E1=(I(e)*(I(1)+hh)/(I(2)*Sq(hh))).b; double BM=(I(2)*I(E1)/I(D0)).b, EM=(I(1)/I(D0-2)).b; int ne=argc>4?atoi(argv[4]):40; bool ok=true; long c=0; double mq=9,md=9,kl=9,ku=0,cl=9,cu=0,ch=9;
    for(int i=0;i<ne&&ok;i++){Par q; q.thin=false; q.d=0; q.e1=I(i?dn(E1*i/ne):0.0,i==ne-1?E1:up(E1*(i+1)/ne)); q.be=I(0,BM); q.et=I(0,EM); q.dinv=I(0,up(1.0/D0)); finish(q,2000); kl=min(kl,q.K.a);ku=max(ku,q.K.b);cl=min(cl,q.Cs.a);cu=max(cu,q.Cs.b);
      Res r=runF6(q,0.01,600,10); ok=ok&&r.ok; c+=r.cells; mq=min(mq,r.mq); md=min(md,r.md); (void)ch;}
    printf("all d >= %d: eps < %.4f, e1 <= %.6f, be <= %.3e, et <= %.3e: %s; %ld cells; smallest quotient bound %.4f, smallest direct bound %.5f; K in [%.4f,%.4f], C* in [%.4f,%.4f]\n",D0,e,E1,BM,EM,ok?"(F6) VERIFIED":"FAILED",c,mq,md,kl,ku,cl,cu);
    // other facts by monotone estimates, d >= D0
    I nu(0,((I(1)+I(EM))*I(2)*I(E1)/(I(3)*I(kl))).b); I tmax=I(nu.b)/I(cl); double rho=(I(cu)*I(2)*I(E1)).b, kap=1+rho; bool f2=(I(cl)*I(D0-2)).a>1; bool f1=(I(kap)*Sq(I(e))).b<1; double sm=tmax.b; bool f3=sm<(I(D0)*(I(1)-I(e)/I(D0))/I(D0+1)).a;
    bool f4=(I(kap)*I(sm)*I(e)).b<(I(1)-I(kap)*Sq(I(sm))).a; bool f5=(I(e)+I(sm)).b<1; I tl=I(2)/(I(3)*I(ku)*I(cu)); I ratio=tl/Sqrt(I(1)+Sq(tmax)); bool f7=ratio.a>1; // smax >= ratio*e1 > e1 >= eps
    printf("other facts for d >= %d: F1 %d F2 %d F3 %d (smax < %.4f) F4 %d F5 %d F7 empty %d (smax/e1 > %.3f)\n",D0,f1,f2,f3,sm,f4,f5,f7,ratio.a); }
}
