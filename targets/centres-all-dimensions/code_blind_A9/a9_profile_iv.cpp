// Curated by Paata Ivanisvili
// Finite statement (P) ([T] 5.3) for d=8,9 and general gamma, interval arithmetic with outward rounding (iv.h).
// Usage: g++ -O2 -o a9_profile_iv a9_profile_iv.cpp ; ./a9_profile_iv d s_num s_den N gamma_num gamma_den
#include <cstdio>
#include <cstdlib>
#include <vector>
#include "iv.h"
using namespace std; typedef double D;
static int d,n; static I al,Ed,En,kn,dr,S,o(1.); static vector<D> sg,gl;
static I Em(int m){ I e=(m%2)?al:sqrtI(PII/I(2.)); for(int j=(m%2)?1:2;j<m;j+=2) e=e*I(j+1)/I(j); return e; }
static I Gam(I s){ // Gamma_0(s)=E_d k_n (s int_0^p cos^n - (1-cos^n p)/n), p=arctan s
  I c=inv(sqrtI(o+sqr(s))),q=s*c,p=atanI(s),C=(n%2)?q:p; for(int j=(n%2)?3:2;j<=n;j+=2) C=powI(c,j-1)*q/I(j)+I(j-1)/I(j)*C; return Ed*kn*(s*C-(o-powI(c,n))/I(n)); }
static D invU(D y){ size_t i=lower_bound(gl.begin(),gl.end(),y)-gl.begin(); return i<sg.size()?sg[i]:INFINITY; }  // upper bound of Gamma_0^{-1}(y)
static I f1(I z,I k,I c){ return powI(z,n-1)*(k-c*z); }                         // unimodal in z for c>0
static I cx(I x){ return I(d)/I(n)*(o-I(2.)*S+I(2.)*S*inv(powI(x,n))); }         // (d/n)(1-s+s(2x^{-n}-1))
static I fx(I xa,I xb,I k){ I a=o-I(2.)*S; return powI(xa,n-1)*k-I(d)/I(n)*(maxI(a*powI(xa,n),a*powI(xb,n))+I(2.)*S); } // lower bound of x^{n-1}(k-c(x)x) on [xa,xb]
static D bottom(D r1,D r2,D c2,I k,bool&inf){ // x in [0,x1]
  I x1=o-inv(I(d)),c=I(d)/I(n)*(o-S); const int NX=400; D T=0; for(int i=0;i<NX;i++){ D xa=x1.b*i/NX,xb=x1.b*(i+1)/NX; D V=INFINITY; if(r1>0) V=up((I(up(1-xa))/I(r1)*I(invU((I(c2)*I(r1)/I(up(1-xa))).b))).b);
    if(V<xa-1e-12){ inf=true; return 0; } D Z=max(min(up((d-1)*up(1-xa)),V),xb),w=max(0.,(I(d)*(o-I(xb))-o).a); I kap=isinf(r2)?I(0.):S*I(w)/I(r2);
    D v=min(min(f1(I(xa),k,c).a,f1(I(xb),k,c).a),(f1(I(Z),k,c)+maxI(I(0.),powI(I(Z),n-1)-powI(I(xb),n-1))*kap).a); T=dn(T+(I(v)*(I(xb)-I(xa))).a); } return T; }
static D topcell(D ua,D ub,D V,D kap,I k){ // x=1-u, u in [ua,ub]; V upper bound of V(u); kap lower bound of s(1-du)/rho
  I xa=o-I(ub),xb=o-I(ua),c=cx(xa); D zl=dn((d-1)*ua); I K(kap); D v=(f1(I(zl),k,c)+K*maxI(I(0.),powI(xa,n-1)-powI(I(zl),n-1))).a;
  if(V>xa.a) v=min(v,fx(xa,xb,k).a); if(V<xb.b) v=min(v,(f1(I(V),k,c)+K*maxI(I(0.),powI(xa,n-1)-powI(I(V),n-1))).a); return v; }
static D That(D r1,D r2,D c1,D c2,const vector<D>&u,bool&inf){ inf=false; I k=dr*I(c1); D T=0;
  for(size_t j=0;j+1<u.size();j++){ D ua=u[j],ub=u[j+1]; D V=up((I(ub)/I(r1)*I(invU((I(c2)*I(r1)/I(ub)).b))).b); if(V<(d-1)*ub*(1-1e-12)-1e-12){ inf=true; return 0; }
    D kap=isinf(r2)?0.:max(0.,(S*(o-I(d)*I(ub))/I(r2)).a); T=dn(T+(I(topcell(ua,ub,V,kap,k))*(I(ub)-I(ua))).a); }
  return dn(T+bottom(r1,r2,c2,k,inf)); }
static D That0(D r2,D c1,D c2){ // all 0<rho<=r2
  I k=dr*I(c1); D T=0; vector<D> u(1,0.); const int M=800; for(int i=0;i<=M;i++) u.push_back(1e-5*pow((1./d)/1e-5,(D)i/M)); u.back()=1./d;
  // for u>=um the bound V is only used as V<=infinity; for the layer u<=rho*se the gain is computed in sigma=u/rho
  for(size_t j=0;j+1<u.size();j++){ D ua=u[j],ub=u[j+1]; D kap=max(0.,(S*(o-I(d)*I(ub))/I(r2)).a); I xa=o-I(ub),xb=o-I(ua),c=cx(xa); D zl=dn((d-1)*ua); D v=min((f1(I(zl),k,c)+I(kap)*maxI(I(0.),powI(xa,n-1)-powI(I(zl),n-1))).a,fx(xa,xb,k).a); T=dn(T+(I(v)*(I(ub)-I(ua))).a); }
  bool inf=false; return dn(T+bottom(0,r2,c2,k,inf)); }
static D layer(D r2,D c1,D c2){ // lower bound of the extra gain int [f(min(x,V))-f(x)] over the layer V<x, uniformly in rho<=r2; f(V)-f(x)>=(kap-k)(x^{n-1}-V^{n-1})+c(x^n-V^n)>=(kap-k)(..), kap=s(1-du)/rho, dx=rho dsigma
  I k=dr*I(c2); D T=0,se=1./(2*d*r2); const int M=3000; for(int i=0;i<M;i++){ D sa=1e-4*pow(se/1e-4,(D)i/M),sb=1e-4*pow(se/1e-4,(D)(i+1)/M); D V=up((I(sb)*I(invU((I(c2)/I(sb)).b))).b); I g=maxI(I(0.),powI(o-I(r2)*I(sb),n-1)-powI(I(V),n-1))*(S*(o-I(d)*I(r2)*I(sb))-I(r2)*k)*(I(sb)-I(sa)); if(g.a>0) T=dn(T+g.a); } return T; }
int main(int ac,char**av){ d=atoi(av[1]); n=d-1; S=I(atoi(av[2]))/I(atoi(av[3])); int N=atoi(av[4]); al=sqrtI(I(2.)/PII); Ed=Em(d); En=Em(n); I W=((n-1)%2)?o:PII/I(2.); for(int j=((n-1)%2)?3:2;j<=n-1;j+=2) W=W*I(j-1)/I(j); kn=inv(W);
  I gm=I(atoi(av[5]))/I(atoi(av[6])),r=(I(d-2)/I(2*d)-inv(I(2.)*gm))/al; dr=I(d)*r; I x1=o-inv(I(d)),tau=I(n)*((o-powI(x1,d))/I(d)-x1*(o-powI(x1,n))/I(n)); if(!((r*al/I(2.)-S*tau).a>0)){ printf("s too large\n"); return 1; }
  for(int i=0;i<=120000;i++){ D s=2e-3*pow(1e7/2e-3,i/120000.),g=Gam(I(s)).a; if(!gl.empty()) g=max(g,gl.back()); sg.push_back(s); gl.push_back(g); }
  D CM=up((I(d-1)*En).b)+1e-9,R0=2e-3,R1=50; vector<D> R(1,0.); for(int i=0;i<=N;i++) R.push_back(R0*pow(R1/R0,(D)i/N)); R.push_back(INFINITY); long cells=0,infc=0; D mn=1e9;
  for(size_t i=0;i+1<R.size();i++){ D r1=R[i],r2=R[i+1]; vector<D> u; if(r1>0){ D lo=min(r1*1e-2,1e-3); u.push_back(0.); for(int j=0;j<=500;j++) u.push_back(lo*pow(1./d/lo,j/500.)); u.back()=1./d; }
    vector<pair<D,D>> Q; const int M=100; for(int j=0;j<M;j++) Q.push_back({CM*j/M,j+1==M?CM:CM*(j+1)/M});
    while(!Q.empty()){ auto c=Q.back(); Q.pop_back(); bool inf=false; D c2=max(c.second,1e-9),T=r1>0?That(r1,r2,c.first,c2,u,inf):dn(That0(r2,c.first,c2)+layer(r2,c.first,c2)); cells++; if(inf){ infc++; continue; } if(T>1e-6){ mn=min(mn,T); continue; }
      if(c.second-c.first<1e-4){ printf("FAIL rho [%g,%g] chi [%g,%g] T=%g\n",r1,r2,c.first,c.second,T); return 1; } D m=.5*(c.first+c.second); Q.push_back({c.first,m}); Q.push_back({m,c.second}); } }
  if(!((S/(I(2.)*I(R0))-dr*I(CM)).a>0)){ printf("layer condition fails\n"); return 1; }
  printf("d=%d s=%s/%s gamma=%s/%s dr in [%.12f,%.12f] E_n=%.10f: all rho>0, chi in [0,%.4f]: %zu rho-cells, %ld cells (%ld not admissible), no exception, smallest accepted lower bound %.3g\n",d,av[2],av[3],av[5],av[6],dr.a,dr.b,En.a,CM,R.size()-1,cells,infc,mn); }
