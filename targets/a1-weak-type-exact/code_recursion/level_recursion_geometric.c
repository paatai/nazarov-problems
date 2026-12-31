// Curated by Paata Ivanisvili
// Theorem 18(c), d=1: recursion with the levels p_k=(1-h)^k on a lattice in [0,B]^2.  Lower recursion: threshold W_j(P+)>=0; upper recursion: W_j(P+)>=-h*Q*p_j.
// Prints b_k = last lattice point of the diagonal with W_k(b,b) > -p_k; b_k tends to C_-^h (lower) or C_+^h (upper), up to the mesh.
// usage: level_recursion_geometric Q B n pmin h1 [h2 ...]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int n; static double *W,*S; static int *st;
#define w(i,j) W[(size_t)(i)*(n+1)+(j)]
#define s_(i,j) S[(size_t)(i)*(n+1)+(j)]
static double hull(double*v,int inc){int m=0;double ch=0;
  for(int t=0;t<=n;t++){double x=v[(size_t)t*inc];while(m>=2){int p=st[m-1],q=st[m-2];double vq=v[(size_t)q*inc];if((v[(size_t)p*inc]-vq)*(t-q)<=(x-vq)*(p-q))m--;else break;}st[m++]=t;}
  for(int r=0;r+1<m;r++){int p=st[r],q=st[r+1];double a=v[(size_t)p*inc],s=(v[(size_t)q*inc]-a)/(q-p);for(int t=p+1;t<q;t++){double y=a+s*(t-p),*z=&v[(size_t)t*inc];if(y>*z){if(y-*z>ch)ch=y-*z;*z=y;}}}return ch;}
int main(int c,char**v){double Q=atof(v[1]),B=atof(v[2]);n=atoi(v[3]);double pm=atof(v[4]),e=B/n;size_t M=(size_t)(n+1)*(n+1);W=malloc(8*M);S=malloc(8*M);st=malloc(4*(n+2));double kap=1-1/Q;
  printf("Q=%g, lattice of mesh %g in [0,%g]^2, levels down to p=%g\n",Q,e,B,pm);
  for(int a=5;a<c;a++){double h=atof(v[a]),res[2];
    for(int up=0;up<2;up++){for(size_t t=0;t<M;t++)W[t]=S[t]=-1e18;double p=1,pp=1;int z=0;
      for(int k=0;p>pm;k++,pp=p,p*=1-h){double th=up?h*Q*pp:0;
        if(k)for(int i=0;i<=n;i++)for(int l=0;l<=n;l++)if(w(i,l)>=-th-1e-13)for(int j=(l+1)/2;j<=(l+n)/2;j++){double x=pp*Q+.5*(w(i,l)+w(i,2*j-l));if(x>s_(i,j))s_(i,j)=x;if(x>s_(j,i))s_(j,i)=x;}
        for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double x=s_(i,j)-p*Q,y=i&&j?-p-fabs((double)(i-j))*e/2:Q*(1-p)-(i+j)*e/2;w(i,j)=i&&j?fmax(x,fmax(y,w(i,j))):y;}
        for(int r=0;r<5000;r++){double d=0,y;for(int i=0;i<=n;i++){y=hull(&w(i,0),1);if(y>d)d=y;}for(int i=0;i<=n;i++)for(int j=0;j<i;j++){double x=fmax(w(i,j),w(j,i));w(i,j)=w(j,i)=x;}if(d<1e-9*p)break;}
        z=0;for(int i=1;i<=n;i++)if(w(i,i)>-p*(1-1e-5))z=i;}
      res[up]=z*e;}
    double k1=kap*(1-h),k2=kap/(1-h);printf("h=%.3f: C_-^h ~ %.3f  C_+^h ~ %.3f   (Q''=%.4f, Q'=%.4f)\n",h,res[0],res[1],1/(1-k1),k2<1?1/(1-k2):INFINITY);fflush(stdout);}
  return 0;}
