/* Optional Proposition (accordion graph, 2 <= p <= 3): minimum of f on H after T updates from the profile g, four orders of the updates */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 700
static int n,adj[NM][64],deg[NM]; static double p,f[NM],nx[NM];
static double phi(double x){return x>=0?pow(x,p-1):-pow(-x,p-1);}
static double M(int u){double lo=1e300,hi=-1e300,s=0;int d=deg[u];for(int i=0;i<d;i++){double v=f[adj[u][i]];if(v<lo)lo=v;if(v>hi)hi=v;s+=v;} if(d<=2||p==2)return s/d; if(hi-lo<1e-15)return lo; for(int k=0;k<45;k++){double y=.5*(lo+hi),t=0;for(int i=0;i<d;i++)t+=phi(y-f[adj[u][i]]);if(t>0)hi=y;else lo=y;}return .5*(lo+hi);}
static void e(int a,int b){adj[a][deg[a]++]=b;adj[b][deg[b]++]=a;}
int main(){ int d=10,m=12,N=m*d; double ps[]={2,2.5,3}; srand48(9);
 for(int ip=0;ip<3;ip++){p=ps[ip]; double lam=16*pow(d,-(p+1)/(p-1)); long ts=(long)((d-1)*pow(m,3)/160), T=ts*(long)floor(1/lam);
  for(int ord=0;ord<4;ord++){ memset(deg,0,sizeof deg); int K=2*m+1,H=K*d; for(int k=0;k+1<K;k++)for(int a=0;a<d;a++)for(int b=0;b<d;b++)e(k*d+a,(k+1)*d+b);
   int w=H,u=H+N,z=H+2*N; n=z+1; /* w+i-1 = w_i, i=1..N ; z boundary */ e(z,w);e(z,u); for(int i=1;i<N;i++){e(w+i-1,w+i);e(u+i-1,u+i);} for(int a=0;a<d;a++){e(w+N-1,a);e(u+N-1,(K-1)*d+a);}
   for(int x=0;x<H;x++)f[x]=1; for(int i=1;i<=N;i++)f[w+i-1]=f[u+i-1]=(double)i/N; f[z]=0; for(int x=0;x<z;x++)nx[x]=M(x);
   long E=0; for(int x=0;x<z;x++)for(int i=0;i<deg[x];i++)if(adj[x][i]!=z)E++; double D=(double)E/z;
   for(long t=0;t<T;t++){int x; if(ord==0){x=0;double b=-1;for(int v=0;v<z;v++){double g=f[v]-nx[v];if(g>b){b=g;x=v;}}} else if(ord==1){x=0;double b=-1;for(int v=0;v<z;v++){double g=(f[v]-nx[v])*(v<H?5:1);if(g>b){b=g;x=v;}}} else if(ord==2)x=(int)(t%z); else x=(int)(drand48()*z);
     f[x]=nx[x]; for(int i=0;i<deg[x];i++)if(adj[x][i]!=z)nx[adj[x][i]]=M(adj[x][i]);}
   double mn=1e9; for(int x=0;x<H;x++)if(f[x]<mn)mn=f[x]; if(f[w+N-1]<mn)mn=f[w+N-1]; if(f[u+N-1]<mn)mn=f[u+N-1];
   printf("p=%.1f d=%d m=%d inner=%d D=%.2f (D/d=%.2f) T=%ld order %d: min on H and path ends %.3f (claim >= 5/8)\n",p,d,m,z,D,D/d,T,ord,mn); fflush(stdout);} } }
