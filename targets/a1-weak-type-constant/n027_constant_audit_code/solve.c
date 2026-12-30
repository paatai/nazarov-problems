/* Curated by Paata Ivanisvili
   Hostile audit of the constant C(Q), N027: own solver, d = 1, multipliers +-1, coordinate lines.
   Slope recursion of [R], Theorem 10, with K levels p_k = 1-k/K on the lattice {0,e,...,B}^2, from below (threshold 0) and from above (threshold -Q/K).
   W_k = least function concave in a and in b with W_k >= l_{p_k} (chord between (0,b) and (b,b)) and W_k + p_k Q >= S_k (jumps).
   usage: solve Q K n B out_low.bin out_up.bin ; writes W_k, k=0..K, as doubles                                                        */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int n; static double *X; static int *hs;
#define ID(i,j) ((i)*(n+1)+(j))
static double hull(double *f,int st){ /* least concave majorant of f[0],f[st],...; returns the largest change */
  int m=0; double ch=0; for(int i=0;i<=n;i++){ double y=f[i*st];
    while(m>=2){ int a=hs[m-2],b=hs[m-1]; if((f[b*st]-f[a*st])*(double)(i-b)<=(y-f[b*st])*(double)(b-a)) m--; else break; } hs[m++]=i; }
  for(int k=0;k+1<m;k++){ int a=hs[k],b=hs[k+1]; double u=f[a*st],v=f[b*st]; for(int i=a+1;i<b;i++){ double y=u+(v-u)*(i-a)/(double)(b-a); if(y>f[i*st]){ if(y-f[i*st]>ch) ch=y-f[i*st]; f[i*st]=y; } } }
  return ch; }
static double ell(double Q,double p,double a,double b){ if(a>b){double t=a;a=b;b=t;} if(b==0) return Q*(1-p); return (1-a/b)*(Q*(1-p)-b/2)-(a/b)*p; }
int main(int c,char**v){ double Q=atof(v[1]); int K=atoi(v[2]); n=atoi(v[3]); double B=atof(v[4]),e=B/n; int M=(n+1)*(n+1); hs=malloc((n+2)*sizeof(int));
  for(int up=0;up<2;up++){ double *W=malloc((size_t)M*8*(K+1)),*S=malloc((size_t)M*8); for(int i=0;i<M;i++) S[i]=-1e300; double thr=up?-Q/K:0; long tot=0;
    for(int k=0;k<=K;k++){ double p=1-(double)k/K,*w=W+(size_t)k*M;
      if(k){ double *u=W+(size_t)(k-1)*M,q=1-(double)(k-1)/K;
        for(int i=0;i<=n;i++) for(int j=0;j<=n;j++){ double s=S[ID(i,j)];
          int r=j<n-j?j:n-j; for(int t=-r;t<=r;t++) if(u[ID(i,j+t)]>=thr){ double y=q*Q+.5*(u[ID(i,j+t)]+u[ID(i,j-t)]); if(y>s) s=y; }
          r=i<n-i?i:n-i; for(int t=-r;t<=r;t++) if(u[ID(i+t,j)]>=thr){ double y=q*Q+.5*(u[ID(i+t,j)]+u[ID(i-t,j)]); if(y>s) s=y; } S[ID(i,j)]=s; } }
      for(int i=0;i<=n;i++) for(int j=0;j<=n;j++){ double y=ell(Q,p,i*e,j*e); if(k){ double a=S[ID(i,j)]-p*Q,b=w[ID(i,j)-M]; if(a>y) y=a; if(b>y) y=b; } w[ID(i,j)]=y; }
      double ch=1; int it=0; while(ch>1e-9&&it<20000){ ch=0; for(int i=0;i<=n;i++){ double d=hull(w+ID(i,0),1); if(d>ch) ch=d; } for(int j=0;j<=n;j++){ double d=hull(w+j,n+1); if(d>ch) ch=d; } it++; } tot+=it; }
    FILE*f=fopen(v[5+up],"wb"); fwrite(W,8,(size_t)M*(K+1),f); fclose(f); double *w=W+(size_t)K*M; int z=0; while(z<=n&&w[ID(z,z)]>1e-7) z++;
    printf("%s Q=%g K=%d n=%d B=%g sweeps=%ld first zero on the diagonal near %.4f  D: ",up?"upper":"lower",Q,K,n,B,tot,z*e); for(int i=0;i<=n;i+=n/12) printf("%.4f ",w[ID(i,i)]); printf("\n"); fflush(stdout); free(W); free(S); }
  return 0; }
