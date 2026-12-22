/* Curated by Paata Ivanisvili */
/* independent lattice test of Proposition 4.6 (two-sided level sets); grid p,q in [-L,1+L], step 1/N */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define L 2
static int N,M; 
#define ID(i,j) ((i)*M+(j))
typedef struct{double *v; double w,m; int act;} Node;
static double X(int i){return (double)(i-L*N)/N;}
static int inS(int i,int j){double p=X(i),q=X(j); return p>1e-12&&p<1-1e-12&&q>1e-12&&q<1-1e-12;}
static void env(double*f,int n){ /* concave envelope of f[0..n-1] in place */
  static int st[4096]; int k=0; for(int i=0;i<n;i++){ while(k>=2){int a=st[k-2],b=st[k-1]; if((f[b]-f[a])*(i-a)<=(f[i]-f[a])*(b-a)) k--; else break;} st[k++]=i;}
  for(int s=0;s+1<k;s++){int a=st[s],b=st[s+1]; for(int i=a+1;i<b;i++) f[i]=f[a]+(f[b]-f[a])*(i-a)/(b-a);} }
static double hull(double*v){ double ch=0; static double t[4096]; for(int i=0;i<M;i++){ memcpy(t,v+ID(i,0),M*sizeof(double)); env(t,M); for(int j=0;j<M;j++) if(inS(i,j)&&t[j]>v[ID(i,j)]){ch=fmax(ch,t[j]-v[ID(i,j)]); v[ID(i,j)]=t[j];}}
 for(int j=0;j<M;j++){ for(int i=0;i<M;i++)t[i]=v[ID(i,j)]; env(t,M); for(int i=0;i<M;i++) if(inS(i,j)&&t[i]>v[ID(i,j)]){ch=fmax(ch,t[i]-v[ID(i,j)]); v[ID(i,j)]=t[i];}} return ch;}
static double worst=-9; static long cnt=0;
static Node build(int depth){ Node x; x.v=malloc(M*M*sizeof(double)); Node a,b; if(depth==0){ x.w=x.m=pow(4,drand48()); x.act=drand48()<0.6; }
 else { a=build(depth-1); b=build(depth-1); x.w=(a.w+b.w)/2; x.m=fmin(a.m,b.m); x.act=a.act||b.act; }
 for(int i=0;i<M;i++)for(int j=0;j<M;j++) x.v[ID(i,j)]=(x.act&&inS(i,j))?-1e9:-x.m*fabs(X(j)-X(i));
 if(x.act){ if(depth>0){ for(int i=0;i<M;i++)for(int j=0;j<M;j++) if(inS(i,j)) for(int h=-L*N;h<=L*N;h++){ int i1=i+h,i2=i-h,j1=j+h,j2=j-h; double c; if(i1>=0&&i1<M&&i2>=0&&i2<M){c=0.5*(a.v[ID(i1,j)]+b.v[ID(i2,j)]); if(c>x.v[ID(i,j)])x.v[ID(i,j)]=c;} if(j1>=0&&j1<M&&j2>=0&&j2<M){c=0.5*(a.v[ID(i,j1)]+b.v[ID(i,j2)]); if(c>x.v[ID(i,j)])x.v[ID(i,j)]=c;}}}
   for(int it=0;it<20000;it++) if(hull(x.v)<1e-13) break; }
 if(depth>0){ double wl=-9; for(int i=0;i<M;i++)for(int j=0;j<M;j++) if(inS(i,j)) for(int s=-L*N;s<=L*N;s++) for(int t=-L*N;t<=L*N;t++) if((long)s*t<0){ int i1=i+s,i2=i-s,j1=j+t,j2=j-t; if(i1<0||i1>=M||i2<0||i2>=M||j1<0||j1>=M||j2<0||j2>=M) continue; double g=0.5*(a.v[ID(i1,j1)]+b.v[ID(i2,j2)])-x.v[ID(i,j)]; cnt++; if(g>wl) wl=g; } if(wl>worst) worst=wl; free(a.v); free(b.v);} return x;}
int main(int c,char**v){ N=atoi(v[1]); M=(2*L+1)*N+1; int depth=atoi(v[2]),T=atoi(v[3]); srand48(atoi(v[4])); double all=-9; for(int t=0;t<T;t++){ worst=-9; Node r=build(depth); free(r.v); if(worst>all)all=worst; } printf("N=%d depth=%d trees=%d pairs=%ld largest value of [mean of ends - value at midpoint] = %.3e\n",N,depth,T,cnt,all); }
