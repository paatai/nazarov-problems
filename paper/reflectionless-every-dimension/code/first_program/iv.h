// Curated by Paata Ivanisvili
// Interval arithmetic (pairs [-n,h], rounding mode always "upward") and jets in (u,v,delta); the interval class is the one of verify_S.cpp (constructor R).
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <immintrin.h>
#pragma STDC FENV_ACCESS ON
using namespace std;
static const double EPS=1.0/(1LL<<50);                  // relative error bound used for exp and log of the C library (4 units in the last place)
struct alignas(16) I{double n,h;};                      // the interval [-n,h]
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
static inline I operator/(I a,I b){return a*inv(b);}
static inline double lo(I a){return -a.n;} static inline double hi(I a){return a.h;}
static inline double mag(I a){return mx(fabs(a.n),fabs(a.h));}
static I iexp(I a){ volatile double x=-a.n,y=a.h; fesetround(FE_TONEAREST); volatile double l=exp(x),u=exp(y); fesetround(FE_UPWARD); double n=(-l)+l*EPS; if(n>0)n=0; return {n,u+u*EPS+5e-324}; }
static I ilog(I a){ volatile double x=-a.n,y=a.h; if(!(x>0)){fprintf(stderr,"log of a nonpositive number\n");exit(2);} fesetround(FE_TONEAREST); volatile double l=log(x),u=log(y); fesetround(FE_UPWARD); return {-l+fabs(l)*EPS+1e-300,u+fabs(u)*EPS+1e-300}; }
static inline I sqr(I a){ I b=a*a; if(b.n>0)b.n=0; return b; }
static inline bool isz(I a){return a.n==0&&a.h==0;}
// ---------- jets: monomials u^i v^j delta^k, i+j <= QQ, k <= KK
static const int QM=9,KM=2,NXY=(QM+1)*(QM+2)/2,NCM=NXY*(KM+1);
static inline int idx(int i,int j){int d=i+j;return d*(d+1)/2+j;}
struct Tr{unsigned char a,b,c;};
struct Tab{int nb,nc;vector<int> dg;vector<Tr> mt;vector<int> beg;};
static Tab TB[QM+1][KM+1]; static const Tab*TT; static int NB,NC,QQ,KK;
static void setqk(int q,int k){TT=&TB[q][k];NB=TT->nb;NC=TT->nc;QQ=q;KK=k;}
static void initjets(){ for(int q=0;q<=QM;q++)for(int k=0;k<=KM;k++){ Tab&t=TB[q][k]; vector<int> ex,ey,ek; t.nb=(q+1)*(q+2)/2; t.nc=t.nb*(k+1); for(int c=0;c<=k;c++)for(int d=0;d<=q;d++)for(int j=0;j<=d;j++){t.dg.push_back(d+c);ex.push_back(d-j);ey.push_back(j);ek.push_back(c);}
    for(int a=0;a<t.nc;a++)for(int b=0;b<t.nc;b++){int i=ex[a]+ex[b],j=ey[a]+ey[b],c=ek[a]+ek[b]; if(i+j<=q&&c<=k)t.mt.push_back({(unsigned char)a,(unsigned char)b,(unsigned char)(c*t.nb+idx(i,j))});}
    stable_sort(t.mt.begin(),t.mt.end(),[&](Tr x,Tr y){return t.dg[x.c]<t.dg[y.c];}); t.beg.assign(q+k+2,0); for(int d=0;d<=q+k+1;d++){int p=0;while(p<(int)t.mt.size()&&t.dg[t.mt[p].c]<d)p++;t.beg[d]=p;} } }
struct J{I c[NCM]; J(){} J(const J&o){memcpy((void*)c,(const void*)o.c,NC*sizeof(I));} J&operator=(const J&o){if(this!=&o)memcpy((void*)c,(const void*)o.c,NC*sizeof(I));return *this;}};
static J jc(I a){J r;for(int k=0;k<NC;k++)r.c[k]={0,0};r.c[0]=a;return r;}
static J operator+(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]=a.c[k]+b.c[k];return r;}
static J operator-(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]=a.c[k]-b.c[k];return r;}
static J operator*(I s,const J&a){J r;for(int k=0;k<NC;k++)r.c[k]=s*a.c[k];return r;}
static J operator*(const J&a,const J&b){J r;for(int k=0;k<NC;k++)r.c[k]={0,0};for(const Tr&t:TT->mt)mac(r.c[t.c],a.c[t.a],b.c[t.b]);return r;}
struct C3{I c[3];};                                     // polynomial in delta, the terms delta^k with k > KK are ignored
static C3 cc(I a){return {{a,pt(0),pt(0)}};}
static C3 lin(I a,I b){return {{a,b,pt(0)}};}
static C3 operator+(const C3&a,const C3&b){return {{a.c[0]+b.c[0],a.c[1]+b.c[1],a.c[2]+b.c[2]}};}
static C3 operator-(const C3&a){return {{-a.c[0],-a.c[1],-a.c[2]}};}
static C3 operator-(const C3&a,const C3&b){return a+(-b);}
static C3 operator*(const C3&a,const C3&b){return {{a.c[0]*b.c[0],a.c[0]*b.c[1]+a.c[1]*b.c[0],a.c[0]*b.c[2]+a.c[1]*b.c[1]+a.c[2]*b.c[0]}};}
static C3 operator*(I s,const C3&b){return {{s*b.c[0],s*b.c[1],s*b.c[2]}};}
static C3 cinv(const C3&a){ I z=inv(a.c[0]),z1=-(a.c[1]*z*z); return {{z,z1,-((a.c[1]*z1+a.c[2]*z)*z)}}; }
static C3 cexp(const C3&a){ I e=iexp(a.c[0]); return {{e,a.c[1]*e,(a.c[2]+pt(0.5)*sqr(a.c[1]))*e}}; }
static void axpy(J&r,const C3&s,const J&a){ for(int p=0;p<=KK;p++){ if(isz(s.c[p]))continue; I w=s.c[p]; for(int k=0;k+p<=KK;k++){ I*x=r.c+(k+p)*NB; const I*y=a.c+k*NB; for(int i=0;i<NB;i++)mac(x[i],w,y[i]); } } }
static J operator*(const C3&s,const J&a){J r=jc(pt(0));axpy(r,s,a);return r;}
static J addC(const J&a,const C3&s){J r=a;for(int k=0;k<=KK;k++)r.c[k*NB]=r.c[k*NB]+s.c[k];return r;}
static J jexp(const J&x){J e=jc(iexp(x.c[0])),xd; for(int k=0;k<NC;k++)xd.c[k]=pt(TT->dg[k])*x.c[k]; const Tr*m=TT->mt.data(); for(int d=1;d<=QQ+KK;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(int p=TT->beg[d];p<TT->beg[d+1];p++)if(m[p].a)mac(acc[m[p].c],xd.c[m[p].a],e.c[m[p].b]); I dd=inv(pt(d)); for(int k=0;k<NC;k++)if(TT->dg[k]==d)e.c[k]=acc[k]*dd; } return e;}
static J jlog(const J&x){J y=jc(ilog(x.c[0]));I x0=inv(x.c[0]); const Tr*m=TT->mt.data(); for(int d=1;d<=QQ+KK;d++){ I acc[NCM];for(int k=0;k<NC;k++)acc[k]={0,0}; for(int p=TT->beg[d];p<TT->beg[d+1];p++)if(m[p].a&&m[p].b)mac(acc[m[p].c],pt(TT->dg[m[p].a])*y.c[m[p].a],x.c[m[p].b]); I dd=inv(pt(d)); for(int k=0;k<NC;k++)if(TT->dg[k]==d)y.c[k]=(x.c[k]-acc[k]*dd)*x0; } return y;}
