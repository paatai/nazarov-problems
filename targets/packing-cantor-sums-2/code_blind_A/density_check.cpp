// Curated by Paata Ivanisvili
// Finite-scale checks for blind_reconstruction_A.md (floating point; evidence only, not part of any proof).
// nu^lambda = law of X + lambda Y, X ~ mu_a, Y ~ mu_b.  nu^lambda(B(z,r)) is bracketed by enumerating the rectangles
// I x I' (generations i, j) whose image c_u + lambda c_v + [0, a^i + lambda b^j] meets B(z,r); refinement stops at size <= r/64.
// Checks (counts of violations printed):
//  (R1)  nu^lambda(B(z,r)) >= 4^{-1-s} lambda^{-d_b} (2r)^s for z in K_lambda;
//  (L2)  nu^lambda(B(z,r)) >= 1/2 nu^{lambda/a}(B(z',r/a)) and >= 1/2 nu^{lambda b}(B(z'',r)), z', z'' as in Lemma 2;
//  (4.3) for lambda = 1: nu(B(z,a^n)) <= a^{ns} M_n and nu(B(z,3a^n)) >= a^{ns} M_n / 2, M_n counted from the definition;
//  (R3)  illustration: quantiles over random points of  lambda^{d_b} min over r in [a^N2, a^N1] of nu^lambda(B(z,r))/(2r)^s.
// usage: ./density_check a b points N1 N2 seed lambda1 lambda2 ...
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
typedef long double ld;
struct Br{ ld lo,hi; };
struct Pr{ ld a,b,lam; ld pa[80],pb[80];
  Pr(ld A,ld B,ld L):a(A),b(B),lam(L){ pa[0]=pb[0]=1; for(int i=1;i<80;i++){pa[i]=pa[i-1]*a;pb[i]=pb[i-1]*b;} } };
void rec(const Pr&P,ld c,int i,int j,ld z,ld r,ld eps,ld m,Br&o){
  ld w=P.pa[i]+P.lam*P.pb[j]; if(c>z+r||c+w<z-r) return;
  if(c>=z-r&&c+w<=z+r){o.lo+=m;o.hi+=m;return;}
  if(w<=eps){o.hi+=m;return;}
  if(P.pa[i]>=P.lam*P.pb[j]){ rec(P,c,i+1,j,z,r,eps,m/2,o); rec(P,c+(1-P.a)*P.pa[i],i+1,j,z,r,eps,m/2,o);}   // digit i of X
  else { rec(P,c,i,j+1,z,r,eps,m/2,o); rec(P,c+P.lam*(1-P.b)*P.pb[j],i,j+1,z,r,eps,m/2,o);} }
Br nu(const Pr&P,ld z,ld r){ Br o{0,0}; rec(P,0,0,0,z,r,r/64,1,o); return o; }
int Mcount(const Pr&P,ld z,int n,int k,ld c,int i,int j){ // rectangles of generations (n,k) whose image is within a^n of z
  ld w=P.pa[i]+P.lam*P.pb[j]; ld t=P.pa[n]; if(c-z>t||z-(c+w)>t) return 0;
  if(i==n&&j==k) return 1;
  int s=0; if(i<n&&(j==k||P.pa[i]>=P.lam*P.pb[j])){ s+=Mcount(P,z,n,k,c,i+1,j)+Mcount(P,z,n,k,c+(1-P.a)*P.pa[i],i+1,j);}
  else { s+=Mcount(P,z,n,k,c,i,j+1)+Mcount(P,z,n,k,c+P.lam*(1-P.b)*P.pb[j],i,j+1);} return s; }
int main(int argc,char**v){
  ld a=strtold(v[1],0),b=strtold(v[2],0); int pts=atoi(v[3]),N1=atoi(v[4]),N2=atoi(v[5]); mt19937_64 R(atoi(v[6]));
  double da=log(2)/log(1/(double)a),db=log(2)/log(1/(double)b),s=da+db; printf("a=%.6g b=%.6g d_a=%.4f d_b=%.4f s=%.4f alpha=log a/log b=%.6f\n",(double)a,(double)b,da,db,s,(double)(logl(a)/logl(b)));
  for(int q=7;q<argc;q++){ ld lam=strtold(v[q],0); Pr P(a,b,lam),Pa(a,b,lam/a),Pb(a,b,lam*b); long nR1=0,nL2a=0,nL2b=0,n43=0,tests=0; vector<double> mins,minw; double worst=1e9;
    double lowR1=pow(4,-1-s)*pow(lam,-db);
    for(int t=0;t<pts;t++){ int D=40; vector<int> w(D),u(D); for(auto&x:w)x=R()&1; for(auto&x:u)x=R()&1;
      auto val=[&](const vector<int>&d,ld r,int from){ ld x=0,p=1; for(int i=from;i<D;i++){x+=d[i]*(1-r)*p;p*=r;} return x; };
      ld x=val(w,a,0),y=val(u,b,0),z=x+lam*y; ld zp=val(w,a,1)+(lam/a)*y, zs=x+lam*b*val(u,b,1); double mn=1e9,mw=1e9;
      for(int n=N1;n<N2;n++) for(int g=0;g<8;g++){ ld r=powl(a,n+g/8.0L); Br o=nu(P,z,r); double den=powl(2*r,s); tests++;
          Br oa=nu(Pa,zp,r/a),ob=nu(Pb,zs,r),oi=nu(P,z,r*(1+1e-9L)); // oi: slightly larger ball, avoids ties at cell ends
          double rho=(double)(o.hi/den); mn=min(mn,rho); worst=min(worst,rho/lowR1); if(n>=N2-3) mw=min(mw,rho);
          if(o.hi<lowR1*den*(1-1e-9)) nR1++;
          if(oi.hi<0.5*oa.lo) nL2a++;
          if(oi.hi<0.5*ob.lo) nL2b++; }
      mins.push_back(mn*pow((double)lam,db)); minw.push_back(mw*pow((double)lam,db));
      if(lam==1) for(int n=1;n<N2;n++){ int k=0; ld pb=1; while(pb>P.pa[n]*(1+1e-15L)){pb*=b;k++;} int M=Mcount(P,z,n,k,0,0,0); double an=powl(P.pa[n],s); Br o1=nu(P,z,P.pa[n]),o3=nu(P,z,3*P.pa[n]);
          if(o1.lo>an*M*(1+1e-9)||o3.hi<0.5*an*M*(1-1e-9)) n43++; } }
    sort(mins.begin(),mins.end()); sort(minw.begin(),minw.end()); auto Q=[&](double f){return mins[(size_t)(f*(mins.size()-1))];}; auto W=[&](double f){return minw[(size_t)(f*(minw.size()-1))];};
    printf("lambda=%-7.4f %ld balls: violations R1 %ld, Lemma2(a) %ld, Lemma2(b) %ld, (4.3) %ld; smallest ratio to the R1 bound %.3f\n",(double)lam,tests,nR1,nL2a,nL2b,n43,worst);
    printf("     lambda^{d_b} * min_{r in [a^%d,a^%d]} density: quantiles 5%% %.4f  25%% %.4f  50%% %.4f  75%% %.4f  95%% %.4f\n",N2,N1,Q(.05),Q(.25),Q(.5),Q(.75),Q(.95));
    printf("     same with r in [a^%d,a^%d] only:                          5%% %.4f  25%% %.4f  50%% %.4f  75%% %.4f  95%% %.4f\n",N2,N2-3,W(.05),W(.25),W(.5),W(.75),W(.95)); fflush(stdout); }
}
