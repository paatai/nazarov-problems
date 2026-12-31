// Curated by Paata Ivanisvili : outer problem on the logarithmic grid u_i=2^{-i/R}, i=0..M (doubling is exact), u=0 added. Output Phi (M+1)^2 doubles.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
int R,M; vector<double> F,X;
// points: x_0=1 > x_1 > ... > x_M > 0 (value 0 at x=0 and at x=1)
static double hull(double*p,long s,vector<double>&v,vector<int>&st){int m=0;double ch=0;auto x=[&](int i){return i>M?0.0:X[i];};auto y=[&](int i){return i>M?0.0:v[i];};
 for(int i=0;i<=M+1;i++){if(i<=M)v[i]=p[i*s];while(m>=2){int a=st[m-2],b=st[m-1];if((y(b)-y(a))*(x(a)-x(i))<=(y(i)-y(a))*(x(a)-x(b)))m--;else break;}st[m++]=i;}
 for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1];for(int i=a+1;i<b;i++){double z=y(a)+(y(b)-y(a))*(x(a)-x(i))/(x(a)-x(b));double d=z-v[i];if(d>0){if(d>ch)ch=d;p[i*s]=z;}}}return ch;}
int main(int c,char**a){R=atoi(a[1]);M=R*atoi(a[2]);long S=M+1;X.resize(M+1);for(int i=0;i<=M;i++)X[i]=pow(2.0,-(double)i/R);F.assign(S*S,0);vector<double>v(S+1);vector<int>st(S+2);double ch=1;int it=0;
 for(;it<100000&&ch>2e-16;it++){ch=0;for(int j=1;j<=M;j++)for(int i=1;i<=M;i++){double u=X[i],w=X[j];double&f=F[i*S+j];if(j>=R){double x=.5*F[i*S+j-R]+u*w*(1-u);if(x>f){ch=max(ch,(x-f));f=x;}}if(i>=R){double x=.5*F[(i-R)*S+j]+u*w*(1-w);if(x>f){ch=max(ch,(x-f));f=x;}}}
  for(int i=1;i<=M;i++)ch=max(ch,hull(&F[i*S],1,v,st));for(int j=1;j<=M;j++)ch=max(ch,hull(&F[j],S,v,st));}
 fprintf(stderr,"R %d M %d it %d ch %.1e Phi(1/2,1/2) %.12f\n",R,M,it,ch,F[R*S+R]);
 FILE*g=fopen(a[3],"wb");fwrite(F.data(),8,S*S,g);fclose(g);}
