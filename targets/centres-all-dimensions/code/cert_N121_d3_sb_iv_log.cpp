// Curated by Paata Ivanisvili
//
// Variant of cert_N121_d3_sb_iv.cpp (md5 409aefb51e5de90b919705446b1ee068) for the second program check_N121_d3_sb_boxes.cpp.  Two changes: (1) function solve: a box with T2 = 1 is never
// divided in T; (2) a fifth argument writes a list of all boxes.  The functions of the proof (interval arithmetic, initV, preV, cellV, LBI) are unchanged.
//
// Computer part of the inequality |s(K) - c(dK)| < w(K)/3 for every convex body K in R^3 (w = mean width): HIGHER_1.md, Section 3.
// The search for boxes and parameters is done in double precision (nothing to be checked there).  Every box that the
// search accepts is evaluated again by the function LBI in interval arithmetic.  After every operation the ends are
// moved outwards by more than one unit in the last place; for sqrt, atan, log, sin, cos by 2e-15 relative (their error in the
// C library is below 2 units in the last place).  A box counts only if the lower end of LBI is positive;
// otherwise the search is repeated with a larger requirement, and then the box is divided.
// Exceptions: if an operation has no finite result, or if the table for the supremum E+ (-3 <= q <= pi/6; for q > pi/6 the supremum is
// infinite) is asked for a value outside of its range, then the variable bad is set and LBI rejects the box.  LBI itself checks all
// hypotheses on the box, on the nodes y[k] and on the parameters.
// Compile:  g++ -O2 -pthread -ffp-contract=off cert_N121_d3_sb_iv_log.cpp -o cert_sb_iv_log
// Run:      ./cert_sb_iv_log [threads] [m from] [m to] [file for the boxes with the smallest margin, or -] [name for the log of all boxes, for check_N121_d3_sb_boxes.cpp]
//           (default 6 threads, m from 1e-6 to 1.6; the range of m may be divided, every piece prints its own result)
// Expected last lines:  "boxes ..., open boxes 0, ...",  "smallest lower end of LBI: ...",  "PROVED (interval arithmetic)".
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>
using namespace std; typedef double D;
const D PI=acos(-1.0), E0=0.5-PI/12;                       // E0 = e'(0)
static D e(D b){return b*(.5/sqrt(1+b*b)-PI/12-atan(b)/6);}
static D e1(D b){return .5/pow(1+b*b,1.5)-PI/12-(atan(b)+b/(1+b*b))/6;}
// Ep(q) >= sup{ e(b)+q*b : b >= BC }.  e is concave on [BC,oo) (e''<0 for b > -0.22792), so the sup is a convex function
// of q; it is tabulated and interpolated linearly, which gives an upper bound.  Ep(pi/6) = 2/3.
const int NQ=40000; const D qa=-3.0, qb=PI/6, BC=-.2279; static D tab[NQ+1];
static D Ep(D q){ if(q>=qb) return q>qb+1e-12?1e9:2./3; if(q<=qa) return 1e9; D x=(q-qa)/(qb-qa)*NQ; int i=min(NQ-1,(int)x); return tab[i]+(x-i)*(tab[i+1]-tab[i]); }
static void init(){ for(int i=0;i<=NQ;i++){ D q=qa+(qb-qa)*i/NQ; if(i==NQ){tab[i]=2./3;break;} D lo=BC,hi=1e5; if(e1(lo)+q<=0){tab[i]=e(lo)+q*lo+1e-12;continue;}
  for(int k=0;k<200;k++){ D c=(k<60&&hi>10)?sqrt((lo+1)*(hi+1))-1:(lo+hi)/2; if(e1(c)+q>0)lo=c; else hi=c; } D c=(lo+hi)/2; tab[i]=e(c)+q*c+1e-11*(1+c); } }
struct Box{ D m1,m2,a1,a2,T1,T2,z1,z2; int depth; int n[4]; };
struct Par{ D sg,l; D th[2],k0[2],k1[2],xi[2]; };
const int K=24, NW=8;                                       // cells in y and in omega
// data that depend only on the box.  Th = base point: T2, or T1 for the last interval (T1,1].
struct Pre{ D y[K+1],S[K+1][NW],eS[K+1][NW],cl[NW],ch[NW],w[NW]; bool last; D Th; };
static void pre(const Box&b,Pre&P){ P.last=b.T2>=1; P.Th=P.last?b.T1:b.T2; D T=P.Th,Y0=min(T,3*b.m2);
 for(int j=0;j<NW;j++){ D o1=PI*j/NW,o2=PI*(j+1)/NW; P.ch[j]=cos(o1); P.cl[j]=cos(o2); P.w[j]=((sin(o2)-sin(o1))/(o2-o1)-P.cl[j])/(P.ch[j]-P.cl[j]); }
 for(int k=0;k<=K;k++){ P.y[k]=Y0<T?(k<=14?Y0*pow(k/14.,1.3):Y0+(T-Y0)*pow((k-14)/(D)(K-14),2)):T*pow((D)k/K,1.3); if(k==K)P.y[k]=T;
  for(int j=0;j<NW;j++){ D c=P.cl[j],s=max(0.,PI*b.m2/(1-P.y[k])-(c<0?b.a2:b.a1)*c); P.S[k][j]=s; P.eS[k][j]=e(-s); } } }
// Upper bound for the mean over one cell of EE(q(y)+xi*c, s), EE(q,s)=sup{e(b)+q*b: b>=-s} <= max(Ep(q), e(-s)-q*s),
// where q(y) is convex with the values q1,q2 at the ends, c=cos(omega) in [cl,ch], s = largest value in the cell.
static inline D cell(D q1,D q2,D xi,D cl,D ch,D w,D s,D es){ D qlo=min(q1,q2)+xi*cl; bool ok=qlo>=-E0; D El=Ep(qlo); if(ok&&s>-BC&&es-qlo*s>El) ok=false;
 if(ok) return .5*((1-w)*(Ep(q1+xi*cl)+Ep(q2+xi*cl))+w*(Ep(q1+xi*ch)+Ep(q2+xi*ch)));   // only Ep matters, and it is convex and increasing here
 D qhi=max(q1,q2)+xi*ch,r=max(El,Ep(qhi)); if(s>-BC) r=max(r,max(es-qlo*s,es-qhi*s)); return r; }
static D LB(const Box&b,const Pre&P,const Par&p){
 D sg=p.sg,l=p.l; if(!(sg>0)||l>1||l<=0||(b.z2>1./3+1e-12&&l<1)) return -1e9;
 D sq=sqrt(max(0.,1-l*l)),e0=1-sq,ta=sq/l,ea=b.a2>ta?(sqrt(1+b.a2*b.a2)-l-sq*b.a2):0,T=P.Th,M=b.m2,zz=b.z2,v=1-T,w=1-zz;
 D Dp=P.last?0:(b.T2-b.T1)/(1-b.T1), mu1=P.last?b.m1*b.T1:b.m1*(1-Dp);       // mu1 <= phi(Th) <= M
 auto Z=[&](D y){return y<zz?zz*y-y*y/2:zz*zz/2;};                                                   // int_0^y (zz-x)+ dx
 auto R0=[&](D y){D c=min(y,zz);return (1-e0)*y+e0*(c+4*(c+(1-zz)*log(1-c)));};                      // int_0^y rho
 auto IR=[&](D y){D c=min(y,zz),r=(1-e0)*y*y/2+e0*(c*c/2+4*(c*c/2+(1-zz)*(-(1-c)*log(1-c)-c)));if(y>zz)r+=e0*(y-zz)*(zz+4*(zz+(1-zz)*log(1-zz)));return r;};  // int_0^y R0
 auto IZ=[&](D y){D c=min(y,zz),r=zz*c*c/2-c*c*c/6;if(y>zz)r+=(y-zz)*zz*zz/2;return r;};              // int_0^y Z
 D c3=v*v*v/3,c3z=0,zq=0,c2z=0,g=0; if(T<zz){g=zz-T;c3z=(v*v*v-w*w*w)/3;zq=g*g/2*w+g*g*g/3;c2z=(v*v-w*w)/2;}
 D rf2=((1-e0)*c3+e0*(c3z+4*zq))/(v*v), zf=zq/v, rho1=(1-e0)*v*v/2+e0*(c2z+2*g*g), GT=rho1/v+rf2;
 D best=1e9,q[K+1];
 for(int s=0;s<2;s++){ D z=s?b.z2:b.z1,th=p.th[s],k0=p.k0[s],k1=p.k1[s],xi=p.xi[s]; if(th+xi>PI/6||xi<0||k0<0||k1<0) return -1e9;
  auto La=[&](D y){return l*(y*y/2-z*y)-M/2*R0(y)-ea*Z(y);};
  auto IH=[&](D y){return l*(y*y*y/6-z*y*y/2)-M/2*IR(y)-ea*IZ(y);};
  D LT=La(T),HT=IH(T),ys=T,yl=min(T,z+M/2*(1-e0)/l+1e-12);                                          // La decreases on [0,yl] and increases on [yl,T]
  if(yl<T){ auto gg=[&](D y){return HT-IH(y)-La(y)*(T-y);}; if(gg(0)>=0)ys=0; else { D lo=0,hi=yl; for(int k=0;k<30;k++){D c=(lo+hi)/2;if(gg(c)<0)lo=c;else hi=c;} ys=hi; } }
  if(T-ys<1e-4) ys=T;
  D Ls=La(ys);
  if(ys<T) Ls=max(Ls,(HT-IH(ys))/(T-ys));
  auto qf=[&](D y){return max(th+(y<ys?max(La(y),Ls):Ls)/sg,-k1);};                                  // int_0^y sg*qf >= int_0^y (sg*th+La)
  for(int k=0;k<=K;k++) q[k]=qf(P.y[k]);
  D I=0; for(int k=0;k<K;k++){ D A=0; for(int j=0;j<NW;j++)A+=cell(q[k],q[k+1],xi,P.cl[j],P.ch[j],P.w[j],P.S[k+1][j],P.eS[k+1][j]); I+=(P.y[k+1]-P.y[k])*A/NW; }
  D J=0; for(int j=0;j<NW;j++)J+=cell(-k0,-k0,xi,P.cl[j],P.ch[j],P.w[j],P.S[K][j],P.eS[K][j]); J/=NW;
  D lossT=0; if(!P.last){ D L=l+M/2*(1+4*zz)+ea*zz,q1=max(qf(b.T1),qf(T)); lossT=M*Dp*max(0.,sg*q1-(sg*th+LT)+L*(b.T2-b.T1)); }
  D lin=l*v/2*((1+2*T)/3-z), al=-lin+M/2*GT+ea*zf+sg*(k0+xi), LG=al>0?1.5*M*al*al/(l*v*v):0; if(P.last)LG/=T;
  D c0=-sg*I-lossT-sg*v*J-LG+sg*xi*b.a1/2+sg*(z-1./3), c1=sg*th+LT+lin-ea*zf+sg*k0, c2=-.5*rf2;     // concave in phi(Th)
  for(D mh:{mu1,M}) best=min(best,c0+c1*mh+c2*mh*mh);
 }
 return best; }
// ---------- interval arithmetic ----------
struct V{ D a,b; };                                                         // a <= x <= b
static inline bool fin(D x){ return x-x==0; }                               // false for infinity and NaN
static thread_local bool bad=false;                                         // set by every exception; LBI then rejects the box
static const V WIDE={-1e200,1e200};                                         // value after an exception (never used in an accepted box)
static inline V exc(){ bad=true; return WIDE; }
static inline V out(D a,D b){ if(!fin(a)||!fin(b)||!(a<=b)) return exc(); return {a-(fabs(a)*2.3e-16+1e-300), b+(fabs(b)*2.3e-16+1e-300)}; }
static inline V wide(D a,D b){ if(!fin(a)||!fin(b)) return exc(); return {a-(fabs(a)*2e-15+1e-300), b+(fabs(b)*2e-15+1e-300)}; }
static inline V P1(D x){ return {x,x}; }
static inline V operator+(V x,V y){ return out(x.a+y.a,x.b+y.b); }
static inline V operator-(V x,V y){ return out(x.a-y.b,x.b-y.a); }
static inline V operator-(V x){ return {-x.b,-x.a}; }
static inline V operator*(V x,V y){ D p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b; if(!fin(p)||!fin(q)||!fin(r)||!fin(s)) return exc(); return out(min(min(p,q),min(r,s)),max(max(p,q),max(r,s))); }
static inline V operator/(V x,V y){ if(!(y.a>0||y.b<0)) return exc(); D p=x.a/y.a,q=x.a/y.b,r=x.b/y.a,s=x.b/y.b; if(!fin(p)||!fin(q)||!fin(r)||!fin(s)) return exc(); return out(min(min(p,q),min(r,s)),max(max(p,q),max(r,s))); }
static inline V operator+(V x,D y){return x+P1(y);} static inline V operator-(V x,D y){return x-P1(y);} static inline V operator*(V x,D y){return x*P1(y);} static inline V operator/(V x,D y){return x/P1(y);}
static inline V operator+(D x,V y){return P1(x)+y;} static inline V operator-(D x,V y){return P1(x)-y;} static inline V operator*(D x,V y){return P1(x)*y;} static inline V operator/(D x,V y){return P1(x)/y;}
static inline V vmax(V x,V y){ return {max(x.a,y.a),max(x.b,y.b)}; } static inline V vmin(V x,V y){ return {min(x.a,y.a),min(x.b,y.b)}; }
static inline V vsqrt(V x){ return wide(sqrt(max(0.,x.a)),sqrt(max(0.,x.b))); } static inline V vatan(V x){ return wide(atan(x.a),atan(x.b)); } static inline V vlog(V x){ return wide(log(x.a),log(x.b)); }
static const V VPI={3.141592653589793,3.1415926535897936};                  // contains pi = 3.14159265358979323846...
static const V VE0=0.5-VPI/12., V13=P1(1.)/3., V6=VPI/6.;
static V ve(V b){ return b*(0.5/vsqrt(1.+b*b)-VPI/12.-vatan(b)/6.); }
static V ve1(V b){ V r=1.+b*b; return 0.5/(r*vsqrt(r))-VPI/12.-(vatan(b)+b/r)/6.; }
// Table: nd[i] = nodes, up[i] >= E+(nd[i]) = sup{e(b)+nd[i]*b : b >= BC}, cc[i] a point with e(cc)+q*cc <= E+(q) for all q.
// e is concave on [BC,oo) and e'(c1)+q >= 0 >= e'(c2)+q, so E+(q) <= e(c1)+q*c1+(e'(c1)+q)*(c2-c1).
static D nd[NQ+1],up[NQ+1],cc[NQ+1],ecl[NQ+1];
static bool initV(){ bad=false; bool good=ve1(P1(BC)).a>0; for(int i=0;i<=NQ;i++){ D q=i==NQ?V6.a:qa+(qb-qa)*i/NQ; nd[i]=q; if(i&&!(nd[i]>nd[i-1]))good=false;
  if(i==NQ){ up[i]=(P1(2.)/3.).b; cc[i]=1e4; ecl[i]=ve(P1(1e4)).a; continue; }       // e(b)+pi*b/6 increases to 2/3
  if((ve1(P1(BC))+q).b<=0){ up[i]=(ve(P1(BC))+P1(q)*BC).b; cc[i]=BC; ecl[i]=ve(P1(BC)).a; continue; }
  D lo=BC,hi=1e5; for(int k=0;k<200;k++){ D c=(k<60&&hi>10)?sqrt((lo+1)*(hi+1))-1:(lo+hi)/2; if(e1(c)+q>0)lo=c; else hi=c; }
  D c1=max(BC,lo-1e-9*(1+fabs(lo))*(1+lo*lo*lo*lo)),c2=hi+1e-9*(1+fabs(hi))*(1+hi*hi*hi*hi); V d1=ve1(P1(c1))+q,d2=ve1(P1(c2))+q; if(!(d2.b<=0)||(!(d1.a>=0)&&c1>BC)) good=false;
  up[i]=(ve(P1(c1))+P1(q)*c1+vmax(d1,P1(0.))*(P1(c2)-c1)).b; cc[i]=lo; ecl[i]=ve(P1(lo)).a; } return good&&!bad; }
static D EpU1(D q){ if(!(q>=nd[0]&&q<=nd[NQ])){ bad=true; return 1e9; } int i=min(NQ-1,max(0,(int)((q-qa)/(qb-qa)*NQ))); while(i>0&&q<nd[i])i--; while(i<NQ-1&&q>nd[i+1])i++;
  V t=(P1(q)-nd[i])/(P1(nd[i+1])-nd[i]); return (P1(up[i])*(1.-t)+P1(up[i+1])*t).b; }                  // chord of a convex function
static D EpU(V q){ return max(EpU1(q.a),EpU1(q.b)); }                                                 // upper bound on an interval
static D EpL(V q){ if(q.a<=nd[0]||q.b>=nd[NQ]) return -1e9; int i=min(NQ-1,max(0,(int)((q.a-qa)/(qb-qa)*NQ))); D r=-1e9; for(int j=i;j<=i+1;j++) r=max(r,(P1(ecl[j])+q*cc[j]).a); return r; }   // lower bound of E+
struct PreV{ V S[K+1][NW],eS[K+1][NW],cl[NW],ch[NW],w[NW]; bool bad; };
static void preV(const Box&b,const Pre&P,PreV&Q){ bad=false;
 for(int j=0;j<NW;j++){ V o1=VPI*(D)j/(D)NW,o2=VPI*(D)(j+1)/(D)NW; V c1=wide(cos(o1.b),cos(o1.a)),c2=wide(cos(o2.b),cos(o2.a)); c1={c1.a-1e-15,min(1.,c1.b+1e-15)}; c2={max(-1.,c2.a-1e-15),c2.b+1e-15};
  V s1=wide(sin(o1.a),sin(o1.b)),s2=wide(sin(o2.a),sin(o2.b)); if(s1.a>s1.b)swap(s1.a,s1.b); if(s2.a>s2.b)swap(s2.a,s2.b); s1={s1.a-1e-15,s1.b+1e-15}; s2={s2.a-1e-15,s2.b+1e-15};
  Q.ch[j]=c1; Q.cl[j]=c2; V w=((s2-s1)/(o2-o1)-c2)/(c1-c2); Q.w[j]={max(0.,w.a),min(1.,w.b)}; }
 for(int k=0;k<=K;k++) for(int j=0;j<NW;j++){ V c=Q.cl[j],t=VPI*b.m2/(1.-P1(P.y[k])),s=vmax(t-P1(b.a1)*c,t-P1(b.a2)*c); s=vmax(s,P1(0.)); Q.S[k][j]=s; Q.eS[k][j]=ve(-s); }
 Q.bad=bad; }
static D cellV(V q1,V q2,V xi,V cl,V ch,V w,V s,V es){ V qlo=vmin(q1,q2)+xi*cl; bool big=s.b>-BC, ok=qlo.a>=(-VE0).b; if(ok&&big&&(es-qlo*s).b>EpL(qlo)) ok=false;
 if(ok){ V r=P1(.5)*((1.-w)*(P1(EpU(q1+xi*cl))+EpU(q2+xi*cl))+w*(P1(EpU(q1+xi*ch))+EpU(q2+xi*ch))); return r.b; }
 V qhi=vmax(q1,q2)+xi*ch; D r=max(EpU(qlo),EpU(qhi)); if(big) r=max(r,max((es-qlo*s).b,(es-qhi*s).b)); return r; }
static D LBI(const Box&b,const Pre&P,const PreV&Q,Par p){
 // all hypotheses (a comparison with a NaN is false, so a NaN is rejected, too); 1./3 is rounded down
 if(!(0<b.m1&&b.m1<=b.m2&&0<=b.a1&&b.a1<=b.a2&&0<=b.T1&&b.T1<b.T2&&b.T2<=1&&(b.T2<1||b.T1>0)&&0<b.z1&&b.z1<=b.z2&&b.z2<1)) return -1e9;
 if(!(p.sg>0&&p.l>0&&p.l<=1&&(p.l==1||b.z2<=1./3))) return -1e9;
 if(!(P.last==(b.T2==1)&&P.Th==(P.last?b.T1:b.T2)&&P.y[0]==0&&P.y[K]==P.Th)) return -1e9; for(int k=0;k<K;k++) if(!(P.y[k]<=P.y[k+1])) return -1e9;
 bad=Q.bad;
 V sg=P1(p.sg),l=P1(p.l),sq=vsqrt(1.-l*l),e0=1.-sq,ta=sq/l,a2=P1(b.a2),ea=b.a2>ta.a?vmax(P1(0.),vsqrt(1.+a2*a2)-l-sq*a2):P1(0.),T=P1(P.Th),M=P1(b.m2),zz=P1(b.z2),v=1.-T,w=1.-zz; if(p.l==1){sq=P1(0.);e0=P1(1.);ea=vsqrt(1.+a2*a2)-1.;}
 V Dp=P.last?P1(0.):(P1(b.T2)-b.T1)/(1.-P1(b.T1)), mu=P.last?P1(b.m1)*b.T1:P1(b.m1)*(1.-Dp);
 auto Z=[&](D y){return y<b.z2?zz*y-P1(y)*y/2.:zz*zz/2.;};
 auto R0=[&](D y){V c=P1(min(y,b.z2));return (1.-e0)*y+e0*(c+4.*(c+w*vlog(1.-c)));};
 auto IR=[&](D y){V c=P1(min(y,b.z2)),r=(1.-e0)*y*y/2.+e0*(c*c/2.+4.*(c*c/2.+w*(-((1.-c)*vlog(1.-c))-c)));if(y>b.z2)r=r+e0*(P1(y)-zz)*(zz+4.*(zz+w*vlog(w)));return r;};
 auto IZ=[&](D y){V c=P1(min(y,b.z2)),r=zz*c*c/2.-c*c*c/6.;if(y>b.z2)r=r+(P1(y)-zz)*zz*zz/2.;return r;};
 V c3=v*v*v/3.,c3z=P1(0.),zq=P1(0.),c2z=P1(0.),g=P1(0.); if(P.Th<b.z2){g=zz-T;c3z=(v*v*v-w*w*w)/3.;zq=g*g/2.*w+g*g*g/3.;c2z=(v*v-w*w)/2.;}
 V rf2=((1.-e0)*c3+e0*(c3z+4.*zq))/(v*v), zf=zq/v, rho1=(1.-e0)*v*v/2.+e0*(c2z+2.*g*g), GT=rho1/v+rf2; D best=1e9;
 for(int s=0;s<2;s++){ D zd=s?b.z2:b.z1; D k0d=p.k0[s],k1d=p.k1[s]; if(fabs(k0d-E0)<1e-9)k0d=E0-1e-12; if(fabs(k1d-E0)<1e-9)k1d=E0-1e-12;   // every kappa >= 0 is admissible
  V z=P1(zd),k0=P1(k0d),k1=P1(k1d),xi=P1(p.xi[s]); D thd=p.th[s]; if(!(p.xi[s]>=0&&p.k0[s]>=0&&p.k1[s]>=0)) return -1e9; if((P1(thd)+xi).b>V6.a-1e-12) thd-=2e-12; V th=P1(thd); if(!((th+xi).b<=V6.a)) return -1e9;   // every theta <= pi/6-xi is admissible
  auto La=[&](D y){return l*(P1(y)*y/2.-z*y)-M/2.*R0(y)-ea*Z(y);};
  auto IH=[&](D y){return l*(P1(y)*y*y/6.-z*y*y/2.)-M/2.*IR(y)-ea*IZ(y);};
  // the point ys is computed in double precision; any ys is admissible because of the choice of Ls
  D Tq=P.Th,ys=Tq,e0d=(e0.a+e0.b)/2,yl=min(Tq,zd+b.m2/2*(1-e0d)/p.l+1e-12); V LT=La(Tq),HT=IH(Tq); auto md=[](V x){return (x.a+x.b)/2;};
  if(yl<Tq){ D HTd=md(HT); auto gg=[&](D y){return HTd-md(IH(y))-md(La(y))*(Tq-y);}; if(gg(0)>=0)ys=0; else { D lo=0,hi=yl; for(int k=0;k<30;k++){D c=(lo+hi)/2;if(gg(c)<0)lo=c;else hi=c;} ys=hi; } }
  if(Tq-ys<1e-4) ys=Tq; if(!(0<=ys&&ys<=Tq)) return -1e9;
  D Ls=La(ys).b; if(ys<Tq) Ls=max(Ls,((HT-IH(ys))/(T-ys)).b);
  auto qf=[&](D y){ V x=P1(Ls); if(y<ys)x=vmax(La(y),x); return vmax(th+x/sg,-k1); };
  V q[K+1]; for(int k=0;k<=K;k++) q[k]=qf(P.y[k]);
  V I=P1(0.); for(int k=0;k<K;k++){ V A=P1(0.); for(int j=0;j<NW;j++)A=A+cellV(q[k],q[k+1],xi,Q.cl[j],Q.ch[j],Q.w[j],Q.S[k+1][j],Q.eS[k+1][j]); I=I+(P1(P.y[k+1])-P.y[k])*A/(D)NW; }
  V J=P1(0.); for(int j=0;j<NW;j++)J=J+cellV(-k0,-k0,xi,Q.cl[j],Q.ch[j],Q.w[j],Q.S[K][j],Q.eS[K][j]); J=J/(D)NW;
  V lossT=P1(0.); if(!P.last){ V L=l+M/2.*(1.+4.*zz)+ea*zz,qm=vmax(qf(b.T1),qf(Tq)); lossT=M*Dp*vmax(P1(0.),sg*qm-(sg*th+LT)+L*(P1(b.T2)-b.T1)); }
  V lin=l*v/2.*((1.+2.*T)/3.-z), al=vmax(P1(0.),M/2.*GT+ea*zf+sg*(k0+xi)-lin), LG=1.5*M*al*al/(l*v*v); if(P.last)LG=LG/T;
  V c0=sg*xi*b.a1/2.+sg*(z-V13)-sg*I-lossT-sg*v*J-LG, c1=sg*th+LT+lin-ea*zf+sg*k0, c2=-(rf2/2.);
  for(D mh:{mu.a,b.m2}){ D x=(c0+c1*mh+c2*mh*mh).a; if(!fin(x)) return -1e9; best=min(best,x); }
 }
 return bad?-1e9:best; }
// ---------- search for the parameters (nothing to be checked here) ----------
static thread_local mt19937_64 rg(7); static D U(){return uniform_real_distribution<D>(0,1)(rg);} static D N(){return normal_distribution<D>(0,1)(rg);}
static D search(const Box&b,const Pre&P,Par&p,int it,D req=1e-3){ p.sg=max(p.sg,.01*b.m2); D need=req*b.m2*b.m2,F=LB(b,P,p),M=b.m2,T=P.Th,Lm=max(0.,T*T/6-b.z1*T/2),ls=b.z2>1./3+1e-12?1:.93; if(F>need)return F; if(F<-1e3)F=-1e18;
 for(D sf:{.5,.6,.75,1.,1.3}) for(D x:{0.,min(.15,b.a1/6)}) for(D t0:{.5,.4,.3}) for(int kk=0;kk<3;kk++) for(D l:{1.,ls}){ if(l<1&&kk==0)continue; D u=min(t0,PI/6-x)-Lm/(sf*M),A=kk?(kk==1?E0:.15):0,B=kk==1?E0:0; Par s={sf*M,l,{u,u},{A,A},{B,B},{x,x}}; D f=LB(b,P,s); if(f>F)F=f,p=s; if(F>need)return F; if(ls==1.)break; }
 // if 1-T is small, the term with alpha^+ forces sigma*(kappa0+xi) <= about L0: start values with sigma*xi = 0.95*L0, kappa0 = 0
 D L0=(1-T)/2*((1+2*T)/3-b.z2); if(b.a1>0&&L0>0) for(D sf:{.03,.06,.12,.25,.5,1.}) for(D t0:{.5,.4,.3,.2}) for(D B:{0.,.03,E0}){ D x=min(.15,.95*L0/(sf*M)),u=min(t0,PI/6-x)-Lm/(sf*M); Par s={sf*M,1,{u,u},{0,0},{B,B},{x,x}}; D f=LB(b,P,s); if(f>F)F=f,p=s; if(F>need)return F; }
 if(F<-1e3) return F; D h=.1; for(int i=0;i<it;i++){ Par w=p; int k=rg()%7; bool all=k==6; if(all||k==0)w.sg=max(.01*M,w.sg*exp(2*h*N())); if((all||k==1)&&b.z2<=1./3+1e-12)w.l=min(1.,max(.05,w.l+h*N()));
  int s=rg()%3; for(int j=0;j<2;j++) if(s==2||s==j){ if(all||k==2)w.th[j]=min(PI/6-w.xi[j],w.th[j]+h*N()*(fabs(w.th[j])+.3)); if(all||k==3)w.k0[j]=max(0.,w.k0[j]+h*N()); if(all||k==4)w.k1[j]=max(0.,w.k1[j]+h*N()); if(all||k==5){w.xi[j]=max(0.,w.xi[j]+h*N());w.th[j]=min(w.th[j],PI/6-w.xi[j]);} }
  D f=LB(b,P,w); if(f>F){F=f;p=w;h=min(.3,h*1.5);if(F>need)return F;} else h=max(1e-4,h*.96); } return F; }
// ---------- covering ----------
static atomic<long> nb(0),nf(0),nr(0); static mutex mu; static D smallest=1e9; struct Rec{D r;Box b;Par p;}; static vector<Rec> recs;
static thread_local Par last; static thread_local bool lastok=false;      // parameters of the last start box that was accepted undivided
// optional log for the second program: one record (21 numbers) for every box that is not divided: number of its start box, depth, kind (0 accepted, 1 (E1), 2 (E2)), box, parameters
static FILE*LOGF=nullptr; static thread_local double curstart=-1; static void logrec(const Box&b,const Par&p,double kind){ if(!LOGF) return; double r[21]={curstart,(double)b.depth,kind,b.m1,b.m2,b.a1,b.a2,b.T1,b.T2,b.z1,b.z2,p.sg,p.l,p.th[0],p.th[1],p.k0[0],p.k0[1],p.k1[0],p.k1[1],p.xi[0],p.xi[1]}; lock_guard<mutex> g(mu); fwrite(r,8,21,LOGF); }
static thread_local long calls=0;                                          // calls of solve for the present start box
static void solve(Box b,Par p,int maxd){
 // emergency exit, it can only reject: the start box is reported as open, and the last line will be "NOT PROVED"
 if(++calls>20000){ if(calls==20001){ nf++; printf("open: given up after 20000 calls of solve for one start box, at m [%g,%g] a [%g,%g] T [%g,%g] z [%g,%g]\n",b.m1,b.m2,b.a1,b.a2,b.T1,b.T2,b.z1,b.z2); } return; }
 if(b.z1>=1./3+.05585||b.m1>=(6/PI)*(1-b.z1)*(1+1e-12)||sqrt(1+b.a1*b.a1)>=6*(1-b.z1)*(1+1e-12)) { logrec(b,p,1); return; }                  // impossible: (E1)
 if(b.m2<=1.000001e-3&&(b.a1>=15*sqrt(b.m2)||b.z2<=1./3-21.7*b.m2||b.z1>=1./3+3.3*b.m2||b.T1>=.5)) { logrec(b,p,2); return; }   // impossible: (E2)
 Pre P; pre(b,P); PreV Q; bool have=false;
 const Par p0={.5*b.m2,1,{.4,.4},{E0,E0},{E0,E0},{0,0}}; if(b.depth%5==4)p=p0;    // standard start values, also taken after a rejection
 for(D req:{1e-3,3e-3,1e-2}){ if(!(search(b,P,p,b.depth<6?60:200,req)>req*b.m2*b.m2)) break; if(!have){preV(b,P,Q);have=true;} D r=LBI(b,P,Q,p)/(1e-3*b.m2*b.m2);
  if(r>0){ logrec(b,p,0); nb++; if(b.depth==0){last=p;lastok=true;} { lock_guard<mutex> g(mu); smallest=min(smallest,r); if(r<1.002)recs.push_back({r,b,p}); } return; } nr++; p=p0; }
 if(b.depth>=maxd){ if(nf++<10)printf("open box: m [%g,%g] a [%g,%g] T [%g,%g] z [%g,%g]\n",b.m1,b.m2,b.a1,b.a2,b.T1,b.T2,b.z1,b.z2); return; }
 // T is never halved in a box with T2 = 1: there the base point is T1, and the bound gets worse if T1 -> 1
 D bg=-1e18; int bi=0,mn=min(min(b.n[0],b.n[1]),b.T2>=1?b.n[3]:min(b.n[2],b.n[3])); for(int i=0;i<4;i++){ if((i==2&&b.T2>=1)||b.n[i]>mn+3)continue; Box c=b; if(i==0)c.m1=c.m2=sqrt(b.m1*b.m2); if(i==1)c.a1=c.a2=(b.a1+b.a2)/2; if(i==2){if(b.T2>=1)c.T1=(1+b.T1)/2; else c.T1=c.T2=(b.T1+b.T2)/2;} if(i==3)c.z1=c.z2=(b.z1+b.z2)/2; Pre Q; pre(c,Q); D f=LB(c,Q,p); if(f>bg)bg=f,bi=i; }
 for(int h=0;h<2;h++){ Box c=b; c.depth++; c.n[bi]++;
  if(bi==0){D m=sqrt(b.m1*b.m2);(h?c.m1:c.m2)=m;} if(bi==1){D m=(b.a1+b.a2)/2;(h?c.a1:c.a2)=m;} if(bi==2){D m=(b.T1+b.T2)/2;(h?c.T1:c.T2)=m;} if(bi==3){D m=(b.z1+b.z2)/2;(h?c.z1:c.z2)=m;}
  solve(c,p,maxd); } }
int main(int c,char**v){ int nt=c>1?atoi(v[1]):6; D ma=c>2?atof(v[2]):1e-6,mb=c>3?atof(v[3]):1.6; init(); if(!initV()){puts("table not certified");return 1;}
 vector<Box> B; vector<D> ms={ma}; while(ms.back()<mb)ms.push_back(min(mb,ms.back()*1.04));
 for(size_t i=0;i+1<ms.size();i++){ D m=ms[i]; vector<D> as={0,.15,.3,.5,.75,1,1.3,1.7,2.2,3,4.9},Ts={0},zs={1./6,.2,.24,.28,.31,1./3,.355,1./3+.05585}; while(Ts.back()<.97)Ts.push_back(1-(1-Ts.back())*.92); Ts.push_back(1);
  if(m<1e-3){ for(D f=1.5;f*m<.08;f*=1.7)Ts.push_back(f*m); for(D f=1;f*sqrt(m)<.15;f*=2)as.push_back(f*sqrt(m)); for(D f=2;f*m<.02;f*=4){zs.push_back(1./3-f*m);zs.push_back(1./3+f*m);} sort(Ts.begin(),Ts.end()); sort(as.begin(),as.end()); sort(zs.begin(),zs.end()); }
  for(size_t j=0;j+1<as.size();j++)for(size_t k=0;k+1<Ts.size();k++)for(size_t q=0;q+1<zs.size();q++)B.push_back({m,ms[i+1],as[j],as[j+1],Ts[k],Ts[k+1],zs[q],zs[q+1],0,{0,0,0,0}}); }
 printf("%zu start boxes, m from %.17g to %.17g\n",B.size(),ma,mb); fflush(stdout);
 if(c>5){ string n=v[5]; FILE*f=fopen((n+"_starts.bin").c_str(),"wb"); LOGF=fopen((n+"_leaves.bin").c_str(),"wb"); if(!f||!LOGF){ puts("cannot write the log"); return 1; } for(auto&b:B) fwrite(&b.m1,8,8,f); fclose(f); }
 atomic<size_t> ix(0); vector<thread> th;
 vector<Par> sol(B.size()); vector<atomic<char>> done(B.size()); for(auto&x:done)x=0;                   // start values: parameters of neighbouring boxes
 for(int t=0;t<nt;t++)th.emplace_back([&,t]{ rg.seed(t+1); Par p={.5*ma,1,{.4,.4},{E0,E0},{E0,E0},{0,0}}; for(;;){ size_t i=ix++; if(i>=B.size())break; if(i%(B.size()/20+1)==0)fprintf(stderr,"start box %zu of %zu, boxes %ld, open %ld, rejections %ld\n",i,B.size(),nb.load(),nf.load(),nr.load()); const Box&b=B[i]; p.sg=.5*b.m2; Pre P; pre(b,P); D F=LB(b,P,p);
   size_t nz=1; while(nz<=i&&nz<64&&B[i-nz].z1!=b.z1)nz++; size_t nT=nz; while(nT<=i&&nT<8192&&!(B[i-nT].T1==b.T1&&B[i-nT].z1==b.z1))nT+=nz; size_t nm=nT; while(nm<=i&&nm<40000&&!(B[i-nm].a1==b.a1&&B[i-nm].T1==b.T1&&B[i-nm].z1==b.z1&&B[i-nm].m1<b.m1))nm+=nT;
   for(size_t o:{(size_t)1,nz,2*nz,nT,nm}) if(o<=i&&done[i-o].load(memory_order_acquire)){ Par c=sol[i-o]; c.sg*=b.m2/B[i-o].m2; D f=LB(b,P,c); if(f>F)F=f,p=c; }
   lastok=false; calls=0; curstart=(double)i; solve(b,p,40); if(lastok){ p=last; sol[i]=last; done[i].store(1,memory_order_release); } } });
 for(auto&t:th)t.join(); if(LOGF) fclose(LOGF); printf("boxes %ld, open boxes %ld, rejections by LBI after a successful search: %ld\n",nb.load(),nf.load(),nr.load());
 printf("smallest lower end of LBI: %.6f in units of 1e-3*m2^2\n%s\n",smallest,nf.load()?"NOT PROVED":"PROVED (interval arithmetic)");
 if(c>4&&v[4][0]!='-'){ sort(recs.begin(),recs.end(),[](const Rec&x,const Rec&y){return x.r<y.r;}); FILE*f=fopen(v[4],"w"); for(size_t i=0;i<recs.size()&&i<400;i++){ auto&R=recs[i]; auto&b=R.b; auto&p=R.p; fprintf(f,"%.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",R.r,b.m1,b.m2,b.a1,b.a2,b.T1,b.T2,b.z1,b.z2,p.sg,p.l); for(int s=0;s<2;s++)fprintf(f," %.17g %.17g %.17g %.17g",p.th[s],p.k0[s],p.k1[s],p.xi[s]); fprintf(f,"\n"); } fclose(f); } }
