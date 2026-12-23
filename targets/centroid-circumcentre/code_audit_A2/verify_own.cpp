// Curated by Paata Ivanisvili
// Independent verification of Proposition 9 of constructor_A2.md, E_d(s) < 0 for 0 < s < eps_d, for 3 <= d < 1000 (or any range of d).
// Written from the text only. Interval arithmetic in double precision: every +,-,*,/,sqrt is correctly rounded (IEEE 754), and every
// result is widened by one ulp on both sides. No library function except sqrt is used; arctan is computed by its alternating series.
//
// Method (different from Section 5 of the text; step (ii) there, with its evaluations of E at many points, is not used):
//   sigma = s/eps.  (I)  L_d(s) > 0 [formula (4.5)] for 0 <= sigma <= sigma_1;
//                   (II) for sigma_1 <= sigma < 1, d >= 4: from (4.2) with the points +-X taken together,
//                        E/c^{n-1} <= (1+s)(B+C) X_2^3/3 - (2/(nd))(h+ns/d) c h_+^n (1-T X_1)^n  =: -Q,   and Q > 0;
//                   (III) for d = 3, sigma_1 <= sigma <= 1: E < 0 from (3.1) in closed form.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
struct I{double lo,hi; I(double a=0):lo(a),hi(a){} I(double a,double b):lo(a),hi(b){}};
static inline double dn(double x){return std::nextafter(x,-INFINITY);} static inline double up(double x){return std::nextafter(x,INFINITY);}
static I operator+(I a,I b){return I(dn(a.lo+b.lo),up(a.hi+b.hi));}
static I operator-(I a,I b){return I(dn(a.lo-b.hi),up(a.hi-b.lo));}
static I operator-(I a){return I(-a.hi,-a.lo);}
static I operator*(I a,I b){double p=a.lo*b.lo,q=a.lo*b.hi,r=a.hi*b.lo,t=a.hi*b.hi;return I(dn(std::min(std::min(p,q),std::min(r,t))),up(std::max(std::max(p,q),std::max(r,t))));}
static I operator/(I a,I b){if(b.lo<=0&&b.hi>=0){fprintf(stderr,"division by 0\n");exit(2);}double p=a.lo/b.lo,q=a.lo/b.hi,r=a.hi/b.lo,t=a.hi/b.hi;return I(dn(std::min(std::min(p,q),std::min(r,t))),up(std::max(std::max(p,q),std::max(r,t))));}
static I sq(I a){if(a.lo>=0)return I(std::max(0.0,dn(a.lo*a.lo)),up(a.hi*a.hi)); if(a.hi<=0)return sq(-a); double m=std::max(-a.lo,a.hi);return I(0,up(m*m));}
static I rt(I a){return I(a.lo<=0?0:std::max(0.0,dn(std::sqrt(a.lo))),a.hi<=0?0:up(std::sqrt(a.hi)));}   // for quantities that are known to be >= 0
static I pw(I a,int k){ // a >= 0
  I r(1),b=a; while(k){if(k&1)r=r*b; b=b*b; k>>=1;} return r;}
static I meet(I a,double lo,double hi){return I(std::max(a.lo,lo),std::min(a.hi,hi));}
static I at(I x){ // arctan, x>=0: reduction arctan x = 2 arctan(x/(1+sqrt(1+x^2))), then the alternating series
  int k=0; while(x.hi>0.2){x=x/(I(1)+rt(I(1)+sq(x)));k++;} I x2=sq(x),p=x,s(0);
  for(int j=0;j<14;j++){I t=p/I(2*j+1); s=(j&1)?s-t:s+t; p=p*x2;} I t=p/I(29); s=I(s.lo,up(s.hi+t.hi)); // 14 terms: the next one is positive
  while(k--){s=s*I(2);} 
  return s;}
// R(h) = nd int_0^{a0} cos^{d-2}a (cos a - h) da - h^d, cos a0 = h; strictly decreasing in h, zero at h = (d+1)c_d/d.  W_m = int_0^{a0} cos^m by recurrence
static I R(int d,double hh){I h(hh),sn=rt((I(1)-h)*(I(1)+h)),W0=at(sn/h),W1=sn; I e=W0,o=W1; I hp=h; // hp = h^{m-1}
  for(int m=2;m<=d-1;m++){I add=hp*sn/I(m),f=I(m-1)/I(m); if(m&1)o=add+f*o; else e=add+f*e; hp=hp*h;}
  I Wd1=((d-1)&1)?o:e,Wd2=((d-2)&1)?o:e; return I((double)(d-1)*d)*(Wd1-h*Wd2)-pw(h,d);}
static I findh(int d){double lo=1-1.0/d,hi=1; // R(lo)>0 is checked, R(1)=-1
  if(!(R(d,lo).lo>0)){fprintf(stderr,"d=%d: start\n",d);exit(3);}
  for(int k=0;k<200;k++){double m=0.5*(lo+hi); if(m<=lo||m>=hi)break; I r=R(d,m); if(r.lo>0)lo=m; else if(r.hi<0)hi=m; else break;}
  // improve both ends separately
  for(int side=0;side<2;side++)for(double st=hi-lo;st>1e-17;st/=2){ if(!side){double m=lo+st; if(m<hi&&R(d,m).lo>0)lo=m;} else{double m=hi-st; if(m>lo&&R(d,m).hi<0)hi=m;}}
  return I(lo,hi);}
struct P{int d,n;I h,eps,r0,g;};
struct Q0{I s,c,T,hp,hm,X1,X2;};
static Q0 par(const P&p,I sg){Q0 q; q.s=sg*p.eps; q.c=rt(I(1)-sq(q.s)); q.T=q.s/q.c; I qq=(I(1)-p.h); // h_± = 1 - qq(1±sigma)
  I ap=qq*(I(1)+sg),am=qq*meet(I(1)-sg,0,1); q.hp=I(1)-ap; q.hm=meet(I(1)-am,0,1);
  q.X1=rt(ap*(I(2)-ap)/sq(q.hp)); q.X2=rt(am*(I(2)-am)/sq(q.hm)); return q;}
static bool Lpos(const P&p,I sg,double&low){ // eps^2 L_d
  Q0 q=par(p,sg); int d=p.d,n=p.n; I D(d),N(n),one(1); if(!(q.s.hi<p.g.lo))return false; I y1=q.T*q.X1; if(!(y1.hi<1))return false;
  I A=pw(meet(one-y1,0,1),n-1),B=pw(one+q.T*q.X2,n-1),G=I(4)*p.h/(D*sq(q.hp)*sq(q.hm)*(q.X1+q.X2));
  I br=q.c/p.h+q.X2+q.s*q.X2/p.h-q.s/(one+q.c); if(!(br.lo>=0))return false; I m(n-1),m2=m/q.c;
  I L=-m2*G*pw(meet(one-q.T*q.X2,0,1),n-2)+m2*(q.X2+q.X1/(one+m*y1))*br+A*(q.c*N/(D*sq(p.h))+I(2)*q.X2/p.h-I(2)/(one+q.c)-G)
     +A*N*pw(q.hp,d-3)/(I(2)*D*pw(p.h,d)*q.X1)+B*N/(I(2)*D*p.h*sq(p.h)*p.r0)+I(2)*m*I(n-2)*q.X2*sq(q.X2)/(I(3)*sq(q.c)*p.r0);
  I v=sq(p.eps)*L; if(v.lo>0){low=std::min(low,v.lo);return true;} return false;}
static bool Qpos(const P&p,I sg,double&low){ // relative form: 1 - (positive part)/(negative part) > 0
  Q0 q=par(p,sg); int d=p.d,n=p.n; I D(d),N(n),one(1); if(!(q.s.hi<p.g.lo))return false; I y1=q.T*q.X1; if(!(y1.hi<1))return false;
  I a=(one+q.s)*(pw(meet(one-q.T*q.X2,0,1),n-1)+pw(one+q.T*q.X2,n-1))*q.X2*sq(q.X2)/I(3), b=I(2)/(N*D)*(p.h+N*q.s/D)*q.c*pw(q.hp*(one-y1),n);
  if(!(b.lo>0))return false; I v=one-a/b; if(v.lo>0){low=std::min(low,v.lo);return true;} return false;}
static I PI2; // pi/2
static bool E3neg(const P&p,I sg,double&low){ // d=3: E from (3.1), a_1 = min(phi+psi_1,pi/2), a_2 = psi_2-phi
  Q0 q=par(p,sg); I s=q.s,c=q.c,h=p.h; I s1=rt(I(1)-sq(q.hp)),s2=rt(I(1)-sq(q.hm));
  I k1=meet(c*q.hp-s*s1,0,1); k1.hi=std::max(k1.hi,0.0); k1.lo=std::max(k1.lo,0.0); I S1=rt(I(1)-sq(k1)); // cos a1, sin a1 (a1 in [0,pi/2])
  I k2=c*q.hm+s*s2,S2=s2*c-q.hm*s; // cos a2, sin a2
  I a1=PI2-at(k1/S1), a2=at(s2/q.hm)-at(s/c);
  // int_{-a2}^{a1} cos a (cos(a-phi)-h) da = [sin(2a-phi)/4 + c a/2 - h sin a]
  I f1=(I(2)*S1*k1*c-(sq(k1)-sq(S1))*s)/I(4)+c*a1/I(2)-h*S1;
  I f2=-(I(2)*S2*k2*c+(sq(k2)-sq(S2))*s)/I(4)-c*a2/I(2)+h*S2; // value at a=-a2: sin(-2a2-phi) = -(sin2a2 c + cos2a2 s)
  I ca1=k1*c+S1*s, ca2=k2*c-S2*s; // cos(a1-phi), cos(a2+phi)
  I e=f1-f2+sq(k1)*((s/I(2)+ca1)/I(3)-h/I(2))+sq(k2)*((ca2-s/I(2))/I(3)-h/I(2));
  if(e.hi<0){low=std::min(low,-e.hi);return true;} return false;}
typedef bool(*Fn)(const P&,I,double&);
static long boxes;
static bool rec(Fn f,const P&p,double a,double b,double&low,int depth=0){boxes++; if(f(p,I(a,b),low))return true; if(depth>22)return false; double m=0.5*(a+b); return rec(f,p,a,m,low,depth+1)&&rec(f,p,m,b,low,depth+1);}
static bool cover(Fn f,const P&p,double a,double b,int N,double&low){for(int i=0;i<N;i++){double u=a+(b-a)*i/N,v=(i==N-1)?b:a+(b-a)*(i+1)/N; if(!rec(f,p,u,v,low))return false;}return true;}
int main(int argc,char**argv){int d0=argc>1?atoi(argv[1]):3,d1=argc>2?atoi(argv[2]):999,verb=argc>3?atoi(argv[3]):0; /* range of d; verbose */ PI2=at(I(1))*I(2); bool all=true;
  double wmax=0,emax=0,minL=1e9,minQ=1e9; int dL=0,dQ=0;
  for(int d=d0;d<=d1;d++){P p; p.d=d;p.n=d-1;p.h=findh(d);p.eps=I(d)*(I(1)-p.h);p.g=I(d)*p.h/I(d+1);p.r0=rt((I(1)-p.h)*(I(1)+p.h)/sq(p.h));
    wmax=std::max(wmax,(p.h.hi-p.h.lo)/(1-p.h.hi)); emax=std::max(emax,p.eps.hi);
    double s1=d==3?0.8:d==4?0.795:d<500?0.75:0.65,lL=1e9,lQ=1e9; /* s1 = switching point sigma_1 */ bool ok1=cover(Lpos,p,0,s1,64,lL),ok2=d==3?cover(E3neg,p,s1,1,64,lQ):cover(Qpos,p,s1,1,32,lQ);
    if(verb||d<=5||(d<1000&&d%200==0)||!(ok1&&ok2))printf("d=%d  h in [%.16f,%.16f]  c_d=%.12f  eps=%.8f  (I) %s, eps^2 L_d >= %.4f   (%s) %s, margin %.4f\n",d,p.h.lo,p.h.hi,0.5*(p.g.lo+p.g.hi),p.eps.hi,ok1?"ok":"FAIL",lL,d==3?"III":"II",ok2?"ok":"FAIL",lQ);
    if(lL<minL){minL=lL;dL=d;} if(d>3&&lQ<minQ){minQ=lQ;dQ=d;} all=all&&ok1&&ok2; if(!all)break;}
  printf("d from %d to %d: %s   boxes %ld, relative width of 1-h at most %.1e, eps at most %.4f, min (I) %.4f at d=%d, min margin (II) %.4f at d=%d\n",d0,d1,all?"ALL VERIFIED":"NOT VERIFIED",boxes,wmax,emax,minL,dL,minQ,dQ); return all?0:1;}
