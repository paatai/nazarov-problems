// Curated by Paata Ivanisvili
// Independent rigorous check of the conditions (A1), (A2), (B1), (B2), (C1) of constructor_A_part2.md (N121, Theorem 4), written by the auditor.
// Interval arithmetic in double precision: every result of + - * / sqrt is widened by one ulp, sin cos asin acos exp log by 4 ulp.
// Half-plane (sigma,a): Y = a cos(psi), u = u0+psi, sin u0 = sigma/a, eta = cos(theta_0), dd = d(d-1), h = eta-sigma/d, k = ((d-1) sin(theta_0)+1)/eta.
// Formulas of the auditor (they differ from the programs of the constructor):
//   W = 1+(s0 b cos psi+c0 sin psi)/sqrt(b+a^2 sin^2 psi),  b = 1-a^2, s0 = sin u0, c0 = cos u0;
//   KK = (eta/(sqrt(al)+sqrt(al-eta/d)))^2, al = h/(d-1);
//   left half, sigma>=0:  (C_m(u)-C_m(u1)) KK <= Y cos^{d-1} u              implies (A2);
//   left half, sigma<0, Y>=h:  (l(u)-l(u1)) (KK+(d-1)|sigma|) <= Y          implies (B2), l(u) = int du/cos u;
//   left half, sigma<0, Y<=h:  (l(u)-l(u1)) KK <= Y exp(-I(u))              implies (B2) on the edge;
//   upper bounds of w on a cell: value at the centre plus sup|w'| times half the length.
// Usage: ./own_rays 3 8 ; ./own_rays 9 9 0.27 0.03     (arguments: first d, last d, sigma_1, s_0, a_0^2 = 1-0.02 sin^2(theta_0), Y_c = cos(0.6 theta_0), ...)
// Compile: g++ -O2 -std=c++17 -ffp-contract=off -o own_rays own_rays.cpp
// Neighbourhood of (sigma,a) = (0,1): interval jets of order 2 (own differentiation formulas), five steps of the fixed point iteration in place of three.
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <ctime>
using namespace std;
static inline double dn(double x){return nextafter(x,-INFINITY);} static inline double up(double x){return nextafter(x,INFINITY);}
struct I{double a,b; I():a(0),b(0){} I(double x):a(x),b(x){} I(double x,double y):a(x),b(y){}};
static inline I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
static inline I operator-(I x,I y){return I(dn(x.a-y.b),up(x.b-y.a));}
static inline I operator-(I x){return I(-x.b,-x.a);}
static inline I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static const double INF=INFINITY;
static inline I operator/(I x,I y){if(!(y.a>0||y.b<0)) return I(-INF,INF); double p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline double dn4(double x){for(int i=0;i<4;i++)x=dn(x);return x;} static inline double up4(double x){for(int i=0;i<4;i++)x=up(x);return x;}
static inline I Sqrt(I x){return I(max(0.0,dn(sqrt(max(x.a,0.0)))),up(sqrt(max(x.b,0.0))));}
static inline I Exp(I x){return I(max(0.0,dn4(exp(x.a))),up4(exp(x.b)));}
static inline I Log(I x){return I(x.a>0?dn4(log(x.a)):-INF,up4(log(x.b)));}
static inline I cap(I x,double l,double r){return I(min(max(x.a,l),r),max(min(x.b,r),l));}      // for quantities known to lie in [l,r]
static inline I cut0(I x){return I(max(x.a,0.0),max(x.b,0.0));}
static const double PI=3.141592653589793, HP=1.5707963267948966;
static inline I Cos(I x){ if(x.a<-3.14||x.b>3.14) return I(-1,1); double p=cos(x.a),q=cos(x.b); return I(max(-1.0,dn4(min(p,q))),(x.a<=0&&x.b>=0)?1.0:min(1.0,up4(max(p,q))));}
static inline I Sin(I x){ if(x.a<-1.5707||x.b>1.5707) return I(-1,1); return I(max(-1.0,dn4(sin(x.a))),min(1.0,up4(sin(x.b))));}
static inline I Asin(I x){x=cap(x,-1,1); return I(dn4(asin(x.a)),up4(asin(x.b)));}
static inline I Acos(I x){x=cap(x,-1,1); return I(x.b>=1?0.0:max(0.0,dn4(acos(x.b))),x.a>=1?0.0:up4(acos(x.a)));}
static inline I Sq(I x){double m=max(fabs(x.a),fabs(x.b)),l=(x.a<=0&&x.b>=0)?0.0:min(fabs(x.a),fabs(x.b));return I(max(0.0,dn(l*l)),up(m*m));}
static inline I hull(I x,I y){return I(min(x.a,y.a),max(x.b,y.b));}
static inline I Pw(I x,int n){I r(1); for(int i=0;i<n;i++) r=r*x; return r;}                     // used for x>=0 only
static inline double mid(I x){return 0.5*(x.a+x.b);}
static inline double mag(I x){return max(fabs(x.a),fabs(x.b));}
struct Pt{double x; I s,c,C0,C1,p,l;};                                                           // sin, cos, C_m, C_{m+1}, cos^{m+1}, int sec at a double x
static Pt mk(double x,int m){Pt P; P.x=x; P.s=Sin(I(x)); P.c=Cos(I(x)); I e(x),o=P.s,pw=P.c; vector<I> C(m+2); C[0]=e; C[1]=o; for(int k=2;k<=m+1;k++){C[k]=(P.s*pw+I(k-1)*C[k-2])/I(k); pw=pw*P.c;} P.C0=C[m]; P.C1=C[m+1]; P.p=pw; P.l=Log((I(1)+P.s)/P.c); return P;}  // pw = cos^{m+1}
struct Dim{int d,m; double dd; I th0,eta,kap,k,del,N;};
static I Efun(int d,double t){Pt P=mk(t,d-2); return P.C1-P.c*P.C0-Pw(P.c,d)/I(d*(d-1.0));}
static Dim mkdim(int d){Dim q; q.d=d; q.m=d-2; q.dd=d*(d-1.0); double lo=0.01,hi=1.4; if(!(Efun(d,lo).b<0&&Efun(d,hi).a>0)){printf("bracket\n");exit(1);} for(int i=0;i<200;i++){double x=0.5*(lo+hi); if(x==lo||x==hi) break; I v=Efun(d,x); if(v.b<0) lo=x; else if(v.a>0) hi=x; else break;}
  double l2=lo,h2=hi,c=0.5*(lo+hi); for(int i=0;i<60;i++){double x=0.5*(l2+c); if(Efun(d,x).b<0) l2=x; else break;} for(int i=0;i<60;i++){double x=0.5*(h2+c); if(Efun(d,x).a>0) h2=x; else break;}
  q.th0=I(l2,h2); q.eta=Cos(q.th0); q.kap=Sin(q.th0); q.k=(I(d-1)*q.kap+I(1))/q.eta; q.del=I(d)*(I(1)-q.eta); q.N=Pw(q.eta,d)/I(q.dd);
  I cc=I(d)*q.eta/I(d+1); if(!(q.del.b<q.eta.a&&cc.b<q.eta.a&&(q.k*cc).a>1)){printf("Lemma 0 fails\n");exit(1);} return q;}
// ---- a half-plane with interval parameters
struct HP_{const Dim*q; I sg,a,b,s0,c0,tau,u0,h,f,KK,fac;};
static HP_ mkhp(const Dim&q,I sg,I a,bool plain){HP_ H; H.q=&q; H.sg=sg; H.a=a; H.b=cut0(I(1)-Sq(a)); H.s0=sg/a; H.c0=Sqrt(I(1)-Sq(H.s0)); H.tau=Sqrt(Sq(a)-Sq(sg)); H.u0=Asin(H.s0); H.h=q.eta-sg/I(q.d); H.f=plain?I(1):cut0(I(1)-q.k*sg);
  I al=H.h/I(q.d-1); H.KK=Sq(q.eta/(Sqrt(al)+Sqrt(al-q.eta/I(q.d)))); H.fac=I(q.dd)/Pw(H.h,q.d); return H;}
static I Wf(const HP_&H,I ps){I sn=Sin(ps); I r=Sqrt(H.b+Sq(H.a)*Sq(sn)); I w=I(1)+(H.s0*H.b*Cos(ps)+H.c0*sn)/r; I lo=I(1)-Sqrt(I(1)-Sq(H.sg)); if(!(w.a>lo.a)) w.a=lo.a; if(!(w.b<2)) w.b=2; if(w.b<w.a) w.b=w.a; return w;}
struct End{I ps,u; Pt P; I g,gl;};                                                               // an end point with a ball for psi
static End mkend(const HP_&H,I ps){End e; e.ps=ps; e.u=H.u0+ps; e.P=mk(mid(e.u),H.q->m); I y=H.a*Cos(e.u-H.u0)-H.q->eta, c=Cos(e.u); /* mean value point: any point of the ball u, so psi=u-u0 as balls */ I dl=e.u-I(e.P.x); e.g=y*Pw(c,H.q->m)*dl; e.gl=y/c*dl; return e;}
static I Gint(const HP_&H,const End&A,const End&B){const Dim&q=*H.q; return -(H.sg*(B.P.p-A.P.p)/I(q.m+1))+H.tau*(B.P.C1-A.P.C1)-q.eta*(B.P.C0-A.P.C0)+B.g-A.g;}       // int (Y-eta) cos^m
static I Lint(const HP_&H,const End&A,const End&B){const Dim&q=*H.q; return -(H.sg*Log(B.P.c/A.P.c))+H.tau*(I(B.P.x)-I(A.P.x))-q.eta*(B.P.l-A.P.l)+B.gl-A.gl;}               // int (Y-eta)/cos
static I dC0(const HP_&H,const End&A,const End&B){int m=H.q->m; return B.P.C0-A.P.C0+Pw(Cos(B.u),m)*(B.u-I(B.P.x))-Pw(Cos(A.u),m)*(A.u-I(A.P.x));}
static I dl(const End&A,const End&B){return B.P.l-A.P.l+(B.u-I(B.P.x))/Cos(B.u)-(A.u-I(A.P.x))/Cos(A.u);}
static inline bool fin(I x){return isfinite(x.a)&&isfinite(x.b);}                                   // no decision with infinite or undefined values
static inline bool le(I x,I y){return fin(x)&&fin(y)&&x.b<=y.a;} static inline bool lt(I x,I y){return fin(x)&&fin(y)&&x.b<y.a;}
static long NC=0;
// ---- case A: sigma>=0, psi from -th to psi_end (cells in t in [0,1])
static bool cellA(const HP_&H,const End&E1,I p0,I p1,double t0,double t1,int depth){const Dim&q=*H.q; int d=q.d; NC++;
  I tl(t0),th(t1); I pl=p0+(p1-p0)*tl, ph=p0+(p1-p0)*th, ps=hull(pl,ph), u=H.u0+ps, Y=H.a*Cos(ps), cu=Cos(u); End Eh=mkend(H,ph);
  if(ph.b<=0){ if(le(cut0(dC0(H,E1,Eh))*H.KK,Pw(cu,d-1)*Y)) return true; }
  End El=mkend(H,pl); I LL=cut0(H.tau+H.sg*(El.P.s/El.P.c+(El.u-I(El.P.x))/Sq(Cos(El.u)))), LH=cut0(H.tau+H.sg*(Eh.P.s/Eh.P.c+(Eh.u-I(Eh.P.x))/Sq(Cos(Eh.u))));
  I wh=Pw(LH,d-1)*H.fac*H.f*cut0(Gint(H,E1,Eh)), wl=Pw(LL,d-1)*H.fac*H.f*cut0(Gint(H,E1,El)); I Wl=Wf(H,pl); if(le(wh,Wl)) return true;
  I rhs=H.fac*Pw(Y,d)*H.f*cut0(Y-q.eta)+I(d-1)*H.sg*wl; if(le((wh-Wl)*H.KK,rhs)||le(wh*H.KK,rhs)) return true;
  if(depth==0) return false; double tm=0.5*(t0+t1); return cellA(H,E1,p0,p1,t0,tm,depth-1)&&cellA(H,E1,p0,p1,tm,t1,depth-1);}
static bool boxA(const Dim&q,I sg,I a,bool near,I Yc){HP_ H=mkhp(q,sg,a,false); I th=Acos(q.eta/a); End E1=mkend(H,-th),E2=mkend(H,th);
  if(!near){I pr=Acos(H.h/a); End ER=mkend(H,pr); I G=cut0(Gint(H,E1,E2)); I Lam=cut0(-Gint(H,E2,ER))+Pw(Cos(ER.u),q.d-1)*H.h/I(q.dd); if(!lt(H.f*G,Wf(H,th)*Lam)) return false; }
  return cellA(H,E1,-th,near?Acos(Yc/a):th,0,1,11);}
// ---- case B / C: sigma=-v<0
static I wedge(const HP_&H,const End&A,const End&B,I w0){I J=cut0(I(H.q->dd)/H.h*cut0(Lint(H,A,B))); return H.f-(H.f-w0)*Exp(-J);}
static bool cellE(const HP_&H,const End&A,I p0,I p1,I w0,bool left,double t0,double t1,int depth){const Dim&q=*H.q; NC++;         // edge: eta<Y<=h
  I pl=p0+(p1-p0)*I(t0), ph=p0+(p1-p0)*I(t1), ps=hull(pl,ph), Y=H.a*Cos(ps); End Eh=mkend(H,ph); I w=wedge(H,A,Eh,w0), Wl=Wf(H,pl); if(le(w,Wl)) return true;
  if(left&&ph.b<=0&&le(cut0(dl(A,Eh))*H.KK*H.f,Y*(H.f-w))) return true;
  if(le((w-Wl)*H.KK,(H.f-w)*cut0(Y-q.eta)*I(q.dd)/H.h*Y)) return true;
  if(depth==0) return false; double tm=0.5*(t0+t1); return cellE(H,A,p0,p1,w0,left,t0,tm,depth-1)&&cellE(H,A,p0,p1,w0,left,tm,t1,depth-1);}
static bool cellI(const HP_&H,const End&E1,const End&Ep,I e0,I p0,I p1,bool plain,double t0,double t1,int depth){const Dim&q=*H.q; int d=q.d; NC++;   // Y>=h, w_I
  I pl=p0+(p1-p0)*I(t0), ph=p0+(p1-p0)*I(t1), pm=p0+(p1-p0)*I(0.5*(t0+t1)), ps=hull(pl,ph), u=H.u0+ps, Y=H.a*Cos(ps), cu=Cos(u), v=-H.sg; End Eh=mkend(H,ph);
  if(!plain&&ph.b<=0&&le(cut0(dl(E1,Eh))*(H.KK+I(d-1)*v),Y)) return true;
  // upper bound of w_I on the cell: (i) monotone factors, (ii) value at the centre plus derivative
  End El=mkend(H,pl),Em=mkend(H,pm); auto Lf=[&](const End&e){return cut0(H.tau+H.sg*(e.P.s/e.P.c+(e.u-I(e.P.x))/Sq(Cos(e.u))));};
  I br=e0+H.fac*H.f*cut0(Gint(H,Ep,Eh)); I w1=Pw(Lf(El),d-1)*br; I w2=Pw(Lf(Em),d-1)*(e0+H.fac*H.f*cut0(Gint(H,Ep,Em)));
  I wlo=Pw(Lf(Eh),d-1)*(e0+H.fac*H.f*cut0(Gint(H,Ep,El))); I wr(min(wlo.a,w1.b),w1.b); I der=(H.fac*Pw(Y,d-1)*H.f*cut0(Y-q.eta)-I(d-1)*v*wr/Y)/cu; double half=max(mag(ph-pm),mag(pm-pl));
  I wu(w2.a,min(w1.b,(w2+I(up(mag(der)*half))).b)); 
  if(plain){ if(lt(wu,I(1))) return true; }
  else{ I Wl=Wf(H,pl); if(le(wu,Wl)) return true; I xi=H.fac*Pw(Y,d-1)*H.f*cut0(Y-q.eta)-I(d-1)*v*wu/Y; if(le((wu-Wl)*H.KK,xi*Y)||le(wu*H.KK,xi*Y)) return true; }
  if(depth==0) return false; double tm=0.5*(t0+t1); return cellI(H,E1,Ep,e0,p0,p1,plain,t0,tm,depth-1)&&cellI(H,E1,Ep,e0,p0,p1,plain,tm,t1,depth-1);}
static bool boxE(const Dim&q,I v,I a){HP_ H=mkhp(q,-v,a,false); I th=Acos(q.eta/a); End E1=mkend(H,-th),E2=mkend(H,th); if(!lt(wedge(H,E1,E2,I(0)),Wf(H,th))) return false; return cellE(H,E1,-th,th,I(0),true,0,1,11);}     // eta<=a<=h
static bool boxI(const Dim&q,I v,I a,bool plain,bool near,I Yc){HP_ H=mkhp(q,-v,a,plain); int d=q.d; I th=Acos(q.eta/a), tp=Acos(H.h/a); End E1=mkend(H,-th),Ep=mkend(H,-tp); I we=wedge(H,E1,Ep,I(0)); I e0=we*Pw(Cos(Ep.u)/H.h,d-1);
  if(!cellI(H,E1,Ep,e0,-tp,near?Acos(Yc/a):tp,plain,0,1,11)) return false; if(plain) return true;
  if(!cellE(H,E1,-th,-tp,I(0),true,0,1,11)) return false; if(near) return true;
  if(le(H.f,Wf(H,tp))) return true;                       // then w<=f<=W on the right edge (or w=w_m<=W(u_m)), and (B1) holds for a<1
  End Eq=mkend(H,tp),E2=mkend(H,th); I L=cut0(H.tau+H.sg*(Eq.P.s/Eq.P.c+(Eq.u-I(Eq.P.x))/Sq(Cos(Eq.u)))); I w2=Pw(L,d-1)*(e0+H.fac*H.f*cut0(Gint(H,Ep,Eq))); w2=I(min(w2.a,H.f.a),min(w2.b,H.f.b));
  if(!lt(wedge(H,Eq,E2,w2),Wf(H,th))) return false; return cellE(H,Eq,tp,th,w2,false,0,1,11);}
// ---- jets of order 2 (value, first derivative, half of the second derivative)
struct J{I v,p,r; J():v(0),p(0),r(0){} J(I x):v(x),p(0),r(0){} J(double x):v(x),p(0),r(0){} J(I x,I y,I z):v(x),p(y),r(z){}};
static J operator+(J x,J y){return J(x.v+y.v,x.p+y.p,x.r+y.r);} static J operator-(J x,J y){return J(x.v-y.v,x.p-y.p,x.r-y.r);} static J operator-(J x){return J(-x.v,-x.p,-x.r);}
static J operator*(J x,J y){return J(x.v*y.v,x.p*y.v+x.v*y.p,x.r*y.v+x.p*y.p+x.v*y.r);}
static J ap(J x,I g,I g1,I g2h){return J(g,g1*x.p,g1*x.r+g2h*Sq(x.p));}
static J inv(J x){I i=I(1)/x.v; return ap(x,i,-Sq(i),i*i*i);} static J operator/(J x,J y){return x*inv(y);}
static J sqrtj(J x){I s=Sqrt(x.v); return ap(x,s,I(0.5)/s,-(I(0.125)/(s*x.v)));} static J sinj(J x){I s=Sin(x.v),c=Cos(x.v); return ap(x,s,c,-(I(0.5)*s));} static J cosj(J x){I s=Sin(x.v),c=Cos(x.v); return ap(x,c,-s,-(I(0.5)*c));}
static J asinj(J x){I w=I(1)-Sq(x.v),s=Sqrt(w); return ap(x,Asin(x.v),I(1)/s,I(0.5)*x.v/(w*s));} static J acosj(J x){I w=I(1)-Sq(x.v),s=Sqrt(w); return ap(x,Acos(x.v),-(I(1)/s),-(I(0.5)*x.v/(w*s)));}
static J expj(J x){I e=Exp(x.v); return ap(x,e,e,I(0.5)*e);} static J powj(J x,int n){I p1=Pw(x.v,n-1),p2=n>=2?Pw(x.v,n-2):I(0); return ap(x,p1*x.v,I(n)*p1,I(0.5*n*(n-1))*p2);}
static J Cj(int m,J u,bool plus){Pt A=mk(u.v.a,m),B=mk(u.v.b,m); int k=plus?m+1:m; I c=Cos(u.v),s=Sin(u.v); I v=plus?I(A.C1.a,B.C1.b):I(A.C0.a,B.C0.b); return ap(u,v,Pw(c,k),-(I(0.5*k)*(k>=1?Pw(c,k-1):I(0))*s));}
static J lj(J u,int m){Pt A=mk(u.v.a,m),B=mk(u.v.b,m); I c=Cos(u.v),s=Sin(u.v); return ap(u,I(A.l.a,B.l.b),I(1)/c,I(0.5)*s/Sq(c));}
static J logcosj(J u){I c=Cos(u.v),s=Sin(u.v); return ap(u,Log(c),-(s/c),-(I(0.5)/Sq(c)));}
static J Pj(const Dim&q,J sg,J tau,J u){int m=q.m; return -(sg*powj(cosj(u),m+1)*J(I(1)/I(m+1)))+tau*Cj(m,u,true)-J(q.eta)*Cj(m,u,false);}
static J Lj(const Dim&q,J sg,J tau,J u){return -(sg*logcosj(u))+tau*u-J(q.eta)*lj(u,q.m);}
static J WcJ(const Dim&q,J sg,J a,I Yc,J&uc){J u0=asinj(sg/a); uc=u0+acosj(J(Yc)/a); return J(1)+(sinj(uc)-sg*J(Yc))*J(I(1)/Sqrt(I(1)-Sq(Yc)));}
static J MA(const Dim&q,J sg,J a,I Yc){int d=q.d; J tau=sqrtj(a*a-sg*sg),u0=asinj(sg/a),th=acosj(J(q.eta)/a),h=J(q.eta)-sg*J(I(1)/I(d)),uR=u0+acosj(h/a),uc; J Wc=WcJ(q,sg,a,Yc,uc); J G=Pj(q,sg,tau,u0+th)-Pj(q,sg,tau,u0-th), La=Pj(q,sg,tau,u0+th)-Pj(q,sg,tau,uR)+powj(cosj(uR),d-1)*h*J(I(1)/I(q.dd));
  return (Wc*La-(J(1)-J(q.k)*sg)*G)*J(I(1)/q.N);}
static J MB(const Dim&q,J v,J a,I Yc,int nit,bool*side){int d=q.d; J sg=-v,f=J(1)+J(q.k)*v,tau=sqrtj(a*a-sg*sg),u0=asinj(sg/a),th=acosj(J(q.eta)/a),h=J(q.eta)+v*J(I(1)/I(d)),up=u0-acosj(h/a),u1=u0-th,uc; J Wc=WcJ(q,sg,a,Yc,uc); J K=Wc*v*J(I(1)/I(d))/f; J y=J(q.eta)+K,yo=y; for(int i=0;i<nit;i++){yo=y; y=J(q.eta)+K*powj(h/y,d);}   // y = Y_nit (nit odd), yo = Y_{nit-1}
  J ua=u0+acosj(y/a); J EL=f*(J(1)-expj(-(J(I(q.dd))/h*(Lj(q,sg,tau,up)-Lj(q,sg,tau,u1))))); J wi=powj(y/cosj(ua),d-1)*(EL*powj(cosj(up)/h,d-1)+J(I(q.dd))/powj(h,d)*f*(Pj(q,sg,tau,ua)-Pj(q,sg,tau,up)));
  if(side) *side=lt(f.v,Wc.v)&&lt(f.v,Wc.v*Pw(h.v/yo.v,d))&&lt(y.v,Yc)&&lt(h.v,a.v); return Wc*powj(y/yo,d)-wi;}
static bool nearjets(const Dim&q,double s0,I a0,I Yc,int ns,int na,int nit){bool ok=true;
  {J A=MA(q,J(I(0),I(1),I(0)),J(1),Yc),B=MB(q,J(I(0),I(1),I(0)),J(1),Yc,nit,nullptr); double w=max(max(mag(A.v),mag(A.p)),max(mag(B.v),mag(B.p))); bool z=A.v.a<=0&&A.v.b>=0&&A.p.a<=0&&A.p.b>=0&&B.v.a<=0&&B.v.b>=0&&B.p.a<=0&&B.p.b>=0; ok=ok&&z&&w<1e-6; printf("  values and first derivatives at (0,1), zero by Lemma 7 of the text: computed enclosures contain 0: %s, largest modulus %.1e\n",z?"yes":"NO",w);} double m1=1e9,m2=1e9,m3=-1e9,m4=-1e9;
  for(int i=0;i<ns;i++){I s(s0*i/ns,up(s0*(i+1)/ns)); I c=MA(q,J(s,I(1),I(0)),J(1),Yc).r; m1=min(m1,c.a); c=MB(q,J(s,I(1),I(0)),J(1),Yc,nit,nullptr).r; m2=min(m2,c.a);
    for(int j=0;j<na;j++){I t(1.0*j/na,1.0*(j+1)/na); I a=I(a0.a)+(I(1)-I(a0.a))*t; a.b=min(a.b,1.0); I x=MA(q,J(s),J(a,I(1),I(0)),Yc).p; m3=max(m3,x.b); bool sd=true; x=MB(q,J(s),J(a,I(1),I(0)),Yc,nit,&sd).p; m4=max(m4,x.b); ok=ok&&sd;}}
  ok=ok&&m1>0&&m2>0&&m3<0&&m4<0; printf("  near (0,1): |sigma|<=%.3f, a>=%.6f: half of d^2/dsigma^2 at a=1: sigma>=0 >= %.4f, sigma<=0 >= %.4f; d/da: sigma>=0 <= %.3f, sigma<=0 <= %.3f; side conditions and signs: %s\n",s0,a0.a,m1,m2,m3,m4,ok?"ok":"FAILED"); return ok;}
// ---- coverage
typedef bool (*Fn)(const Dim&,I,I,I); struct Box{double a,b,c,e; int k;};
template<class F,class S> static bool cover(const char*nm,F f,S skip,double x0,double x1,double y0,double y1,int nx,int ny,int maxk){vector<Box> st; for(int i=0;i<nx;i++)for(int j=0;j<ny;j++) st.push_back({x0+(x1-x0)*i/nx,i==nx-1?x1:x0+(x1-x0)*(i+1)/nx,y0+(y1-y0)*j/ny,j==ny-1?y1:y0+(y1-y0)*(j+1)/ny,0}); long n=0,ns=0; NC=0; clock_t t0=clock(); int mk_=0;
  while(!st.empty()){Box B=st.back(); st.pop_back(); n++; if(skip(B)){ns++;continue;} if(f(I(B.a,B.b),I(B.c,B.e))){mk_=max(mk_,B.k);continue;} if(B.k>=maxk){printf("  %s FAILED at [%.9g,%.9g]x[%.9g,%.9g] after %ld boxes\n",nm,B.a,B.b,B.c,B.e,n);return false;}
    if((B.b-B.a)/(x1-x0)>=(B.e-B.c)/(y1-y0)){double m=0.5*(B.a+B.b); st.push_back({B.a,m,B.c,B.e,B.k+1}); st.push_back({m,B.b,B.c,B.e,B.k+1});} else {double m=0.5*(B.c+B.e); st.push_back({B.a,B.b,B.c,m,B.k+1}); st.push_back({B.a,B.b,m,B.e,B.k+1});}}
  printf("  %s: verified, %ld boxes (%ld inside the neighbourhood), %ld cells, at most %d bisections, %.1f s\n",nm,n,ns,NC,mk_,double(clock()-t0)/CLOCKS_PER_SEC); fflush(stdout); return true;}
int main(int c,char**v){ int d0=c>1?atoi(v[1]):3,d1=c>2?atoi(v[2]):9; double S1=c>3?atof(v[3]):0.36,s0=c>4?atof(v[4]):0.05,lam=c>5?atof(v[5]):0.02,fc=c>6?atof(v[6]):0.6; int ns=c>7?atoi(v[7]):1000,na=c>8?atoi(v[8]):4,mb=c>9?atoi(v[9]):40; bool all=true;
  for(int d=d0;d<=d1;d++){Dim q=mkdim(d); I Yc=Cos(I(fc)*q.th0), a0=Sqrt(I(1)-I(lam)*Sq(q.kap)), cd=I(d)*q.eta/I(d+1); printf("d=%d: eta=%.12f, c_d in [%.14f,%.14f], k=%.6f, delta=%.6f, sigma_1=%.3f\n",d,mid(q.eta),cd.a,cd.b,mid(q.k),mid(q.del),S1);
    bool ok=q.eta.b<Yc.a&&Yc.b<a0.a&&S1<q.del.a; ok=nearjets(q,s0,a0,Yc,ns,na,5)&&ok; double smax=up((I(1)/q.k).b), th0=q.th0.b; auto no=[](const Box&){return false;}; double sin_=dn(s0);
    ok=cover("A, 0<=sigma<=1/k, eta<=a<=1",[&](I s,I t){I a=q.eta/Cos(t); a.a=min(a.a,1.0); a.b=min(a.b,1.0); return boxA(q,s,a,false,Yc);},[&](const Box&B){return B.b<=sin_&&(q.eta/Cos(I(B.c))).a>=a0.b;},0,smax,0,th0,8,8,mb)&&ok;
    ok=cover("A near, 0<=sigma<=s0, u<=u_c",[&](I s,I a){return boxA(q,s,a,true,Yc);},no,0,s0,dn(a0.a),1,2,2,mb)&&ok;
    ok=cover("B, a<=h",[&](I w,I y){I a=q.eta+w/I(d)*y; return boxE(q,w,a);},no,0,S1,0,1,8,4,mb)&&ok;
    ok=cover("B, a>=h",[&](I w,I z){I h=q.eta+w/I(d); I a=h+(I(1)-h)*z; a.b=min(a.b,1.0); a.a=max(a.a,h.a); return boxI(q,w,a,false,false,Yc);},[&](const Box&B){if(B.b>sin_) return false; I h=q.eta+I(B.a)/I(d); return (h+(I(1)-h)*I(B.c)).a>=a0.b;},0,S1,0,1,16,8,mb)&&ok;
    ok=cover("B near, -s0<=sigma<=0, u<=u_c",[&](I w,I a){return boxI(q,w,a,false,true,Yc);},no,0,s0,dn(a0.a),1,2,2,mb)&&ok;
    ok=cover("C, -delta<=sigma<=-sigma_1, a>=h",[&](I w,I z){I h=q.eta+w/I(d); I a=h+(I(1)-h)*z; a.b=min(a.b,1.0); a.a=max(a.a,h.a); return boxI(q,w,a,true,false,Yc);},no,S1,up(q.del.b),0,1,16,8,mb)&&ok;
    printf("d=%d: %s\n",d,ok?"ALL CONDITIONS VERIFIED":"FAILED"); fflush(stdout); all=all&&ok;}
  printf("%s\n",all?"ALL VERIFIED":"FAILED"); return all?0:1;}
