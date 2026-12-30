// Curated by Paata Ivanisvili
// Rigorous verification, by interval arithmetic, of the matrix inequality M(p;s) > 0 and of H(p;s) > 0 for all p in the closed half-plane minus {0,x}
// and ALL s in an interval [sm-hm,sm+hm]. Input: a certificate whose exponents and coefficients are linear functions of s (exact rationals).
// Method. On a box (cell in the plane) x (interval of s, centre s0, half-length hs) every entry F of the scaled matrix is written as
//   F = P0(x,y)+R0 + sigma (P1(x,y)+R1) + sigma^2 (P2(x,y)+R2),   sigma = s-s0  (Taylor's formula in s with Lagrange remainder of order 2),
// P0, P1: Taylor polynomials of order Q (value and first s-derivative at s0); P2: Taylor polynomial of order Q3 of half the second s-derivative, with
// interval coefficients valid for all s of the box; R0, R1, R2: Lagrange remainders in (x,y) (coefficients of order Q+1 on the cell at s0, resp. of order Q3+1 on the whole box).
// The matrix is first multiplied by the positive factor w^{s-sref}, w = rho|p|/G, G = (1+|p|^2)/2. The functions H, F_a, F_b, F_c of the certificate are
// w^{-(s-sref)} times functions that do not depend on s, so most of the dependence on s becomes polynomial.
// Then adaptive subdivision in (x,y,sigma): affine part minus beta*Id positive definite at the 8 corners (interval Cholesky).
// The derivatives of the fields F_a, F_b, F_c are obtained by differentiating the Taylor polynomials (computed with one order more).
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
// ---------- certificate: exponents (a+b(s-sref))/1000
struct Ex{long a,b;}; static bool operator<(Ex x,Ex y){return x.a<y.a||(x.a==y.a&&x.b<y.b);} static bool operator==(Ex x,Ex y){return x.a==y.a&&x.b==y.b;}
static Ex operator+(Ex x,Ex y){return {x.a+y.a,x.b+y.b};} static Ex operator-(Ex x,Ex y){return {x.a-y.a,x.b-y.b};} static Ex operator*(long k,Ex x){return {k*x.a,k*x.b};} static Ex operator-(Ex x){return {-x.a,-x.b};}
static const Ex E0={0,0},E1={1000,0},SL={0,1000};    // SL = s-sref
static long SREF,SM,HM; static Ex S_,SP_,E_,M_,I0_,J0_,ET_,ET1_,ET2_;
// l,j,g: exponents of the function; vl,vj,vg: exponents after multiplication by w^{s-sref}
struct Term{char ty;int c;Ex l,j,g;int k;long long c0,c1;Ex vl,vj,vg,D;}; static vector<Term> T;
struct Sub{int j,d,t;}; struct Grp{Ex l;int k;vector<Sub> s;bool byD;}; struct Fam{vector<int> t;vector<Grp> g;vector<Ex> js,ds;Ex ref[4];bool used;}; static Fam FA[8]; // 0:A1 1:A0 2:B1 3:B0 4:C1 5:C0 6:B0 leading (l=-s-1,k=0) 7:B0 without leading
static I SV,DS,DSF; static double SA,SB;                // DSF: s-sref on the whole interval
static C3 exv(Ex e){ C3 r=cc(rat(e.a,1000)); if(e.b){I b=rat(e.b,1000);r.c[0]=r.c[0]+b*DS;r.c[1]=b;} return r; }
static bool posex(Ex e){ if(e.a==0&&e.b==0)return true; return lo(pt((double)e.a)+pt((double)e.b)*DSF)>0; }
static C3 coef(long long c0,long long c1){ I n=inv(pt(1e9)),h=pt(1e6)*inv(pt((double)HM)); C3 r=cc(pt((double)c0)*n); if(c1){I b=pt((double)c1)*n*h; r.c[0]=r.c[0]+b*(SV-rat(SM,1000000)); r.c[1]=b;} return r; }
static bool load(const char*fn){ FILE*f=fopen(fn,"r"); if(!f)return false; char b[256]; if(!fgets(b,256,f))return false; int n; S_={0,1000};
  Ex*p[8]={&SP_,&E_,&M_,&I0_,&J0_,&ET_,&ET1_,&ET2_}; if(fscanf(f,"%ld",&SREF)!=1)return false; S_.a=SREF; for(int i=0;i<8;i++)if(fscanf(f,"%ld %ld",&p[i]->a,&p[i]->b)!=2)return false; if(fscanf(f,"%ld %ld %d",&SM,&HM,&n)!=3)return false;
  for(int i=0;i<n;i++){Term t; if(fscanf(f," %c %d %ld %ld %ld %ld %ld %ld %d %lld %lld",&t.ty,&t.c,&t.l.a,&t.l.b,&t.j.a,&t.j.b,&t.g.a,&t.g.b,&t.k,&t.c0,&t.c1)!=11)return false; if(llabs(t.c0)>4000000000000000LL||llabs(t.c1)>4000000000000000LL)return false; t.vl=t.l+SL;t.vj=t.j+SL;t.vg=t.g-2*SL; t.D=-(t.vl+t.vj+t.vg+(long)(2*t.k)*E1); T.push_back(t);} fclose(f);
  { I a=rat(SM-HM,1000000)-pt(1e-9),c=rat(SM+HM,1000000)+pt(1e-9); SA=lo(a);SB=hi(c); DSF=iv(SA,SB)-rat(SREF,1000); }
  // exact condition for the leading terms of F_b at x: sum of c(s) = n_0(s) e/2 (needs constant s', e)
  if(SP_.b||E_.b){printf("s' and e must be constant\n");return false;} __int128 l0=0,l1=0;
  for(size_t i=0;i<T.size();i++){ const Term&t=T[i]; if(t.ty=='H')continue; int q=(t.ty=='A'?0:t.ty=='B'?2:4)+(t.c==1?0:1); FA[q].t.push_back(i); if(q==3){ bool L=(t.vl==SL-(S_+E1)&&t.k==0); FA[L?6:7].t.push_back(i); if(L){l0+=t.c0;l1+=t.c1;} } }
  if(l0*4!=(__int128)(2000000-1000*SP_.a+SM)*E_.a||l1*4!=(__int128)HM*E_.a){printf("the leading terms at x do not cancel\n");return false;}
  for(int q=0;q<8;q++){ Fam&F=FA[q]; F.used=!F.t.empty(); auto fi=[](vector<Ex>&v,Ex e)->int{for(size_t i=0;i<v.size();i++)if(v[i]==e)return i;v.push_back(e);return v.size()-1;};
    for(int i:F.t){ const Term&t=T[i]; Grp*g=0; for(Grp&h:F.g)if(h.l==t.vl&&h.k==t.k)g=&h; if(!g){F.g.push_back({t.vl,t.k,{},false});g=&F.g.back();} g->s.push_back({fi(F.js,t.vj),fi(F.ds,t.D),i}); }
    for(Grp&g:F.g){ vector<int> a,c; for(Sub&s:g.s){if(find(a.begin(),a.end(),s.j)==a.end())a.push_back(s.j);if(find(c.begin(),c.end(),s.d)==c.end())c.push_back(s.d);} g.byD=c.size()<a.size(); }
    for(int r=0;r<4;r++){ F.ref[r]=E0; if(r==3||!F.used)continue; bool first=true; for(int i:F.t){ const Term&t=T[i]; Ex a=r==0?t.vl+(long)t.k*E1:r==1?t.vj:t.D; if(first||a<F.ref[r]){F.ref[r]=a;first=false;} } } }
  return true; }
// ---------- one cell
enum Reg{RX,R0,RI,RM};
struct Cell{Reg r;double u0,hu,v0,hv;bool end;double T;double s0,hs;};
static J U_; static bool END; static double TEND; static Reg REG;
static J zpw(const C3&e,bool zero){ // z^{e(s)}
  if(REG==RM||zero)return jc(pt(1)); if(!END)return jexp(e*U_);
  double g=lo(e.c[0]); if(!(g>0)){fprintf(stderr,"exponent not positive\n");exit(2);} J r=jc(pt(0)); I B[3]; for(int p=0;p<=2;p++){ double b=TEND*g>=p?hi(iexp(pt((-g)*TEND))):hi(iexp(pt(-(double)p))); double w; if(TEND*g>=p){w=b;for(int i=0;i<p;i++)w*=TEND;} else {w=b;I q=pt(p)*inv(pt(g));for(int i=0;i<p;i++)w*=hi(q);} B[p]=p==1?iv(-w,0):iv(0,w); }
  static const double fc[11]={1,1,2,6,24,120,720,5040,40320,362880,3628800}; I ep[12],bp[3]; ep[0]=pt(1);for(int i=1;i<=QQ;i++)ep[i]=ep[i-1]*e.c[0]; bp[0]=pt(1);bp[1]=e.c[1];bp[2]=e.c[1]*e.c[1];
  for(int k=0;k<=KK;k++)for(int i=0;i<=QQ;i++){ I s=pt(0); for(int m=0;m<=min(i,k);m++) s=s+(ep[i-m]*inv(pt(fc[i-m])))*(bp[k]*inv(pt(fc[k-m]*fc[m])))*B[k-m]; r.c[k*NB+idx(i,0)]=s; } return r; }
static J zpe(Ex e){return zpw(exv(e),e==E0);}
struct Fld{J S,Fu,Sv;Ex R;};                            // f = z^R S ; z d_z f = z^R Fu ; d_theta f = z^R Sv (region RM: f = S, f_a = Fu, f_b = Sv)
struct Bd{Ex a;J S,F1,F2;};                             // f = z^a S, first derivative z^{a+del}F1, second z^{a+del+1}F2
struct Acc{map<Ex,J> m[10],h;}; static int IJ[4][4]={{0,1,2,3},{1,4,5,6},{2,5,7,8},{3,6,8,9}};
static bool build(const Cell&C,bool box,bool boxs,int q,int kp,J out[10],J&hout){
  REG=C.r;END=C.end;TEND=C.T; SV=boxs?iv(-((-C.s0)+C.hs),C.s0+C.hs):pt(C.s0); DS=SV-rat(SREF,1000); const I half=pt(0.5),two=pt(2);
  I u=box?iv(-((-C.u0)+C.hu),C.u0+C.hu):pt(C.u0), v=box?iv(-((-C.v0)+C.hv),C.v0+C.hv):pt(C.v0);
  setqk(q+1,kp); const int q1_=q+1; J one=jc(pt(1)),zero=jc(pt(0)),z=one,cs=one,sn=zero,V=jc(v); V.c[idx(0,1)]=pt(1); if(!END){U_=jc(u);U_.c[idx(1,0)]=pt(1);} 
  if(C.r!=RM){ z=END?zpw(cc(pt(1)),false):jexp(U_); I c=icos(v),d=isin(v),a[4]={c,-d,-c,d},b[4]={d,c,-d,-c},f=pt(1); cs=zero; for(int k=0;k<=QQ;k++){ if(k>0)f=f*inv(pt(k)); cs.c[idx(0,k)]=a[k%4]*f; sn.c[idx(0,k)]=b[k%4]*f; } }
  J Lr=zero,LY=zero,LG,Wh,R2,r2,q1;
  if(C.r==RX){ R2=addc((two*(z*cs))+z*z,pt(1)); q1=addc(R2,pt(1)); LY=half*jlog(R2); LG=half*jlog(half*q1); Wh=(two*cs)+z; r2=one; }
  else if(C.r==R0||C.r==RI){ J z2=z*z; r2=addc(z2-(two*(z*cs)),pt(1)); q1=addc(z2,pt(1)); Lr=half*jlog(r2); LG=half*jlog(half*q1); Wh=C.r==R0?addc(z2,pt(-1)):addc(pt(-1)*z2,pt(1)); R2=one; }
  else { J am=addc(U_,pt(-1)),b2=V*V; r2=am*am+b2; R2=U_*U_+b2; q1=addc(R2,pt(1)); Lr=half*jlog(r2); LY=half*jlog(R2); LG=half*jlog(half*q1); Wh=addc(R2,pt(-1)); }
  // --- the fields F_a, F_b, F_c: grouped sums, then derivatives by differentiation of the Taylor polynomials
  static Fld FL[8]; J rG=pt(-1)*LG, LrG=Lr-LG, LyG=LY-LG;
  for(int f=0;f<8;f++){ Fam&F=FA[f]; if(!F.used)continue; if(C.r==RX?f==3:f>=6)continue; setqk(q1_,kp); Ex ref=F.ref[C.r]; if(C.r==RX&&f==6)ref=SL-(S_+E1); static J PJ[40],PD[40]; J S=zero;
    auto pw=[&](const J&L,const C3&e,Ex x)->J{ // exp(e L) z^x, x >= 0 on the whole interval of s
      J a=e*L; if(C.r==RM||x==E0)return jexp(a); if(!posex(x)){fprintf(stderr,"exponent difference not positive\n");exit(2);} if(!END){add(a,exv(x)*U_);return jexp(a);} return jexp(a)*zpe(x); };
    for(size_t i=0;i<F.js.size();i++)PJ[i]=pw(LyG,exv(F.js[i]),C.r==R0?F.js[i]-ref:E0); for(size_t i=0;i<F.ds.size();i++)PD[i]=pw(rG,exv(F.ds[i]),C.r==RI?F.ds[i]-ref:E0);
    for(Grp&g:F.g){ J L=exv(g.l)*LrG; if(g.k)add(L,pt(-2.0*g.k)*LG); J X=pw(L,cc(pt(1)),C.r==RX?g.l+(long)g.k*E1-ref:E0); for(int i=0;i<g.k;i++)X=X*Wh; J A=zero; int no=g.byD?F.ds.size():F.js.size();
      for(int o=0;o<no;o++){ bool any=false; J in; for(Sub&s:g.s)if((g.byD?s.d:s.j)==o){ if(!any){in=zero;any=true;} axpy(in,coef(T[s.t].c0,T[s.t].c1),g.byD?PJ[s.j]:PD[s.d]); } if(any)add(A,in*(g.byD?PD[o]:PJ[o])); }
      add(S,X*A); }
    setqk(q,kp); Fld&G=FL[f]; G.R=ref; G.S=cut(S,q1_); G.Fu=dx(S); G.Sv=dy(S); if(C.r!=RM)add(G.Fu,exv(ref)*G.S); }
  // --- geometry in the order q
  setqk(q,kp); if(!END)U_=cut(U_,q1_); z=cut(z,q1_);cs=cut(cs,q1_);sn=cut(sn,q1_);V=cut(V,q1_);Lr=cut(Lr,q1_);LY=cut(LY,q1_);LG=cut(LG,q1_);R2=cut(R2,q1_);r2=cut(r2,q1_);q1=cut(q1,q1_); one=jc(pt(1));zero=jc(pt(0));
  C3 n0=cc(pt(1))-cc(half)*(exv(SP_)-exv(S_)), s1=exv(S_+E1), NN=exv(SP_+E1), EE=exv(E_), hf=cc(half), un=cc(pt(1));
  J iR=zero,iq=jinv(q1),ir=zero,D1l=zero,D1j=zero,D1g=zero,D2l=zero,D2j=zero,D2g=zero,chi,X1,X2,K,irho,pr1,pr2,iRc,iqc,chm,qz,am; Ex ec,egc,ek,er=E0; const long del=C.r==RI?1:C.r==RM?0:-1; const Ex dl=del*E1, zz=C.r==RM?E0:E1; const bool tiny=C.r==RX&&(END||hi(u)<-14); J iRt,iqt,Ljt,Lgt,izz;
  if(C.r==RX){ iR=jinv(R2); qz=cs+z; J a=z*qz; D1l=one; D1j=a*iR; D1g=a*iq; iRc=qz*iR; iqc=qz*iq; J b=pt(-1)*sn; D2j=b*iR; D2g=b*iq;
    if(tiny){ double zm=END?hi(iexp(pt(-C.T))):hi(iexp(pt(hi(u)))); J zt=zero; double fz=zm; zt.c[0]=iv(0,zm); if(!END)for(int k=1;k<=QQ;k++){fz=fz/k;zt.c[idx(k,0)]=iv(0,fz);} J qt=cs+zt; J Rt=addc((two*(zt*cs))+zt*zt,pt(1)); J qq=addc(Rt,pt(1)); iRt=qt*jinv(Rt); iqt=qt*jinv(qq); Ljt=half*jlog(Rt); Lgt=half*jlog(half*qq); } else izz=jexp(pt(-1)*U_);
    J t=addc(z*z,pt(1)),lt=jlog(t),rt=jexp(half*lt),irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt),w=irt*jinv(addc(rt,pt(1))); chi=irt;ec=E0;X1=pt(-1)*i3;X2=zero;egc=E1;K=(n0*w)-i3;ek=E1;chm=pt(-1)*w; }
  else if(C.r==R0){ ir=jinv(r2); J zc=z-cs; D1l=(z*zc)*ir; D1j=one; D1g=(z*z)*iq; D2l=sn*ir; irho=jexp(pt(-1)*Lr); pr1=zc*irho; pr2=sn*irho; J t=addc(r2,pt(1)),lt=jlog(t),irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt),rt=jexp(half*lt); chi=irt;ec=E0;X1=pt(-1)*(i3*zc);X2=pt(-1)*(i3*sn);egc=E0;K=jexp(Lr)*((n0*(irt*jinv(addc(rt,pt(1)))))-i3);ek=E0; }
  else if(C.r==RI){ ir=jinv(r2); J c1=addc(pt(-1)*(z*cs),pt(1)),c2=z*sn; D1l=c1*ir; D1j=one; D1g=iq; D2l=sn*ir; irho=jexp(pt(-1)*Lr); er=E1; pr1=c1*irho; pr2=c2*irho; J t=r2+z*z,lt=jlog(t),irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt); chi=irt;ec=E1;X1=pt(-1)*(i3*c1);X2=pt(-1)*(i3*c2);egc=2*E1;K=(n0*(addc(pt(-1)*(z*irt),pt(1))*irho))-(z*(jexp(Lr)*i3));ek=E1; }
  else { ir=jinv(r2);iR=jinv(R2); am=addc(U_,pt(-1)); D1l=am*ir;D1j=U_*iR;D1g=U_*iq;D2l=V*ir;D2j=V*iR;D2g=V*iq; irho=jexp(pt(-1)*Lr);pr1=am*irho;pr2=V*irho; J t=addc(r2,pt(1)),lt=jlog(t),irt=jexp(pt(-0.5)*lt),i3=jexp(pt(-1.5)*lt),rt=jexp(half*lt); chi=irt;ec=E0;X1=pt(-1)*(i3*am);X2=pt(-1)*(i3*V);egc=E0;K=jexp(Lr)*((n0*(irt*jinv(addc(rt,pt(1)))))-i3);ek=E0; }
  Ex sg[4]; if(C.r==RX){sg[0]=-(S_+E1);sg[1]=-I0_;sg[2]=ET_-S_-3*E1;sg[3]=-(S_+E1)-ET1_;} else if(C.r==R0){Ex jd=S_+E1-E_-M_; sg[0]=sg[1]=-J0_;sg[2]=-J0_-2*E1;sg[3]=J0_-2*jd-2*E1;} else if(C.r==RI){sg[0]=sg[1]=M_;sg[2]=M_+2*E1;sg[3]=SP_+E1+ET2_;} else sg[0]=sg[1]=sg[2]=sg[3]=E0;
  if(C.r==RX||C.r==R0)for(int i=0;i<4;i++)sg[i]=sg[i]+SL; // factor w^{s-sref}
  Acc A; bool bad=false;
  auto P=[&](int i,int j,Ex e,const J&x,const C3&c){ Ex e2=C.r==RM?E0:2*e-sg[i]-sg[j]; if(!posex(e2)){bad=true; if(getenv("DBG"))fprintf(stderr,"region %d entry %d%d exponent %ld %ld\n",(int)C.r,i,j,e2.a,e2.b); return;} auto&m=A.m[IJ[i][j]]; auto it=m.find(e2); if(it==m.end())it=m.emplace(e2,jc(pt(0))).first; axpy(it->second,c,x); };
  // near x the variable is D = d_rho W-(n_0/rho)W, so W_rho = D+(n_0/rho)W
  auto Q=[&](int i,int j,Ex e,const J&x,const C3&c){ if(i>j)swap(i,j); P(i,j,e,x,c); if(C.r==RX&&i==0){ C3 w=c*n0; if(j==0){P(0,2,e-E1,x,w);P(2,2,e-2*E1,x,w*n0);} else if(j==2)P(2,2,e-E1,x,w+w); else P(2,j,e-E1,x,w);} };
  auto lin=[&](const Bd&f,const C3&c){ C3 h=c*hf; Q(0,3,f.a+dl,f.F1,h);Q(1,3,f.a+dl+zz,f.F2,h);Q(3,3,f.a+dl+egc,f.F1*X1,c); if(C.r!=RX)Q(3,3,f.a+dl+zz+egc,f.F2*X2,c); };
  auto tilde=[&](Ex j,Ex g)->J{ C3 cj=exv(j),cg=exv(g); if(tiny){ J L=cj*Ljt; axpy(L,cg,Lgt); J d=cj*iRt; axpy(d,cg,iqt); return d*jexp(L); } J L=cj*LY; axpy(L,cg,LG); return addc(jexp(L),pt(-1))*izz; }; // (F-1)/rho, F = |p|^j((1+|p|^2)/2)^{g/2}
  // sums of terms c rho^l |p|^j G^{g/2} (k = 0)
  struct Mo{Ex l,j,g;C3 c;Ex tl,tj,tg;}; /* exponents for the values and for the derivatives */ auto bundle=[&](const vector<Mo>&v)->Bd{ Bd B; bool first=true; for(const Mo&t:v){Ex a=C.r==RX?t.l:C.r==R0?t.j:-(t.l+t.j+t.g); if(first||a<B.a){B.a=a;first=false;}} if(C.r==RM)B.a=E0; B.S=zero; J Sl=zero,Sj=zero,Sg=zero;
    for(const Mo&t:v){ Ex a=C.r==RX?t.l:C.r==R0?t.j:-(t.l+t.j+t.g); C3 el=exv(t.tl),ej=exv(t.tj),eg=exv(t.tg); J L=exv(t.l)*Lr; axpy(L,exv(t.j),LY); axpy(L,exv(t.g),LG); Ex x=C.r==RM?E0:a-B.a; if(!posex(x)){bad=true;return B;} J F; if(x==E0)F=jexp(L); else if(!END){axpy(L,exv(x),U_);F=jexp(L);} else F=jexp(L)*zpe(x); axpy(B.S,t.c,F); axpy(Sl,t.c*el,F); axpy(Sj,t.c*ej,F); axpy(Sg,t.c*eg,F); }
    B.F1=(D1l*Sl)+(D1j*Sj)+(D1g*Sg); if(C.r==RX)B.F2=(D2j*Sj)+(D2g*Sg); else if(C.r==RM)B.F2=(D2l*Sl)+(D2j*Sj)+(D2g*Sg); else B.F2=D2l*Sl; return B; };
  const Ex ms1=SL-(S_+E1), jw=SL, gw=-2*SL; const C3 sig=exv(SL); // rho^{-s-1} w^{s-sref} = rho^{ms1} |p|^{jw} G^{gw/2}
  { J Lu=D1l+D1j-(two*D1g), Lt=C.r==RX?D2j-(two*D2g):C.r==RM?D2l+D2j-(two*D2g):D2l; if(C.r==RI)Lu=pt(-1)*Lu; if(C.r!=RM)Lt=z*Lt; // logarithmic derivatives of w
    for(int f=0;f<8;f++){ if(!FA[f].used||(C.r==RX?f==3:f>=6))continue; Fld&G=FL[f]; axpy(G.Fu,-sig,Lu*G.S); axpy(G.Sv,-sig,Lt*G.S); } }
  if(C.r==RX){ J om=jexp(sig*(LY-(two*LG))); P(0,0,ms1,om,s1);P(0,3,ms1+ek,om*K,s1);P(3,3,ms1+2*ek,om*(K*K),s1); J g=om*((s1*tilde(E_,E0))-((EE*iRc)*jexp(EE*LY))); Q(0,3,ms1,g,n0*hf);Q(3,3,ms1+egc,g*X1,n0);Q(1,3,ms1+E1,sn*tilde(E_-2*E1+jw,gw),n0*hf*EE); }
  else { Bd b=bundle({{ms1,jw,gw,un,-(S_+E1),E0,E0}}); const J*w[4]={&pr1,&pr2,&irho,&K}; Ex we[4]={E0,E0,er,ek}; C3 wc[4]={un,un,-n0,un}; for(int i=0;i<4;i++)for(int j=i;j<4;j++)P(i,j,b.a+we[i]+we[j],b.S*((*w[i])*(*w[j])),s1*wc[i]*wc[j]); lin(b,n0); Bd b2=bundle({{ms1,E_+jw,gw,un,-(S_+E1),E_,E0}}); lin(b2,-n0); }
  // --- H
  { vector<Mo> v,v0; for(const Term&t:T)if(t.ty=='H'){ C3 c=coef(t.c0,t.c1); Ex j0=E_-S_-E1-t.l-t.j-t.g; v.push_back({t.vl,t.vj,t.vg,c,t.l,t.j,t.g}); v0.push_back({t.vl,j0+SL,t.vg,c,t.l,j0,t.g}); }
    Bd h=bundle(v),h0=bundle(v0); if(bad){fprintf(stderr,"H: exponents\n");return false;} Q(0,0,h.a,h.S,un);Q(1,1,h.a,h.S,un); { Ex e2=C.r==RM?E0:2*h.a-2*sg[1]; if(!posex(e2))bad=true; A.h.emplace(e2,h.S); }
    Q(0,2,h.a+dl,h.F1,hf);Q(1,2,h.a+dl+zz,h.F2,hf); Q(0,3,h.a+egc,h.S*X1,un); if(C.r!=RX)Q(0,3,h.a+dl+ec,chi*h.F1,hf); Q(1,3,h.a+dl+zz+ec,chi*h.F2,hf); J gg=h.F1*X1,xx=X1*X1; if(C.r!=RX){Q(1,3,h.a+egc,h.S*X2,un); J g3=h.F2*X2; if(C.r!=RM)g3=z*g3; add(gg,g3); add(xx,X2*X2);}
    Q(2,3,h.a+dl+egc,gg,hf);Q(3,3,h.a+2*egc,h.S*xx,un);
    if(C.r!=RX){Q(3,3,h.a+dl+egc+ec,chi*gg,un);lin(h0,-un);}
    else { J y=chm*h.F1; Q(0,3,h.a+dl+2*E1,y,hf);Q(3,3,h.a+dl+2*E1+egc,y*X1,un); // chi H_rho-(H_0)_rho = (chi-1)H_rho+(H-H_0)_rho
      for(size_t i=0;i<v.size();i++){ const Mo&t=v[i];const Mo&t0=v0[i]; J w=exv(t.tl)*(tilde(t.j,t.g)-tilde(t0.j,t0.g)); J L=exv(t.j)*LY;axpy(L,exv(t.g),LG); J d=exv(t.tj)*iRc;axpy(d,exv(t.tg),iqc);add(w,d*jexp(L)); L=exv(t0.j)*LY;axpy(L,exv(t0.g),LG);d=exv(t0.tj)*iRc;axpy(d,exv(t0.tg),iqc);w=w-d*jexp(L); Q(0,3,t.l,w,t.c*hf);Q(3,3,t.l+egc,w*X1,t.c); }
      Q(1,3,h0.a+dl+zz,h0.F2,-hf); } }
  // --- F_a, F_b, F_c
  for(int f=0;f<8;f++){ if(!FA[f].used||(C.r==RX?f==3:f>=6))continue; Fld&G=FL[f]; int c1=(f==0||f==2||f==4)?1:0, row=f<2?2:(f==4||f==5)?-1:3; J c0,cc1,dv; Ex e0,e1,ed; bool has1=true;
    if(C.r==RX){ if(c1){c0=G.S;e0=G.R+E1;has1=false;dv=(NN*G.S)+G.Fu;ed=G.R;} else {c0=qz*G.S;e0=G.R;cc1=pt(-1)*(sn*G.S);e1=G.R;dv=(qz*G.Fu)-(sn*G.Sv)+(z*(NN*G.S));ed=G.R-E1;} }
    else if(C.r==R0){ if(!c1){c0=G.S;e0=G.R+E1;has1=false;dv=(NN*G.S)+G.Fu;ed=G.R;} else {J zc=z-cs;c0=zc*G.S;e0=G.R;cc1=sn*G.S;e1=G.R;dv=(zc*G.Fu)+(sn*G.Sv)+(z*(NN*G.S));ed=G.R-E1;} }
    else if(C.r==RI){ if(!c1){c0=G.S;e0=G.R-E1;has1=false;dv=(NN*G.S)-G.Fu;ed=G.R;} else {c0=addc(pt(-1)*(z*cs),pt(1))*G.S;e0=G.R-E1;cc1=(z*sn)*G.S;e1=G.R-E1;dv=(NN*G.S)-G.Fu+z*((cs*G.Fu)+(sn*G.Sv));ed=G.R;} }
    else { const J&a=c1?am:U_; c0=a*G.S;e0=E0;cc1=V*G.S;e1=E0;dv=(NN*G.S)+(a*G.Fu)+(V*G.Sv);ed=E0; }
    if(row<0){Q(3,3,ed,dv,un);continue;} Q(0,row,e0,c0,un); if(row==2)Q(2,2,ed,dv,un); else Q(2,3,ed,dv,un);
    if(has1){ if(!(C.r==RX&&f==6))Q(1,row,e1,cc1,un); else { // leading terms: sum c_k (|p|^{j_k}G^{g_k/2}-1)/rho, the constants cancel with the term of the weight |p|^e
          J t; if(!tiny)t=addC(G.S,-(n0*hf*EE))*izz; else { J a=zero,b=zero; for(int i:FA[6].t){ const Term&w=T[i]; C3 cj=exv(w.vj),cg=exv(w.vg),c=coef(w.c0,w.c1); J L=cj*Ljt;axpy(L,cg,Lgt); J F=jexp(L); axpy(a,c*cj,F);axpy(b,c*cg,F); } t=(iRt*a)+(iqt*b); } Q(1,3,ms1+E1,sn*t,-un); } } }
  if(bad){fprintf(stderr,"negative exponent: the scales do not fit\n");return false;}
  map<Ex,J> zp; auto half2=[&](Ex e)->const J&{ auto it=zp.find(e); if(it==zp.end())it=zp.emplace(e,zpw(hf*exv(e),e==E0)).first; return it->second; };
  for(int i=0;i<10;i++){ J r=zero; for(auto&kv:A.m[i]){ if(kv.first==E0)add(r,kv.second); else add(r,half2(kv.first)*kv.second); } out[i]=r; }
  hout=zero; for(auto&kv:A.h){ if(kv.first==E0)add(hout,kv.second); else add(hout,half2(kv.first)*kv.second); }
  return true; }
// ---------- positivity on a box; normalized variables in [-1,1]^3
static const int QP=8, NP=(QP+1)*(QP+2)/2; struct Poly{I c[11][3][NP];double rem[11];int q;};
static bool chol4(const I a[10]){ I L[4][4]; for(int j=0;j<4;j++){ I d=a[IJ[j][j]]; for(int k=0;k<j;k++) d=d-L[j][k]*L[j][k]; if(!(lo(d)>0))return false;
    volatile double x=lo(d),y=hi(d); fesetround(FE_TONEAREST); volatile double r1=sqrt(x),r2=sqrt(y); fesetround(FE_UPWARD); I r={-r1+r1*EPS,r2+r2*EPS}; I ri=inv(r); for(int i=j+1;i<4;i++){ I t=a[IJ[j][i]]; for(int k=0;k<j;k++) t=t-L[i][k]*L[j][k]; L[i][j]=t*ri; } } return true; }
static long nsub=0,maxdepth=0;
static void halve(const Poly&P,Poly&R,int dir,double sgn){ int q=P.q; R.q=q; memcpy(R.rem,P.rem,sizeof(P.rem)); I sg=pt(sgn); static const double p2[9]={1,0.5,0.25,0.125,0.0625,0.03125,0.015625,0.0078125,0.00390625};
  for(int e=0;e<11;e++){ if(dir==2){ for(int i=0;i<NP;i++){ I a=P.c[e][0][i],b=pt(0.5)*P.c[e][1][i],c=pt(0.25)*P.c[e][2][i]; R.c[e][0][i]=a+sg*b+c; R.c[e][1][i]=b+pt(2*sgn)*c; R.c[e][2][i]=c; } continue; }
    for(int k=0;k<3;k++)for(int o=0;o<=q;o++){ int n=q-o; I a[QP+1]; for(int i=0;i<=n;i++)a[i]=pt(p2[i])*P.c[e][k][dir==0?idx(i,o):idx(o,i)]; for(int m=0;m<n;m++)for(int i=n-1;i>=m;i--)a[i]=sgn>0?a[i]+a[i+1]:a[i]-a[i+1]; for(int i=0;i<=n;i++)R.c[e][k][dir==0?idx(i,o):idx(o,i)]=a[i]; } } }
static bool sub(const Poly&P,int dep){ nsub++; if(dep>maxdepth)maxdepth=dep; double B[11],bx=0,by=0,bs=0; int n=(P.q+1)*(P.q+2)/2; for(int e=0;e<11;e++){ double b=P.rem[e]; for(int k=0;k<3;k++)for(int i=(k==0?3:k==1?1:0);i<n;i++)b+=mag(P.c[e][k][i]); B[e]=b; }
  double beta=0; for(int i=0;i<4;i++){double r=0;for(int j=0;j<4;j++)r+=B[IJ[i][j]];beta=mx(beta,r);} const I*h0=P.c[10][0]; bool ok=lo(iv(-B[10],B[10])+iv(-1,1)*h0[1]+iv(-1,1)*h0[2]+iv(-1,1)*P.c[10][1][0]+h0[0])>0;
  if(ok)for(int c=0;c<8&&ok;c++){ I a[10],x=pt(c&1?1:-1),y=pt(c&2?1:-1),w=pt(c&4?1:-1); for(int e=0;e<10;e++)a[e]=P.c[e][0][0]+x*P.c[e][0][1]+y*P.c[e][0][2]+w*P.c[e][1][0]; for(int i=0;i<4;i++)a[IJ[i][i]]=a[IJ[i][i]]-pt(beta); ok=chol4(a); }
  if(ok)return true; if(dep>40||(beta<1e-11&&B[10]<1e-11))return false;
  for(int e=0;e<11;e++){ double w=(e==0||e==4||e==7||e==9)?1:2; double xy=mag(P.c[e][0][4]),xs=mag(P.c[e][1][1]),ys=mag(P.c[e][1][2]); bx+=w*(mag(P.c[e][0][3])+.5*(xy+xs)); by+=w*(mag(P.c[e][0][5])+.5*(xy+ys)); bs+=w*(mag(P.c[e][2][0])+.5*(xs+ys)); }
  int d=bx>=by&&bx>=bs?0:by>=bs?1:2; if(mx(bx,mx(by,bs))==0)return false; Poly*R=new Poly; halve(P,*R,d,-1); bool r=sub(*R,dep+1); if(r){halve(P,*R,d,1);r=sub(*R,dep+1);} delete R; return r; }
static long ncell=0; static double THR=4e-6,THS=2.5e-5; static int MAXLEV=9,Q3=4;
static bool cell(const Cell&C,int q,int lev=0){ ncell++; static J b[10],bh; static Poly PP; double rm[11]; memset(rm,0,sizeof(rm)); auto rowmax=[&](const double*r){double m=0;for(int i=0;i<4;i++){double x=0;for(int j=0;j<4;j++)x+=r[IJ[i][j]];m=mx(m,x);}return m;};
  double pu[QM+2],pv[QM+2]; pu[0]=pv[0]=1; for(int i=1;i<=q+1;i++){pu[i]=pu[i-1]*(C.end?0:C.hu);pv[i]=pv[i-1]*C.hv;} const double hs=C.hs,hs2=hs*hs;
  auto splits=[&]()->bool{ Cell A=C; A.hs=C.hs*0.5+1e-15; A.s0=C.s0-C.hs*0.5; if(!cell(A,q,lev+1))return false; A.s0=C.s0+C.hs*0.5; return cell(A,q,lev+1); };
  auto splituv=[&]()->bool{ Cell A=C; A.hv=C.hv/2; if(C.end){ A.v0=C.v0-A.hv; if(!cell(A,q,lev+1))return false; A.v0=C.v0+A.hv; return cell(A,q,lev+1); } A.hu=C.hu/2; for(int k=0;k<4;k++){ A.u0=(k&1)?C.u0+A.hu:C.u0-A.hu; A.v0=(k&2)?C.v0+A.hv:C.v0-A.hv; if(!cell(A,q,lev+1))return false; } return true; };
  Poly&P=PP; P.q=q; memset((void*)P.c,0,sizeof(P.c));
  // second derivative in s
  if(!build(C,false,true,Q3,2,b,bh))return false; double ws[11]; for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; double w=0; for(int i=0;i<=Q3;i++)for(int j=0;i+j<=Q3;j++){ I t=((pt(hs)*pt(hs))*(pt(pu[i])*pt(pv[j])))*x.c[2*NB+idx(i,j)]; P.c[e][2][idx(i,j)]=t; w+=t.h+t.n; } ws[e]=w; }
  if(rowmax(ws)>THS&&lev<MAXLEV)return splits();
  if(!build(C,true,true,Q3+1,2,b,bh))return false; for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; double r=0; for(int j=0;j<=Q3+1;j++)r+=hs2*mag(x.c[2*NB+idx(Q3+1-j,j)])*(pu[Q3+1-j]*pv[j]); rm[e]=r; }
  if(!build(C,true,false,q+1,1,b,bh))return false; for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; double r=rm[e]; for(int j=0;j<=q+1;j++)r+=(mag(x.c[idx(q+1-j,j)])+hs*mag(x.c[NB+idx(q+1-j,j)]))*(pu[q+1-j]*pv[j]); rm[e]=r; P.rem[e]=r; }
  double nr=rowmax(rm); if(nr>THR&&lev<MAXLEV)return splituv();
  if(!build(C,false,false,q,1,b,bh))return false; for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; for(int i=0;i<=q;i++)for(int j=0;i+j<=q;j++){ I w=pt(pu[i])*pt(pv[j]); P.c[e][0][idx(i,j)]=w*x.c[idx(i,j)]; P.c[e][1][idx(i,j)]=(pt(hs)*w)*x.c[NB+idx(i,j)]; } }
  bool ok=sub(P,0); if(ok||lev>=MAXLEV||(nr<1e-3*THR&&rowmax(ws)<1e-3*THS))return ok; return nr/THR>rowmax(ws)/THS?splituv():splits(); }
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(argc<9){printf("usage: verify_S certificate region(0 x,1 zero,2 infinity,3 middle,all) order du dv T layers_from layers_to layers [part parts]\n");return 2;} if(!load(argv[1])){printf("cannot use the certificate\n");return 2;}
  string mode=argv[2]; int q=atoi(argv[3]); double du=atof(argv[4]),dv=atof(argv[5]),TX=atof(argv[6]); int l0=atoi(argv[7]),l1=atoi(argv[8]),nl=atoi(argv[9]); int part=argc>10?atoi(argv[10]):0,parts=argc>11?atoi(argv[11]):1; long done=0,fail=0,cnt=0; const char*nm[4]={"x-end","0-end","infinity","middle"}; if(getenv("THR"))THR=atof(getenv("THR")); if(getenv("THS"))THS=atof(getenv("THS")); if(getenv("Q3"))Q3=atoi(getenv("Q3"));
  for(int L=l0;L<l1;L++){ double w=(SB-SA)/nl,hs=w/2+1e-12,s0=SA+(L+0.5)*w; long dL=done,fL=fail;
    for(int r=0;r<4;r++){ if(mode!="all"&&mode!=string(1,(char)('0'+r)))continue; long d0=done,s00=nsub,f0=fail,c0=ncell; if(r<3){ double top=-1.0; // z <= exp(-1)
        for(double u=top-du;;u-=2*du){ bool end=(u-du<-TX); for(double v=dv;v-dv<3.1416;v+=2*dv){ if((cnt++)%parts!=part)continue; Cell C={(Reg)r,end?0:u,end?0:du,v,dv,end,-(u+du),s0,hs}; done++; if(!cell(C,q)){fail++; if(fail<20)printf("FAIL region %s z=exp(%.4f) theta %.4f end %d s0 %.6f\n",nm[r],u,v,(int)end,s0);} } if(end)break; } }
      else { double h=dv; for(double a=-2.75+h;a-h<2.75;a+=2*h)for(double b=h;b-h<2.75;b+=2*h){ double amin=mx(0,fabs(a)-h),bmin=mx(0,b-h),bmax=b+h; double x1=fabs(a)+h,x2=fabs(a-1)+h; if(x1*x1+bmax*bmax<=0.3678*0.3678||x2*x2+bmax*bmax<=0.3678*0.3678||(-amin)*amin+(-bmin)*bmin<=-2.7183*2.7183)continue; if((cnt++)%parts!=part)continue; Cell C={RM,a,h,b,h,false,0,s0,hs}; done++; if(!cell(C,q)){fail++; if(fail<20)printf("FAIL region middle a %.4f b %.4f s0 %.6f\n",a,b,s0);} } }
      printf("layer %d s in [%.6f,%.6f] region %-9s cells %ld evaluations %ld boxes %ld failures %ld\n",L,s0-hs,s0+hs,nm[r],done-d0,ncell-c0,nsub-s00,fail-f0); fflush(stdout); }
    printf("%s layer %d of %d: s in [%.9f,%.9f], cells %ld, failures %ld\n",fail>fL?"NOT VERIFIED":(mode=="all"&&parts==1)?"VERIFIED":"verified part of",L,nl,s0-hs,s0+hs,done-dL,fail-fL); fflush(stdout); }
  printf("%s : cells %ld (evaluations %ld), boxes %ld, depth %ld, failures %ld\n",fail?"NOT VERIFIED":"VERIFIED",done,ncell,nsub,maxdepth,fail); return fail?1:0; }
