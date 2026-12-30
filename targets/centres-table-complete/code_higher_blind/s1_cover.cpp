// Curated by Paata Ivanisvili
// S1 (d=3): covering for the finite statement of Section 6. Notation as in the report.
// Compile: g++ -O2 -o s1_cover s1_cover.cpp (needs iv.h) ; run: ./s1_cover rho1 rho2 eta1 eta2
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include "iv.h"
using namespace std; typedef double D; const D PI=M_PI, T1=.5+PI/12, VP=.5-PI/12, KA0=.0369, SG1=.832, G2=.6619;
static void gam(D s,D&gp,D&gm){ D r=sqrt(1+s*s),u=s/r,C=1/r,j1=(1-C*C*C)/3,j0=(u*C+asin(u))/2,a=1.5*(s*j1-u*u*u/3),b=(s*j0-u*u/2)/3; gp=a+b; gm=a-b; }
static D Gam(D z){ D p,q; gam(fabs(z),p,q); return z<0?p:-q; }
static D dGp(D s){ D r=sqrt(1+s*s),u=s/r,C=1/r; return .5*(1-C*C*C)+(u*C+asin(u))/6; }
const int NT=20000; static D TR[NT+1],TC[NT+1];
static void init(){ for(int i=0;i<=NT;i++){ D u=sin(PI/2*i/NT),c=cos(PI/2*i/NT); TR[i]=.5*(1-c*c*c)+(u*c+PI/2*i/NT)/6; TC[i]=.5*u*u*u+u*u/6; } }
// conjugate of Gamma_+ (convex): linear interpolation in r is an upper bound
static D conj(D r){ if(r<=0) return 0; if(r>=TR[NT]) return TC[NT]; int i=upper_bound(TR,TR+NT+1,r)-TR-1; return TC[i]+(TC[i+1]-TC[i])*(r-TR[i])/(TR[i+1]-TR[i]); }
static D psi(D s,D m,D g){ D gg=g>=0?g:2*g,best=0; const int N=12; D gp=0,gm=0,p=0,k=VP; if(s>=0) gam(s,gp,gm); else { D q; gam(-s,gp,q); p=dGp(-s); k=max(VP,p);} 
  for(int i=0;i<N;i++){ D z1=(D)(i+1)/N,r=k-((2./9)*(2-z1)+gg)/m,v=0; if(s>=0){ if(r>-KA0){ D rp=max(r,0.); v=rp*s-gm+max(conj(rp),max(0.,gm-rp*s)); } } else if(r>p) v=conj(r)+r*s+gp; best=max(best,(1-(D)i/N)*v);} return -m*(2./3)*best; }
struct Cell{D r1,r2,e1,e2,g1,g2;}; struct Mul{D m,xi,th,tau,C;};
struct Aux{D A,B,Tn,x1g,xp,I2;};
static Aux aux(const Cell&c,D tau){ Aux a; D q=sqrt(1+tau*c.e2*c.e2); a.B=c.e2*c.e2/(2*q); a.A=q-1-a.B*tau; a.x1g=2./3+c.g1; a.xp=max(2./3,2./3+c.g2); D lo=max(2./3,a.x1g); auto P=[&](D x){return x*x*x/3-a.x1g*x*x/2;}; a.I2=P(1)-P(lo); a.Tn=0;
  if(c.g1<0){ auto Q=[&](D x){return -x*x*x/3+(1+a.x1g)*x*x/2-a.x1g*x;}; a.Tn=6*(sqrt(1+c.e2*c.e2)-1)*(Q(2./3)-Q(a.x1g)); } return a; }
static D Bf(D x,D y2,D rho,D g,const Aux&a,D th){ D xg=2./3+g,xs=max(x,a.xp),Q=a.A+a.B*(2-3*y2),t=max(0.,x-a.x1g); return 1.5*((1-xg)*(1-xg)-(x-xg)*(x-xg))+1.5*Q*((1-a.x1g)*(1-a.x1g)-t*t)+1.5*(1-th)*rho*(2*log(1/xs)-(1-xs*xs)/2); }
// arrays O[sign][i] of the f-dependent part at one node y
static void node(const Cell&c,const Aux&a,D m,D xi,D th,D rho,D eta,D g,D y,int NX,int NF,vector<D>*O){ D F=PI*c.r2; D r1u=0,r1l=0,r2u=0,xt=0; D rb=T1-(xi+Bf(1,y*y,rho,g,a,th))/m; D xb=1;
  D um=min(1./3,2.5*m); int NH=um<1./3?NX/2:NX; for(int k=1;k<=NX;k++){ D ua; if(k<=NH){ D t=(D)k/NH; ua=um*t*t; } else ua=um+(1./3-um)*(D)(k-NH)/(NX-NH); if(k==NX) ua=1./3; D xa=1-ua; D ra=T1-(xi+Bf(xa,y*y,rho,g,a,th))/m,h=xb-xa,rm=T1-(xi+Bf(.5*(xa+xb),y*y,rho,g,a,th))/m; r1u+=h*(max(ra,0.)+max(rb,0.))/2; r1l+=h*max(rm,0.); r2u+=h*(conj(max(ra,0.))+conj(max(rb,0.)))/2; if(max(ra,rb)>=-KA0) xt+=h; xb=xa; rb=ra; }
  for(int sg=0;sg<2;sg++){ O[sg].resize(NF+1); for(int i=0;i<=NF;i++){ D f=F*i/NF,s=(sg?-1:1)*eta*y+f,G=Gam(s); O[sg][i]=m*(T1*s-(s>0?r1u:r1l)*s-r2u-xt*(VP*max(0.,s-SG1)+G)+G)+psi(s,m,g)-xi*f-3*a.B*a.I2*f*(2-3*y*y); } } }
static D constp(const Aux&a,D m,D th,D rho,D g,D&C2){ D xg=2./3+g,D2=0; if(g>=0) C2=2*(1-xg)-(1-xg*xg*xg)/3; else { C2=2./3-(1-8./27)/3; auto P=[&](D x){return -2/x-4*log(x)+x+x*x-x*x*x/3;}; D2=4*(P(2./3)-P(xg)); }
  return 1.5*g*rho-1.5*C2*(1+3*th)*rho*rho-1.5*D2*rho*rho-3*a.A*rho*a.I2-a.Tn*rho-m*g; }
static void weights(int NY,vector<D>&y,vector<D>&w,D&dy2){ y.resize(NY+1); w.assign(NY+1,0); dy2=0; for(int j=0;j<=NY;j++) y[j]=cos(PI/2*j/NY); y[NY]=0; for(int j=0;j<NY;j++){ D p0=PI/2*j/NY,p1=PI/2*(j+1)/NY,d=y[j]-y[j+1],I=sin(p1)-sin(p0); w[j]+=(I-y[j+1]*(p1-p0))/d/(PI/2); w[j+1]+=(y[j]*(p1-p0)-I)/d/(PI/2); dy2+=d*d*(p1-p0)/(PI/2);} }
// Q[j][k] = min over f_+ + f_- = k*F/NF (grid) of (O_n(f_+)+O_{-n}(f_-))/2 at the node y_j
struct Arr{vector<D> y,w; D dy2; vector<vector<D>> Q; int NY,NF;};
static void build(const Cell&c,const Aux&a,D m,D xi,D th,D rho,D eta,D g,int NY,int NX,int NF,Arr&R){ weights(NY,R.y,R.w,R.dy2); R.NY=NY; R.NF=NF; R.Q.assign(NY+1,vector<D>(2*NF+1,1e300)); vector<D> O[2];
  for(int j=0;j<=NY;j++){ node(c,a,m,xi,th,rho,eta,g,R.y[j],NX,NF,O); D*q=R.Q[j].data(); for(int i=0;i<=NF;i++){ D u=O[0][i]; for(int k=0;k<=NF;k++){ D v=.5*(u+O[1][k]); if(v<q[i+k]) q[i+k]=v; } } } }
static D value(const Arr&R,D K,D b,D C,D F,D*mean){ D val=K,me=0; for(int j=0;j<=R.NY;j++){ D best=1e300; int kb=0; for(int k=0;k<=2*R.NF;k++){ D h=.5*F*k/R.NF,v=R.Q[j][k]+h*(b*h+C); if(v<best){best=v;kb=k;} } val+=R.w[j]*best; me+=R.w[j]*.5*F*kb/R.NF; } if(mean)*mean=me; return val; }
// choose C at the centre (heuristic; not part of the proof)
static D choose(const Arr&R,D K,D b,D rho,D F,D scale,D&C){ D lo=-scale-2*b*F,hi=scale,best=-1e300; for(int it=0;it<30;it++){ D c=.5*(lo+hi),me,v=value(R,K-c*rho,b,c,F,&me); if(v>best){best=v;C=c;} if(me>rho) lo=c; else hi=c; } return best; }
static D ximin(const Cell&c,const Aux&a,D th){ D x=0; for(int k=0;k<8;k++){ D r=k&1?c.r2:c.r1,g=k&2?c.g2:c.g1,y=k&4?1:0; x=max(x,-Bf(2./3,y*y,r,g,a,th)); } return x*(1+1e-12)+1e-13; }
// ---------- interval version of the lower bound at a vertex (this is the proof; the double version above only chooses the multipliers) ----------
static const I T1I=I(.5)+PII/I(12.),VPI=I(.5)-PII/I(12.); static I TRI[NT+1],TCI[NT+1];
static void initI(){ for(int i=0;i<=NT;i++){ D ud=i==NT?1.:sin(PI/2*i/NT); I u(ud),c=sqrtI(I(1.)-sqr(u)),as=asinI(u); if(i==NT) as=PII/I(2.); TRI[i]=I(.5)*(I(1.)-c*c*c)+(u*c+as)/I(6.); TCI[i]=I(.5)*u*u*u+u*u/I(6.); TR[i]=.5*(TRI[i].a+TRI[i].b); TC[i]=TCI[i].b; } }
static void gamI(I s,I&gp,I&gm){ if(s.b<1e-9){ gp=I(0,1e-17); gm=I(-1e-17,1e-17); return; } I r=sqrtI(I(1.)+sqr(s)),u=s/r,C=inv(r),j1=(I(1.)-C*C*C)/I(3.),j0=(u*C+asinI(u))/I(2.),a=I(1.5)*(s*j1-u*u*u/I(3.)),b=(s*j0-u*u/I(2.))/I(3.); gp=a+b; gm=a-b; }
static I GamI(I z){ I p,q; if(z.a>=0){ gamI(z,p,q); return -q; } if(z.b<=0){ gamI(-z,p,q); return p; } return I(-1e-15,1e-15); }
static I dGpI(I s){ I r=sqrtI(I(1.)+sqr(s)),u=s/r,C=inv(r); return I(.5)*(I(1.)-C*C*C)+(u*C+asinI(u))/I(6.); }
static D conjU(D r){ if(r<=0) return 0; if(r>=TRI[NT].a) return TCI[NT].b; int i=upper_bound(TR,TR+NT+1,r)-TR-1; i=min(max(i,0),NT-1); I v=TCI[i]+(TCI[i+1]-TCI[i])*(I(r)-TRI[i])/(TRI[i+1]-TRI[i]); return up(min(v.b,TCI[i+1].b)+1e-11); }
// lower bound of psi_m(s): zeta in 12 steps; for kappa_s = varpi' the numbers r_i and Gamma_+^*(r_i) do not depend on s and are cached
static D psiL(I s,D m,D g){ const int N=12; static D cm=-1,cg=9,ru[N],cu[N]; I gg=g>=0?I(g):I(2*g); auto RI=[&](I k,int i){ I z1=I(i+1.)/I(N); return (k-((I(2.)/I(9.))*(I(2.)-z1)+gg)/I(m)).b; };
  if(m!=cm||g!=cg){ for(int i=0;i<N;i++){ ru[i]=RI(VPI,i); cu[i]=conjU(max(ru[i],0.)); } cm=m; cg=g; }
  D best=0; I gp(0.),gm(0.); if(s.b>=0){ I sp=maxI(s,I(0.)); gamI(sp,gp,gm); for(int i=0;i<N;i++) if(ru[i]>-KA0){ I t=I(max(ru[i],0.))*sp; D v=up((t-gm).b+max(cu[i],max(0.,(gm-t).b))); best=max(best,up((1-(D)i/N)*v)); } }
  else { I q; gamI(-s,gp,q); I p=dGpI(-s); bool same=p.b<=VPI.a; I k=maxI(VPI,p); for(int i=0;i<N;i++){ D r=same?ru[i]:RI(k,i); if(r>p.a){ D v=max(0.,(I(same?cu[i]:conjU(r))+I(r)*s+gp).b); best=max(best,up((1-(D)i/N)*v)); } } }
  return -(I(m)*I(2.)/I(3.)*I(best)).b; }
struct AuxI{I A,B,Tn,x1g,xp,I2;};
static AuxI auxI(const Cell&c,D tau){ AuxI a; I e2=sqr(I(c.e2)),q=sqrtI(I(1.)+I(tau)*e2),t=I(2.)/I(3.); a.B=e2/(I(2.)*q); a.A=q-I(1.)-a.B*I(tau); a.x1g=t+I(c.g1); a.xp=c.g2>0?t+I(c.g2):t; I lo=c.g1>0?a.x1g:t; auto P=[&](I x){return x*x*x/I(3.)-a.x1g*x*x/I(2.);}; a.I2=P(I(1.))-P(lo); a.Tn=I(0.);
  if(c.g1<0){ auto Q=[&](I x){return -(x*x*x)/I(3.)+(I(1.)+a.x1g)*x*x/I(2.)-a.x1g*x;}; a.Tn=I(6.)*(sqrtI(I(1.)+e2)-I(1.))*(Q(t)-Q(a.x1g)); } return a; }
static I BfI(I x,I y2,D rho,D g,const AuxI&a,D th){ I xg=I(2.)/I(3.)+I(g),xs=maxI(x,a.xp),Q=a.A+a.B*(I(2.)-I(3.)*y2),t=maxI(I(0.),x-a.x1g),o(1.); return I(1.5)*(sqr(o-xg)-sqr(x-xg))+I(1.5)*Q*(sqr(o-a.x1g)-sqr(t))+I(1.5)*(o-I(th))*I(rho)*(-(I(2.)*logI(xs))-(o-sqr(xs))/I(2.)); }
static bool nodeI(const Cell&c,const AuxI&a,D m,D xi,D th,D rho,D eta,D g,D y,int NX,int NF,D F,vector<D>*O){ I y2=sqr(I(y)); D r1u=0,r1l=0,r2u=0,xt=0,xb=1; auto R=[&](D x){return T1I-(I(xi)+BfI(I(x),y2,rho,g,a,th))/I(m);}; I rb=R(1.); if((I(xi)+BfI(I(2.)/I(3.),y2,rho,g,a,th)).a<0) return false;
  D um=min(1./3,2.5*m); int NH=um<1./3?NX/2:NX; for(int k=1;k<=NX;k++){ D ua; if(k<=NH){ D t=(D)k/NH; ua=um*t*t; } else ua=um+(1./3-um)*(D)(k-NH)/(NX-NH); if(k==NX) ua=1./3; D xa=k==NX?2./3-1e-15:1-ua,xm=.5*(xa+xb); I ra=R(xa),h=I(xb)-I(xa),rm=R(xm); 
    r1u=up(r1u+(h*(maxI(ra,I(0.))+maxI(rb,I(0.)))/I(2.)).b); r1l=dn(r1l+max(0.,(h*maxI(rm,I(0.))).a)); r2u=up(r2u+(h*(I(conjU(max(ra.b,0.)))+I(conjU(max(rb.b,0.))))/I(2.)).b); if(max(ra.b,rb.b)>=-KA0) xt=up(xt+h.b); xb=xa; rb=ra; }
  I M(m),BI=I(3.)*a.B*a.I2*(I(2.)-I(3.)*y2); for(int sg=0;sg<2;sg++){ O[sg].resize(NF+1); for(int i=0;i<=NF;i++){ I f(F*i/NF),s=I(sg?-eta:eta)*I(y)+f,G=GamI(s); D rs=s.b>0?up(r1u*s.b):up(r1l*s.b); I v=M*(T1I*s-I(rs)-I(r2u)-I(xt)*(VPI*maxI(I(0.),s-I(SG1))+G)+G)+I(psiL(s,m,g))-I(xi)*f-BI*f; O[sg][i]=v.a; } } return true; }
static I constpI(const AuxI&a,D m,D th,D rho,D g,I&C2){ I t=I(2.)/I(3.),xg=t+I(g),D2(0.),o(1.),r(rho); if(g>=0) C2=I(2.)*(o-xg)-(o-xg*xg*xg)/I(3.); else { C2=I(35.)/I(81.); auto P=[&](I x){return -(I(2.)/x)-I(4.)*logI(x)+x+x*x-x*x*x/I(3.);}; D2=I(4.)*(P(t)-P(xg)); }
  return I(1.5)*I(g)*r-I(1.5)*(C2*(o+I(3.)*I(th))+D2)*r*r-I(3.)*a.A*r*a.I2-a.Tn*r-I(m)*I(g); }
static D vertexI(const Cell&c,const Mul&B,D xi,D rr,D ee,D gg,int NY,int NX,int NF){ AuxI a=auxI(c,B.tau); if((I(1.)+a.A-a.B).a<=0) return -1; D F=up(up(c.r2*3.1415926535897936)),m=B.m; I C2,val=constpI(a,m,B.th,rr,gg,C2)-I(B.C)*I(rr),b=I(4.5)*I(B.th)*C2; vector<D> O[2],Q(2*NF+1); vector<D> y(NY+1),best(NY+1); for(int j=0;j<=NY;j++) y[j]=j==NY?0.:cos(PI/2*j/NY); y[0]=1;
  for(int j=0;j<=NY;j++){ if(!nodeI(c,a,m,xi,B.th,rr,ee,gg,y[j],NX,NF,F,O)) return -1; fill(Q.begin(),Q.end(),1e300); for(int i=0;i<=NF;i++){ D u=O[0][i]; for(int k=0;k<=NF;k++){ D v=.5*(u+O[1][k]); if(v<Q[i+k]) Q[i+k]=v; } } D bb=1e300; for(int k=0;k<=2*NF;k++){ D h0=.5*F*k/NF; I h(dn(h0),up(h0)); bb=min(bb,(I(dn(Q[k]))+h*(b*h+I(B.C))).a); } best[j]=bb; }
  I dy2(0.); for(int j=0;j<NY;j++){ I p0=acosI(I(y[j])),p1=acosI(I(y[j+1])),d=I(y[j])-I(y[j+1]),dp=p1-p0,S=sqrtI(I(1.)-sqr(I(y[j+1])))-sqrtI(I(1.)-sqr(I(y[j]))),hp=PII/I(2.),w0=(S-I(y[j+1])*dp)/d/hp; w0=I(max(0.,w0.a),w0.b); I w=dp/hp; val=val+w*I(best[j+1])+w0*(I(best[j])-I(best[j+1])); dy2=dy2+d*d*w; }
  I hf=I(F)/I(NF),de=I(c.e2)-I(c.e1),M(m),G(G2); val=val-G*M*de*de/I(16.)-(G*M+b)*hf*hf/I(8.)-(G*M*sqr(I(ee))+I(18.)*a.B*a.I2*I(F))*dy2/I(8.); return val.a; }
static bool check(const Cell&c,D&worst){ D r=.5*(c.r1+c.r2),e=.5*(c.e1+c.e2),g=.5*(c.g1+c.g2),F=PI*c.r2; D bestv=-1e300; Mul B; const D ML[]={.03,.1,.35,.7,1.1,1.5,1.9,2.4,3.2,4.5,7,11}; D tau=max(.35,1-1.6/max(c.e2*c.e2,1e-9)); if(tau>1) tau=1; Aux a=aux(c,tau); if(1+a.A-a.B<=1e-6) return false;
  auto tryit=[&](D m,D th,D xa){ D xi=ximin(c,a,th)+xa; Arr R; build(c,a,m,xi,th,r,e,g,8,20,24,R); D C2,K=constp(a,m,th,r,g,C2),C; D v=choose(R,K,4.5*th*C2,r,F,3*m+xi+12*a.B*a.I2+1,C); if(v>bestv){bestv=v;B.m=m;B.xi=xa;B.th=th;B.tau=tau;} };
  for(D q:ML) tryit(q*r,.15,.06*r); D m0=B.m; for(D q:{.8,.9,1.12,1.25}) tryit(q*m0,.15,.06*r); m0=B.m; for(D th:{.07,.25}) for(D xa:{0.,.2}) tryit(m0,th,xa*r);
  if(bestv<=0) { worst=bestv; return false; }
  D m=B.m,th=B.th,xi=ximin(c,a,th)+B.xi; int NY=40,NX=48,NF=72; Arr R; build(c,a,m,xi,th,r,e,g,NY,NX,NF,R); D C2,K=constp(a,m,th,r,g,C2); choose(R,K,4.5*th*C2,r,F,3*m+xi+12*a.B*a.I2+1,B.C); worst=1e300; D hf=F/NF;
  for(int v=0;v<8;v++){ D rr=v&1?c.r2:c.r1,ee=v&2?c.e2:c.e1,gg=v&4?c.g2:c.g1; Arr V; build(c,a,m,xi,th,rr,ee,gg,NY,NX,NF,V); D c2,val=constp(a,m,th,rr,gg,c2)-B.C*rr,A=4.5*th*c2; val=value(V,val,A,B.C,F,nullptr);
    D de=c.e2-c.e1; val-=G2*m*de*de/16+(G2*m+A)*hf*hf/8+(G2*m*ee*ee+18*a.B*a.I2*F)*V.dy2/8; if(val<=1e-9){ worst=min(worst,val); return false; } Mul Bm=B; Bm.m=m; val=vertexI(c,Bm,xi,rr,ee,gg,NY,NX,NF); worst=min(worst,val); if(val<=0) return false; }
  return true; }
// without arguments: reads lines 'rho eta gamma m xi_add theta tau' and prints the lower bound W at that point (used by s1_test.py)
static int evalmode(){ D rho,eta,g,m,xa,th,tau; while(scanf("%lf %lf %lf %lf %lf %lf %lf",&rho,&eta,&g,&m,&xa,&th,&tau)==7){ Cell c{rho,rho,eta,eta,g,g}; if(g<0) c.g2=g; Aux a=aux(c,tau); if(1+a.A-a.B<=1e-6){ printf("nan\n"); continue; } D xi=ximin(c,a,th)+xa,F=PI*rho; Arr R; build(c,a,m,xi,th,rho,eta,g,40,80,72,R); D C2,K=constp(a,m,th,rho,g,C2),C; D v=choose(R,K,4.5*th*C2,rho,F,3*m+xi+12*a.B*a.I2+1,C); printf("%.10g\n",v); } return 0; }
int main(int ac,char**av){ init(); initI(); if(ac<5) return evalmode(); D r1=atof(av[1]),r2=atof(av[2]),e1=atof(av[3]),e2=atof(av[4]); int part=ac>5?atoi(av[5]):0,parts=ac>6?atoi(av[6]):1; vector<Cell> S; long done=0,skip=0,split=0; int id=0; D gmin=-.073; 
  for(D r=r1;r<r2-1e-12;){ D rn=min(r2,r*1.15); D de=.35*sqrt(rn)+.02; for(D e=e1;e<e2-1e-12;){ D en=min(e2,e+de+.12*e); D dg=.25*rn+.02; for(D g=gmin;g<1./3-1e-12;){ D gn=g<0?min(0.,g+dg):min(1./3,g+dg+.2*g); if((id++)%parts==part) S.push_back({r,rn,e,en,g,gn}); g=gn; } e=en; } r=rn; }
  long init_n=S.size(); D minw=1e300; Cell mc{}; while(!S.empty()){ Cell c=S.back(); S.pop_back(); D wb=max(2*PI/6*c.r1,sqrt(1+c.e1*c.e1)/2); if(c.g2<wb/3-2./3-1e-12){skip++;continue;} D w; if(check(c,w)){ done++; D q=w/(1.5*c.r1*c.r1); if(q<minw){minw=q;mc=c;} continue; }
    split++; D wr=(c.r2-c.r1)/(.2*c.r2),we=(c.e2-c.e1)/(.5*sqrt(c.r2)+.12*c.e2),wg=(c.g2-c.g1)/(.3*c.r2+.1*max(c.g1,0.)); if(max(wr,max(we,wg))<.004){ printf("FAIL cell r[%.5f,%.5f] e[%.5f,%.5f] g[%.5f,%.5f] value %.3e\n",c.r1,c.r2,c.e1,c.e2,c.g1,c.g2,w); return 1; }
    Cell x=c,y=c; if(wr>=we&&wr>=wg){ x.r2=y.r1=.5*(c.r1+c.r2);} else if(we>=wg){ x.e2=y.e1=.5*(c.e1+c.e2);} else { x.g2=y.g1=.5*(c.g1+c.g2);} S.push_back(x); S.push_back(y); if((done+split)%4000==0){ fprintf(stderr,"done %ld split %ld stack %zu\n",done,split,S.size()); } }
  printf("DONE r[%g,%g] eta[%g,%g] part %d/%d: initial %ld, verified %ld, impossible %ld, split %ld, smallest lower bound/(1.5 rho^2) %.4g at r=%.4f e=%.4f g=%.4f\n",r1,r2,e1,e2,part,parts,init_n,done,skip,split,minw,mc.r1,mc.e1,mc.g1); }
