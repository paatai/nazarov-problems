/* Curated by Paata Ivanisvili
   Reading B (no jumps to other points). Floating point solver for W_k on the grid i,j=0..n (step h=B/n), p_k=k/K.
   Conditions with a margin mu: rows and columns concave; if W_j>0 at a corner of a cell, there is k>j with W_k<=-mu at all corners and
   Phi_j>=Phi_k+mu at all corners (Phi_k=W_k+p_k*Q); TC; conditions at the side b=B for the extension by scaling.
   Usage: solveB Qp Qq B n K S out */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n,K,PW=2;double *W,mu=2e-9;static double pk(int k){double x=k/(double)K;return PW==1?x:PW==2?x*x:x*x*x;}
#define A(k,i,j) W[((k)*(long)(n+1)+(i))*(n+1)+(j)]
static double v[8192];static int st[8192];
static double hull(double*p,long str){int m=0;double ch=0;for(int i=0;i<=n;i++){v[i]=p[i*str]+mu*i*(double)i;while(m>=2){int a=st[m-2],b=st[m-1];if((v[b]-v[a])*(i-a)<=(v[i]-v[a])*(b-a))m--;else break;}st[m++]=i;}
 for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1];double sl=(v[b]-v[a])/(b-a);for(int i=a+1;i<b;i++){double x=v[a]+sl*(i-a);double d=x-v[i];if(d>0){if(d>ch)ch=d;p[i*str]=x-mu*i*(double)i;}}}return ch;}
int main(int c,char**a){double Q=atof(a[1])/atof(a[2]),B=atof(a[3]);n=atoi(a[4]);K=atoi(a[5]);double S=atof(a[6]);if(c>8)PW=atoi(a[8]);double h=B/n;W=malloc(8L*(K+1)*(n+1)*(n+1));
 for(int k=0;k<=K;k++){double p=pk(k);for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double x=abs(i-j)*h/2;A(k,i,j)=(i==0||j==0)?Q*(1-p)-x:(abs(i-j)<=1?-p:-p-x)+mu;}}
 double ch=1;int it;for(it=0;it<200000&&ch>2e-13;it++){ch=0;
  for(int k=0;k<=K;k++){for(int i=1;i<=n;i++){double d=hull(&A(k,i,0),1);if(d>ch)ch=d;}for(int j=1;j<=n;j++)for(int i=1;i<=n;i++)if(A(k,j,i)>A(k,i,j))A(k,i,j)=A(k,j,i);else A(k,j,i)=A(k,i,j);
   for(int i=n;i>=1;i--){double r;if(i==n)r=A(k,n-1,n)+mu;else r=(A(k,i,n-1)-(h/2)*(1-i/(double)n)-(i/(double)n)*A(k,i+1,n))/(1-i/(double)n)+mu*n;double d=r-A(k,i,n);if(d>0){if(d>ch)ch=d;A(k,i,n)=A(k,n,i)=r;}}}
  for(int i=0;i<n;i++)for(int j=i;j<n;j++){ /* cell */
   #define C4(k,op) A(k,i,j) op A(k,i+1,j) op A(k,i,j+1) op A(k,i+1,j+1)
   double mx[1024];for(int k=0;k<=K;k++){double m=A(k,i,j);if(A(k,i+1,j)>m)m=A(k,i+1,j);if(A(k,i,j+1)>m)m=A(k,i,j+1);if(A(k,i+1,j+1)>m)m=A(k,i+1,j+1);mx[k]=m;}
   int k0=0;while(k0<K&&mx[k0]>-mu)k0++; /* smallest admissible index */
   for(int l=k0-1;l>=0;l--){double dp=(pk(k0)-pk(l))*Q+mu;for(int e=0;e<4;e++){int x=i+(e&1),y=j+(e>>1);if(x==0||y==0)continue;double r=A(k0,x,y)+dp,d=r-A(l,x,y);if(d>0){if(d>ch)ch=d;A(l,x,y)=r;A(l,y,x)=r;}}}}
  if(it%200==0)fprintf(stderr,"it %d ch %.3e\n",it,ch);}
 fprintf(stderr,"it %d ch %.3e\n",it,ch);
 FILE*f=fopen(a[7],"wb");for(long q=0;q<(K+1L)*(n+1)*(n+1);q++){long long x=llround(W[q]*S);fwrite(&x,8,1,f);}fclose(f);
 for(int i=0;i<=n;i++){double m=1e9;for(int k=0;k<=K;k++){double x=A(k,i,i)+pk(k)*Q;if(x<m)m=x;}if(i*h>=2*Q-0.6&&i%(n/24>0?n/24:1)==0)printf("(%.3f,%.5f) ",i*h,m);}printf("\n");}
