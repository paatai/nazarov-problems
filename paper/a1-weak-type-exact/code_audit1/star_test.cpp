// Curated by Paata Ivanisvili
// Audit 1: random test of (11.10) [the inequality for one jump in Lemma 11.5], and of convexity of Lambda_alpha, 113-bit arithmetic.
#include <bits/stdc++.h>
#include <quadmath.h>
using namespace std; typedef __float128 Q4; int d; Q4 vp,rho,eta,del,bet,kap,B0,C1,d1,g0,al0;
Q4 mn(Q4 a,Q4 b){return a<b?a:b;} Q4 mx(Q4 a,Q4 b){return a>b?a:b;} Q4 g(int n){return 1+1/(n+eta);} Q4 ab(Q4 a){return a<0?-a:a;}
Q4 yn(int n,Q4 x){Q4 G=g(n); return x*G<=1?G*x*x-2*x:-1/G;}
Q4 Y(Q4 x,Q4 b){ if(b<=0)return 0; Q4 Bn=B0; int n=0; while(Bn*rho>=b&&n<4000){Bn*=rho;n++;} Q4 lo=Bn*rho,t=(b-lo)/(Bn-lo); return t*Bn*yn(n,x)+(1-t)*lo*yn(n+1,x);}
Q4 Lc(Q4 c,Q4 a,Q4 b){ if(mn(a,b)<=0)return ab(a-b)/2; if(mx(a,b)<=2*c)return (a+b)/2-a*b/(4*c); return c*mn(a,b)/mx(a,b)+ab(a-b)/2; }
Q4 e(Q4 t){return t<=2*d1?t-t*t/(4*d1):d1;}
Q4 Lam(Q4 al,Q4 a,Q4 b){ Q4 L=Lc(1,a,b); if(al<=0)return L; Q4 c=1+kap*al/2,l=Lc(c,a,b),F2=l-kap*al*bet/16,r=mx(L,F2); if(a>=0&&a<=1&&b>=0){ Q4 F1=l-kap*al*bet*a/8; if(b<=B0)F1+=kap*al*al*Y(a/al,b)/16; else F1+=kap*al*al*B0*yn(0,a/al)/16+kap*al*C1*a*e(b-B0)/16; r=mx(r,F1);} return r; }
int main(){ mt19937_64 R(7); auto U=[&](){return (Q4)uniform_real_distribution<double>(0,1)(R);}; for(d=1;d<=3;d++)for(int par=0;par<3;par++){ vp=1/(Q4)(1<<d); rho=1-vp; eta=par==0?.3:par==1?1:.1; del=mn(vp,par==1?.05:.3); bet=par==2?.125:.05; kap=par==0?.5:par==1?.9:.05; B0=2+del; C1=1<<(d+1); d1=bet/(2*C1); g0=1+1/eta; Q4 c1=bet/2*powq(Q4(.5)-1/(2+del/2),2);
   al0=mn(mn(del/4,powq(2,-2*d-6)*bet),mn(mn(powq(4,-d)/(24*g0),bet/(8*g0)),c1/g0)); double worst=1e9,wc=1e9; long cnt=0;
   for(long it=0;it<1500000;it++){ Q4 al=al0*(U()<.3?1:U()),a=al*powq(U(),1+2*U()),ap=a+(al-a)*powq(U(),1+3*U()),bp=al*(U()<.2?-powq(10,3*(double)U()):(U()<.3?0:U()));
     Q4 b; double u=(double)U(); if(u<.4){int n=(int)(8*(double)U()); b=B0*powq(rho,n)*(1+al*(U()-.5)*4);} else if(u<.8)b=bet+(3-bet)*U(); else b=bet*powq(10,3*(double)U()); if(b<=bet||a<=0||a>=al)continue;
     Q4 am=(a-vp*ap)/rho,bm=(b-vp*bp)/rho; Q4 lhs=vp*Lam(a,ap,bp)+rho*Lam(a,am,bm),rhs=Lam(al,a,b),N=rhs-Lc(1,a,b); if(N<=0)continue; cnt++; worst=min(worst,(double)((lhs-rhs)/(kap*a*a))); }
   for(long it=0;it<700000;it++){ Q4 al=al0*U(),a=al*powq(10,4*(double)U()-2),b=bet+3*U(),D=al*powq(10,3*(double)U()-1),t=U()*D,s=(U()<.3?0:U())*D; Q4 v=(Lam(al,a+t,b-s)+Lam(al,a-t,b+s))/2-Lam(al,a,b); wc=min(wc,(double)(v/(kap*(t*t+s*s+al*al)))); }
   printf("d=%d eta=%.2f delta=%.2f beta=%.3f kappa=%.2f alpha0=%.2e: %ld cases with N>0, smallest (lhs-rhs)/(kappa a^2) = %.3e ; convexity, smallest scaled second difference = %.3e\n",d,(double)eta,(double)del,(double)bet,(double)kap,(double)al0,cnt,worst,wc); } }
