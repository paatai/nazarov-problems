// Curated by Paata Ivanisvili
// General (non-dyadic) filtrations: least h with h(P)=H_{tbar(P)}(P), tbar(P)=inf of t over the cone at P; H_t biconcave envelope of h on the contact set {tbar<=t} and of b-A(t) on the ray.
// Implemented as: iterate h <- max(h, H_{tbar}) with H_t = biconcave envelope of max(h, ray).
// usage: grid_general Q N B K iterations out.bin [local]      With the last argument "local": the local problem of Theorem 7, where tbar(P) is replaced by t(P).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int N,K; static double Q,B,st; static double*hh,*HH; static int*stk;
#define h(i,j) hh[(size_t)(i)*(N+1)+(j)]
#define H(k,i,j) HH[((size_t)(k)*(N+1)+(i))*(N+1)+(j)]
static double hull(double*v,int n,int inc){int m=0;for(int t=0;t<n;t++){double vt=v[(size_t)t*inc];while(m>=2){int t1=stk[m-1],t0=stk[m-2];double v0=v[(size_t)t0*inc],v1=v[(size_t)t1*inc];if((v1-v0)*(t-t0)<=(vt-v0)*(t1-t0))m--;else break;}stk[m++]=t;}
 double ch=0;if(m<n)for(int r=0;r+1<m;r++){int t0=stk[r],t1=stk[r+1];if(t1-t0<2)continue;double v0=v[(size_t)t0*inc],sl=(v[(size_t)t1*inc]-v0)/(t1-t0);for(int t=t0+1;t<t1;t++){double z=v0+sl*(t-t0);double*p=&v[(size_t)t*inc];if(z>*p){if(z-*p>ch)ch=z-*p;*p=z;}}}return ch;}
int main(int argc,char**argv){Q=atof(argv[1]);N=atoi(argv[2]);B=atof(argv[3]);K=atoi(argv[4]);int outer=atoi(argv[5]);int loc=argc>7;st=B/N;double dt=Q/K;
 hh=calloc((size_t)(N+1)*(N+1),8);HH=malloc(8*(size_t)(K+1)*(N+1)*(N+1));stk=malloc(4*(N+2));double*tb=malloc(8*(size_t)(N+1)*(N+1));
 #define A(t) (1+(t)*(Q-1)/Q)
 for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double a=(i<j?i:j)*st,b=(i<j?j:i)*st;h(i,j)=b<=2*Q?a*b/(4*Q):a-a*Q/b;for(int k=0;k<=K;k++){double Ak=A(k*dt);H(k,i,j)=b<=2*Ak?a*b/(4*Ak):a-a*Ak/b;}}
 double z=0;for(int it=0;it<outer;it++){double chj=0;
  for(int k=0;k<=K;k++){for(size_t q=0;q<(size_t)(N+1)*(N+1);q++)if(hh[q]>HH[(size_t)k*(N+1)*(N+1)+q])HH[(size_t)k*(N+1)*(N+1)+q]=hh[q];for(int r=0;r<30;r++){double c=0;for(int i=0;i<=N;i++){double y=hull(&H(k,i,0),N+1,1);if(y>c)c=y;}for(int j=0;j<=N;j++){double y=hull(&H(k,0,j),N+1,N+1);if(y>c)c=y;}if(c<1e-13)break;}}
  // tbar: min over lines (first coordinate fixed / second fixed); quadrant {i'<=i,j'>=j} and {i'>=i,j'<=j}
  // m1(i,j)=min_{i'<=i,j'>=j} t ; m2 symmetric
  static double*m1=0;if(!m1)m1=malloc(8*(size_t)(N+1)*(N+1));
  for(int i=0;i<=N;i++)for(int j=N;j>=0;j--){double t=(i+j)*st/2-h(i,j);if(i>0&&m1[(size_t)(i-1)*(N+1)+j]<t)t=m1[(size_t)(i-1)*(N+1)+j];if(j<N&&m1[(size_t)i*(N+1)+j+1]<t)t=m1[(size_t)i*(N+1)+j+1];m1[(size_t)i*(N+1)+j]=t;}
  for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double t=m1[(size_t)i*(N+1)+j],t2=m1[(size_t)j*(N+1)+i];if(t2<t)t=t2;if(loc)t=(i+j)*st/2-h(i,j);if(t>Q)t=Q;if(t<0)t=0;tb[(size_t)i*(N+1)+j]=t;}
  for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double t=tb[(size_t)i*(N+1)+j];int k=(int)(t/dt);if(k>=K)k=K-1;double f=(k+1)-t/dt;int k2=k+2<=K?k+2:K;double v=H(k+1,i,j)+f*(H(k+1,i,j)-H(k2,i,j));double d=v-h(i,j);if(d>0){if(d>chj)chj=d;h(i,j)=v;}}
  for(int i=1;i<=N;i++){double g=Q-i*st+h(i,i);if(g>1e-9)z=i*st;} if(it%10==9)fprintf(stderr,"it %d chj %.1e last positive %.4f\n",it,chj,z);if(chj<1e-11)break;}
 printf("%s Q %g N %d K %d: last grid point with g(b,b)>0: %.4f\n",loc?"LOCAL":"GENERAL",Q,N,K,z);
 FILE*f=fopen(argv[6],"wb");int hd[2]={N,K};double d3[3]={Q,B,st};fwrite(hd,4,2,f);fwrite(d3,8,3,f);fwrite(hh,8,(size_t)(N+1)*(N+1),f);fwrite(HH,8,(size_t)(K+1)*(N+1)*(N+1),f);fclose(f);return 0;}
