// Curated by Paata Ivanisvili : test of the interval class of own_inner.cpp (compared with exact fractions)
#include <bits/stdc++.h>
#include <cfenv>
using namespace std; typedef double D;
struct I{D l,n;}; // [l,-n]
static inline I mk(D a,D b){return {a,-b};} static inline I pt(D a){return {a,-a};}
static inline I operator+(I a,I b){return {a.l+b.l,a.n+b.n};} static inline I operator-(I a,I b){return {a.l+b.n,a.n+b.l};} static inline I neg(I a){return {a.n,a.l};}
static inline D mn(D a,D b){return a<b?a:b;}
static inline I operator*(I a,I b){ const D al=a.l,an=a.n,bl=b.l,bn=b.n; // products of end points, each rounded down
  const D l=mn(mn(al*bl,(-al)*bn),mn((-an)*bl,an*bn)); const D n=mn(mn((-al)*bl,al*bn),mn(an*bl,(-an)*bn)); return {l,n}; }
static inline I sc(D c,I a){return {c*a.l,c*a.n};} // c>=0 exact

int main(){ fesetround(FE_DOWNWARD); mt19937_64 g(7); uniform_real_distribution<double> U(-1,1),E(-30,30); auto r=[&](){return U(g)*exp2(E(g));};
 for(int q=0;q<60000;q++){ D a=r(),b=r(),c=r(),d=r(); if(a>b)swap(a,b); if(c>d)swap(c,d); I x=mk(a,b),y=mk(c,d); I s=x+y,m=x-y,p=x*y; D du=fabs(a)+1e-9; D iv_l=1/du,iv_u=-(-1/du); printf("%a %a %a %a %a %a %a %a %a %a %a %a %a\n",a,b,c,d,s.l,-s.n,m.l,-m.n,p.l,-p.n,du,iv_l,iv_u); } }
