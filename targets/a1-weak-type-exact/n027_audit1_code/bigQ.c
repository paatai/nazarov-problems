/* Curated by Paata Ivanisvili */
/* Hostile audit 1 of N027: C*(Q) for large Q (Theorem 4(b)); R on I_k=[kap^(k+1),kap^k], n Gauss nodes per interval, direct O(N^2) sums. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define n 6
#define ns 10
static void gauss(int m,double*x,double*w){ for(int i=0;i<m;i++){ double z=cos(M_PI*(i+0.75)/(m+0.5)),pp; for(int it=0;it<100;it++){ double p1=1,p2=0; for(int j=0;j<m;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);} pp=m*(z*p1-p2)/(z*z-1); double d=p1/pp; z-=d; if(fabs(d)<1e-16)break;} x[i]=z; w[i]=2/((1-z*z)*pp*pp);} }
int main(int c,char**v){ double Q=atof(v[1]),umin=atof(v[2]),kap=1-1/Q; int K=(int)ceil(log(umin)/log(kap)); double x[n],w[n],xs[ns],ws[ns]; gauss(n,x,w); gauss(ns,xs,ws); long N=(long)(K+2)*n; double*R=calloc(N,8),*W=calloc(N,8); double P[n][ns][n],SW[n][ns];
 for(int i=0;i<n;i++)for(int q=0;q<ns;q++){ double z=x[i]+(1-x[i])*(xs[q]+1)/2; SW[i][q]=ws[q]*(1-x[i])/2; for(int j=0;j<n;j++){double l=1; for(int m=0;m<n;m++)if(m!=j)l*=(z-x[m])/(x[j]-x[m]); P[i][q][j]=l;} }
 double pk=1; for(int k=0;k<=K+1;k++){ for(int i=0;i<n;i++)W[(long)k*n+i]=w[i]*pk*(1-kap)/2; pk*=kap; }
 pk=1; double last=0; for(int k=0;k<=K;k++){ double h=pk*(1-kap)/2; double*Rk=R+(long)k*n,*Rn=Rk+n; 
  /* nodes with larger x (larger u) have smaller R; process all */
  for(int i=0;i<n;i++){ double rs[ns]; for(int q=0;q<ns;q++){rs[q]=0; for(int j=0;j<n;j++)rs[q]+=P[i][q][j]*Rk[j];} double X= k==0? 2*(1-pk*(1+kap+(1-kap)*x[i])/2) : 2*Rk[i]-(k>1?Rk[i-n]:0); double lo=Rk[i],hi=1e300; if(X<=lo)X=lo*1.0001+1e-9; for(int it=0;it<60;it++){ double F=0,D=0; long M=(long)k*n; for(long m=0;m<M;m++){double t=1/(X-R[m]); F+=W[m]*t; D+=W[m]*t*t;} for(int q=0;q<ns;q++){double t=1/(X-rs[q]); F+=SW[i][q]*h*t; D+=SW[i][q]*h*t*t;} if(F>1)lo=X; else hi=X; double Y=X+(F-1)*F/D; /* Newton for 1/F */ if(!(Y>lo&&Y<hi))Y= hi<1e299?(lo+hi)/2:2*X-lo+1e-9; if(fabs(Y-X)<1e-13*X){X=Y;break;} X=Y; } Rn[i]=X; last=X; }
  pk*=kap; }
 double top=0; for(long m=0;m<N;m++)if(R[m]>top)top=R[m]; printf("Q=%g K=%d  C*/(2Q)=%.8f  C*/(2Q)-log Q=%.6f  (R at u=%.1e)\n",Q,K,top,top-log(Q),pk); (void)last; }
