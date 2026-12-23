/* Curated by Paata Ivanisvili
   Lattice check of Prop. 4.6 of the paper (prescribed set T of leaves, two-sided level sets), refinement at the worst step.
   Usage: lattice_prop46 DEPTH TREE N0 N1 N2 ... (N1, N2, ... multiples of N0).
   Finds on the lattice of size N0 the step with dp*dq<=0 that has the largest gain over V_J(P), and prints for this fixed step
   V_{J+}(P+), V_{J-}(P-), V_J(P) and the gain on all lattices. The lattice functions are lower bounds for the true ones. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 401
typedef struct { double m; int act; double v[MAXN][MAXN]; } Node;
static int N;
static double val(const Node*a,int i,int j){ if(i<=0||j<=0||i>=N||j>=N||!a->act) return -a->m*abs(j-i)/(double)N; return a->v[i][j]; }
static void env(double*y,int n){ static int h[MAXN+1]; int k=0; for(int i=0;i<=n;i++){ while(k>=2 && (y[h[k-1]]-y[h[k-2]])*(i-h[k-2])<=(y[i]-y[h[k-2]])*(h[k-1]-h[k-2])) k--; h[k++]=i; }
  for(int s=0;s+1<k;s++) for(int i=h[s]+1;i<h[s+1];i++) y[i]=y[h[s]]+(y[h[s+1]]-y[h[s]])*(i-h[s])/(double)(h[s+1]-h[s]); }
static void relax(Node*a){ double y[MAXN]; for(int it=0;it<20000;it++){ double d=0;
   for(int j=1;j<N;j++){ for(int i=0;i<=N;i++) y[i]=val(a,i,j); env(y,N); for(int i=1;i<N;i++){ d=fmax(d,y[i]-a->v[i][j]); a->v[i][j]=y[i]; } }
   for(int i=1;i<N;i++){ for(int j=0;j<=N;j++) y[j]=val(a,i,j); env(y,N); for(int j=1;j<N;j++){ d=fmax(d,y[j]-a->v[i][j]); a->v[i][j]=y[j]; } }
   if(d<1e-13) break; } }
static double gmax; static int search=1; static int loc[6]; static int curnode;
static void combine(Node*r,const Node*a,const Node*b){ r->m=fmin(a->m,b->m); r->act=a->act||b->act; if(!r->act) return;
   for(int i=1;i<N;i++) for(int j=1;j<N;j++){ double w=-1e9; for(int s=-N;s<=N;s++){ w=fmax(w,.5*(val(a,i+s,j)+val(b,i-s,j))); w=fmax(w,.5*(val(a,i,j+s)+val(b,i,j-s))); } r->v[i][j]=w; }
   relax(r);
   if(search) for(int i=1;i<N;i++) for(int j=1;j<N;j++) for(int s=-N;s<=N;s++) for(int t=0;t<=N-abs(s);t++){ int tt=(s>0)?-t:t; double g=.5*(val(a,i+s,j+tt)+val(b,i-s,j-tt))-r->v[i][j]; if(g>gmax){ gmax=g; loc[0]=curnode; loc[1]=i; loc[2]=j; loc[3]=s; loc[4]=tt; } } }
static double rnd(void){ return rand()/(RAND_MAX+1.0); }

static Node*tr[64];
int main(int c,char**v){ int depth=atoi(v[1]), t=atoi(v[2]); int L=1<<depth; double w[16]; int T[16]; int any=0; srand(1000*depth+t);
  for(int i=0;i<L;i++){ w[i]=exp(2.5*rnd()); T[i]=rnd()<.6; any|=T[i]; } if(!any) T[0]=1; int N0=atoi(v[3]);
  for(int k=3;k<c;k++){ N=atoi(v[k]); search=(k==3); gmax=0;
      for(int i=0;i<2*L;i++){ if(!tr[i]) tr[i]=malloc(sizeof(Node)); memset(tr[i],0,sizeof(Node)); }
      for(int i=0;i<L;i++){ Node*a=tr[L+i]; a->m=w[i]; a->act=T[i]; for(int x=1;x<N;x++) for(int y=1;y<N;y++) a->v[x][y]=-1e9; if(T[i]) relax(a); }
      for(int n=L-1;n>=1;n--){ curnode=n; combine(tr[n],tr[2*n+1],tr[2*n]); }
      if(k==3) printf("tree %d: node %d, P=(%d,%d)/%d, half step (%d,%d)/%d, gain %.3e\n",t,loc[0],loc[1],loc[2],N,loc[3],loc[4],N,gmax);
      int f=N/N0, n=loc[0]; double a=val(tr[2*n+1],(loc[1]+loc[3])*f,(loc[2]+loc[4])*f), b=val(tr[2*n],(loc[1]-loc[3])*f,(loc[2]-loc[4])*f), d=val(tr[n],loc[1]*f,loc[2]*f);
      printf("   N=%3d  V_J+(P+)=%.6f  V_J-(P-)=%.6f  V_J(P)=%.6f  gain at this step %.3e\n",N,a,b,d,.5*(a+b)-d); fflush(stdout); }
  return 0; }
