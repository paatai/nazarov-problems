/* Curated by Paata Ivanisvili.  Count states (n1,n2) of three intervals, index m(m+1)/2+n2, m=n1+n2.  Q += w * last(E) * T^(s-1). */
#include <string.h>
#include <stdlib.h>
static int id(int a,int b){int m=a+b;return m*(m+1)/2+b;}
void dp(int s,const double*T,const double*E,double w,double*Q,int N,double*A,double*B){
  int k,m,a,b; int *up=malloc(3*N*sizeof(int)); int i=0;
  for(m=0;m<=s;m++)for(b=0;b<=m;b++,i++){int n1=m-b;up[3*i]=i;up[3*i+1]=(m<s)?id(n1+1,b):0;up[3*i+2]=(m<s)?id(n1,b+1):0;}
  A[0]=1.;
  for(k=0;k<s;k++){int nk=(k+1)*(k+2)/2,nn=(k+2)*(k+3)/2; const double*M=(k<s-1)?T:E; for(i=0;i<nn;i++)memset(B+(long)i*N,0,nn*sizeof(double));
    for(i=0;i<nk;i++){double*ai=A+(long)i*N; for(a=0;a<3;a++){double*bi=B+(long)up[3*i+a]*N; double t0=M[3*a],t1=M[3*a+1],t2=M[3*a+2]; int j=0,mm; for(mm=0;mm<=k;mm++){int off=mm+1; for(b=0;b<=mm;b++,j++){double x=ai[j]; bi[j]+=t0*x; bi[j+off]+=t1*x; bi[j+off+1]+=t2*x;}}}}
    double*tmp=A;A=B;B=tmp;}
  for(i=0;i<N;i++){double*q=Q+(long)i*N,*ai=A+(long)i*N;int j;for(j=0;j<N;j++)q[j]+=w*ai[j];}
  free(up);
}
