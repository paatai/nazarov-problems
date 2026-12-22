/* Tilted laws E_theta[X] = E[X e^{theta w}]/E[e^{theta w}] for the winding number w of a Gaussian process on a ring.
   mode 0: straight line.  X(x) = stationary complex Gaussian process with covariance exp(-(x-y)^2/2) (this is F^ on the real axis), closed to a ring of length L = 2 pi r.
   mode 1: circle.         X(phi) = exp(-i r^2 phi) F^(r e^{i phi}), so w = n(r) - r^2 (r^2 must be an integer).
   Both are written with local white noise (kernel ~ exp(-s^2)).  Two reversible moves, both preserve the law of the noise:
   (a) refresh one noise variable, (b) twist: multiply the noise on a random interval by exp(+-2 pi i (j-j0)/m) (changes w by about +-1; needed for large theta).
   Output: mean of w/(2 pi r), variance of w divided by 2 pi r, errors from 20 blocks.   usage: ring mode r theta sweeps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long s0,s1;
static double U(void){unsigned long long a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
static void gauss2(double*x,double*y){double r=sqrt(-log(1-U())),t=2*M_PI*U();*x=r*cos(t);*y=r*sin(t);} /* standard complex Gaussian */
static int M,g=8,G,W;static double*Kr,*Ki,*Xr,*Xi,*A,*zr,*zi,*nr,*ni,*na;
static void build(void){memset(Xr,0,8*G);memset(Xi,0,8*G);for(int j=0;j<M;j++)for(int d=-W;d<=W;d++){int i=((j*g+d)%G+G)%G;Xr[i]+=zr[j]*Kr[d+W]-zi[j]*Ki[d+W];Xi[i]+=zr[j]*Ki[d+W]+zi[j]*Kr[d+W];}
  for(int i=0;i<G;i++){int n=(i+1)%G;A[i]=atan2(Xi[n]*Xr[i]-Xr[n]*Xi[i],Xr[n]*Xr[i]+Xi[n]*Xi[i]);}}
/* change the noise at sites j0..j0+m-1 by (dr,di); returns 1 if accepted */
static int upd(int j0,int m,const double*dr,const double*di,double th){int b=j0*g-W-1,n=(m-1)*g+2*W+3;double dw=0;   /* n points b..b+n-1, n-1 increments; requires n <= G */
  for(int q=0;q<n;q++){int i=((b+q)%G+G)%G;nr[q]=Xr[i];ni[q]=Xi[i];}
  for(int l=0;l<m;l++)for(int d=0;d<=2*W;d++){int q=l*g+1+d;nr[q]+=dr[l]*Kr[d]-di[l]*Ki[d];ni[q]+=dr[l]*Ki[d]+di[l]*Kr[d];}
  for(int q=0;q<n-1;q++){int i=((b+q)%G+G)%G;na[q]=atan2(ni[q+1]*nr[q]-nr[q+1]*ni[q],nr[q+1]*nr[q]+ni[q+1]*ni[q]);dw+=na[q]-A[i];}
  dw/=2*M_PI;if(log(1-U())>=th*dw)return 0;
  for(int l=0;l<m;l++){int j=(j0+l)%M;zr[j]+=dr[l];zi[j]+=di[l];}for(int q=1;q<n-1;q++){int i=((b+q)%G+G)%G;Xr[i]=nr[q];Xi[i]=ni[q];}for(int q=0;q<n-1;q++)A[((b+q)%G+G)%G]=na[q];return 1;}
int main(int c,char**v){int mode=atoi(v[1]);double r=atof(v[2]),th=atof(v[3]);long S=atol(v[4]);s0=atoll(v[5])*0x9E3779B97F4A7C15ULL+7;s1=0xD1B54A32D192ED03ULL^(s0<<7);for(int i=0;i<30;i++)U();
  double L=2*M_PI*r;int k0=0;
  if(mode==0) M=(int)ceil(L/0.42); else {int R=(int)floor(r*r+.5);k0=R-(int)(9.5*r)-3;if(k0<0)k0=0;int k1=R+(int)(10.5*r)+20;M=k1-k0;}
  G=M*g;double dx=L/G;W=(int)ceil(5.2/dx);if(2*W+3>G)W=(G-3)/2;
  Kr=calloc(2*W+1,8);Ki=calloc(2*W+1,8);
  for(int d=-W;d<=W;d++){if(mode==0){Kr[d+W]=pow(2/M_PI,.25)*sqrt(L/M)*exp(-(d*dx)*(d*dx));}
    else{double a=0,b=0;for(int k=k0;k<k0+M;k++){double l=.5*(-r*r+2*k*log(r)-lgamma(k+1.0));double p=2*M_PI*(k-r*r)*d/G;a+=exp(l)*cos(p);b+=exp(l)*sin(p);}Kr[d+W]=a/sqrt(M);Ki[d+W]=b/sqrt(M);}}
  Xr=calloc(G,8);Xi=calloc(G,8);A=calloc(G,8);zr=calloc(M,8);zi=calloc(M,8);nr=calloc(G+8,8);ni=calloc(G+8,8);na=calloc(G+8,8);double*dr=calloc(M,8),*di=calloc(M,8);
  for(int j=0;j<M;j++)gauss2(zr+j,zi+j);build();
  int mmax=(G-2*W-3)/g+1;if(mmax>40)mmax=40;
  long acc=0,tot=0,ta=0,tt=0;double blk[20]={0},blk2[20]={0};long cnt[20]={0};long burn=S/5;double last=0;
  for(long s=0;s<S;s++){ if(s%1000==999)build();
    for(int q=0;q<M;q++){int j=(int)(U()*M);double u=U();double be=u<.34?1:(u<.67?.5:.2),al=sqrt(1-be*be);double x,y;gauss2(&x,&y);dr[0]=al*zr[j]+be*x-zr[j];di[0]=al*zi[j]+be*y-zi[j];tot++;acc+=upd(j,1,dr,di,th);}
    for(int q=0;q<M/12+1;q++){int m=4+(int)(U()*(mmax-3)),j0=(int)(U()*M);double sg=U()<.5?1:-1;for(int l=0;l<m;l++){int j=(j0+l)%M;double p=sg*2*M_PI*(l+.5)/m;dr[l]=zr[j]*cos(p)-zi[j]*sin(p)-zr[j];di[l]=zr[j]*sin(p)+zi[j]*cos(p)-zi[j];}tt++;ta+=upd(j0,m,dr,di,th);}
    if(s>=burn){double w=0;for(int i=0;i<G;i++)w+=A[i];w/=2*M_PI;int b=(int)((s-burn)*20/(S-burn));blk[b]+=w;blk2[b]+=w*w;cnt[b]++;last=w;}}
  double m=0,m2=0,e=0,e2=0;for(int b=0;b<20;b++){blk[b]/=cnt[b];blk2[b]/=cnt[b];m+=blk[b]/20;m2+=blk2[b]/20;}for(int b=0;b<20;b++){e+=(blk[b]-m)*(blk[b]-m);}
  double var=m2-m*m;for(int b=0;b<20;b++){double q=blk2[b]-2*m*blk[b]+m*m-var;e2+=q*q;}
  printf("mode %d r %.6g theta %g : mean w/(2 pi r) = %.5f +- %.5f   var w/(2 pi r) = %.4f +- %.4f   acc %.3f twist %.4f  last w %.4f  M %d G %d\n",mode,r,th,m/L,sqrt(e/380)/L,var/L,sqrt(e2/380)/L,(double)acc/tot,(double)ta/tt,last,M,G);fflush(stdout);return 0;}
