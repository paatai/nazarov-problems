/* Curated by Paata Ivanisvili
   Lattice check of Prop. 4.6 of the paper (prescribed set T of leaves, two-sided level sets), random weight trees.
   V_J = smallest lattice function that is concave in p and in q, >= -m|q-p| on R, >= values of the axis-parallel splits.
   Usage: lattice_prop46_scan DEPTH TREES. Prints for N = 12, 24, 48 the maximum over all inner nodes and all lattice steps with
   dp*dq<=0 of (V_{J+}(P+)+V_{J-}(P-))/2 - V_J(P). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 97
typedef struct { double m; int act; double v[MAXN][MAXN]; } Node;
static int N;
static double val(const Node*a,int i,int j){ if(i<=0||j<=0||i>=N||j>=N||!a->act) return -a->m*abs(j-i)/(double)N; return a->v[i][j]; }
static void env(double*y,int n){ static int h[MAXN+1]; int k=0; for(int i=0;i<=n;i++){ while(k>=2 && (y[h[k-1]]-y[h[k-2]])*(i-h[k-2])<=(y[i]-y[h[k-2]])*(h[k-1]-h[k-2])) k--; h[k++]=i; }
  for(int s=0;s+1<k;s++) for(int i=h[s]+1;i<h[s+1];i++) y[i]=y[h[s]]+(y[h[s+1]]-y[h[s]])*(i-h[s])/(double)(h[s+1]-h[s]); }
static void relax(Node*a){ double y[MAXN]; for(int it=0;it<20000;it++){ double d=0;
   for(int j=1;j<N;j++){ for(int i=0;i<=N;i++) y[i]=val(a,i,j); env(y,N); for(int i=1;i<N;i++){ d=fmax(d,y[i]-a->v[i][j]); a->v[i][j]=y[i]; } }
   for(int i=1;i<N;i++){ for(int j=0;j<=N;j++) y[j]=val(a,i,j); env(y,N); for(int j=1;j<N;j++){ d=fmax(d,y[j]-a->v[i][j]); a->v[i][j]=y[j]; } }
   if(d<1e-13) break; } }
static double gmax, ginner;
static void combine(Node*r,const Node*a,const Node*b){ r->m=fmin(a->m,b->m); r->act=a->act||b->act; if(!r->act) return;
   for(int i=1;i<N;i++) for(int j=1;j<N;j++){ double w=-1e9; for(int s=-N;s<=N;s++){ w=fmax(w,.5*(val(a,i+s,j)+val(b,i-s,j))); w=fmax(w,.5*(val(a,i,j+s)+val(b,i,j-s))); } r->v[i][j]=w; }
   relax(r);
   for(int i=1;i<N;i++) for(int j=1;j<N;j++) for(int s=-N;s<=N;s++) for(int t=0;t<=N-abs(s);t++){ int tt=(s>0)?-t:t; double g=.5*(val(a,i+s,j+tt)+val(b,i-s,j-tt))-r->v[i][j]; if(g>gmax) gmax=g; } }
static double rnd(void){ return rand()/(RAND_MAX+1.0); }
int main(int c,char**v){ int depth=atoi(v[1]), trees=atoi(v[2]); int Ns[3]={12,24,48};
  double worst[3]={0,0,0}; double rel[3]={0,0,0};
  for(int t=0;t<trees;t++){ int L=1<<depth; double w[16]; int T[16]; int any=0; srand(1000*depth+t); for(int i=0;i<L;i++){ w[i]=exp(2.5*rnd()); T[i]=rnd()<.6; any|=T[i]; } if(!any) T[0]=1;
    for(int k=0;k<3;k++){ N=Ns[k]; gmax=0; Node*A=calloc(L,sizeof(Node)),*B=calloc(L,sizeof(Node));
      for(int i=0;i<L;i++){ A[i].m=w[i]; A[i].act=T[i]; for(int x=1;x<N;x++) for(int y=1;y<N;y++) A[i].v[x][y]=-1e9; if(T[i]) relax(&A[i]); }
      for(int n=L;n>1;n/=2){ for(int i=0;i<n/2;i++){ memset(&B[i],0,sizeof(Node)); combine(&B[i],&A[2*i+1],&A[2*i]); } Node*C=A;A=B;B=C; }
      if(gmax>worst[k]) worst[k]=gmax; free(A);free(B); } }
  printf("depth %d, %d trees: max gain of dp*dq<=0 over axis-parallel: N=12 %.2e, N=24 %.2e, N=48 %.2e\n",depth,trees,worst[0],worst[1],worst[2]); return 0; }
