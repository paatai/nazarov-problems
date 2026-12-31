// Curated by Paata Ivanisvili
//
// Certificate for part (6) of the result
//     |s(K) - c(dK)| < w(K)/3   for every convex body K in R^3   (w = mean width),
// see notes_F.md, Result 1l.  It shows that the lower bound H0 of part (5) is positive for
//     1e-6 <= m <= 1.6,  0 <= a <= 4.9,  0 <= T <= 1,  1/6 <= z <= 1/3 + max e.
// The domain is covered by boxes [m1,m2] x [a1,a2] x (T1,T2] x [z1,z2].  In every box the program finds numbers
// sigma, lambda (the same at both ends of [z1,z2]) and theta, k0, k1, xi (for each end) such that the
// lower bound, with all quantities replaced by their worst values in the box, is larger than 1e-3*m2^2.
// How a number was found plays no role; only the function LB has to be checked.
// Compile:  g++ -O2 -pthread cert_N121_d3_sb.cpp -o cert_sb
// Run:      ./cert_sb [number of threads]      (about 5 minutes with 6 threads)
// Expected last lines:  "failures 0"  and  "PROVED".
// Arithmetic: double precision, no directed rounding.  For m >= 1e-5 the rounding error of LB is below 4e-15 and the required
// margin is at least 1e-13.  For m <= 1e-5 only boxes with T < 2z matter (T > z is excluded by hand, see part (6) of the
// notes); there the error is proportional to m and far below 1e-3*m2^2.  The program cert_N121_d3_sb_iv.cpp evaluates
// every accepted box again in interval arithmetic and needs no such argument.
// NOTE (29 December 2026, 22:13 PT): for q > pi/6, where the supremum is infinite, Ep returns 1e9 and the box is not rejected.  So this
// program alone is not a proof.  Use cert_N121_d3_sb_iv.cpp, where this is corrected.
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <random>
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
// ---------- search for the parameters (nothing to be checked here) ----------
static thread_local mt19937_64 rg(7); static D U(){return uniform_real_distribution<D>(0,1)(rg);} static D N(){return normal_distribution<D>(0,1)(rg);}
static D search(const Box&b,const Pre&P,Par&p,int it){ D need=1e-3*b.m2*b.m2,F=LB(b,P,p),M=b.m2,T=P.Th,Lm=max(0.,T*T/6-b.z1*T/2),ls=b.z2>1./3+1e-12?1:.93; if(F>need)return F; if(F<-1e3)F=-1e18;
 for(D sf:{.5,.6,.75,1.,1.3}) for(D x:{0.,min(.15,b.a1/6)}) for(D t0:{.5,.4,.3}) for(int kk=0;kk<3;kk++) for(D l:{1.,ls}){ if(l<1&&kk==0)continue; D u=min(t0,PI/6-x)-Lm/(sf*M),A=kk?(kk==1?E0:.15):0,B=kk==1?E0:0; Par s={sf*M,l,{u,u},{A,A},{B,B},{x,x}}; D f=LB(b,P,s); if(f>F)F=f,p=s; if(F>need)return F; if(ls==1.)break; }
 if(F<-1e3) return F; D h=.1; for(int i=0;i<it;i++){ Par w=p; int k=rg()%7; bool all=k==6; if(all||k==0)w.sg*=exp(2*h*N()); if((all||k==1)&&b.z2<=1./3+1e-12)w.l=min(1.,max(.05,w.l+h*N()));
  int s=rg()%3; for(int j=0;j<2;j++) if(s==2||s==j){ if(all||k==2)w.th[j]=min(PI/6-w.xi[j],w.th[j]+h*N()*(fabs(w.th[j])+.3)); if(all||k==3)w.k0[j]=max(0.,w.k0[j]+h*N()); if(all||k==4)w.k1[j]=max(0.,w.k1[j]+h*N()); if(all||k==5){w.xi[j]=max(0.,w.xi[j]+h*N());w.th[j]=min(w.th[j],PI/6-w.xi[j]);} }
  D f=LB(b,P,w); if(f>F){F=f;p=w;h=min(.3,h*1.5);if(F>need)return F;} else h=max(1e-4,h*.96); } return F; }
// ---------- covering ----------
static atomic<long> nb(0),nf(0);
static void solve(Box b,Par p,int maxd){
 if(b.z1>=1./3+.05585||b.m1>=(6/PI)*(1-b.z1)||sqrt(1+b.a1*b.a1)>=6*(1-b.z1)) return;                  // impossible by (4)
 Pre P; pre(b,P); if(search(b,P,p,b.depth<6?60:200)>1e-3*b.m2*b.m2){nb++;return;}
 if(b.depth>=maxd){ if(nf++<10)printf("open box: m [%g,%g] a [%g,%g] T [%g,%g] z [%g,%g]\n",b.m1,b.m2,b.a1,b.a2,b.T1,b.T2,b.z1,b.z2); return; }
 D bg=-1e18; int bi=0,mn=min(min(b.n[0],b.n[1]),min(b.n[2],b.n[3])); for(int i=0;i<4;i++){ if(b.n[i]>mn+3)continue; Box c=b; if(i==0)c.m1=c.m2=sqrt(b.m1*b.m2); if(i==1)c.a1=c.a2=(b.a1+b.a2)/2; if(i==2){if(b.T2>=1)c.T1=(1+b.T1)/2; else c.T1=c.T2=(b.T1+b.T2)/2;} if(i==3)c.z1=c.z2=(b.z1+b.z2)/2; Pre Q; pre(c,Q); D f=LB(c,Q,p); if(f>bg)bg=f,bi=i; }
 for(int h=0;h<2;h++){ Box c=b; c.depth++; c.n[bi]++;
  if(bi==0){D m=sqrt(b.m1*b.m2);(h?c.m1:c.m2)=m;} if(bi==1){D m=(b.a1+b.a2)/2;(h?c.a1:c.a2)=m;} if(bi==2){D m=(b.T1+b.T2)/2;(h?c.T1:c.T2)=m;} if(bi==3){D m=(b.z1+b.z2)/2;(h?c.z1:c.z2)=m;}
  solve(c,p,maxd); } }
int main(int c,char**v){ int nt=c>1?atoi(v[1]):6; D ma=c>2?atof(v[2]):1e-6,mb=c>3?atof(v[3]):1.6; init();
 vector<Box> B; vector<D> ms={ma}; while(ms.back()<mb*(1-1e-12))ms.push_back(min(mb,ms.back()*1.04));
 for(size_t i=0;i+1<ms.size();i++){ D m=ms[i]; vector<D> as={0,.15,.3,.5,.75,1,1.3,1.7,2.2,3,4.9},Ts={0},zs={1./6,.2,.24,.28,.31,1./3,.355,1./3+.05585}; while(Ts.back()<.97)Ts.push_back(1-(1-Ts.back())*.92); Ts.push_back(1);
  if(m<1e-3){ for(D f=1.5;f*m<.08;f*=1.7)Ts.push_back(f*m); for(D f=1;f*sqrt(m)<.15;f*=2)as.push_back(f*sqrt(m)); for(D f=2;f*m<.02;f*=4){zs.push_back(1./3-f*m);zs.push_back(1./3+f*m);} sort(Ts.begin(),Ts.end()); sort(as.begin(),as.end()); sort(zs.begin(),zs.end()); }
  for(size_t j=0;j+1<as.size();j++)for(size_t k=0;k+1<Ts.size();k++)for(size_t q=0;q+1<zs.size();q++)B.push_back({m,ms[i+1],as[j],as[j+1],Ts[k],Ts[k+1],zs[q],zs[q+1],0,{0,0,0,0}}); }
 printf("%zu start boxes, m from %g to %g\n",B.size(),ma,mb); fflush(stdout); atomic<size_t> ix(0); vector<thread> th;
 for(int t=0;t<nt;t++)th.emplace_back([&,t]{ rg.seed(t+1); Par p={.5*ma,1,{.4,.4},{E0,E0},{E0,E0},{0,0}}; for(;;){ size_t i=ix++; if(i>=B.size())break; p.sg=.5*B[i].m2; solve(B[i],p,40); } });
 for(auto&t:th)t.join(); printf("boxes %ld, failures %ld\n%s\n",nb.load(),nf.load(),nf.load()?"NOT PROVED":"PROVED"); }
