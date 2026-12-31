// Curated by Paata Ivanisvili
// Second-order limit problem for Q -> 1 (Lemma 4 of constructor_A.md): the least F(u,nu), 0<=u<=1, nu>=0, concave in u and in nu,
// with F >= -(1-u)nu^2 and all nu-slopes <= -u(1-u), by monotone iteration on a grid; comparison with the function F* of Theorem 2(c).
// usage: second_order_problem N M numax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){int N=atoi(v[1]),M=atoi(v[2]);double nmax=atof(v[3]);double h=1.0/N,k=nmax/M;double*F=malloc(8*(size_t)(N+1)*(M+1));int*st=malloc(4*(N+M+5));
#define f(i,j) F[(size_t)(i)*(M+1)+(j)]
for(int i=0;i<=N;i++)for(int j=0;j<=M;j++){double u=i*h,n=j*k;f(i,j)=-(1-u)*n*n;}
int it;for(it=0;it<20000;it++){double ch=0;
 for(int i=0;i<=N;i++){double u=i*h,s=u*(1-u)*k;for(int j=M-1;j>=0;j--){double z=f(i,j+1)+s;if(z>f(i,j)){if(z-f(i,j)>ch)ch=z-f(i,j);f(i,j)=z;}}
  int m=0;for(int t=0;t<=M;t++){while(m>=2){int a=st[m-2],b=st[m-1];if((f(i,b)-f(i,a))*(t-a)<=(f(i,t)-f(i,a))*(b-a))m--;else break;}st[m++]=t;}
  for(int r=0;r+1<m;r++)for(int t=st[r]+1;t<st[r+1];t++){double z=f(i,st[r])+(f(i,st[r+1])-f(i,st[r]))*(t-st[r])/(st[r+1]-st[r]);if(z>f(i,t)){if(z-f(i,t)>ch)ch=z-f(i,t);f(i,t)=z;}}}
 for(int j=0;j<=M;j++){int m=0;for(int t=0;t<=N;t++){while(m>=2){int a=st[m-2],b=st[m-1];if((f(b,j)-f(a,j))*(t-a)<=(f(t,j)-f(a,j))*(b-a))m--;else break;}st[m++]=t;}
  for(int r=0;r+1<m;r++)for(int t=st[r]+1;t<st[r+1];t++){double z=f(st[r],j)+(f(st[r+1],j)-f(st[r],j))*(t-st[r])/(st[r+1]-st[r]);if(z>f(t,j)){if(z-f(t,j)>ch)ch=z-f(t,j);f(t,j)=z;}}}
 if(ch<1e-13)break;}
double mx=0,mn=0;for(int i=0;i<=N;i++)for(int j=0;j<=M;j++){double u=i*h,n=j*k,s2=sqrt(2*n),G=s2<=u?(u-u*u*u*u)/12-u*(1-u)*n:(s2<=1?u/12*pow(1-s2,3)*(1+3*s2):0)-(1-u)*n*n,d=f(i,j)-G;if(d>mx)mx=d;if(d<mn)mn=d;}
printf("N=%d M=%d numax=%g iterations=%d: F(grid)-F* between %.2e and %.2e;  slope of F(.,0) at u=0: %.5f (1/12 = %.5f)\n",N,M,nmax,it,mn,mx,f(1,0)/h,1/12.);return 0;}
