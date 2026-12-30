// Curated by Paata Ivanisvili
// Rigorous verification of the matrix inequality M(p) > 0 (p in the closed half-plane minus {0,x}) by interval arithmetic.
// Input: a certificate file (exact rational exponents with denominator 1000, coefficients with denominator 10^9).
// Method: Taylor polynomials of order Q in two variables with interval coefficients at the centre of a cell, Lagrange remainder from the
// Taylor coefficients of order Q+1 evaluated on the whole cell; then adaptive subdivision: affine part positive at the 4 corners with a margin.
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <string>
#include <algorithm>
#pragma STDC FENV_ACCESS ON
using namespace std;
static const double EPS=1.0/(1LL<<50);
struct I{double n,h;};                                  // the interval [-n,h]; rounding mode is always "upward"
static inline I iv(double lo,double hi){return {-lo,hi};}
static inline I pt(double x){return {-x,x};}
static inline I operator+(I a,I b){return {a.n+b.n,a.h+b.h};}
static inline I operator-(I a){return {a.h,a.n};}
static inline I operator-(I a,I b){return {a.n+b.h,a.h+b.n};}
static inline double mx(double a,double b){return a>b?a:b;}
static inline I operator*(I a,I b){
  double h=mx(mx(a.n*b.n,a.h*b.h),mx((-a.n)*b.h,a.h*(-b.n)));
  double n=mx(mx(a.n*b.h,a.h*b.n),mx((-a.n)*b.n,(-a.h)*b.h)); return {n,h};}
static inline I inv(I a){ if(!(a.n<0||a.h<0)){fprintf(stderr,"division by an interval containing 0\n");exit(2);} return {(-1.0)/a.h,1.0/(-a.n)}; }
static inline double lo(I a){return -a.n;} static inline double hi(I a){return a.h;}
static inline double mag(I a){return mx(fabs(a.n),fabs(a.h));}
static inline I hull(I a,I b){return {mx(a.n,b.n),mx(a.h,b.h)};}
static I iexp(I a){ volatile double x=-a.n,y=a.h; fesetround(FE_TONEAREST); volatile double l=exp(x),u=exp(y); fesetround(FE_UPWARD);
  double n=(-l)+l*EPS; if(n>0)n=0; return {n,u+u*EPS+5e-324}; }
static I ilog(I a){ volatile double x=-a.n,y=a.h; if(!(x>0)){fprintf(stderr,"log of a nonpositive number\n");exit(2);} fesetround(FE_TONEAREST); volatile double l=log(x),u=log(y); fesetround(FE_UPWARD);
  return {-l+fabs(l)*EPS+1e-300,u+fabs(u)*EPS+1e-300}; }
static const double PI_LO=3.141592653589793, PI_HI=3.1415926535897936;
static I icos1(double x){ volatile double t=x; fesetround(FE_TONEAREST); volatile double c=cos(t); fesetround(FE_UPWARD); return {-c+EPS,c+EPS}; }
static I isin1(double x){ volatile double t=x; fesetround(FE_TONEAREST); volatile double c=sin(t); fesetround(FE_UPWARD); return {-c+EPS,c+EPS}; }
// arguments in (-1.5,4.6)
static I icos(I a){ I r=hull(icos1(lo(a)),icos1(hi(a))); if(lo(a)<=0&&hi(a)>=0) r.h=1; if(lo(a)<=PI_HI&&hi(a)>=PI_LO) r.n=1; return r; }
static I isin(I a){ I r=hull(isin1(lo(a)),isin1(hi(a))); if(lo(a)<=PI_HI/2&&hi(a)>=PI_LO/2) r.h=1; return r; }
// ---------- jets
static const int QM=10, NCM=(QM+1)*(QM+2)/2;
static int NC,QQ; static int dg_[NCM],ex_[NCM],ey_[NCM]; static int idx(int i,int j){int d=i+j;return d*(d+1)/2+j;}
struct Tr{unsigned char a,b,c;}; static vector<Tr> MT[QM+1]; static int NCq[QM+1];
static void initjets(){ for(int d=0,k=0;d<=QM;d++)for(int j=0;j<=d;j++,k++){dg_[k]=d;ex_[k]=d-j;ey_[k]=j;}
  for(int q=0;q<=QM;q++){NCq[q]=(q+1)*(q+2)/2; for(int a=0;a<NCq[q];a++)for(int b=0;b<NCq[q];b++) if(dg_[a]+dg_[b]<=q) MT[q].push_back({(unsigned char)a,(unsigned char)b,(unsigned char)idx(ex_[a]+ex_[b],ey_[a]+ey_[b])});
    stable_sort(MT[q].begin(),MT[q].end(),[](Tr x,Tr y){return dg_[x.c]<dg_[y.c];});} }
static void setq(int q){QQ=q;NC=NCq[q];}
struct J{I c[NCM];};
static J jc(I a){J r;for(int k=0;k<NC;k++)r.c[k]={0,0};r.c[0]=a;return r;}
static J operator+(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]=a.c[k]+b.c[k];return r;}
static J operator-(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]=a.c[k]-b.c[k];return r;}
static J operator*(I s,const J&a){J r;for(int k=0;k<NC;k++)r.c[k]=s*a.c[k];return r;}
static J operator*(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]={0,0};for(const Tr&t:MT[QQ])r.c[t.c]=r.c[t.c]+a.c[t.a]*b.c[t.b];return r;}
static void axpy(J&r,I s,const J&a){for(int k=0;k<NC;k++)r.c[k]=r.c[k]+s*a.c[k];}
static J addc(const J&a,I s){J r=a;r.c[0]=r.c[0]+s;return r;}
static I ii(long a){return pt((double)a);}
static I rat(long a,long b){return pt((double)a)*inv(pt((double)b));}
static J jexp(const J&x){J e;for(int k=0;k<NC;k++)e.c[k]={0,0};e.c[0]=iexp(x.c[0]); int d=1; J s; // graded recursion
  for(d=1;d<=QQ;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(const Tr&t:MT[QQ]) if(dg_[t.c]==d&&dg_[t.a]>=1) acc[t.c]=acc[t.c]+(pt(dg_[t.a])*x.c[t.a])*e.c[t.b]; I dd=inv(pt(d)); for(int k=0;k<NC;k++) if(dg_[k]==d) e.c[k]=acc[k]*dd; } return e;}
static J jinv(const J&x){J z;for(int k=0;k<NC;k++)z.c[k]={0,0};I x0=inv(x.c[0]);z.c[0]=x0; for(int d=1;d<=QQ;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(const Tr&t:MT[QQ]) if(dg_[t.c]==d&&dg_[t.a]>=1) acc[t.c]=acc[t.c]+x.c[t.a]*z.c[t.b]; for(int k=0;k<NC;k++) if(dg_[k]==d) z.c[k]=-(acc[k]*x0);} return z;}
static J jlog(const J&x){J y;for(int k=0;k<NC;k++)y.c[k]={0,0};y.c[0]=ilog(x.c[0]);I x0=inv(x.c[0]); for(int d=1;d<=QQ;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(const Tr&t:MT[QQ]) if(dg_[t.c]==d&&dg_[t.a]>=1&&dg_[t.b]>=1) acc[t.c]=acc[t.c]+(pt(dg_[t.a])*y.c[t.a])*x.c[t.b]; I dd=inv(pt(d)); for(int k=0;k<NC;k++) if(dg_[k]==d) y.c[k]=(x.c[k]-acc[k]*dd)*x0;} return y;}
// ---------- certificate
struct Term{char ty;int c;long l,j,g;int k;I co;long long num;};       // exponents times 1000
static const long D=1000; static long S_,SP_,E_,M_,I0_,J0_,ET_,E1_,E2_; static vector<Term> T;
static I ex(long a){return rat(a,D);}
static bool load(const char*fn){ FILE*f=fopen(fn,"r"); if(!f)return false; char b[256]; if(!fgets(b,256,f))return false; int n;
  if(fscanf(f,"%ld %ld %ld %ld %ld %ld %ld %ld %ld %d",&S_,&SP_,&E_,&M_,&I0_,&J0_,&ET_,&E1_,&E2_,&n)!=10)return false;
  for(int i=0;i<n;i++){Term t;long long co;if(fscanf(f," %c %d %ld %ld %ld %d %lld",&t.ty,&t.c,&t.l,&t.j,&t.g,&t.k,&co)!=7)return false; t.num=co; t.co=pt((double)co)*inv(pt(1e9)); if(fabs((double)co)>9e15)return false; T.push_back(t);} fclose(f);return true;}
// ---------- one cell
enum Reg{RX,R0,RI,RM};
struct Cell{Reg r;double u0,hu,v0,hv;bool end;double T;};   // end: small variable z in [0,exp(-T)]
struct Acc{map<long,J> m[4][4],h;};
static void put(Acc&A,int i,int j,long e2,const J&x,I s){ if(i>j)swap(i,j); auto it=A.m[i][j].find(e2); if(it==A.m[i][j].end())it=A.m[i][j].emplace(e2,jc({0,0})).first; axpy(it->second,s,x);} // e2 = 2*1000*exponent
static bool build(const Cell&C,bool box,J out[4][4],J&hout){
  const long s=S_,N=SP_+D; I s1=ex(s+D), n0=ex(D)-ex(SP_-S_)*pt(0.5), NN=ex(N);
  I u=box?iv(-((-C.u0)+C.hu),C.u0+C.hu):pt(C.u0), v=box?iv(-((-C.v0)+C.hv),C.v0+C.hv):pt(C.v0);
  if(C.end) u=pt(0);
  // variables
  J U=jc(u),V=jc(v); if(QQ>=1){ if(!C.end)U.c[1]=pt(1); V.c[2]=pt(1);} J one=jc(pt(1));
  J z=one,lz=jc(pt(0)); I zi=pt(1);
  if(C.r!=RM){ if(C.end){ z=jc(iv(0,hi(iexp(pt(-C.T))))); } else { lz=U; z=jexp(U);} }
  J cs=one,sn=one; if(C.r!=RM){ I c=icos(v),q=isin(v); I a[4]={c,-q,-c,q},b[4]={q,c,-q,-c}; I f=pt(1); cs=jc(pt(0));sn=jc(pt(0)); for(int k=0;k<=QQ;k++){ if(k>0)f=f*inv(pt(k)); cs.c[idx(0,k)]=a[k%4]*f; sn.c[idx(0,k)]=b[k%4]*f; } }
  // log-factors, derivatives of the logarithms, factor w
  J Ll,Lj,Lg,D1l,D1j,D1g,D2l,D2j,D2g,W,W1,W2,C1[2],C2[2]; long ep[2]; int del; bool hl,hj; // C[0]=p , C[1]=P=p-x
  J zero=jc(pt(0)); J chi,X1,X2,K; long ec,egc,ek; J pr1,pr2,irho,iRc,iqc,chm,iRt,iqt,Ljt,Lgt; bool tiny=false; long er; // unit vector P/rho, 1/rho
  I half=pt(0.5),two=pt(2);
  if(C.r==RX){ J q=cs+z; J R2=addc((two*(z*cs))+z*z,pt(1)); J q1=addc(R2,pt(1)); J iR=jinv(R2),iq=jinv(q1); hl=false;hj=true; Ll=zero;D1l=D2l=zero; Lj=half*jlog(R2); Lg=half*jlog(half*q1);
    J a=z*q; D1j=a*iR; D1g=a*iq; iRc=q*iR; iqc=q*iq;
    if(!C.end&&hi(u)<-14){ tiny=true; double zm=hi(iexp(pt(hi(u)))); J zt=jc(pt(0)); double fz=zm; for(int k=0;k<=QQ;k++){ if(k>0)fz=fz/k; zt.c[idx(k,0)]=iv(0,fz); } J qt=cs+zt; J Rt=addc((two*(zt*cs))+zt*zt,pt(1)); J q1t=addc(Rt,pt(1)); iRt=qt*jinv(Rt); iqt=qt*jinv(q1t); Ljt=half*jlog(Rt); Lgt=half*jlog(half*q1t); } J b=pt(-1)*sn; D2j=b*iR; D2g=b*iq; W=(two*cs)+z; W1=z; W2=pt(-2)*sn; del=-1; C1[1]=one;C2[1]=zero;ep[1]=D; C1[0]=q;C2[0]=pt(-1)*sn;ep[0]=0;
    J t=addc(z*z,pt(1)); J lt=jlog(t); J rt=jexp(half*lt), irt=jexp(pt(-0.5)*lt), i3=jexp(pt(-1.5)*lt); chi=irt; ec=0; X1=pt(-1)*i3; X2=zero; egc=D; K=(n0*(irt*jinv(addc(rt,pt(1)))))-i3; ek=D; chm=pt(-1)*(irt*jinv(addc(rt,pt(1)))); }
  else if(C.r==R0){ J r2=addc((z*z)-(two*(z*cs)),pt(1)); J q1=addc(z*z,pt(1)); J ir=jinv(r2),iq=jinv(q1); hl=true;hj=false; Lj=zero;D1j=D2j=zero; Ll=half*jlog(r2); Lg=half*jlog(half*q1);
    D1l=(z*(z-cs))*ir; D1g=(z*z)*iq; D2l=sn*ir; D2g=zero; W=addc(z*z,pt(-1)); W1=two*(z*z); W2=zero; del=-1; C1[0]=one;C2[0]=zero;ep[0]=D; C1[1]=z-cs;C2[1]=sn;ep[1]=0;
    irho=jexp(pt(-1)*Ll); er=0; pr1=C1[1]*irho; pr2=C2[1]*irho; J t=addc(r2,pt(1)); J lt=jlog(t); J irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt); chi=irt;ec=0; X1=pt(-1)*(i3*C1[1]); X2=pt(-1)*(i3*C2[1]); egc=0;
    J rho=jexp(Ll); J rt=jexp(half*lt); K=rho*((n0*(irt*jinv(addc(rt,pt(1)))))-i3); ek=0; }
  else if(C.r==RI){ J z2=z*z; J r2=addc(z2-(two*(z*cs)),pt(1)); J q1=addc(z2,pt(1)); J ir=jinv(r2),iq=jinv(q1); hl=true;hj=false; Lj=zero;D1j=D2j=zero; Ll=half*jlog(r2); Lg=half*jlog(half*q1);
    D1l=pt(-1)*((z2-(z*cs))*ir); D1g=pt(-1)*(z2*iq); D2l=sn*ir; D2g=zero; W=addc(pt(-1)*z2,pt(1)); W1=two*z2; W2=zero; del=1; C1[0]=one;C2[0]=zero;ep[0]=-D; C1[1]=addc(pt(-1)*(z*cs),pt(1)); C2[1]=z*sn; ep[1]=-D;
    irho=jexp(pt(-1)*Ll); er=D; pr1=C1[1]*irho; pr2=C2[1]*irho; J t=r2+z2; J lt=jlog(t); J irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt); chi=irt;ec=D; X1=pt(-1)*(i3*C1[1]); X2=pt(-1)*(i3*C2[1]); egc=2*D;
    // K = d_rho chi + n0 (1-chi)/rho = z [ n0 (1-z irt) irho - z rho i3 ],  rho = rhohat/z
    J rh=jexp(Ll); K=(n0*(addc(pt(-1)*(z*irt),pt(1))*irho))-(z*(rh*i3)); ek=D; }
  else { J a=U,b=V; J am=addc(a,pt(-1)); J b2=b*b; J r2=am*am+b2,R2=a*a+b2,q1=addc(R2,pt(1)); J ir=jinv(r2),iR=jinv(R2),iq=jinv(q1); hl=hj=true; Ll=half*jlog(r2);Lj=half*jlog(R2);Lg=half*jlog(half*q1);
    D1l=am*ir;D1j=a*iR;D1g=a*iq;D2l=b*ir;D2j=b*iR;D2g=b*iq;W=addc(R2,pt(-1));W1=two*a;W2=two*b;del=0;C1[0]=a;C2[0]=b;ep[0]=0;C1[1]=am;C2[1]=b;ep[1]=0; irho=jexp(pt(-1)*Ll);er=0;pr1=am*irho;pr2=b*irho;
    J t=addc(r2,pt(1)); J lt=jlog(t); J irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt); chi=irt;ec=0; X1=pt(-1)*(i3*am); X2=pt(-1)*(i3*b); egc=0; J rho=jexp(Ll),rt=jexp(half*lt); K=rho*((n0*(irt*jinv(addc(rt,pt(1)))))-i3); ek=0; }
  long sg[4]; // 2*exponent of the scales
  if(C.r==RX){sg[0]=-(s+D);sg[1]=-I0_;sg[2]=-s-3*D+ET_;sg[3]=-s-D-E1_;} else if(C.r==R0){long jd=s+D-E_-M_,cz=-2*jd-2*D+J0_; sg[0]=sg[1]=-J0_;sg[2]=-J0_-2*D;sg[3]=cz;} else if(C.r==RI){sg[0]=sg[1]=M_;sg[2]=M_+2*D;sg[3]=N+E2_;} else sg[0]=sg[1]=sg[2]=sg[3]=0;
  Acc A; bool bad=false; string cur="base";
  auto P=[&](int i,int j,long e,const J&x,I c){ long e2=2*e-sg[i]-sg[j]; if(C.r==RM)e2=0; if(e2<0){bad=true; if(getenv("DBG"))fprintf(stderr,"reg %d entry %d%d e2 %ld term %s\n",(int)C.r,i,j,e2,cur.c_str()); return;} put(A,i,j,e2,x,c); };
  // entry (1,?) contributions in region X are re-expressed through D = d_rho W - (n0/rho) W
  auto Q=[&](int i,int j,long e,const J&x,I c){ if(i>j)swap(i,j); P(i,j,e,x,c); if(C.r==RX&&i==0){ if(j==0){P(0,2,e-D,x,c*n0);P(2,2,e-2*D,x,c*n0*n0);} else if(j==2){P(2,2,e-D,x,c*n0*two);} else P(2,j,e-D,x,c*n0);} };
  struct Fn{long a;J F,F1,F2,G2;bool g2;}; const long zz=C.r==RM?0:D;   // f_2 = z^{a+del}( z F2 + G2 )
  auto fn=[&](long l,long j,long g,int k)->Fn{ Fn r; J L=jc(pt(0)); if(hl&&l)axpy(L,ex(l),Ll); if(hj&&j)axpy(L,ex(j),Lj); if(g)axpy(L,ex(g),Lg); J F0=jexp(L); J d1=jc(pt(0)),d2=jc(pt(0)); if(hl&&l){axpy(d1,ex(l),D1l);axpy(d2,ex(l),D2l);} if(hj&&j){axpy(d1,ex(j),D1j);axpy(d2,ex(j),D2j);} if(g){axpy(d1,ex(g),D1g);axpy(d2,ex(g),D2g);}
    if(C.r==RX){r.a=l+k*D; d1.c[0]=d1.c[0]+ex(r.a);} else if(C.r==R0){r.a=j; d1.c[0]=d1.c[0]+ex(r.a);} else if(C.r==RI){r.a=-(l+j+g+2*k*D); d1.c[0]=d1.c[0]-ex(r.a);} else r.a=0;
    J Fk=F0,Fk1=F0; for(int q=0;q<k;q++){Fk1=Fk;Fk=Fk*W;} r.F=Fk; r.F1=d1*Fk; r.F2=d2*Fk; r.g2=false; if(k>0){ r.F1=r.F1+pt(k)*(Fk1*W1); if(C.r==RM) r.F2=r.F2+pt(k)*(Fk1*W2); else if(C.r==RX){r.G2=pt(k)*(Fk1*W2);r.g2=true;} } return r; };
  long dl=del*D;
  auto lin=[&](const Fn&f,I c){ // + c * ( grad f . grad U ) * cc : entries of "cc grad f.grad U"
    Q(0,3,f.a+dl,f.F1,c*half); Q(1,3,f.a+dl+zz,f.F2,c*half); Q(3,3,f.a+dl+egc,f.F1*X1,c); if(C.r!=RX)Q(3,3,f.a+dl+zz+egc,f.F2*X2,c); };
  auto tilde=[&](long j,long g)->J{ // (F-1)/rho, F=R^j((1+R^2)/2)^{g/2} in region X
    J L=jc(pt(0)); axpy(L,ex(j),Lj); axpy(L,ex(g),Lg); J F=jexp(L); if(C.end){ J d=jc(pt(0)); axpy(d,ex(j),iRc); axpy(d,ex(g),iqc); return d*F; }
    if(tiny){ // (F-1)/rho is the mean of d_rho F over [0,rho]; its Taylor coefficients in (tau,theta) are means of those of d_rho F
      J L2=jc(pt(0)); axpy(L2,ex(j),Ljt); axpy(L2,ex(g),Lgt); J F2=jexp(L2); J d=jc(pt(0)); axpy(d,ex(j),iRt); axpy(d,ex(g),iqt); return d*F2; }
    return addc(F,pt(-1))*jexp(pt(-1)*lz); };
  __int128 lead=0;
  // base square
  { Fn b=fn(-s-D,0,0,0); if(C.r==RX){ P(0,0,-s-D,one,s1); P(0,3,-s-D+ek,K,s1); P(3,3,-s-D+2*ek,K*K,s1);} 
    else { J w[4]={pr1,pr2,irho,K}; long we[4]={0,0,er,ek}; I wc[4]={pt(1),pt(1),-n0,pt(1)}; for(int i=0;i<4;i++)for(int j=i;j<4;j++) P(i,j,b.a+we[i]+we[j],b.F*(w[i]*w[j]),s1*wc[i]*wc[j]); }
    if(C.r==RX){ Fn b2=fn(-s-D,E_,0,0); J g=(s1*tilde(E_,0))-(ex(E_)*(iRc*b2.F)); Q(0,3,-s-D,g,n0*half); Q(3,3,-s-D+egc,g*X1,n0); Q(1,3,-s,sn*tilde(E_-2*D,0),n0*half*ex(E_)); }
    else { lin(b,n0); Fn b2=fn(-s-D,E_,0,0); lin(b2,-n0);} }
  map<long,J> hm;
  for(const Term&t:T){ if(getenv("DBG")){char b[99];snprintf(b,99,"%c %d %ld %ld %ld %d",t.ty,t.c,t.l,t.j,t.g,t.k);cur=b;}
    if(t.ty=='H'){ Fn f=fn(t.l,t.j,t.g,0); I c=t.co; Q(0,0,f.a,f.F,c);Q(1,1,f.a,f.F,c); {long e2=2*f.a-2*sg[1]; if(C.r==RM)e2=0; if(e2<0)bad=true; auto it=hm.find(e2); if(it==hm.end())it=hm.emplace(e2,jc({0,0})).first; axpy(it->second,c,f.F);} 
      Q(0,2,f.a+dl,f.F1,c*half);Q(1,2,f.a+dl+zz,f.F2,c*half); J Fx1=f.F*X1; Q(0,3,f.a+egc,Fx1,c); J xF1=chi*f.F1,xF2=chi*f.F2; if(C.r!=RX)Q(0,3,f.a+dl+ec,xF1,c*half);Q(1,3,f.a+dl+zz+ec,xF2,c*half); J gg=f.F1*X1,xx=X1*X1; if(C.r!=RX){Q(1,3,f.a+egc,f.F*X2,c); J g3=f.F2*X2; if(C.r!=RM)g3=z*g3; gg=gg+g3; xx=xx+X2*X2;}
      Q(2,3,f.a+dl+egc,gg,c*half); Q(3,3,f.a+2*egc,f.F*xx,c); long j0=E_-s-D-t.l-t.j-t.g; Fn h0=fn(t.l,j0,t.g,0);
      if(C.r!=RX){ Q(3,3,f.a+dl+egc+ec,chi*gg,c); lin(h0,-c); }
      else { // chi H_rho - (H_0)_rho = (chi-1) H_rho + (H-H_0)_rho ; both are of lower order at x
        J y=chm*f.F1; Q(0,3,f.a+dl+2*D,y,c*half); Q(3,3,f.a+dl+2*D+egc,y*X1,c);
        J w=ex(t.l)*(tilde(t.j,t.g)-tilde(j0,t.g)); J d=jc(pt(0)); axpy(d,ex(t.j),iRc); axpy(d,ex(t.g),iqc); w=w+d*f.F; d=jc(pt(0)); axpy(d,ex(j0),iRc); axpy(d,ex(t.g),iqc); w=w-d*h0.F; Q(0,3,f.a,w,c*half); Q(3,3,f.a+egc,w*X1,c); Q(1,3,h0.a+dl+zz,h0.F2,-(c*half)); } }
    else { Fn f=fn(t.l,t.j,t.g,t.k); int cc=t.c==1?1:0; I c=t.co; const J&c1=C1[cc]; const J&c2=C2[cc]; bool p1=(cc==1&&C.r==RX)||(cc==0&&(C.r==R0||C.r==RI)); // coordinate vector = z^ep (1,0)
      J f2=C.r==RM?f.F2:z*f.F2; if(f.g2)f2=f2+f.G2; J dv; long de; if(p1) dv=f.F1; else dv=c1*f.F1+c2*f2; if(ep[cc]+dl==0||C.r==RM){ de=f.a; axpy(dv,NN,f.F);} else { de=f.a-D; axpy(dv,NN,z*f.F);} // here ep+dl=-1
      int row=t.ty=='A'?2:3; if(t.ty=='C') Q(3,3,de,dv,c); else { if(p1) Q(0,row,f.a+ep[cc],f.F,c); else {Q(0,row,f.a+ep[cc],c1*f.F,c); if(C.r==RX&&t.ty=='B'&&t.l==-s-D&&t.k==0){lead+=t.num; Q(1,3,-s,c2*tilde(t.j,t.g),c);} else Q(1,row,f.a+ep[cc],c2*f.F,c);} if(t.ty=='A')Q(2,2,de,dv,c); else Q(2,3,de,dv,c);} }
  }
  if(C.r==RX&&lead*4*D*D!=(__int128)(2*D-(SP_-S_))*E_*1000000000LL){fprintf(stderr,"leading terms at x do not cancel\n");return false;}
  if(bad){fprintf(stderr,"negative exponent: scales do not fit\n");return false;}
  auto zpow=[&](long e2)->J{ if(e2==0||C.r==RM)return one; if(C.end){ I t=rat(e2,2*D)*pt(-C.T); return jc(iv(0,hi(iexp(t)))); } return jexp(rat(e2,2*D)*lz); };
  map<long,J> zp; auto zp_=[&](long e2)->const J&{auto it=zp.find(e2); if(it==zp.end())it=zp.emplace(e2,zpow(e2)).first; return it->second;};
  if(getenv("DBG3")) for(int i=0;i<4;i++)for(int j=i;j<4;j++){ fprintf(stderr,"entry %d%d exponents:",i,j); int c=0; for(auto&kv:A.m[i][j]) if(c++<7) fprintf(stderr," %.4f(%.2g)",kv.first/2000.0,mag(kv.second.c[0])); fprintf(stderr,"\n"); }
  for(int i=0;i<4;i++)for(int j=i;j<4;j++){ J r=jc(pt(0)); for(auto&kv:A.m[i][j]) r=r+(kv.first==0?kv.second:zp_(kv.first)*kv.second); out[i][j]=r; }
  hout=jc(pt(0)); for(auto&kv:hm) hout=hout+(kv.first==0?kv.second:zp_(kv.first)*kv.second);
  return true; }
// ---------- positivity on a cell
static bool chol4(const I a[4][4]){ I L[4][4]; for(int j=0;j<4;j++){ I d=a[j][j]; for(int k=0;k<j;k++) d=d-L[j][k]*L[j][k]; if(!(lo(d)>0))return false; // LDL^T-like: use square roots
    volatile double x=lo(d),y=hi(d); fesetround(FE_TONEAREST); volatile double r1=sqrt(x),r2=sqrt(y); fesetround(FE_UPWARD); I r={-r1+r1*EPS,r2+r2*EPS}; I ri=inv(r); L[j][j]=r; for(int i=j+1;i<4;i++){ I t=a[j][i]; for(int k=0;k<j;k++) t=t-L[i][k]*L[j][k]; L[i][j]=t*ri; } } return true; }
struct Poly{J m[4][4],h;double rem[4][4],remh;int q;};
static long nsub=0,maxdepth=0;
static bool sub(const Poly&P,double u,double hu,double v,double hv,int dep){ nsub++; if(dep>maxdepth)maxdepth=dep; if(dep>26){ if(getenv("DBG2")){ double r=0; for(int i=0;i<4;i++){double x=0;for(int j=0;j<4;j++)x+=P.rem[min(i,j)][max(i,j)]; r=mx(r,x);} fprintf(stderr,"stuck at offset %.6f %.6f remainder norm %.3g remh %.3g\n",u,v,r,P.remh);} return false;}
  // Taylor shift: values and first derivatives at (u,v); bound of the rest
  int q=P.q; I pu[QM+1],pv[QM+1]; pu[0]=pv[0]=pt(1); for(int k=1;k<=q;k++){pu[k]=pu[k-1]*pt(u);pv[k]=pv[k-1]*pt(v);} double hup[QM+1],hvp[QM+1];hup[0]=hvp[0]=1;for(int k=1;k<=q;k++){hup[k]=hup[k-1]*hu;hvp[k]=hvp[k-1]*hv;}
  static double bin[QM+1][QM+1]; static bool ib=false; if(!ib){ib=true;for(int n=0;n<=QM;n++){bin[n][0]=1;for(int k=1;k<=n;k++)bin[n][k]=(k<=n-1?bin[n-1][k]:0)+bin[n-1][k-1];}}
  I A0[4][4],A1[4][4],A2[4][4]; double B[4][4]; I h0,h1,h2;double hb;
  auto shift=[&](const J&c,double rem,I&a0,I&a1,I&a2,double&b){ a0=a1=a2=pt(0); b=rem; int n=NCq[q]; for(int i=0;i<=q;i++)for(int j=0;i+j<=q;j++){ I t=pt(0); for(int k=idx(i,j);k<n;k++){ int x=ex_[k],y=ey_[k]; if(x<i||y<j)continue; t=t+c.c[k]*(pt(bin[x][i]*bin[y][j])*(pu[x-i]*pv[y-j])); } if(i+j==0)a0=t; else if(i==1&&j==0)a1=t; else if(i==0&&j==1)a2=t; else b+=mag(t)*(hup[i]*hvp[j]); } };
  for(int i=0;i<4;i++)for(int j=i;j<4;j++) shift(P.m[i][j],P.rem[i][j],A0[i][j],A1[i][j],A2[i][j],B[i][j]); shift(P.h,P.remh,h0,h1,h2,hb);
  double beta=0; for(int i=0;i<4;i++){double r=0;for(int j=0;j<4;j++)r+=B[min(i,j)][max(i,j)]; beta=mx(beta,r);} bool ok=true; I Hh=iv(-hb,hb)+iv(-hu,hu)*h1+iv(-hv,hv)*h2+h0; if(!(lo(Hh)>0))ok=false;
  double mid; { double g1=0,g2=0; for(int i=0;i<4;i++)for(int j=i;j<4;j++){g1=mx(g1,mag(A1[i][j]));g2=mx(g2,mag(A2[i][j]));} mid=(g1*hu>=g2*hv)?1:0; }
  if(ok) for(int c=0;c<4&&ok;c++){ I a[4][4]; double x=(c&1)?hu:-hu,y=(c&2)?hv:-hv; for(int i=0;i<4;i++)for(int j=i;j<4;j++){ a[i][j]=A0[i][j]+pt(x)*A1[i][j]+pt(y)*A2[i][j]; if(i==j)a[i][j]=a[i][j]-pt(beta);} ok=chol4(a); }
  if(ok)return true; // subdivide; halves are exact in binary
  // direction: by the size of the second order part if it dominates
  double b1=0,b2=0; { I t0,t1,t2; double x; for(int i=0;i<4;i++)for(int j=i;j<4;j++){ b1+=mag(P.m[i][j].c[idx(2,0)])*hu*hu+mag(P.m[i][j].c[idx(1,1)])*hu*hv*0.5; b2+=mag(P.m[i][j].c[idx(0,2)])*hv*hv+mag(P.m[i][j].c[idx(1,1)])*hu*hv*0.5; } }
  bool su=(b1>=b2); if(hu==0)su=false; if(hv==0)su=true; (void)mid;
  if(su) return sub(P,u-hu/2,hu/2,v,hv,dep+1)&&sub(P,u+hu/2,hu/2,v,hv,dep+1); return sub(P,u,hu,v-hv/2,hv/2,dep+1)&&sub(P,u,hu,v+hv/2,hv/2,dep+1); }
static long ncell=0; static double THR=2e-6; static int MAXSPLIT=7;
static bool cell(const Cell&C,int q,int lev=0){ Poly P; P.q=q; setq(q+1); static J bm[4][4],bh; ncell++; double nr=0; { if(!build(C,true,bm,bh))return false;
  auto rem=[&](const J&c){ double r=0; for(int k=NCq[q];k<NCq[q+1];k++){ double t=mag(c.c[k]); for(int i=0;i<ex_[k];i++)t=t*C.hu; for(int i=0;i<ey_[k];i++)t=t*C.hv; r=r+t;} return r; };
  for(int i=0;i<4;i++)for(int j=i;j<4;j++)P.rem[i][j]=rem(bm[i][j]); P.remh=rem(bh); for(int i=0;i<4;i++){double r=0;for(int j=0;j<4;j++)r+=P.rem[min(i,j)][max(i,j)]; nr=mx(nr,r);} }
  bool ok=false; if(nr<=THR||lev>=MAXSPLIT){ setq(q); if(!build(C,false,P.m,P.h))return false; ok=sub(P,0,C.end?0:C.hu,0,C.hv,0); if(ok||lev>=MAXSPLIT||nr<1e-3*THR)return ok; }
  if(C.end){ Cell A=C; A.hv=C.hv/2; A.v0=C.v0-A.hv; Cell B=A; B.v0=C.v0+A.hv; return cell(A,q,lev+1)&&cell(B,q,lev+1); }
  for(int k=0;k<4;k++){ Cell A=C; A.hu=C.hu/2; A.hv=C.hv/2; A.u0=(k&1)?C.u0+A.hu:C.u0-A.hu; A.v0=(k&2)?C.v0+A.hv:C.v0-A.hv; if(!cell(A,q,lev+1))return false; } return true; }
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(argc<2||!load(argv[1])){printf("cannot read the certificate\n");return 2;} string mode=argc>2?argv[2]:"all"; int q=argc>3?atoi(argv[3]):8;
  if(mode=="eval"){ // print the scaled matrix at points: region u v
    int r;double u,v; setq(1); while(scanf("%d %lf %lf",&r,&u,&v)==3){ Cell C={(Reg)r,u,0,v,0,false,0}; J o[4][4],h; if(!build(C,false,o,h))return 3; for(int i=0;i<4;i++)for(int j=i;j<4;j++)printf("%.12g ",0.5*(lo(o[i][j].c[0])+hi(o[i][j].c[0]))); printf("%.12g %.3g\n",0.5*(lo(h.c[0])+hi(h.c[0])),hi(o[0][0].c[0])-lo(o[0][0].c[0])); } return 0; }
  double du=argc>4?atof(argv[4]):0.125, dv=argc>5?atof(argv[5]):0.0625, TX=argc>6?atof(argv[6]):60; int part=argc>7?atoi(argv[7]):0, parts=argc>8?atoi(argv[8]):1; long cnt=0,done=0,fail=0; const char*nm[4]={"x-end","0-end","infinity","middle"};
  for(int r=0;r<4;r++){ if(mode!="all"&&mode!=string(1,(char)('0'+r)))continue; long d0=done,s0=nsub,f0=fail; if(r<3){ double top=-1.0; // z <= exp(-1): rho, |p| <= 0.36787 ; |p| >= 2.71829
      for(double u=top-du;;u-=2*du){ bool end=(u-du<-TX); for(double v=dv;v-dv<3.1416;v+=2*dv){ if((cnt++)%parts!=part)continue; Cell C={(Reg)r,end?0:u,end?0:du,v,dv,end,-(u+du)}; done++; if(!cell(C,q)){fail++; if(fail<20)printf("FAIL region %s z=exp(%.4f) theta %.4f end %d\n",nm[r],u,v,(int)end);} } if(end)break; } }
    else { double h=dv; for(double a=-2.75+h;a-h<2.75;a+=2*h)for(double b=h;b-h<2.75;b+=2*h){ double amin=mx(0,fabs(a)-h),amax=fabs(a)+h,bmin=mx(0,b-h),bmax=b+h; double x1=mx(0,fabs(a-1)-h),x2=fabs(a-1)+h; if(amax*amax+bmax*bmax<=0.3678*0.3678||x2*x2+bmax*bmax<=0.3678*0.3678||(-amin)*amin+(-bmin)*bmin<=-2.7183*2.7183)continue; if((cnt++)%parts!=part)continue; Cell C={RM,a,h,b,h,false,0}; done++; if(!cell(C,q)){fail++; if(fail<20)printf("FAIL region middle a %.4f b %.4f\n",a,b);} } }
    printf("region %-9s cells %ld subcells %ld failures %ld\n",nm[r],done-d0,nsub-s0,fail-f0); fflush(stdout); }
  printf("%s : cells %ld (with splits %ld), subcells %ld, depth %ld, failures %ld\n",fail?"NOT VERIFIED":"VERIFIED",done,ncell,nsub,maxdepth,fail); return fail?1:0; }
