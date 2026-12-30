// Curated by Paata Ivanisvili
// Interval version of s3_planar_table.py (3.1) and s3_cover.py (3.7 (gamma)). Usage: g++ -O2 -o s3_iv s3_iv.cpp ; ./s3_iv
#include <cstdio>
#include <vector>
#include "iv.h"
using namespace std; typedef double D; static const D UK[6]={.6,.8,1.05,1.5,2.,3.4},QK[6]={1.855,1.83,1.80,1.76,1.70,1.6};
static I third(int a,int b){ return I(a)/I(b); }
static I Gp(I h){ I e=third(4,3); return (h*h*h-e*e*e)/I(3.)-(h*h-e*e)/I(2.); }
static D Ilow(D H){ const int N=20000; I e=third(4,3),L=I(H)-e,GH=Gp(I(H)); D S=0; I xo=e; for(int i=1;i<=N;i++){ I t=I(1.)-I((D)i)/I((D)N),x=I(H)-L*sqr(t); I v=sqrtI(maxI(I(0.),I(1.)-Gp(x)/GH)),w=x-xo; if(w.a>0) S=dn(S+dn(v.a*w.a)); xo=x; } return S; }
static I sn(I x){ return I(max(-1.,dn(sin(x.a))),min(1.,up(sin(x.b)))); }   // 0<=x<=pi/2
static I cs(I x){ return I(max(-1.,dn(cos(x.b))),min(1.,up(cos(x.a)))); }   // 0<=x<=pi
static D half(D l,D Y){ D u=up((I(Y)/I(l)).b),q=4./3-1e-15; for(int k=0;k<6;k++) if(u<=UK[k]){ q=QK[k]; break; } return (I(.5)*I(l)+I(.5)*sqrtI(sqr(I(l))+sqr(I(q)*I(Y)))).a; }
struct B{D v[8];};
static bool good(const B&b,bool&infeas){ D r1=b.v[0],r2=b.v[1],g1=b.v[2],g2=b.v[3],C1=b.v[4],C2=b.v[5],p1=b.v[6],p2=min(b.v[7],1.5707963267948966); infeas=false; I o(1.); I cg2=cs(I(g2)),cg1=cs(I(g1)),sg1=sn(I(g1)); 
  D t3=(I(.5)*cg2*(sn(I(C1))+I(2.)*cs(I(C2)/I(2.))*cs(I(p2)))-I(2.)*I(r2)).a; if(t3>0) return true;
  I den=cs(I(C2))+cs(I(min(2*p2,3.14159265358979))),num=cs(I(2.)*I(max(p1-g2,0.)))-cs(I(C2)); D mu=1./3+1e-15; if(den.a>1e-6) mu=min(mu,max(0.,(num/den).b)); D db=(I(2.)*cg1*I(mu)/(o+I(mu))).b; I t=(I(4.)-I(8.)*sqr(I(r1))-I(r1))/(I(3.)*I(r1)); D T=db<.999?min(1.,(t/(o-I(db))).b):1.;
  if(sg1.a>T){ infeas=true; return true; } I Y0=I(r1)*(cg1*sqrtI(maxI(I(0.),o-sqr(I(T))))+sg1*I(T))+sg1; D ym=(Y0/(o+I(.3516)*I(mu))).a,c2=cg2.a; I g3=I(g2)*I(g2)*I(g2)/I(24.); D b1=(I(half(c2,ym))-g3-I(2.)*I(r2)).a; if(b1>0) return true; return (I(half((cg2/(o+I(mu))).a,Y0.a))-I(2.)*I(r2)).a>0; }
int main(){ // planar table: H in [1.5,2.2]
  const int n=3500; D ok=1e9; vector<D> E(n+1); vector<I> g(n+1); for(int i=0;i<=n;i++){ D H=i==n?2.2:1.5+.7*i/n; E[i]=(third(4,3)+I(Ilow(H))).a; g[i]=third(8,81)/Gp(I(H)); } for(int k=0;k<6;k++){ I q(QK[k]),la=I(2.)/(I(1.)+sqrtI(I(1.)+sqr(q*I(UK[k])))); D m=1e9; for(int i=0;i<n;i++) m=min(m,(sqr(I(E[i]))-q*q*(I(1.)-la*g[i+1])).a); D m2=(third(16,9)+I(8.)/(I(3.)*I(UK[k]))-q*q).a,m3=(third(4,3)+third(2,3)*(I(2.2)-third(4,3))-q).a; printf("u<=%.2f q=%.3f: min(E^2-q^2(1-lam g))>=%.5f, 16/9+8/(3u)-q^2>=%.4f, H>=2.2: %.4f\n",UK[k],QK[k],m,m2,m3); ok=min(ok,min(m,min(m2,m3))); }
  printf("planar table %s\n",ok>0?"OK":"FAILED");
  D gm=acos(.42)+1e-9,PH=1.5707963267948968; vector<D> R={.5,.505},G,C,P; for(int i=1;i<24;i++) R.push_back(.505+(.5971-.505)*i/23); R.back()=.5971; for(int i=0;i<5;i++) G.push_back(.1*i/4); for(int i=1;i<=20;i++) G.push_back(.1+(gm-.1)*i/20); for(int i=0;i<5;i++) C.push_back(.1*i/4); for(int i=1;i<=20;i++) C.push_back(.1+(1.0471975511965979-.1)*i/20); C.back()=1.0471975511965979; for(int i=0;i<=16;i++) P.push_back(PH*i/16); P.back()=PH;
  vector<B> S; for(size_t i=0;i+1<R.size();i++) for(size_t j=0;j+1<G.size();j++) for(size_t k=0;k+1<C.size();k++) for(size_t l=0;l+1<P.size();l++) S.push_back({{R[i],R[i+1],G[j],G[j+1],C[k],C[k+1],P[l],P[l+1]}}); long tot=0,out=0; while(!S.empty()){ B b=S.back(); S.pop_back(); if(b.v[6]>min(b.v[5]/2+b.v[3],(3.1415926535897936-3*b.v[4])/2)+1e-9||(b.v[1]<=.505&&b.v[3]<=.1&&b.v[5]<=.1)){ out++; continue; } tot++; bool inf; if(good(b,inf)) continue; D w[4]={3*(b.v[1]-b.v[0]),b.v[3]-b.v[2],b.v[5]-b.v[4],.7*(b.v[7]-b.v[6])}; int k=0; for(int i=1;i<4;i++) if(w[i]>w[k]) k=i; if(w[k]<1e-5){ printf("FAIL\n"); return 1; } B c=b; D m=.5*(b.v[2*k]+b.v[2*k+1]); b.v[2*k+1]=m; c.v[2*k]=m; S.push_back(b); S.push_back(c); }
  printf("covering 3.7(gamma): %ld boxes, no exception (%ld boxes outside the region)\n",tot,out); }
