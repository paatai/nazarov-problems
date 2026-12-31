// Curated by Paata Ivanisvili : outer (first-order) problem on the lattice (i/N,j/N): least Phi, 0 on the boundary, biconcave,
// Phi(u,v) >= Phi(u,2v)/2+uv(1-u), and symmetric. Output: binary doubles (N+1)^2
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
int N; vector<double> F; 
static double hull(double*p,long s,vector<double>&v,vector<int>&st){int m=0;double ch=0;for(int i=0;i<=N;i++){v[i]=p[i*s];while(m>=2){int a=st[m-2],b=st[m-1];if((v[b]-v[a])*(i-a)<=(v[i]-v[a])*(b-a))m--;else break;}st[m++]=i;}
 for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1];for(int i=a+1;i<b;i++){double x=v[a]+(v[b]-v[a])*(i-a)/(b-a);double d=x-v[i];if(d>0){if(d>ch)ch=d;p[i*s]=x;}}}return ch;}
int main(int c,char**a){N=atoi(a[1]);long M=N+1;F.assign(M*M,0);vector<double>v(M);vector<int>st(M);double ch=1;int it=0;double h=1.0/N;
 for(;it<100000&&ch>1e-15;it++){ch=0;for(int j=N-1;j>=1;j--)for(int i=1;i<N;i++){double u=i*h,w=j*h;double&f=F[i*M+j];if(2*j<=N){double x=.5*F[i*M+2*j]+u*w*(1-u);if(x>f){ch=max(ch,x-f);f=x;}}if(2*i<=N){double x=.5*F[2*i*M+j]+u*w*(1-w);if(x>f){ch=max(ch,x-f);f=x;}}}
  for(int i=1;i<N;i++){ch=max(ch,hull(&F[i*M],1,v,st));}for(int j=1;j<N;j++)ch=max(ch,hull(&F[j],M,v,st));}
 fprintf(stderr,"N %d it %d ch %.1e Phi(1/2,1/2) %.12f\n",N,it,ch,F[(N/2)*M+N/2]);
 FILE*g=fopen(a[2],"wb");fwrite(F.data(),8,M*M,g);fclose(g);}
