/* Curated by Paata Ivanisvili
   Reading C (weights 1/2, 1/2): UNFINISHED attempt, floating point, not used in any proof. Usage: solveH Qp Qq B n K out bigmax [n0 file0 n1 file1 lam]
   p_k = round(1e7 (k/K)^3)/1e7 (p_1 >= 1e-7); output: 64-bit integers, unit 1e-12. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int n,K;static double *W,*PT,Q,B,h,mu=2e-9,TA=1e-10,mm=2e-8;static char*dirty;static double v[8192];static int st[8192];
#define A(k,i,j) W[((k)*(long)(n+1)+(i))*(n+1)+(j)]
static double pk(int k){return PT[k];}
static double hull(double*p){int m=0;double ch=0;for(int i=0;i<=n;i++){v[i]=p[i]+mu*i*(double)i;while(m>=2){int a=st[m-2],b=st[m-1];if((v[b]-v[a])*(i-a)<=(v[i]-v[a])*(b-a))m--;else break;}st[m++]=i;}
 if(m==n+1)return 0;for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1];if(b==a+1)continue;double sl=(v[b]-v[a])/(b-a);for(int i=a+1;i<b;i++){double x=v[a]+sl*(i-a),d=x-v[i];if(d>0){if(d>ch)ch=d;p[i]=x-mu*i*(double)i;}}}return ch;}
/* make W_k biconcave (with TC on the diagonal cells and the condition at the side b=B) */
static int fix(int k,double tol){int it;for(it=0;it<100000;it++){double ch=0,d;
  for(int i=1;i<=n;i++){d=hull(&A(k,i,0));if(d>ch)ch=d;}
  for(int j=1;j<=n;j++)for(int i=1;i<j;i++){double a=A(k,j,i),b=A(k,i,j);if(a>b)A(k,i,j)=a;else A(k,j,i)=b;}
  for(int i=n;i>=1;i--){double r;if(i==n)r=A(k,n-1,n)+mu;else r=(A(k,i,n-1)-(h/2)*(1-i/(double)n)-(i/(double)n)*A(k,i+1,n))/(1-i/(double)n)+mu*n;d=r-A(k,i,n);if(d>0){if(d>ch)ch=d;A(k,i,n)=A(k,n,i)=r;}}
  if(ch<tol)break;}
 dirty[k]=0;return it;}
static double slopes(void){double ch=0;
 for(int k=0;k<K;k++)for(int i=1;i<=n;i++){double r=A(K,1,i)+(1-pk(k))*Q+mu+TA*(K-k)-A(k,1,i);if(r>0){if(r>ch)ch=r;dirty[k]=1;A(k,1,i)+=r;A(k,i,1)=A(k,1,i);}}
 for(int i=0;i<n;i++)for(int j=i;j<n;j++){int k0=0;for(;k0<K;k0++)if(A(k0,i,j)<=-mu&&A(k0,i+1,j)<=-mu&&A(k0,i,j+1)<=-mu&&A(k0,i+1,j+1)<=-mu)break;
  for(int l=k0-1;l>=0;l--){double dp=(pk(k0)-pk(l))*Q+mu+TA*(k0-l);for(int e=0;e<4;e++){int x=i+(e&1),y=j+(e>>1);if(x==0||y==0)continue;double r=A(k0,x,y)+dp-A(l,x,y);if(r>0){if(r>ch)ch=r;dirty[l]=1;A(l,x,y)+=r;A(l,y,x)=A(l,x,y);}}}}
 return ch;}
#include "midH.h"
int main(int c,char**a){Q=atof(a[1])/atof(a[2]);B=atof(a[3]);n=atoi(a[4]);K=atoi(a[5]);int bm=atoi(a[7]);h=B/n;W=malloc(8L*(K+1)*(n+1)*(n+1));PT=malloc(8*(K+1));dirty=malloc(K+1);
 for(int k=0;k<=K;k++){long long q=(20000000LL*k*k*k+(long long)K*K*K)/(2LL*K*K*K);PT[k]=q/1e7;}PT[0]=1e-7;for(int k=1;k<=K;k++)if(PT[k]<=PT[k-1])PT[k]=PT[k-1]+1e-7;
 for(int k=0;k<=K;k++){dirty[k]=1;double p=pk(k);for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double x=abs(i-j)*h/2;A(k,i,j)=(i==0||j==0)?Q*(1-p)-x:(abs(i-j)<=1?-p:-p-x)+mu;}}
 if(c>12){int nn[2]={atoi(a[8]),atoi(a[10])};char*fn[2]={a[9],a[11]};double lam=atof(a[12]),cf[2]={-lam,1+lam};double*X=calloc((n+1L)*(n+1),8);long long*Y[2];FILE*g[2];for(int f=0;f<2;f++){Y[f]=malloc(8L*(nn[f]+1)*(nn[f]+1));g[f]=fopen(fn[f],"rb");}
  for(int k=0;k<=K;k++){for(long q=0;q<(n+1L)*(n+1);q++)X[q]=0;for(int f=0;f<2;f++){int m=nn[f];if(fread(Y[f],8,(m+1L)*(m+1),g[f])==0)return 1;for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double x=i*(double)m/n,y=j*(double)m/n;int p=(int)x,q=(int)y;if(p>=m)p=m-1;if(q>=m)q=m-1;x-=p;y-=q;long long*Z=Y[f]+(long)p*(m+1)+q;X[i*(n+1L)+j]+=cf[f]*1e-12*((1-x)*(1-y)*Z[0]+x*(1-y)*Z[m+1]+(1-x)*y*Z[1]+x*y*Z[m+2]);}}
   for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)if(X[i*(n+1L)+j]>A(k,i,j))A(k,i,j)=X[i*(n+1L)+j];}}
 for(int big=0;big<bm;big++){int its=0,r=0;double d;do{for(int k=0;k<=K;k++)if(dirty[k])its+=fix(k,big<3?1e-9:3e-12);d=slopes();r++;}while(d>1e-10&&r<200);
  double md=mid();fprintf(stderr,"big %d rounds %d its %d mid %.3e\n",big,r,its,md);if(md<1e-9)break;}
 for(int r=0;r<50;r++){for(int k=0;k<=K;k++)if(dirty[k])fix(k,2e-12);if(slopes()<2e-10)break;}
 FILE*f=fopen(a[6],"wb");for(long q=0;q<(K+1L)*(n+1)*(n+1);q++){long long x=llround(W[q]*1e12);fwrite(&x,8,1,f);}fclose(f);return 0;}
