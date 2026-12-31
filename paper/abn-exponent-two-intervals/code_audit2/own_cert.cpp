// Curated by Paata Ivanisvili
// Own certificate (paper audit 2, N131, two intervals): Lemma 6.1 for 1/10<=q<=1/2 and the five inequalities (6.4) with the printed D,
// H' = \underline H, n' = n_1 (tau<=1), n' = min(n_1,n_2) (tau>=1). Own interval arithmetic: doubles, every operation rounded outwards by one ulp,
// arctan and log from reductions and power series with remainder. Natural interval extensions, no use of monotonicity at corners, no FLINT.
// Variables: (x=sqrt k, tau) for tau<=1; (y=sqrt q, v=1/tau) for tau>=1.   g++ -O2 -std=c++17 -frounding-math -ffp-contract=off own_cert.cpp
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
using namespace std;
static inline double dn(double a){return nextafter(a,-INFINITY);} static inline double up(double a){return nextafter(a,INFINITY);}
struct I{double l,h; I(double a=0):l(a),h(a){} I(double a,double b):l(a),h(b){}};
I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));} I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));}
I operator*(I a,I b){double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
I operator/(I a,I b){ if(b.l<=0&&b.h>=0) return I(-INFINITY,INFINITY); double p=a.l/b.l,q=a.l/b.h,r=a.h/b.l,s=a.h/b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
I sq(I a){double p=a.l*a.l,q=a.h*a.h; if(a.l<=0&&a.h>=0) return I(0,up(max(p,q))); return I(max(0.0,dn(min(p,q))),up(max(p,q)));}
I Sqrt(I a){return I(a.l<=0?0:dn(sqrt(a.l)),up(sqrt(max(a.h,0.0))));}
I Max(I a,I b){return I(max(a.l,b.l),max(a.h,b.h));} I Min(I a,I b){return I(min(a.l,b.l),min(a.h,b.h));}
I atan1(double x){ I t(x); for(int i=0;i<4;i++) t=t/(I(1)+Sqrt(I(1)+sq(t))); I t2=sq(t),p=t,s=t; for(int j=1;j<8;j++){p=p*t2; I c=p/I(2*j+1); s=(j%2)?s-c:s+c;} p=p*t2; I c=p/I(17); return I(16)*(s+I(-c.h,c.h)); }
I Atan(I a){ return I(atan1(max(a.l,0.0)).l,atan1(a.h).h);}      // a>=0
I log1(double x){ I u(x); for(int i=0;i<8;i++) u=Sqrt(u); I z=(u-I(1))/(u+I(1)); I z2=sq(z),p=z,s=z; for(int j=1;j<7;j++){p=p*z2; s=s+p/I(2*j+1);} p=p*z2; I r=p/(I(15)*(I(1)-z2)); return I(512)*(s+I(0,max(r.h,0.0))); }
I Log(I a){ return I(log1(max(a.l,1.0)).l,log1(max(a.h,1.0)).h);}   // a>=1
I arsinh(I a){return Log(a+Sqrt(sq(a)+I(1)));} I arcosh(I a){ I b=I(max(a.l,1.0),max(a.h,1.0)); return Log(b+Sqrt(sq(b)-I(1)));}
const I PI(3.141592653589793,3.1415926535897936);
I dec(int a,int b){return I(a)/I(b);}
long n1c=0,nA=0,nB=0; 
// Lemma 6.1: arctan(sqrt q) (q/2 + K) >= (1-q/2) arctan( 2 s sqrt q/(1+q-s(1-q)) ),  K = 2(1-q)s^2/(q(1+s^2))
bool L61(double q0,double q1,double s0,double s1,int d){ n1c++; I q(q0,q1),s(s0,s1),r=Sqrt(q),A=Atan(r),K=I(2)*(I(1)-q)*sq(s)/(q*(I(1)+sq(s)));
  I B=Atan(I(2)*s*r/((I(1)-s)+q*(I(1)+s))); I m=A*(q/I(2)+K)-(I(1)-q/I(2))*B; if(m.l>0) return true; if(d>44){printf("fail61 %g %g %g %g\n",q0,q1,s0,s1);return false;}
  if(q1-q0>s1-s0){double c=(q0+q1)/2;return L61(q0,c,s0,s1,d+1)&&L61(c,q1,s0,s1,d+1);} double c=(s0+s1)/2;return L61(q0,q1,s0,c,d+1)&&L61(q0,q1,c,s1,d+1);}
I aof(I D){return I(2)*Sqrt(D*(I(1)+D))/(I(1)+I(2)*D);}
I quot(I r){ // r/arctan r, value 1 at 0; increasing
  double lo=r.l<=0?1.0:(I(r.l)/atan1(r.l)).l, hi=r.h<=0?1.0:(I(r.h)/atan1(r.h)).h; return I(max(lo,1.0),hi);}
I betaI(I q){ I b1=I(1)-q,b2=I(1)-q/I(2); I tenth=dec(1,10); if(q.h<=tenth.l) return b1; if(q.l>tenth.h) return b2; return I(min(b1.l,b2.l),max(b1.h,b2.h)); }
bool boxA(double x0,double x1,double t0,double t1,I D){ I x(x0,x1),t(t0,t1),k=sq(x),q=k*t,a=aof(D),l=I(1)+I(2)*D; I w=Sqrt((I(1)+t)/(I(1)+k)); I rho=x*w; // rho/x=w
  I h=PI/I(4)*betaI(q)*quot(rho), N=(I(1)+I(2)*k)*Sqrt(I(1)+t)/(I(4)*(I(1)+k)); I g=h-l*N; if(!(g.l>0)) return false;
  I m=(I(1)+k)*Max(h-rho,I(0))/(I(1)-q); if(t0>0) m=Min(m,rho/t);
  if(!((I(2)*a*h-m).l>0&&(I(4)*a*g-m).l>0)) return false;                                            // 4th and 5th
  if(!((I(2)*a*(I(1)+t)-(I(1)+k)).l>0)) return false;                                                 // 2nd
  if((I(4)*a*(I(1)+t)*(I(1)-l*N/h)-(I(1)+k)).l>0) return true;                                        // 3rd, first form
  if(x0<=0) return false; I tr=t/rho; I e=I(4)*a*Max((I(1)+t)/(I(1)+k)-l*N*tr,g*tr)-I(1); return e.l>0; }
bool recA(double x0,double x1,double t0,double t1,I D,int d){ nA++; if(boxA(x0,x1,t0,t1,D)) return true; if(d>40){printf("failA %g %g %g %g\n",x0,x1,t0,t1);return false;}
  if(x1-x0>=t1-t0){double c=(x0+x1)/2;return recA(x0,c,t0,t1,D,d+1)&&recA(c,x1,t0,t1,D,d+1);} double c=(t0+t1)/2;return recA(x0,x1,t0,c,D,d+1)&&recA(x0,x1,c,t1,D,d+1);}
double n2up(I q,I k,I v){ // upper bound of n_2/sqrt q
  I Lam=I(2)*arsinh(Sqrt(I(2)/v+I(1))), us=Sqrt(I(1)-q+k); double smin=(v/(I(2)+v)).l, best=0; vector<double> S; for(double s=max(smin,0.0);s<0.5;s*=1.09) S.push_back(s); for(int i=0;i<=64;i++) S.push_back(0.5+i/128.0); sort(S.begin(),S.end());
  for(size_t i=0;i+1<S.size();i++){ I s(S[i],S[i+1]); I om=I(1)-s; I U=Sqrt((I(1)-q*om+k/I(2)*(I(1)+s))*(I(1)+v/I(2))*I(max(om.l,0.0),om.h)); I z=U-us*arcosh(I(1)/s)/Lam; best=max(best,z.h);} return best; }
bool boxB(double y0,double y1,double v0,double v1,I D){ I y(y0,y1),v(v0,v1),q=sq(y); if(q.h>0.5) q.h=0.5; I k=q*v,a=aof(D),l=I(1)+I(2)*D; I w=Sqrt((I(1)+v)/(I(1)+k)), rho=y*w;
  I H=PI/I(4)*betaI(q)*quot(rho)/w; double n1u=((I(1)+I(2)*k)/(I(4)*Sqrt(v*(I(1)+k)))).h; double nu=n1u; if((H-l*I(nu)).l<=0||(I(4)*a*(H-l*I(nu))-y*v).l<=0) nu=min(nu,n2up(q,k,v)); I n(nu);
  I g=H-l*n; if(!(g.l>0)) return false; I kk=y*v; I Z=Max(H,y*(I(1)+v)/(I(1)+k)); if(!((I(2)*a*Z-kk).l>0&&(I(4)*a*(Z-l*n)-kk).l>0)) return false;
  I m=Min(kk,(I(1)+k)*Max(H-y,I(0))/(I(1)-q)); return (I(2)*a*H-m).l>0&&(I(4)*a*g-m).l>0; }
bool recB(double y0,double y1,double v0,double v1,I D,int d){ nB++; if(boxB(y0,y1,v0,v1,D)) return true; if(d>40){printf("failB %g %g %g %g\n",y0,y1,v0,v1);return false;}
  if((y1-y0)>=(v1-v0)/v1*0.5){double c=(y0+y1)/2;return recB(y0,c,v0,v1,D,d+1)&&recB(c,y1,v0,v1,D,d+1);} double c=(v0+v1)/2;return recB(y0,y1,v0,c,D,d+1)&&recB(y0,y1,c,v1,D,d+1);}
int main(){ I e=Atan(I(1)); printf("4 atan 1 in [%.17g,%.17g], log 2 in [%.17g,%.17g]\n",(I(4)*e).l,(I(4)*e).h,log1(2).l,log1(2).h);
  bool r=L61(0.0999999,0.5,0,1,0); printf("Lemma 6.1, 1/10<=q<=1/2: %d boxes %ld\n",r,n1c); double xs=up(sqrt(0.5));
  bool a1=recA(0,xs,0,0.5,dec(36,100),0); long c1=nA; bool a2=recA(0,xs,0.5,1,dec(20,100),0); printf("(6.4), tau<=1/2: %d boxes %ld; 1/2<=tau<=1: %d boxes %ld\n",a1,c1,a2,nA-c1);
  bool b1=recB(0,xs,dn(1.0/3),1,dec(12,100),0); long d1=nB; bool b2=recB(0,xs,dn(1.0/30),up(1.0/3),dec(10,100),0); long d2=nB; bool b3=recB(0,xs,dn(0.001),up(1.0/30),dec(3,100),0);
  printf("(6.4), 1<=tau<=3: %d boxes %ld; 3<=tau<=30: %d boxes %ld; 30<=tau<=1000: %d boxes %ld\n",b1,d1,b2,d2-d1,b3,nB-d2); printf(r&&a1&&a2&&b1&&b2&&b3?"ALL PROVED\n":"NOT PROVED\n"); }
