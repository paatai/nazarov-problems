/* Curated by Paata Ivanisvili: value iteration from below for W_p on a grid (lower approximation of U) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int n,K; double *W,h,Q; static double pk(int k){double x=k/(double)K;return x*x*x;}
#define A(k,i,j) W[((k)*(long)(n+1)+(i))*(n+1)+(j)]
static double *v; static int *st;
static double hull(double *p,int stride,double sl){ /* upper concave envelope on 0..n, slope at 0 <= sl is not enforced */
  int m=0; double ch=0; for(int i=0;i<=n;i++){v[i]=p[i*(long)stride]; while(m>=2){int a=st[m-2],b=st[m-1]; if((v[b]-v[a])*(i-a)<=(v[i]-v[a])*(b-a)) m--; else break;} st[m++]=i;}
  for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1]; for(int i=a+1;i<b;i++){double x=v[a]+(v[b]-v[a])*(i-a)/(b-a); double d=x-v[i]; if(d>ch)ch=d; if(d>0)p[i*(long)stride]=x;}}
  return ch;}
int main(int c,char**a){Q=atof(a[1]);h=atof(a[2]);double B=atof(a[3]);K=atoi(a[4]);int L=atoi(a[5]),dy=atoi(a[6]);double tol=1e-7;double*T=0;n=(int)floor(B/h+.5);
 W=malloc(sizeof(double)*(K+1)*(n+1L)*(n+1L));v=malloc(8*(n+1));st=malloc(4*(n+1));double*ph=malloc(8*(n+1L)*(n+1L)),*R=malloc(8*(n+1));T=malloc(8L*(L+1)*(n+1)*(n+1));
 for(int k=0;k<=K;k++)for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double p=pk(k),x=fabs(i-j)*h/2;A(k,i,j)=(i==0||j==0)?Q*(1-p)-x:-p-x;}
 int it;double ch=1;for(it=0;it<20000&&ch>tol;it++){ch=0;
  for(int k=0;k<=K;k++){for(int i=1;i<=n;i++){double d=hull(&A(k,i,0),1,.5);if(d>ch)ch=d;d=hull(&A(k,0,i),n+1,.5);if(d>ch)ch=d;}}
  for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double m=1e9;for(int k=0;k<=K;k++){double x=A(k,i,j)+pk(k)*Q;if(x<m)m=x;}ph[i*(n+1L)+j]=m;}
  for(int i=0;i<=n;i++){double m=-1e9;for(int j=0;j<=n;j++)if(ph[i*(n+1L)+j]>m)m=ph[i*(n+1L)+j];R[i]=m;}
  for(int i=1;i<=n;i++)for(int j=1;j<=n;j++){double M=ph[i*(n+1L)+j];int k0=0;while(k0<K&&pk(k0)*Q<M-1e-12)k0++;double m=1e9;for(int k=k0;k<=K;k++){double x=A(k,i,j)+pk(k)*Q;if(x<m)m=x;}
   for(int k=0;k<k0;k++){double x=m-pk(k)*Q;if(x>A(k,i,j)){double d=x-A(k,i,j);if(d>ch)ch=d;A(k,i,j)=x;}}}
  if(dy){ for(int l=0;l<=L;l++)for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double s=1+l*(Q-1)/L,m=1e9;for(int k=0;k<=K;k++){double x=A(k,i,j)+pk(k)*s;if(x<m)m=x;}T[l*(n+1L)*(n+1L)+i*(n+1L)+j]=m;}
   #define TT(l,i,j) T[(l)*(n+1L)*(n+1L)+(i)*(n+1L)+(j)]
   for(int i=1;i<=n;i++)for(int j=1;j<=i;j++)for(int l=0;l<=L;l++){double best=-1e9;for(int e=1;e<=L;e++){int l1=2*l-L-e;if(l1<0)break;double f2=1+e*(Q-1)/L/Q;for(int d=-n;d<=n;d++){if(i-d>=0&&i-d<=n&&i+d>=0&&i+d<=n){double y=.5*TT(l1,i-d,j)+.5*f2*TT(L,i+d,j);if(y>best)best=y;}if(j-d>=0&&j-d<=n&&j+d>=0&&j+d<=n){double y=.5*TT(l1,i,j-d)+.5*f2*TT(L,i,j+d);if(y>best)best=y;}}}
     if(best>-1e8){double s=1+l*(Q-1)/L;for(int k=0;k<=K;k++){double x=best-pk(k)*s;if(x>A(k,i,j)){double d=x-A(k,i,j);if(d>ch)ch=d;A(k,i,j)=A(k,j,i)=x;}}}}}
 }
 printf("Q=%g h=%g B=%g K=%d it=%d\n",Q,h,B,K,it);int s=1;for(int i=0;i<=n;i+=s)printf("a=%.3f D=%.6f R=%.6f\n",i*h,ph[i*(n+1L)+i],R[i]);}
