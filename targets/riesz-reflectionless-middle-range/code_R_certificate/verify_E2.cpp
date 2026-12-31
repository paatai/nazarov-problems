// Curated by Paata Ivanisvili
// Rigorous verification of an integrated ("flux") certificate for one weight, with or without one mode in w = t^2/r^2, and all s in an interval:
//   (i) H > 0, (ii) G = alpha-a.A^{-1}a > 0 at every point of the closed half-plane minus {0,x}, (iii) E(s) = int t^a lam dp > 0,
//   lam = gamma-b.A^{-1}b-(beta-a.A^{-1}b)^2/G,  A = H Id+(s+1)rho^{-s-1}P^P^^T  (notation of the text).
// The half-plane is divided exactly into rho <= 1/2, |p| <= 1/2, xi = rho+|p| >= 2 and the rest. All functions are represented on a cell by Taylor models
// (polynomial in the two plane variables and in s, interval coefficients, plus a remainder bound); lam is computed by arithmetic of Taylor models and
// integrated over the cell. Every function carries an explicit power z^{e(s)} of the small variable, so the infinite ends are treated with exact exponents.
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <string>
#include <algorithm>
#include <immintrin.h>
#pragma STDC FENV_ACCESS ON
using namespace std;
static const double EPS=1.0/(1LL<<50);
struct alignas(16) I{double n,h;};                      // the interval [-n,h]; the rounding mode is always "upward"
static inline I iv(double lo,double hi){return {-lo,hi};}
static inline I pt(double x){return {-x,x};}
static inline I operator+(I a,I b){return {a.n+b.n,a.h+b.h};}
static inline I operator-(I a){return {a.h,a.n};}
static inline I operator-(I a,I b){return {a.n+b.h,a.h+b.n};}
static inline double mx(double a,double b){return a>b?a:b;}
static inline __m128d vmul(__m128d a,__m128d b){ const __m128d sg=_mm_set1_pd(-0.0); __m128d bs=_mm_shuffle_pd(b,b,1),an=_mm_unpacklo_pd(a,a),ah=_mm_unpackhi_pd(a,a);
  __m128d p1=_mm_mul_pd(an,bs),p2=_mm_mul_pd(ah,b),p3=_mm_mul_pd(_mm_xor_pd(an,sg),b),p4=_mm_mul_pd(_mm_xor_pd(ah,sg),bs); return _mm_max_pd(_mm_max_pd(p1,p2),_mm_max_pd(p3,p4)); }
static inline I operator*(I a,I b){ I r; _mm_store_pd(&r.n,vmul(_mm_load_pd(&a.n),_mm_load_pd(&b.n))); return r; }
static inline void mac(I&r,const I&a,const I&b){ _mm_store_pd(&r.n,_mm_add_pd(_mm_load_pd(&r.n),vmul(_mm_load_pd(&a.n),_mm_load_pd(&b.n)))); }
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
static I rat(long a,long b){return pt((double)a)*inv(pt((double)b));}
static inline bool isz(I a){return a.n==0&&a.h==0;}
// ---------- jets in (x,y,sigma): monomials x^i y^j sigma^k, i+j <= QQ, k <= KK (quotient of the polynomial ring by an ideal)
static const int QM=10,KM=2,NXY=(QM+1)*(QM+2)/2,NCM=NXY*(KM+1);
static inline int idx(int i,int j){int d=i+j;return d*(d+1)/2+j;}
struct Tr{unsigned char a,b,c;};
struct Tab{int nb,nc;vector<int> dg,ex,ey,ek;vector<Tr> mt;vector<int> beg;};
static Tab TB[QM+1][KM+1]; static const Tab*TT; static int NB,NC,QQ,KK;
static void setqk(int q,int k){TT=&TB[q][k];NB=TT->nb;NC=TT->nc;QQ=q;KK=k;}
static void initjets(){ for(int q=0;q<=QM;q++)for(int k=0;k<=KM;k++){ Tab&t=TB[q][k]; t.nb=(q+1)*(q+2)/2; t.nc=t.nb*(k+1); for(int c=0;c<=k;c++)for(int d=0;d<=q;d++)for(int j=0;j<=d;j++){t.dg.push_back(d+c);t.ex.push_back(d-j);t.ey.push_back(j);t.ek.push_back(c);}
    for(int a=0;a<t.nc;a++)for(int b=0;b<t.nc;b++){int i=t.ex[a]+t.ex[b],j=t.ey[a]+t.ey[b],c=t.ek[a]+t.ek[b]; if(i+j<=q&&c<=k)t.mt.push_back({(unsigned char)a,(unsigned char)b,(unsigned char)(c*t.nb+idx(i,j))});}
    stable_sort(t.mt.begin(),t.mt.end(),[&](Tr x,Tr y){return t.dg[x.c]<t.dg[y.c];}); t.beg.assign(q+k+2,0); for(int d=0;d<=q+k+1;d++){int p=0;while(p<(int)t.mt.size()&&t.dg[t.mt[p].c]<d)p++;t.beg[d]=p;} } }
struct J{I c[NCM]; J(){} J(const J&o){memcpy((void*)c,(const void*)o.c,NC*sizeof(I));} J&operator=(const J&o){if(this!=&o)memcpy((void*)c,(const void*)o.c,NC*sizeof(I));return *this;}};
static J jc(I a){J r;for(int k=0;k<NC;k++)r.c[k]={0,0};r.c[0]=a;return r;}
static J operator+(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]=a.c[k]+b.c[k];return r;}
static J operator-(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]=a.c[k]-b.c[k];return r;}
static J operator*(I s,const J&a){J r;for(int k=0;k<NC;k++)r.c[k]=s*a.c[k];return r;}
static J operator*(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]={0,0};for(const Tr&t:TT->mt)mac(r.c[t.c],a.c[t.a],b.c[t.b]);return r;}
static void add(J&r,const J&a){for(int k=0;k<NC;k++)r.c[k]=r.c[k]+a.c[k];}
static J addc(const J&a,I s){J r=a;r.c[0]=r.c[0]+s;return r;}
struct C3{I c[3];};                                     // polynomial in sigma, terms sigma^k with k > KK are dropped
static C3 cc(I a){return {{a,pt(0),pt(0)}};}
static C3 operator+(const C3&a,const C3&b){return {{a.c[0]+b.c[0],a.c[1]+b.c[1],a.c[2]+b.c[2]}};}
static C3 operator-(const C3&a){return {{-a.c[0],-a.c[1],-a.c[2]}};}
static C3 operator-(const C3&a,const C3&b){return a+(-b);}
static C3 operator*(const C3&a,const C3&b){return {{a.c[0]*b.c[0],a.c[0]*b.c[1]+a.c[1]*b.c[0],a.c[0]*b.c[2]+a.c[1]*b.c[1]+a.c[2]*b.c[0]}};}
static void axpy(J&r,const C3&s,const J&a){ for(int p=0;p<=KK;p++){ if(isz(s.c[p]))continue; I w=s.c[p]; for(int k=0;k+p<=KK;k++){ I*x=r.c+(k+p)*NB; const I*y=a.c+k*NB; for(int i=0;i<NB;i++)mac(x[i],w,y[i]); } } }
static J operator*(const C3&s,const J&a){J r=jc(pt(0));axpy(r,s,a);return r;}
static J addC(const J&a,const C3&s){J r=a;for(int k=0;k<=KK;k++)r.c[k*NB]=r.c[k*NB]+s.c[k];return r;}
static J jexp(const J&x){J e=jc(iexp(x.c[0])),xd; for(int k=0;k<NC;k++)xd.c[k]=pt(TT->dg[k])*x.c[k]; const Tr*m=TT->mt.data(); for(int d=1;d<=QQ+KK;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(int p=TT->beg[d];p<TT->beg[d+1];p++)if(m[p].a)mac(acc[m[p].c],xd.c[m[p].a],e.c[m[p].b]); I dd=inv(pt(d)); for(int k=0;k<NC;k++)if(TT->dg[k]==d)e.c[k]=acc[k]*dd; } return e;}
static J jinv(const J&x){I x0=inv(x.c[0]);J z=jc(x0); const Tr*m=TT->mt.data(); for(int d=1;d<=QQ+KK;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(int p=TT->beg[d];p<TT->beg[d+1];p++)if(m[p].a)mac(acc[m[p].c],x.c[m[p].a],z.c[m[p].b]); for(int k=0;k<NC;k++)if(TT->dg[k]==d)z.c[k]=-(acc[k]*x0); } return z;}
static J jlog(const J&x){J y=jc(ilog(x.c[0]));I x0=inv(x.c[0]); const Tr*m=TT->mt.data(); for(int d=1;d<=QQ+KK;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(int p=TT->beg[d];p<TT->beg[d+1];p++)if(m[p].a&&m[p].b)mac(acc[m[p].c],pt(TT->dg[m[p].a])*y.c[m[p].a],x.c[m[p].b]); I dd=inv(pt(d)); for(int k=0;k<NC;k++)if(TT->dg[k]==d)y.c[k]=(x.c[k]-acc[k]*dd)*x0; } return y;}
// change of the order: a has order q1, the current order is QQ <= q1
static J cut(const J&a,int q1){ J r; int n1=(q1+1)*(q1+2)/2; for(int k=0;k<=KK;k++)for(int i=0;i<NB;i++)r.c[k*NB+i]=a.c[k*n1+i]; return r; }
static J dx(const J&a){ J r; int n1=(QQ+2)*(QQ+3)/2; for(int k=0;k<=KK;k++)for(int d=0;d<=QQ;d++)for(int j=0;j<=d;j++)r.c[k*NB+idx(d-j,j)]=pt(d-j+1)*a.c[k*n1+idx(d-j+1,j)]; return r; }
static J dy(const J&a){ J r; int n1=(QQ+2)*(QQ+3)/2; for(int k=0;k<=KK;k++)for(int d=0;d<=QQ;d++)for(int j=0;j<=d;j++)r.c[k*NB+idx(d-j,j)]=pt(j+1)*a.c[k*n1+idx(d-j,j+1)]; return r; }
// ---------- certificate. Exponents (a+b(s-sref))/DU. File: line 1 comment; line 2: 10^5 sref, 10^5 s', 10^5 e; line 3: 10^6 sm, 10^6 hm, number of terms;
// then "type centre l j g k c0 c1" (exponents times 10^5): the summand (c0+c1 (s-sm)/hm) 10^-9 w^{-(s-sref)} rho^l|p|^jG^{g/2}(|p|^2-1)^k, w = rho|p|/G, G = (1+|p|^2)/2,
// type H (k = 0), A (F_a), B (F_b); centre 1: times P = p-x, centre 0: times p.
static const long DU=100000; struct Ex{long a,b;}; static bool operator<(Ex x,Ex y){return x.a<y.a||(x.a==y.a&&x.b<y.b);} static bool operator==(Ex x,Ex y){return x.a==y.a&&x.b==y.b;}
static Ex operator+(Ex x,Ex y){return {x.a+y.a,x.b+y.b};} static Ex operator-(Ex x,Ex y){return {x.a-y.a,x.b-y.b};} static Ex operator*(long k,Ex x){return {k*x.a,k*x.b};} static Ex operator-(Ex x){return {-x.a,-x.b};}
static const Ex E0={0,0},E1={DU,0},SL={0,DU}; static long SREF,SM,HM; static Ex S_,SP_,E_;
struct Term{char ty;int c;Ex l,j,g;int k;long long c0,c1;Ex D;}; static vector<Term> T;       // l,j,g: exponents after multiplication by w^{s-sref}
struct Sub{int j,d,t;}; struct Grp{Ex l;int k;vector<Sub> s;bool byD;}; struct Fam{vector<int> t;vector<Grp> g;vector<Ex> js,ds;}; static Fam FA[6]; static bool MODE=false; // 0:A1 1:A0 2:B1 3:B0 4:F1 5:F0 (field F of the mode 1); type G: multiplier g = b^2 ghat, the terms give ghat
static I SV,DS,DSF; static double SA,SB;
static C3 exv(Ex e){ C3 r=cc(rat(e.a,DU)); if(e.b){I b=rat(e.b,DU);r.c[0]=r.c[0]+b*DS;r.c[1]=b;} return r; }
static bool posex(Ex e){ if(e.a==0&&e.b==0)return true; return lo(pt((double)e.a)+pt((double)e.b)*DSF)>0; }
static C3 coef(long long c0,long long c1){ I n=inv(pt(1e9)),h=pt(1e6)*inv(pt((double)HM)); C3 r=cc(pt((double)c0)*n); if(c1){I b=pt((double)c1)*n*h; r.c[0]=r.c[0]+b*(SV-rat(SM,1000000)); r.c[1]=b;} return r; }
static bool load(const char*fn){ FILE*f=fopen(fn,"r"); if(!f)return false; char b[1024]; if(!fgets(b,1024,f))return false; int n; if(fscanf(f,"%ld %ld %ld %ld %ld %d",&SREF,&SP_.a,&E_.a,&SM,&HM,&n)!=6)return false; SP_.b=E_.b=0; S_={SREF,DU};
  for(int i=0;i<n;i++){Term t;t.l.b=t.j.b=t.g.b=0; if(fscanf(f," %c %d %ld %ld %ld %d %lld %lld",&t.ty,&t.c,&t.l.a,&t.j.a,&t.g.a,&t.k,&t.c0,&t.c1)!=8)return false; if(llabs(t.c0)>4000000000000000LL||llabs(t.c1)>4000000000000000LL)return false; t.D=-(t.l+t.j+t.g+(long)(2*t.k)*E1); T.push_back(t);} fclose(f);
  { I a=rat(SM-HM,1000000)-pt(1e-9),c=rat(SM+HM,1000000)+pt(1e-9); SA=lo(a);SB=hi(c); DSF=iv(SA,SB)-rat(SREF,DU); }
  for(size_t i=0;i<T.size();i++){ const Term&t=T[i]; if(t.ty=='F'||t.ty=='G')MODE=true; if(t.ty!='H'&&t.ty!='G')FA[(t.ty=='A'?0:t.ty=='B'?2:4)+(t.c==1?0:1)].t.push_back(i); }
  for(Fam&F:FA){ auto fi=[](vector<Ex>&v,Ex e)->int{for(size_t i=0;i<v.size();i++)if(v[i]==e)return i;v.push_back(e);return v.size()-1;};
    for(int i:F.t){ const Term&t=T[i]; Grp*g=0; for(Grp&h:F.g)if(h.l==t.l&&h.k==t.k)g=&h; if(!g){F.g.push_back({t.l,t.k,{},false});g=&F.g.back();} g->s.push_back({fi(F.js,t.j),fi(F.ds,t.D),i}); }
    for(Grp&g:F.g){ vector<int> a,c; for(Sub&s:g.s){if(find(a.begin(),a.end(),s.j)==a.end())a.push_back(s.j);if(find(c.begin(),c.end(),s.d)==c.end())c.push_back(s.d);} g.byD=c.size()<a.size(); } }
  return true; }
// ---------- charts: 0: rho = z <= 1/2, 1: |p| = z <= 1/2, 2: xi = rho+|p| = 1/z >= 2 (z = 2^{u-1}, u <= 0; polar angle resp. eta = cos(theta), theta = pi v or pi(1-v), 0 <= v <= 1/2),
//            3: xi = 1+zeta, zeta = 2^u in [2^-6,1], eta = |p|-rho = zeta lambda, lambda = v in [-1,1]; 4: (a,b^2) = (u,v) near the point (1/2,0)
struct Cell{int r;double u0,hu,v0,hv;int f;bool end;double T;double s0,hs;};
static J U_; static bool END; static double TEND; static int REG;
static const double LN2_LO=0.6931471805599453, LN2_HI=0.6931471805599454; static I ln2(){return iv(LN2_LO,LN2_HI);} static I pi_(){return iv(PI_LO,PI_HI);}
static J zpw(const C3&e,bool zero){ // z^{e(s)}
  if(REG>=3||zero)return jc(pt(1)); if(!END)return jexp(e*U_);
  double g=lo(e.c[0]); if(!(g>0)){fprintf(stderr,"exponent not positive\n");exit(2);} J r=jc(pt(0)); I B[3]; for(int p=0;p<=2;p++){ double b=TEND*g>=p?hi(iexp(pt((-g)*TEND))):hi(iexp(pt(-(double)p))); double w; if(TEND*g>=p){w=b;for(int i=0;i<p;i++)w*=TEND;} else {w=b;I q=pt(p)*inv(pt(g));for(int i=0;i<p;i++)w*=hi(q);} B[p]=p==1?iv(-w,0):iv(0,w); }
  static const double fc[12]={1,1,2,6,24,120,720,5040,40320,362880,3628800,39916800}; I ep[12],bp[3]; ep[0]=pt(1);for(int i=1;i<=QQ;i++)ep[i]=ep[i-1]*e.c[0]; bp[0]=pt(1);bp[1]=e.c[1];bp[2]=e.c[1]*e.c[1];
  for(int k=0;k<=KK;k++)for(int i=0;i<=QQ;i++){ I s=pt(0); for(int m=0;m<=min(i,k);m++) s=s+(ep[i-m]*inv(pt(fc[i-m])))*(bp[k]*inv(pt(fc[k-m]*fc[m])))*B[k-m]; r.c[k*NB+idx(i,0)]=s; } return r; }
static J zpe(Ex e){return zpw(exv(e),e==E0);}
static void setmode(const Cell&C,bool box,bool boxs,int q,int kp){ REG=C.r;END=C.end;TEND=C.T; SV=boxs?iv(-((-C.s0)+C.hs),C.s0+C.hs):pt(C.s0); DS=SV-rat(SREF,DU); setqk(q,kp);
  if(REG<3&&!END){ I u=box?iv(-((-C.u0)+C.hu),C.u0+C.hu):pt(C.u0); U_=jc((u-pt(1))*ln2()); if(QQ>=1)U_.c[idx(1,0)]=ln2(); } }
enum {pAS1,pAD1,pAS0,pAD0,pBS1,pBD1,pBS0,pBD0,pH,pHl,pHj,pHg,p0l,p0j,p0g,pir,piR2,piq,ppp,pb2,pE1,pEq,pTt,pchi,pK,prho,pW,pM,pFS1,pFD1,pFS0,pFD0,pg,pgl,pgj,pgg,pgll,pgjj,pggg,pglj,pglg,pgjg,pR2,pa1,pa2,NPR};
static Ex PE[NPR];
// all primary functions as jets of order q (in the two plane variables); exponents in PE
static bool prim(const Cell&C,bool box,bool boxs,int q,int kp,J*o){
  const int q1=q+1; setmode(C,box,boxs,q1,kp); const I half=pt(0.5),two=pt(2); I u=box?iv(-((-C.u0)+C.hu),C.u0+C.hu):pt(C.u0),v=box?iv(-((-C.v0)+C.hv),C.v0+C.hv):pt(C.v0); const int r=C.r; const double fl=C.f;
  J one=jc(pt(1)),zero=jc(pt(0)),z=one,cs=zero,sn=zero,c_=zero,lam,ze,Lr,LY,LG,Wh,R2,r2,q2; // q2 = 1+R^2 (reduced)
  if(r<3){ z=END?zpw(cc(pt(1)),false):jexp(U_); I th=v*pi_(),c=icos(th),d=isin(th),a[4]={c,-d,-c,d},b[4]={d,c,-d,-c},f=pt(1); for(int k=0;k<=QQ;k++){ if(k>0)f=f*pi_()*inv(pt(k)); cs.c[idx(0,k)]=a[k%4]*f; sn.c[idx(0,k)]=b[k%4]*f; } c_=pt(fl)*cs; }
  if(r==0){ R2=addc((two*(z*c_))+z*z,pt(1)); r2=one; q2=addc(R2,pt(1)); Lr=zero; LY=half*jlog(R2); LG=half*jlog(half*q2); Wh=(two*c_)+z; }
  else if(r==1){ J z2=z*z; r2=addc(z2-(two*(z*c_)),pt(1)); R2=one; q2=addc(z2,pt(1)); Lr=half*jlog(r2); LY=zero; LG=half*jlog(half*q2); Wh=addc(z2,pt(-1)); }
  else if(r==2){ J zc=z*c_, a=half*addc(pt(-1)*zc,pt(1)), b=half*addc(zc,pt(1)); r2=a*a; R2=b*b; q2=(z*z)+R2; Lr=jlog(a); LY=jlog(b); LG=half*jlog(half*q2); Wh=R2-(z*z); }
  else if(r==3){ J x=jc(u*ln2()); x.c[idx(1,0)]=ln2(); ze=jexp(x); lam=jc(v); lam.c[idx(0,1)]=pt(1); J zl=ze*lam, a=half*(addc(ze,pt(1))-zl), b=half*(addc(ze,pt(1))+zl); r2=a*a;R2=b*b;q2=addc(R2,pt(1)); Lr=jlog(a);LY=jlog(b);LG=half*jlog(half*q2);Wh=addc(R2,pt(-1)); }
  else { J a=jc(u),b=jc(v); a.c[idx(1,0)]=pt(1); b.c[idx(0,1)]=pt(1); J am=addc(a,pt(-1)); r2=am*am+b; R2=a*a+b; q2=addc(R2,pt(1)); Lr=half*jlog(r2);LY=half*jlog(R2);LG=half*jlog(half*q2);Wh=addc(R2,pt(-1)); ze=a; lam=b; }
  auto expo=[&](Ex l,Ex j,Ex g,int k)->Ex{ return r==0?l+(long)k*E1:r==1?j:r==2?-(l+j+g+(long)(2*k)*E1):E0; };
  // --- grouped sums of F_a, F_b and their derivatives P.grad, p.grad
  static J PJ[80],PD[80],SS[6]; Ex RF[6]; const int nf=MODE?6:4; J rG=pt(-1)*LG,LrG=Lr-LG,LyG=LY-LG;
  auto pw=[&](const J&L,const C3&e,Ex x)->J{ J a=e*L; if(r>=3||x==E0)return jexp(a); if(!posex(x)){fprintf(stderr,"exponent difference not positive\n");exit(2);} if(!END){add(a,exv(x)*U_);return jexp(a);} return jexp(a)*zpe(x); };
  for(int f=0;f<nf;f++){ Fam&F=FA[f]; Ex ref=E0; bool first=true; for(int i:F.t){Ex a=expo(T[i].l,T[i].j,T[i].g,T[i].k); if(first||a<ref){ref=a;first=false;}} RF[f]=ref; J S=zero;
    for(size_t i=0;i<F.js.size();i++)PJ[i]=pw(LyG,exv(F.js[i]),r==1?F.js[i]-ref:E0); for(size_t i=0;i<F.ds.size();i++)PD[i]=pw(rG,exv(F.ds[i]),r==2?F.ds[i]-ref:E0);
    for(Grp&g:F.g){ J L=exv(g.l)*LrG; if(g.k)add(L,pt(-2.0*g.k)*LG); J X=pw(L,cc(pt(1)),r==0?g.l+(long)g.k*E1-ref:E0); for(int i=0;i<g.k;i++)X=X*Wh; J A=zero; int no=g.byD?F.ds.size():F.js.size();
      for(int oo=0;oo<no;oo++){ bool any=false; J in; for(Sub&s:g.s)if((g.byD?s.d:s.j)==oo){ if(!any){in=zero;any=true;} axpy(in,coef(T[s.t].c0,T[s.t].c1),g.byD?PJ[s.j]:PD[s.d]); } if(any)add(A,in*(g.byD?PD[oo]:PJ[oo])); }
      add(S,X*A); }
    SS[f]=S; }
  setqk(q,kp); J S4[6],Dx[6],Dy[6]; for(int f=0;f<nf;f++){S4[f]=cut(SS[f],q1);Dx[f]=dx(SS[f]);Dy[f]=dy(SS[f]);} if(!END&&r<3)U_=cut(U_,q1); z=cut(z,q1);cs=cut(cs,q1);sn=cut(sn,q1);c_=cut(c_,q1);Lr=cut(Lr,q1);LY=cut(LY,q1);LG=cut(LG,q1);Wh=cut(Wh,q1);R2=cut(R2,q1);r2=cut(r2,q1);q2=cut(q2,q1); if(r>=3){ze=cut(ze,q1);lam=cut(lam,q1);} one=jc(pt(1));zero=jc(pt(0));
  const C3 sig=exv(SL),un=cc(pt(1)); J iq=jinv(q2),ir2=jinv(r2),iR2=jinv(R2),ipi=jc(inv(pi_())); I il2=END?pt(1):inv(ln2());
  J z2=z*z, zq, P1; // P.p (reduced)
  if(r==0){zq=z+c_;P1=zq;PE[ppp]=E1;} else if(r==1){zq=z-c_;P1=zq;PE[ppp]=E1;} else if(r==2){P1=pt(0.25)*addc(z2*addc(c_*c_,pt(-2)),pt(1));PE[ppp]=-2*E1;} else {P1=half*addc(r2+R2,pt(-1));PE[ppp]=E0;}
  for(int f=0;f<nf;f++){ bool c1=(f%2==0); const J&S=S4[f]; int iS=(f<2?pAS1:f<4?pBS1:pFS1)+(c1?0:2),iD=iS+1; PE[iS]=RF[f];PE[iD]=RF[f]; J D; o[iS]=S;
    if(r<3){ J Dz=il2*Dx[f]; add(Dz,exv(RF[f])*S); J Dt=inv(pi_())*Dy[f]; // z d_z, d_theta (theta = pi v)
      J e1=pt(fl)*((cs*Dz)-(sn*Dt));                                     // z e_1.grad  (charts 0,1)
      if(r==0){ if(c1){D=Dz; axpy(D,-sig,S*addc((z*zq)*(iR2-(two*iq)),pt(1)));} else {D=(z*Dz)+e1; axpy(D,-sig,S*(zq+z*addc(pt(-2)*(R2*iq),pt(1)))); PE[iD]=RF[f]-E1;} }
      else if(r==1){ if(!c1){D=Dz; axpy(D,-sig,S*addc((z*zq)*ir2-(two*(z2*iq)),pt(1)));} else {D=(z*Dz)-e1; axpy(D,-sig,S*(z+zq*addc(pt(-2)*(z2*iq),pt(1)))); PE[iD]=RF[f]-E1;} }
      else { J m=addc(pt(-1)*z2,pt(1))*Dz, n=pt(fl)*((z*sn)*Dt), h=z*c_; if(c1){D=(n-m)*jinv(addc(h,pt(1))); axpy(D,-sig,S*addc(P1*(iR2-(two*iq)),pt(1)));} else {D=(pt(-1)*(n+m))*jinv(addc(pt(-1)*h,pt(1))); axpy(D,-sig,S*addc((P1*ir2)-(two*(R2*iq)),pt(1)));} } }
    else { if(r==3){ J Dz=il2*Dx[f], a=addc(ze,pt(2))*(Dz-(lam*Dy[f])), zl=ze*lam, b=(addc(pt(-1)*(zl*zl),pt(1))*jinv(ze))*Dy[f]; D=half*(c1?(a-b)*jexp(pt(-1)*LY):(a+b)*jexp(pt(-1)*Lr)); } else { J a=c1?addc(ze,pt(-1)):ze; D=(a*Dx[f])+(two*(lam*Dy[f])); }
      axpy(D,-sig,S*addc(c1?P1*(iR2-(two*iq)):(P1*ir2)-(two*(R2*iq)),pt(1))); }
    o[iD]=D; }
  // --- H and H_0 ; exponents for the values: after multiplication by w^{s-sref}; for the derivatives: true exponents
  struct Mo{Ex l,j,g;C3 c;Ex tl,tj,tg;}; auto bundle=[&](const vector<Mo>&w,J*a,Ex&ex){ bool first=true; for(const Mo&t:w){Ex x=expo(t.l,t.j,t.g,0); if(first||x<ex){ex=x;first=false;}} for(int i=0;i<4;i++)a[i]=zero; for(const Mo&t:w){ Ex x=expo(t.l,t.j,t.g,0)-ex; J L=exv(t.l)*Lr; axpy(L,exv(t.j),LY); axpy(L,exv(t.g),LG); J F; if(r>=3||x==E0)F=jexp(L); else { if(!posex(x)){fprintf(stderr,"exponents of H\n");exit(2);} if(!END){axpy(L,exv(x),U_);F=jexp(L);} else F=jexp(L)*zpe(x); } axpy(a[0],t.c,F);axpy(a[1],t.c*exv(t.tl),F);axpy(a[2],t.c*exv(t.tj),F);axpy(a[3],t.c*exv(t.tg),F); } };
  { vector<Mo> w,w0; for(const Term&t:T)if(t.ty=='H'){ C3 c=coef(t.c0,t.c1); Ex tl=t.l-SL,tj=t.j-SL,tg=t.g+2*SL,j0=E_-S_-E1-tl-tj-tg; w.push_back({t.l,t.j,t.g,c,tl,tj,tg}); w0.push_back({t.l,j0+SL,t.g,c,tl,j0,tg}); } J a[4]; Ex x; bundle(w,a,x); for(int i=0;i<4;i++){o[pH+i]=a[i];PE[pH+i]=x;} bundle(w0,a,x); for(int i=0;i<3;i++){o[p0l+i]=a[i+1];PE[p0l+i]=x;} }
  if(MODE){ vector<const Term*> w; Ex ex=E0; bool first=true; for(const Term&t:T)if(t.ty=='G'){w.push_back(&t);Ex x=expo(t.l,t.j,t.g,0);if(first||x<ex){ex=x;first=false;}} for(int i=0;i<10;i++){o[pg+i]=zero;PE[pg+i]=ex;}
    for(const Term*q:w){ const Term&t=*q; Ex x=expo(t.l,t.j,t.g,0)-ex; J L=exv(t.l)*Lr; axpy(L,exv(t.j),LY); axpy(L,exv(t.g),LG); J F; if(r>=3||x==E0)F=jexp(L); else { if(!posex(x)){fprintf(stderr,"exponents of g\n");exit(2);} if(!END){axpy(L,exv(x),U_);F=jexp(L);} else F=jexp(L)*zpe(x); }
      C3 c=coef(t.c0,t.c1),l=exv(t.l-SL),j=exv(t.j-SL),g=exv(t.g+2*SL),W[10]={un,l,j,g,l*l,j*j,g*g,l*j,l*g,j*g}; for(int i=0;i<10;i++)axpy(o[pg+i],c*W[i],F); }
    o[pR2]=R2;PE[pR2]=r==1?2*E1:r==2?-2*E1:E0; if(r==0){o[pa1]=addc(z*c_,pt(1));PE[pa1]=E0;o[pa2]=pt(-1)*c_;PE[pa2]=E1;} else if(r==1){o[pa1]=c_;PE[pa1]=E1;o[pa2]=addc(pt(-1)*(z*c_),pt(1));PE[pa2]=E0;} else if(r==2){o[pa1]=half*(z+c_);PE[pa1]=-E1;o[pa2]=half*(z-c_);PE[pa2]=-E1;}
    else { J a=r==3?half*addc(addc(ze,pt(1))*(ze*lam),pt(1)):ze; o[pa1]=a;PE[pa1]=E0;o[pa2]=addc(pt(-1)*a,pt(1));PE[pa2]=E0; } }
  // --- geometry
  const Ex eR=r==1?E1:r==2?-E1:E0,er=r==0?E1:r==2?-E1:E0; C3 n0=un-cc(half)*(exv(SP_)-exv(S_)),nu=exv(S_+E1),EE=exv(E_);
  o[pir]=jexp(pt(-1)*Lr);PE[pir]=-er; o[prho]=jexp(Lr);PE[prho]=er; o[piR2]=iR2;PE[piR2]=-2*eR; o[piq]=iq;PE[piq]=r==2?2*E1:E0; o[ppp]=P1;
  if(r<3){ o[pb2]=r==2?pt(0.25)*(addc(pt(-1)*z2,pt(1))*(sn*sn)):sn*sn; PE[pb2]=r==2?-2*E1:2*E1; } else if(r==3){ J zl=ze*lam; o[pb2]=pt(0.25)*((ze*addc(ze,pt(2)))*addc(pt(-1)*(zl*zl),pt(1))); PE[pb2]=E0; } else {o[pb2]=lam;PE[pb2]=E0;}
  J lw=Lr+LY-(two*LG); { Ex l=-(S_+E1)+SL; J L=exv(l)*Lr; axpy(L,sig,LY); axpy(L,cc(pt(-2))*sig,LG); o[pE1]=nu*jexp(L); PE[pE1]=expo(l,SL,-2*SL,0); axpy(L,EE,LY); o[pEq]=jexp(L); PE[pEq]=expo(l,SL+E_,-2*SL,0); }
  if(r==0){ // (R^e-1)/rho : difference quotient, for small rho as a mean of derivatives over [0,rho]
    if(END||hi(u)<-20){ double zm=END?hi(iexp(pt(-TEND))):hi(iexp((iv(-hi(u),hi(u))*pt(1)-pt(1))*ln2())); if(!END){ I w=(pt(hi(u))-pt(1))*ln2(); zm=hi(iexp(pt(hi(w)))); } J zt=zero; zt.c[0]=iv(0,zm); if(!END){ I f=iv(0,zm); for(int k=1;k<=QQ;k++){f=f*ln2()*inv(pt(k)); zt.c[idx(k,0)]=iv(0,hi(f));} } J Rt=addc((two*(zt*c_))+zt*zt,pt(1)); o[pTt]=EE*((c_+zt)*jexp((EE-cc(two))*(half*jlog(Rt)))); }
    else o[pTt]=addc(jexp(EE*LY),pt(-1))*jexp(pt(-1)*U_); PE[pTt]=E0; }
  else { o[pTt]=jexp(EE*LY); PE[pTt]=r==1?E_:r==2?-E_:E0; }   // here: R^e
  { J t=r==0?addc(z2,pt(1)):r==2?r2+z2:addc(r2,pt(1)), lt=jlog(t), rt=jexp(half*lt), irt=jexp(pt(-0.5)*lt), i3=jexp(pt(-1.5)*lt); o[pchi]=irt; PE[pchi]=r==2?E1:E0;
    if(r==2){ J rh=jexp(Lr); o[pK]=(n0*(addc(pt(-1)*(z*irt),pt(1))*jexp(pt(-1)*Lr)))-(z*(rh*i3)); PE[pK]=E1; } else { J w=(n0*(irt*jinv(addc(rt,pt(1)))))-i3; o[pK]=r==0?w:jexp(Lr)*w; PE[pK]=r==0?E1:E0; } }
  o[pW]=jexp((-sig)*lw); PE[pW]=r<2?-SL:E0;
  // --- measure b^{N-2} da db in the variables of the chart; without the factor v^{N-2} on cells with v0 = hv, without (1-zeta^2 lambda^2)^{(N-3)/2} on corner cells
  C3 N2=exv(SP_-E1),N3h=cc(half)*exv(SP_-2*E1); if(r<3){ J a; if(C.v0-C.hv==0){ J S1=zero; I p2=pi_()*pi_(); for(int j=0;j<=QQ;j++){ I s=pt(0),pk=pi_(); for(int k=0;k<=16;k++){ if(2*k>=j){ I t=pk; for(int i=0;i<2*k-j;i++)t=t*v; double bc=1; for(int i=0;i<j;i++)bc=bc*(2*k-i)/(i+1); t=t*pt(bc); for(int i=2;i<=2*k+1;i++)t=t*inv(pt(i)); s=k%2?s-t:s+t; } pk=pk*p2; } S1.c[idx(0,j)]=s+iv(-1e-17,1e-17); } a=jexp(N2*jlog(S1)); } else a=jexp(N2*jlog(sn));
      a=(pi_()*(END?pt(1):ln2()))*a; if(r==2){ J h=z*c_; a=jexp(N3h*jlog(addc(pt(-1)*z2,pt(1))))*(addc(pt(-1)*(h*h),pt(1))*a); I w=iexp(pt(-1)*exv(SP_+E1).c[0]*ln2()); a=w*a; } o[pM]=a; PE[pM]=r==2?-(SP_+E1):SP_+E1; }
  else if(r==3){ J zl=ze*lam; J L=N3h*jlog(ze*addc(ze,pt(2))); bool corner=(C.u0+C.hu==0&&fabs(C.v0)+C.hv==1); if(!corner)add(L,N3h*jlog(addc(pt(-1)*(zl*zl),pt(1)))); J a=jexp(L)*jexp(Lr+LY)*(ze*ze); I w=half*iexp(pt(-2)*N3h.c[0]*ln2())*ln2(); o[pM]=w*a; PE[pM]=E0; }
  else { o[pM]=one; PE[pM]=E0; }
  return true; }
// ---------- Taylor models on a cell: normalized variables X, Y, Z in [-1,1] (plane, plane, s), order <= TQ in (X,Y), <= 2 in Z ; |function-polynomial| <= r
static const int TQM=8, TNM=(TQM+1)*(TQM+2)/2; static int TQ=7,Q3=3,TN; struct TM{I c[3][TNM];double r;};
struct Tr2{unsigned char a,b,c;}; static vector<Tr2> TP; static int TD[TNM],TX[TNM],TY[TNM]; static bool TFAIL=false; static bool TNEG=false; static double FX=0,FY=0;   // on failure of a division: size of the parts that depend on X, on Y
static void inittm(){ TN=(TQ+1)*(TQ+2)/2; for(int d=0,k=0;d<=TQM;d++)for(int j=0;j<=d;j++,k++){TD[k]=d;TX[k]=d-j;TY[k]=j;} TP.clear(); for(int a=0;a<TN;a++)for(int b=0;b<TN;b++)if(TD[a]+TD[b]<=TQ)TP.push_back({(unsigned char)a,(unsigned char)b,(unsigned char)idx(TX[a]+TX[b],TY[a]+TY[b])}); }
static TM tz(){TM t;memset((void*)&t,0,sizeof(TM));return t;}
static TM tc(I a,I b=pt(0)){TM t=tz();t.c[0][0]=a;t.c[1][0]=b;return t;}
static TM operator+(const TM&a,const TM&b){TM t=tz();for(int k=0;k<3;k++)for(int i=0;i<TN;i++)t.c[k][i]=a.c[k][i]+b.c[k][i];t.r=a.r+b.r;return t;}
static TM operator-(const TM&a){TM t=tz();for(int k=0;k<3;k++)for(int i=0;i<TN;i++)t.c[k][i]=-a.c[k][i];t.r=a.r;return t;}
static TM operator*(I s,const TM&a){TM t=tz();for(int k=0;k<3;k++)for(int i=0;i<TN;i++)t.c[k][i]=s*a.c[k][i];t.r=mag(s)*a.r;return t;}
static void norms(const TM&a,double n[3][TQM+1],double t[3]){ for(int k=0;k<3;k++){t[k]=0;for(int d=0;d<=TQM;d++)n[k][d]=0;for(int i=0;i<TN;i++)n[k][TD[i]]+=mag(a.c[k][i]);for(int d=0;d<=TQ;d++)t[k]+=n[k][d];} }
static double tnorm(const TM&a){double s=a.r;for(int k=0;k<3;k++)for(int i=0;i<TN;i++)s+=mag(a.c[k][i]);return s;}
static TM operator*(const TM&a,const TM&b){ TM t=tz(); bool za[3],zb[3]; double na[3][TQM+1],nb[3][TQM+1],ta[3],tb[3]; norms(a,na,ta);norms(b,nb,tb); for(int k=0;k<3;k++){za[k]=ta[k]==0;zb[k]=tb[k]==0;}
  for(int k=0;k<3;k++)for(int l=0;k+l<3;l++){ if(za[k]||zb[l])continue; I*c=t.c[k+l];const I*x=a.c[k],*y=b.c[l]; for(const Tr2&p:TP)mac(c[p.c],x[p.a],y[p.b]); }
  double r=0; for(int k=0;k<3;k++)for(int l=0;l<3;l++){ if(k+l>2)r+=ta[k]*tb[l]; else for(int d=1;d<=TQ;d++)for(int f=TQ+1-d;f<=TQ;f++)r+=na[k][d]*nb[l][f]; }
  double sa=ta[0]+ta[1]+ta[2],sb=tb[0]+tb[1]+tb[2]; t.r=r+sa*b.r+sb*a.r+a.r*b.r; return t; }
static TM tinv(const TM&a,bool needpos){ double m=0.5*(lo(a.c[0][0])+hi(a.c[0][0])); if(needpos?!(m>0):!(m!=0)){TFAIL=true;if(needpos&&hi(a.c[0][0])<=0)TNEG=true;return tc(pt(1));} I im=inv(pt(m)); TM u=im*a; u.c[0][0]=u.c[0][0]-pt(1); double d=tnorm(u); if(!(d<0.8)){TFAIL=true; FX=FY=u.r; for(int k=0;k<3;k++)for(int i=1;i<TN;i++){double w=mag(u.c[k][i]);if(TX[i])FX+=w;if(TY[i])FY+=w;} return tc(pt(1));}
  u=-u; TM y=tc(pt(1)); double e=d; int n=0; while(e>1e-17&&n<60){ y=u*y; y.c[0][0]=y.c[0][0]+pt(1); e*=d; n++; } y.r+=e/(-(d-1.0)); return im*y; }   // sum of u^k, k <= n ; the rest is <= d^{n+1}/(1-d)
struct ZT{Ex e;TM t;}; static map<Ex,TM> ZC; static const Cell*CC;
static void addjets(TM&t,const Cell&C,int what,const J&x){ // what: 1 = centre, s0 (values and first s-derivative); 2 = centre, all s (second derivative); 3 = cell, s0, order TQ+1 (remainder); 4 = cell, all s, order Q3+1
  double pu[QM+2],pv[QM+2]; pu[0]=pv[0]=1; for(int i=1;i<=QM;i++){pu[i]=pu[i-1]*(C.end?0:C.hu);pv[i]=pv[i-1]*C.hv;} double hs=C.hs,h2=hs*hs;
  if(what==1)for(int i=0;i<TN;i++){I w=pt(pu[TX[i]])*pt(pv[TY[i]]);t.c[0][i]=w*x.c[i];t.c[1][i]=(pt(hs)*w)*x.c[NB+i];}
  else if(what==2)for(int i=0;i<NB;i++)t.c[2][i]=((pt(hs)*pt(hs))*(pt(pu[TX[i]])*pt(pv[TY[i]])))*x.c[2*NB+i];
  else if(what==3){double r=0;for(int j=0;j<=TQ+1;j++)r+=(mag(x.c[idx(TQ+1-j,j)])+hs*mag(x.c[NB+idx(TQ+1-j,j)]))*(pu[TQ+1-j]*pv[j]);t.r+=r;}
  else {double r=0;for(int j=0;j<=Q3+1;j++)r+=h2*mag(x.c[2*NB+idx(Q3+1-j,j)])*(pu[Q3+1-j]*pv[j]);t.r+=r;} }
static const TM& zt(Ex e){ auto it=ZC.find(e); if(it!=ZC.end())return it->second; TM t=tz(); const Cell&C=*CC; setmode(C,false,false,TQ,1);addjets(t,C,1,zpe(e)); setmode(C,false,true,Q3,2);addjets(t,C,2,zpe(e)); setmode(C,true,false,TQ+1,1);addjets(t,C,3,zpe(e)); setmode(C,true,true,Q3+1,2);addjets(t,C,4,zpe(e)); return ZC.emplace(e,t).first->second; }
static ZT operator*(const ZT&a,const ZT&b){return {CC->r>=3?E0:a.e+b.e,a.t*b.t};}
static ZT operator*(const TM&a,const ZT&b){return {b.e,a*b.t};}
static ZT operator*(I s,const ZT&b){return {b.e,s*b.t};}
static ZT operator-(const ZT&a){return {a.e,-a.t};}
static ZT operator+(const ZT&a,const ZT&b){ if(CC->r>=3||a.e==b.e)return {a.e,a.t+b.t}; Ex d=b.e-a.e; if(posex(d))return {a.e,a.t+b.t*zt(d)}; d=-d; if(!posex(d)){fprintf(stderr,"exponents cross\n");exit(2);} return {b.e,b.t+a.t*zt(d)}; }
static ZT operator-(const ZT&a,const ZT&b){return a+(-b);}
static ZT zinv(const ZT&a,bool pos){return {CC->r>=3?E0:-a.e,tinv(a.t,pos)};}
static TM poly(Ex e){ C3 r; I k=rat(e.a,DU); if(e.b)k=k+rat(e.b,DU)*(pt(CC->s0)-rat(SREF,DU)); return tc(k,rat(e.b,DU)*pt(CC->hs)); (void)r; }   // the linear function e(s)
static bool density(const Cell&C,ZT&D,ZT*dbg=0){ CC=&C; ZC.clear(); TFAIL=TNEG=false; FX=FY=1; static J o[NPR]; static ZT P[NPR]; for(int i=0;i<NPR;i++)P[i].t=tz(); const int np=MODE?(int)NPR:(int)pFS1;
  prim(C,false,false,TQ,1,o); for(int i=0;i<np;i++)addjets(P[i].t,C,1,o[i]); prim(C,false,true,Q3,2,o); for(int i=0;i<np;i++)addjets(P[i].t,C,2,o[i]); prim(C,true,false,TQ+1,1,o); for(int i=0;i<np;i++)addjets(P[i].t,C,3,o[i]); prim(C,true,true,Q3+1,2,o); for(int i=0;i<np;i++)addjets(P[i].t,C,4,o[i]);
  for(int i=0;i<np;i++)P[i].e=C.r>=3?E0:PE[i];
  const I half=pt(0.5),two=pt(2); TM n0=poly(E1)+(-(half*(poly(SP_)+(-poly(S_))))), nu=poly(S_+E1), NN=poly(SP_+E1), e_=poly(E_);
  const ZT&ir=P[pir],&rh=P[prho],&pp=P[ppp],&b2=P[pb2],&H=P[pH],&E=P[pE1],&K=P[pK],&ch=P[pchi]; ZT iR2=P[piR2],iq=P[piq];
  ZT Hp=P[pHj]*iR2+P[pHg]*iq, Hr=ir*(P[pHl]+pp*Hp), H0p=P[p0j]*iR2+P[p0g]*iq, H0r=ir*(P[p0l]+pp*H0p), c3=ch*(ch*ch), ppi=pp*ir;
  ZT Tt=C.r==0?P[pTt]:(P[pTt]*ir)-ir; ZT inE=E; // E = nu rho^{-nu} (times w^{s-sref})
  { TM i=tinv(nu,true); inE=i*E; }                                             // rho^{-nu}
  ZT qr=(-(nu*(inE*Tt)))+(e_*(P[pEq]*iR2))*ppi, qp=e_*(P[pEq]*iR2);           // gradient of (R^e-1)rho^{-nu}: component along P^, coefficient of p
  ZT ar=half*Hr+rh*P[pAS1]+ppi*P[pAS0], an=ir*(half*Hp+P[pAS0]);
  ZT br=(-(rh*(c3*H)))+half*(ch*Hr)-half*H0r-half*(n0*qr)+rh*P[pBS1]+ppi*P[pBS0], bn=ir*(half*(ch*Hp)-half*H0p-half*(n0*qp)+P[pBS0]);
  ZT gr,gn,b1; const TM j1=half*(poly(SP_)+tc(pt(-2))); // mode: g = b^2 ghat, field 0 gets +j1 grad g, j1 = (s'-2)/2 ; b1 = -(1/2)(Lap g-2s' ghat) = -(1/2)b^2(Lap ghat+4(ghat_rho/rho+ghat_R/R)), because p_perp.P = p_perp.p = b^2
  if(MODE){ const ZT&g=P[pg],&a2=P[pa2],&R2=P[pR2]; ZT ir2=ir*ir, gP=P[pgl]*ir2, gp=P[pgj]*iR2+P[pgg]*iq; gr=b2*(ir*(P[pgl]+pp*gp+two*g)); gn=ir*(b2*gp+two*(g*a2)); TM N2=NN+tc(pt(-2)); ZT Rq=(R2*iq)*iq;
    ZT lap=ir2*(P[pgll]+N2*P[pgl])+iR2*(P[pgjj]+N2*P[pgj])+two*(iq*P[pgjg])+Rq*(P[pggg]-two*P[pgg])+NN*(iq*P[pgg])+two*((pp*ir2)*(iR2*P[pglj]+iq*P[pglg])); b1=-(half*(b2*(lap+pt(4)*(gP+gp))));
    br=br+half*(j1*gr); bn=bn+half*(j1*gn); }
  ZT dA=NN*(P[pAS1]+P[pAS0])+P[pAD1]+P[pAD0], dB=NN*(P[pBS1]+P[pBS0])+P[pBD1]+P[pBD0];
  ZT HE=zinv(H+E,true), iH=zinv(H,true), kp=E*HE;  if(TFAIL)return false;
  ZT n0r=n0*ir; ZT G=dA+kp*((n0r*n0r)*H+two*(n0r*ar))-(ar*ar)*HE-(b2*(an*an))*iH; ZT iG=zinv(G,true); if(TFAIL)return false;
  ZT gam=(H*(rh*rh))*(c3*c3)-(c3*rh)*(ch*Hr-H0r-n0*qr); if(MODE)gam=gam-j1*((c3*rh)*gr); ZT be=dB-half*((c3*rh)*Hr);
  ZT t=be-(n0r*K)*(kp*H)+(n0r*kp)*br-ar*(kp*K+br*HE)-(b2*(an*bn))*iH;
  ZT lam=gam+(kp*H)*(K*K)-two*((kp*K)*br)-(br*br)*HE-(b2*(bn*bn))*iH-(t*t)*iG;
  if(MODE){ ZT fr=rh*P[pFS1]+ppi*P[pFS0], fn=ir*P[pFS0], dF=NN*(P[pFS1]+P[pFS0])+P[pFD1]+P[pFD0]+b1, t1=dF+(n0r*kp)*fr-(ar*fr)*HE-(b2*(an*fn))*iH; ZT iG1=zinv(b2*G+two*(poly(SP_)*H),true); bool simple=false; if(TFAIL){ if(C.r<3&&(C.end||C.u0<-5)){TFAIL=TNEG=false;simple=true;} else return false; } // simple: b^2t^2/(b^2G+2s'H) <= t^2/G is used
    TM n1=(poly(SP_)+tc(pt(-2)))*tinv(poly(SP_)+tc(pt(2)),true); lam=lam-n1*((fr*fr)*HE+(b2*(fn*fn))*iH+(simple?(t1*t1)*iG:(b2*(t1*t1))*iG1)); }
  if(dbg){dbg[0]=H;dbg[1]=G;dbg[2]=lam;} D=lam*P[pW]*P[pM]; return true; }
// ---------- integration
static I ES[3]; static double ER=0; static long ncell=0,nfail=0,nint=0; static double TOL=1e-9; static int MAXLEV=12; static double supM=0;
static bool cell(const Cell&C,int lev=0){ ncell++; ZT D; bool ok=density(C,D); bool corner=(C.r==3&&C.u0+C.hu==0&&fabs(C.v0)+C.hv==1),axis=(C.r<3&&C.v0-C.hv==0); I N2=rat(SP_.a-DU,DU);
  double area=2*(C.end?1:C.hu)*2*C.hv; if(ok&&C.r<3&&!C.end&&!(D.e==E0)){D.t=D.t*zt(D.e);D.e=E0;}
  if(axis)area=2*(C.end?1:C.hu)*hi(iexp(ilog(pt(2*C.hv))*(N2+pt(1)))*inv(N2+pt(1)));
  double err=ok?D.t.r*area:1e9; bool split=!ok||(err>TOL&&C.r<4&&!C.end)||(corner&&lev<4); double tail=0;
  if(ok&&C.end){ double g=lo(exv(D.e).c[0]); setmode(C,false,true,0,0); g=lo(exv(D.e).c[0]); if(!(g>0)){fprintf(stderr,"tail does not converge\n");exit(2);} tail=hi(iexp(pt((-g)*C.T)))/g; err=tnorm(D.t)*tail*area; } /* the last cells are divided only if H, G are not seen to be positive */
  if(split){ if(lev>=MAXLEV||(!ok&&TNEG)){nfail++;if(nfail<20)printf("FAIL chart %d u %.5f %.5f v %.5f %.5f flip %d ok %d err %.2e%s\n",C.r,C.u0,C.hu,C.v0,C.hv,C.f,(int)ok,err,TNEG?"  H or G is not positive at the centre":"");return false;} Cell A=C;A.hv=C.hv/2; bool r=true; if(C.end){A.v0=C.v0-A.hv;r=cell(A,lev+1);A.v0=C.v0+A.hv;return cell(A,lev+1)&&r;} if(!ok&&FX<0.1*FY){A.hu=C.hu;A.u0=C.u0;A.v0=C.v0-A.hv;r=cell(A,lev+1);A.v0=C.v0+A.hv;return cell(A,lev+1)&&r;} if(!ok&&FY<0.1*FX){A.hv=C.hv;A.v0=C.v0;A.hu=C.hu/2;A.u0=C.u0-A.hu;r=cell(A,lev+1);A.u0=C.u0+A.hu;return cell(A,lev+1)&&r;} A.hu=C.hu/2; for(int k=0;k<4;k++){A.u0=(k&1)?C.u0+A.hu:C.u0-A.hu;A.v0=(k&2)?C.v0+A.hv:C.v0-A.hv;r=cell(A,lev+1)&&r;} return r; }
  nint++; if(C.end){ER+=err;return true;} if(C.r==4){supM=mx(supM,tnorm(D.t));return true;}
  if(corner){ double z=hi(iexp((pt(C.u0)-pt(C.hu))*ln2())),l=1-2*C.hv; I w=pt(1)-(pt(1)*iexp(pt(2)*((pt(C.u0)-pt(C.hu))*ln2())))*(pt(l)*pt(l)); double m=hi(iexp(ilog(iv(hi(w),hi(w)))*(rat(SP_.a-2*DU,DU)*pt(0.5)))); (void)z; ER+=tnorm(D.t)*area*m; return true; }
  // int X^i dX, int Y^j (weight) dY
  I Ix[TQM+1],Iy[TQM+1]; for(int i=0;i<=TQ;i++){Ix[i]=i%2?pt(0):pt(2)*inv(pt(i+1));Iy[i]=Ix[i];} if(axis){ for(int j=0;j<=TQ;j++){ I s=pt(0); double b=1; for(int i=0;i<=j;i++){ I p=N2+pt(i+1); I t=(pt(b)*iexp(p*ln2()))*inv(p); s=(j-i)%2?s-t:s+t; b=b*(j-i)/(i+1); } Iy[j]=s; } }
  I fac=pt(C.hu)*(axis?iexp(ilog(pt(C.hv))*(N2+pt(1))):pt(C.hv)); for(int k=0;k<3;k++){ I s=pt(0); for(int i=0;i<TN;i++)s=s+D.t.c[k][i]*(Ix[TX[i]]*Iy[TY[i]]); ES[k]=ES[k]+s*fac; } ER+=err; return true; }
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(argc<9){printf("usage: verify_E certificate order Q3 du nv T layer layers [tol]\n");return 2;} if(!load(argv[1])){printf("cannot read the certificate\n");return 2;} TQ=atoi(argv[2]);Q3=atoi(argv[3]);inittm(); double du=atof(argv[4]);int nv=atoi(argv[5]);double Tz=atof(argv[6]);int L=atoi(argv[7]),nl=atoi(argv[8]);if(argc>9)TOL=atof(argv[9]);
  double w=(SB-SA)/nl,hs=w/2+1e-12,s0=SA+(L+0.5)*w; for(int k=0;k<3;k++)ES[k]=pt(0); double hv=0.25/nv; const char*nm[4]={"rho <= 1/2","|p| <= 1/2","xi >= 2","rest"};
  for(int r=0;r<3;r++){ long n0=ncell,m0=nint; for(int f=1;f>=-1;f-=2)for(int i=0;i<nv;i++){ double v0=(2*i+1)*hv; for(double b=0;b>-Tz;){double h=b>-16?du:b>-48?2*du:b>-80?4*du:8*du; Cell C={r,b-h,h,v0,hv,f,false,0,s0,hs};cell(C);b-=2*h;} /* T must be a multiple of 16, du = 2^-k */ Cell C={r,0,0,v0,hv,f,true,-(-(Tz+1)*LN2_LO),s0,hs};cell(C); }
    printf("chart %-11s evaluations %ld cells %ld failures %ld  E = [%.8f,%.8f] +- %.2e\n",nm[r],ncell-n0,nint-m0,nfail,lo(ES[0]),hi(ES[0]),ER); fflush(stdout); }
  { long n0=ncell,m0=nint; double h2=1.0/(2*nv); for(double u=-du;u>-6;u-=2*du)for(double v=-1+h2;v<1;v+=2*h2){Cell C={3,u,du,v,h2,1,false,0,s0,hs};cell(C);} Cell M={4,0.5,1.0/64,1.0/128,1.0/128,1,false,0,s0,hs}; for(int i=0;i<4;i++)for(int j=0;j<2;j++){Cell A=M;A.hu=M.hu/4;A.hv=M.hv/2;A.u0=M.u0+(2*i-3)*A.hu;A.v0=M.v0+(2*j-1)*A.hv;if(!cell(A,2))nfail++;}
    I b2=pt(1.0/64)*(pt(2)+pt(1.0/64))*pt(0.25); double vol=hi(pt(0.5)*iexp(ilog(b2)*(rat(SP_.a-2*DU,DU)*pt(0.5)))*(pt(0.516)*pt(0.516))*(pt(1.0/64)*pt(1.0/64))); ER+=supM*vol; printf("chart %-11s evaluations %ld cells %ld failures %ld  sup |lam| at the midpoint %.3f, volume %.2e\n",nm[3],ncell-n0,nint-m0,nfail,supM,vol); }
  double low=lo(ES[0])-mag(ES[1])-mag(ES[2])-ER; printf("s in [%.9f,%.9f]: E(s) = [%.8f,%.8f] + [%.3e,%.3e] Z + [%.3e,%.3e] Z^2 +- %.2e , |Z| <= 1\n",s0-hs,s0+hs,lo(ES[0]),hi(ES[0]),lo(ES[1]),hi(ES[1]),lo(ES[2]),hi(ES[2]),ER);
  bool ok=nfail==0&&low>0; printf("%s: E(s) >= %.8f for all s of the layer; H > 0, G > 0 on all cells; evaluations %ld, cells %ld, failures %ld\n",ok?"VERIFIED":"NOT VERIFIED",low,ncell,nint,nfail); return ok?0:1; }
