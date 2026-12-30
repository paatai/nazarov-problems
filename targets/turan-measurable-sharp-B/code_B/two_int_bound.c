/* Curated by Paata Ivanisvili
 * Two intervals J1=[a1,b1], J2=[a2,1], base point 0, growth gamma from E = J1 u J2 to 0; max of u in the gap = -sigma at x1.
 * Proven constraints: (i) polynomial q of Theorem 2: weighted Green function V with V=-sigma on [a1,a'], V=-gamma on J2, V(0) >= 0;
 * (ii) interval theorem from x1; (iii) interval theorem from 0.   Maximize l1+l2 and compare with w(gamma) and with 4 e^{-gamma}.
 * gcc -O2 -o two_int_bound two_int_bound.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NQ 24
static double X[NQ], W8[NQ];
static void gl(void){int n=NQ;for(int i=0;i<n;i++){double x=cos(M_PI*(i+0.75)/(n+0.5));for(int k=0;k<100;k++){double p0=1,p1=x;for(int j=2;j<=n;j++){double p2=((2*j-1)*x*p1-(j-1)*p0)/j;p0=p1;p1=p2;}double dp=n*(x*p1-p0)/(x*x-1);double dx=p1/dp;x-=dx;if(fabs(dx)<1e-15)break;}
 double p0=1,p1=x;for(int j=2;j<=n;j++){double p2=((2*j-1)*x*p1-(j-1)*p0)/j;p0=p1;p1=p2;}double dp=n*(x*p1-p0)/(x*x-1);double wt=2/((1-x*x)*dp*dp);X[i]=sin(M_PI/2*x);W8[i]=cos(M_PI/2*x)*M_PI/2*wt;}}
static double w(double g){double c=cosh(g/2);return 1/(c*c);}
static double drop(double a1,double ap,double a2){double s=0,m=(ap+a2)/2,h=(a2-ap)/2;for(int i=0;i<NQ;i++){double x=m+h*X[i];double v=(x-ap)/((x-a1)*(a2-x)*(1-x));if(v>0)s+=sqrt(v)*h*W8[i];}return s;}
static double rise(double a1,double ap,double a2){double s=0;for(int i=0;i<NQ;i++){double x=a1/2+a1/2*X[i];double v=(ap-x)/((a1-x)*(a2-x)*(1-x));if(v>0)s+=sqrt(v)*a1/2*W8[i];}return s;}
static double V0(double a1,double a2,double g,double sg){double d=g-sg;if(acosh(2*(1-a1)/(1-a2)-1)<=d)return acosh(2/(1-a2)-1)-g;
 double lo=a1,hi=a2;for(int k=0;k<32;k++){double m=(lo+hi)/2;if(drop(a1,m,a2)>d)lo=m;else hi=m;}return rise(a1,(lo+hi)/2,a2)-sg;}
static double tot(double g,double sg,double l2,double*A,double*X1,double*L1){double W=w(g),wd=w(g-sg),a2=1-l2;double x1=1-l2/wd;if(x1>a2)x1=a2;if(x1<=0)return 0;
 double hi=x1-1e-10;if(V0(hi,a2,g,sg)<0)return 0;double lo=1e-10,a1;if(V0(lo,a2,g,sg)>=0)a1=lo;else{double l=lo,h=hi;for(int k=0;k<30;k++){double m=(l+h)/2;if(V0(m,a2,g,sg)>=0)h=m;else l=m;}a1=h;}
 double as=x1*wd/(wd+W/(1-W));double a=a1>as?a1:as;double f1=(x1-a)*wd,f2=a*W/(1-W);double l1=f1<f2?f1:f2;*A=a;*X1=x1;*L1=l1;return l1+l2;}
int main(int c,char**v){gl();for(int q=1;q<c;q++){double g=atof(v[q]),W=w(g),best=0,bs=.5,bl=.5,A,X1,L1,bA=0,bX=0,bL=0;double s0=.01,s1=.995,l0=.01,l1=.9999;
 for(int r=0;r<7;r++){int N=r?8:24;for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double s=s0+(s1-s0)*i/N,l=l0+(l1-l0)*j/N;double t=tot(g,s*g,l*W,&A,&X1,&L1);if(t>best){best=t;bs=s;bl=l;bA=A;bX=X1;bL=L1;}}
  double ds=(s1-s0)/N*1.5,dl=(l1-l0)/N*1.5;s0=fmax(bs-ds,1e-4);s1=fmin(bs+ds,.9999);l0=fmax(bl-dl,1e-4);l1=fmin(bl+dl,.999999);}
 double al=(1+exp(-g))*(1+exp(-g));printf("gamma %.2f bound/w %.6f allowed %.6f %s bound/(4e^-g) %.6f | sigma/gamma %.4f l2/w %.4f l1/w %.4f a1 %.4f x1 %.4f\n",g,best/W,al,best/W<=al?"OK":"FAIL",best*exp(g)/4,bs,bl,bL/W,bA,bX);fflush(stdout);}return 0;}
