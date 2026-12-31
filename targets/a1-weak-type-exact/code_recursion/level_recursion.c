// Curated by Paata Ivanisvili
// Theorem 10 (d=1, coordinate directions): recursion in the slope p, p_k = 1-k/K, on the lattice of mesh B/n in [0,B]^2 (all moves inside the square).
// Lower recursion: W_k = least function concave in a and in b, = Q(1-p_k)-|x| for min(a,b)=0, >= -p_k on a=b, W_k+p_k Q >= S_k,
//   S_k = max(S_{k-1}, p_{k-1}Q+(W_{k-1}(P+)+W_{k-1}(P-))/2 with W_{k-1}(P+) >= 0);  g_lower = W_n+p_n Q, n = K+ceil(Q-1).
// Upper recursion: the same with W_{k-1}(P+) >= -Q/K;  g_upper = W_K.   Proved: 0 <= g-g_lower <= Q(Q-1)/K, 0 <= g_upper-g <= Q(Q-1)/K.
// usage: level_recursion Q B n K1 [K2 ...]      prints the values g(b,b) at 6 points, the last lattice point with g_lower(b,b)>0, max and min of g_upper-g_lower
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int n; static double *W,*S; static int *st;
#define w(i,j) W[(size_t)(i)*(n+1)+(j)]
#define s_(i,j) S[(size_t)(i)*(n+1)+(j)]
static double hull(double*v,int inc){int m=0;double ch=0;
  for(int t=0;t<=n;t++){double x=v[(size_t)t*inc];while(m>=2){int p=st[m-1],q=st[m-2];double vq=v[(size_t)q*inc];if((v[(size_t)p*inc]-vq)*(t-q)<=(x-vq)*(p-q))m--;else break;}st[m++]=t;}
  for(int r=0;r+1<m;r++){int p=st[r],q=st[r+1];double a=v[(size_t)p*inc],s=(v[(size_t)q*inc]-a)/(q-p);for(int t=p+1;t<q;t++){double y=a+s*(t-p),*z=&v[(size_t)t*inc];if(y>*z){if(y-*z>ch)ch=y-*z;*z=y;}}}return ch;}
static void run(double Q,int K,double h,int upper,double*out){int L=upper?K:K+(int)ceil(Q-1);double th=upper?Q/K:0;
  for(int i=0;i<=n;i++)for(int j=0;j<=n;j++)s_(i,j)=w(i,j)=-1e18;
  for(int k=0;k<=L;k++){double p=1-(double)k/K,pp=p+1./K;
    if(k)for(int i=0;i<=n;i++)for(int l=0;l<=n;l++)if(w(i,l)>=-th-1e-13)for(int j=(l+1)/2;j<=(l+n)/2;j++){double x=pp*Q+.5*(w(i,l)+w(i,2*j-l));if(x>s_(i,j))s_(i,j)=x;if(x>s_(j,i))s_(j,i)=x;}
    for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double x=s_(i,j)-p*Q,y=i&&j?-p-fabs((double)(i-j))*h/2:Q*(1-p)-(i+j)*h/2;w(i,j)=i&&j?fmax(x,fmax(y,w(i,j))):y;} // the W_k do not decrease in k
    for(int r=0;r<5000;r++){double d=0,y;for(int i=0;i<=n;i++){y=hull(&w(i,0),1);if(y>d)d=y;}for(int i=0;i<=n;i++)for(int j=0;j<i;j++){double x=fmax(w(i,j),w(j,i));w(i,j)=w(j,i)=x;}if(d<1e-11)break;}}
  double pn=1-(double)L/K;for(int i=0;i<=n;i++)for(int j=0;j<=n;j++)out[(size_t)i*(n+1)+j]=w(i,j)+pn*Q;}
int main(int c,char**v){double Q=atof(v[1]),B=atof(v[2]);n=atoi(v[3]);double h=B/n;size_t M=(size_t)(n+1)*(n+1);W=malloc(8*M);S=malloc(8*M);st=malloc(4*(n+2));double*lo=malloc(8*M),*up=malloc(8*M);
  printf("Q=%g, lattice of mesh %g in [0,%g]^2\n",Q,h,B);
  for(int q=4;q<c;q++){int K=atoi(v[q]);run(Q,K,h,0,lo);run(Q,K,h,1,up);double mx=-1e9,mn=1e9;int z=0;for(size_t t=0;t<M;t++){double d=up[t]-lo[t];if(d>mx)mx=d;if(d<mn)mn=d;}
    for(int i=1;i<=n&&lo[(size_t)i*(n+2)]>1e-9;i++)z=i;printf("K=%4d  g_lower(b,b)>0 up to b=%.3f   g_upper-g_lower in [%.1e, %.4f], bound 2Q(Q-1)/K = %.4f\n   ",K,z*h,mn,mx,2*Q*(Q-1)/K);
    for(int t=1;t<=6;t++){int i=(int)(t*Q*.33/h+.5);printf(" b=%.2f: %.5f/%.5f",i*h,lo[(size_t)i*(n+2)],up[(size_t)i*(n+2)]);}printf("\n");fflush(stdout);}
  return 0;}
