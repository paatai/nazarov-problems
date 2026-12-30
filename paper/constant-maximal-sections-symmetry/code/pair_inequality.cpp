// Curated by Paata Ivanisvili
// Second verification, with another arithmetic (interval arithmetic in double precision, outward rounding), of the inequality
//   2 F_w I_i N sin(3k) > sin(a)^2 F^2  for one i in {1,2,3},   k in [0.02, pi/6], 0 < a <= pi/3-k,
// N = A sin(3k+a) - B sin a. A, B, F from complete elliptic integrals by the arithmetic-geometric mean (monotone in the modulus).
// g++ -O2 -o pair_inequality pair_inequality.cpp ; ./pair_inequality [ratio of the k-intervals]
// The range starts at dn(0.02), the double below the double 0.02, because the double 0.02 is larger than 0.02 (by 4.2e-19).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
using namespace std;
static double up(double x){return nextafter(x,INFINITY);} static double dn(double x){return nextafter(x,-INFINITY);}
struct I{double l,h;I(double a=0):l(a),h(a){}I(double a,double b):l(a),h(b){}};
static I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));} static I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));}
static I operator*(I a,I b){double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static I operator/(I a,I b){if(b.l<=0){printf("division\n");exit(1);}double p=a.l/b.l,q=a.l/b.h,r=a.h/b.l,s=a.h/b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static double w(double x){return fabs(x)*1e-15+1e-300;}                                   // more than 4 units in the last place
static I inc(double(*f)(double),I x){double a=f(x.l),b=f(x.h);return I(a-w(a),b+w(b));}  // increasing function
static I dec(double(*f)(double),I x){double a=f(x.h),b=f(x.l);return I(a-w(a),b+w(b));}  // decreasing function
static I hull(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}
static const I PI(3.141592653589793,3.1415926535897936);
static I Sq(I x){return inc(sqrt,x);} static I Log(I x){return inc(log,x);}
static I Cos(I x){return dec(cos,x);}                                                    // on [0,pi]
static I Sin(I x){ if(x.h<=1.5707)return inc(sin,x); if(x.l>=1.5708)return dec(sin,x); I r=hull(I(sin(x.l)),I(sin(x.h)));return I(r.l-w(1),1);} // on [0,pi]
static I Tan(I x){return inc(tan,x);}                                                    // on [0,pi/2)
// K(m) and K(m)-E(m) at a parameter m=k^2 known up to an interval; both increase with m
static void KE(I m,I m1,I&K,I&D){ // m1=1-m
  for(int side=0;side<2;side++){I a(1),b=Sq(I(side?m1.l:m1.h)),s=I(side?m.h:m.l)*I(0.5);double p=1; // s=sum 2^{n-1}c_n^2
    for(int n=1;n<=7;n++){I c=(a-b)*I(0.5),a2=(a+b)*I(0.5),b2=Sq(a*b);s=s+I(p)*c*c;p*=2;a=a2;b=b2;}
    // AGM lies in [b.l,a.h]; the remaining terms of s are positive and < 1e-30
    I k=PI/(I(2)*I(b.l,a.h)),d=k*(s+I(0,1e-20)); if(side==0){K.l=k.l;D.l=d.l;}else{K.h=k.h;D.h=d.h;}}}
int main(int argc,char**argv){
  double ratio=argc>1?atof(argv[1]):1.0005; I s3=Sq(I(3)),s6=Sq(I(6)),s2=Sq(I(2)),Fw=I(2)/(s3*PI),C0=s2/(I(2)*PI*PI); long nk=0,nb=0,cnt[4]={0,0,0,0};double wmin=1;
  const double top=0.5235987755982990;                                                   // > pi/6
  for(double k1=dn(0.02);k1<top;){double k2=min(top,k1*ratio);I k(k1,k2),t=Tan(k);nk++;
    // k'^2=2t/(sqrt3+t) increasing in t, k^2=(sqrt3-t)/(sqrt3+t) decreasing
    I tl(t.l),th(t.h),mp((I(2)*tl/(s3+tl)).l,(I(2)*th/(s3+th)).h),m(((s3-th)/(s3+th)).l,((s3-tl)/(s3+tl)).h);
    I K,D,Kp,Dp;KE(m,mp,K,D);KE(mp,m,Kp,Dp);
    I y=PI/I(6)-k; if(y.l<0)y.l=0; if(y.h<0)y.h=0; I c=Cos(y),sy=Sin(y),W=Sq(s2*c),x1=c/s2-sy/s6,x3=I(0)-c/s2-sy/s6;
    I Im=I(2)*K/W,Ip=I(2)*Kp/W,Jm=s6*(x3*Im+I(2)*W*D),Jp=s6*(x1*Ip-I(2)*W*Dp);
    I A=C0*Ip*Im,B=C0*I(0.5)*(Jp*Im+Ip*Jm),F=C0*(Ip*Im-Jp*Jm)/I(3); // F also from (A^2-B^2+3/pi^2)/(3A); intersect
    I F2=(A*A-B*B+I(3)/(PI*PI))/(I(3)*A); F=I(max(F.l,F2.l),min(F.h,F2.h)); I rhs=F*F,s3k=Sin(I(3)*k);
    double amax=up((PI/I(3)-I(k1)).h);
    for(double a1=0,h=0.004;a1<amax;){double a2=min(amax,a1+h);I a(a1,a2),s=Sin(a),C=Cos(a),ch=Cos(a*I(0.5)),q=I(1)/(I(2)*ch*ch); // q=(1-cos a)/sin^2 a
      I N=A*Sin(I(3)*k+a)-B*s,G=I(2)*N*s3k*Fw;int r=0;
      if((G*(s3*I(0.5))*q-rhs).l>0)r=2;
      else if(k2+a2<0.52359&&(G*Cos(k+a)/(Sin(I(3)*(k+a))*Sin(I(3)*(k+a)))*q-rhs).l>0)r=3;
      else if(a1>0.05*k1){I L=Log(I(1)+a/k),T2=a-I(2)*k*L+k*a/(k+a),J=s/k-C*L-(s-a*C)/(k+a)-s*I(0.5)*T2; if((G*(J/(I(9)*s*s)+I(5)/I(18)*q)-rhs).l>0)r=1;}
      if(!r){h*=0.5;if(h<1e-9){printf("FAILED at k=%g a=%g\n",k1,a1);return 1;}continue;}
      cnt[r]++;nb++;wmin=min(wmin,a2-a1);a1=a2;h=min(0.02,h*1.5);}
    k1=k2;}
  printf("VERIFIED for k in [0.02, pi/6]: %ld k-intervals (ratio %g), %ld boxes, by I1/I2/I3: %ld/%ld/%ld, smallest a-width %.2e\n",nk,ratio,nb,cnt[1],cnt[2],cnt[3],wmin);
}
