// Curated by Paata Ivanisvili
// Audit 1: random test of Lemma 9.7 (jumps) and of (C4) for the function v of Section 9.4 with parameters chosen by (9.10)-(9.12).
#include <bits/stdc++.h>
#include <quadmath.h>
using namespace std; typedef __float128 F; F th,tp,om,ta,e1,c,b,de,M1,r,x0,et,k1,C2,Q,G0,vp,qq; F mx(F a,F b){return a>b?a:b;} F mn(F a,F b){return a<b?a:b;} F ab(F a){return a<0?-a:a;}
F lp(F s){return s<=tp?logq(s)-s/tp:logq(2*tp-s)+s/tp-2;} F G(F s){return tp*lp(s+ta)-G0;} F Gp(F s){s+=ta; return s<=tp?tp/s-1:1-tp/(2*tp-s);}
F al(F y){y=ab(y);return y<=de?M1*y*y/2:(1+e1)*(y-de/2);} F rh(F x){x=ab(x);return x<=r/Q?Q*x*x/(2*r):x-r/(2*Q);} F Ps(F x){x=ab(x); F s=k1*x; if(x<=1/Q)return s+C2*Q*x*x/2; F z=mn(x,3*x0),v=th*z*logq(Q*z)+(C2-th)*z+(th-C2/2)/Q; if(x>3*x0)v+=(x-3*x0)*(C2+th*logq(3*Q*x0)); return s+v;}
F a_(F s){return s-(c+b*s*s)/Q;} F v_(F x,F y,F s){return al(y)*a_(s)+rh(x)*G(s)-Ps(x);} F kk; F vh(F x,F y,F s){return mn(s-kk*ab(x),v_(x,y,s));}
int main(){ mt19937_64 R(11); auto U=[&](){return (F)uniform_real_distribution<double>(0,1)(R);}; 
 struct P{int d;double tp,th;}; for(P p:{P{1,.85,.95},P{1,.80,.88},P{2,1.2,1.35},P{3,1.4,1.55}}){ vp=1/(F)(1<<p.d); qq=1/(1-vp); tp=p.tp; th=p.th; om=mn(.1,(2*tp-1)/4); ta=mn(.01,(2*tp-1-om)/2); e1=mn(.01,(sqrtq(th/tp)-1)/2);
  G0=0; F lo=mn(G(0),G(1+om)); G0=lo; F Gs=0,G1=0; for(int i=0;i<=4000;i++){F s=(1+om)*i/4000; Gs=mx(Gs,G(s)); G1=mx(G1,ab(s*Gp(s)-G(s)));} F m=-1e9; for(int i=0;i<=400;i++)for(int j=0;j<=i;j++){F s=i/(F)400,t=j/(F)400; m=mx(m,(1+e1)*(s-t)+G(t)-G(s));} F mu=th*logq(qq)-m;
  c=e1/8; b=c*vp*om/2; de=e1/2; M1=(1+e1)/de; r=.5; x0=.25/M1; while((1+e1)*(1+e1)*tp>(1-r/2)*(th-2*M1*x0)){r/=1.5;x0/=1.5;} et=expq(-2); auto Pb=[&](){return M1*x0+2*et+Gs*(2*et+r/2)+2*th*et*logq(1/et);}; while(Pb()>mu/2){r/=1.3;x0/=1.3;et/=1.3;}
  k1=mx(mx(Gs,G1),(3*(1+1/et)+Gs*(2+1/et))/(vp*om)); C2=mx(mx(mx(4,16*M1),mx(8*M1/b,32/r)),8*Gs/r); C2=mx(C2,(8*M1+16*M1/b+12*Gs/r)/vp); 
  for(double lq:{14.,18.,24.}){ Q=powq(10,lq); kk=th*logq(Q)+k1+C2+2/x0; F w1=1e30,w2=1e30; long n1=0;
   for(long it=0;it<700000;it++){ F u=U(),x=u<.3?powq(10,-3*(double)U())/Q:u<.35?0:x0*powq(Q*x0,-U()); F s=mx(1/Q,U()<.2?1:U()); F Dm=vp/(1-vp)*(1+om-s); F D=Dm+(s-1/Q-Dm)*powq(U(),1+2*U()); if(D<Dm||s-D<1/Q)continue; F z; F t=U(); if(t<.4)z=x*(2*U()-1)*et*2; else if(t<.7)z=x*(4*U()-2); else z=(U()<.5?-1:1)*(x+1/Q)*powq(10,4*(double)U()-2); F X=z-x,Y=ab(X)*(U()<.4?(U()<.5?1:-1):2*U()-1),y=U()<.4?0:(U()<.5?de*(2*U()-1)*2:2*U()-1); F sp=s+(1-vp)/vp*D;
     F L=vp*sp*v_(z,y+Y,1)+(1-vp)*v_((x-vp*z)/(1-vp),y-vp*Y/(1-vp),s-D),Rr=v_(x,y,s); F q=(Rr-L)/(ab(x)+ab(z)+1e-30/Q); n1++; w1=mn(w1,q); }
   for(long it=0;it<700000;it++){ F u=U(),x=(U()<.5?-1:1)*(u<.4?3*U()/Q:2*x0*powq(2*Q*x0,-U())),s=1/Q+(1+om-1/Q)*U(),X=ab(x)*powq(10,3*(double)U()-2.5),Y=X*(2*U()-1),D=mn(mn(s-1/Q,1+om-s),powq(10,-3*(double)U())),y=U()<.4?de*(4*U()-2):3*U()-1.5; F q=(vh(x,y,s)-(vh(x+X,y+Y,s+D)+vh(x-X,y-Y,s-D))/2)/(ab(x)+X); w2=mn(w2,q); }
   printf("d=%d theta'=%.2f theta=%.2f mu=%.3g Q=1e%.0f C2=%.2g: Lemma 9.7 %ld cases, smallest (right-left)/(|x|+|z|) = %.3e; concavity (C4), smallest scaled defect = %.3e\n",p.d,(double)tp,(double)th,(double)mu,lq,(double)C2,n1,(double)w1,(double)w2); } } }
