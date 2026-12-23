/* Curated by Paata Ivanisvili */
/* two-sided level sets, a single weight with 2^D pieces, no rearrangement, prescribed set T of pieces: minimal cost for signs and for
   multipliers in [-1,1] on a lattice of step 1/N. Line 1: minimum over all starts with p+q=s (mean of psi prescribed), s=1/2,1,3/2.
   Line 2: number of starts in S (both means prescribed) where the two costs differ. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define L 2
static int N,M; static double W[64]; static int S[64];
#define ID(i,j) ((i)*M+(j))
static double X(int i){return (double)(i-L*N)/N;}
static double leaf(double p,double q,double w,int t){ if(t&&p>0&&p<1&&q>0&&q<1) return w*(p+q-2*p*q); return w*fabs(p-q);}
static double best(double*a,double*b,int i,int j,int mult){ double B=1e9; int K=(2*L+1)*N; for(int s=-K;s<=K;s++){ int i1=i+s,i2=i-s; if(i1<0||i2<0||i1>=M||i2>=M) continue; if(!mult){ double c=0.5*(a[ID(i1,j)]+b[ID(i2,j)]); if(c<B)B=c; } else { int lo=s>0?-K:0,hi=s>0?0:K; if(s==0) lo=-K; for(int t=lo;t<=hi;t++){ int j1=j+t,j2=j-t; if(j1<0||j2<0||j1>=M||j2>=M) continue; double c=0.5*(a[ID(i1,j1)]+b[ID(i2,j2)]); if(c<B)B=c; } } }
 if(!mult) for(int t=-K;t<=K;t++){ int j1=j+t,j2=j-t; if(j1<0||j2<0||j1>=M||j2>=M) continue; double c=0.5*(a[ID(i,j1)]+b[ID(i,j2)]); if(c<B)B=c; } return B; }
static double* node(int d,int k,int mult){ double*g=malloc(M*M*sizeof(double)); if(d==0){ for(int i=0;i<M;i++)for(int j=0;j<M;j++) g[ID(i,j)]=leaf(X(i),X(j),W[k],S[k]); return g; } double*a=node(d-1,2*k,mult),*b=node(d-1,2*k+1,mult); for(int i=0;i<M;i++)for(int j=0;j<M;j++) g[ID(i,j)]=best(a,b,i,j,mult); free(a); free(b); return g; }
int main(int c,char**v){ N=atoi(v[1]); M=(2*L+1)*N+1; int D=atoi(v[2]),T=atoi(v[3]); srand48(atoi(v[4])); int n=1<<D,nd=0,pd=0,pt=0; double big=0; for(int t=0;t<T;t++){ int any=0; for(int k=0;k<n;k++){W[k]=exp(2.5*drand48()); S[k]=drand48()<0.6; any|=S[k];} if(!any)S[0]=1; double*g[2]={node(D,0,0),node(D,0,1)}; for(int h=1;h<=3;h++){ double r[2]={1e9,1e9}; for(int m=0;m<2;m++)for(int i=0;i<M;i++){int j=2*L*N+h*N/2-i; if(j<0||j>=M)continue; if(g[m][ID(i,j)]<r[m])r[m]=g[m][ID(i,j)];} double rel=r[0]/r[1]-1; if(rel>1e-9)nd++; if(rel>big)big=rel; } int f=0; for(int i=L*N+1;i<(L+1)*N;i++)for(int j=L*N+1;j<(L+1)*N;j++) if(g[0][ID(i,j)]>g[1][ID(i,j)]+1e-9) f=1; pd+=f; pt++; free(g[0]);free(g[1]); }
 printf("N=%d pieces=%d weights=%d: mean of psi prescribed: differences %d of %d, largest %.1e; both means prescribed: weights with a difference %d of %d\n",N,n,T,nd,3*T,big,pd,pt); }
