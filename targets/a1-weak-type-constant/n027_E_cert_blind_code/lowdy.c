/* Curated by Paata Ivanisvili
   Rigorous lower bounds for U(z,s) (integers, unit 2^-40, every operation rounded down).
   Only consequences of the main inequality are used: averages in (a,s) or (b,s) with m_i = 1, the in-place monotonicity, and the MIDPOINT inequality with w_2>Q m (dyadic reading).
   Usage: lowdy Qp Qq hp hq n N qm : Q = Qp/Qq, step h = hp/hq, grid 0..n, s-levels 1+k(Q-1)/N, slanted lines |q| <= qm */
#include <stdio.h>
#include <stdlib.h>
typedef long long L; typedef __int128 LL;
int n,N,qm; L *U,Qp,Qq,hp,hq; const L S=1LL<<40;
#define A(k,i,j) U[((k)*(long)(n+1)+(i))*(n+1)+(j)]
static L fl(LL a,LL b){LL q=a/b; if(a%b!=0&&((a<0)!=(b<0)))q--; return (L)q;} /* floor, b>0 */
static L v[4096]; static L*pp[4096]; static int st[4096];
static int env(int c){int m=0,ch=0;for(int i=0;i<c;i++){v[i]=*pp[i];while(m>=2){int a=st[m-2],b=st[m-1];if((LL)(v[b]-v[a])*(i-a)<=(LL)(v[i]-v[a])*(b-a))m--;else break;}st[m++]=i;}
 for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1];for(int i=a+1;i<b;i++){L y=fl((LL)v[a]*(b-i)+(LL)v[b]*(i-a),b-a);if(y>v[i]+1024){*pp[i]=y;ch=1;}}}return ch;}
int main(int c,char**a){Qp=atoll(a[1]);Qq=atoll(a[2]);hp=atoll(a[3]);hq=atoll(a[4]);n=atoi(a[5]);N=atoi(a[6]);qm=atoi(a[7]);
 U=malloc(8*(N+1)*(n+1L)*(n+1L));L*R=malloc(8*(n+1));
 for(int k=0;k<=N;k++)for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){L x2=llabs((L)i-j)*hp; /* |x| = x2/(2hq) */
   L y=fl(-(LL)x2*S,2*hq); A(k,i,j)=(i==0||j==0)?S+fl((LL)k*(Qp-Qq)*S,(LL)N*Qq)+y:y;}
 int ch=1,it;for(it=0;it<20000&&ch;it++){ch=0;
  for(int i=1;i<=n;i++)for(int dir=0;dir<2;dir++){
   #define P(k,j) (dir?&A(k,j,i):&A(k,i,j))
   for(int k=0;k<=N;k++){for(int j=0;j<=n;j++)pp[j]=P(k,j);ch|=env(n+1);}
   for(int q=-qm;q<=qm;q++)for(int j0=-qm*N;j0<=n+qm*N;j0++){int m=0;for(int k=0;k<=N;k++){int j=j0+q*k;if(j<0||j>n)continue;pp[m++]=P(k,j);}if(m>=3)ch|=env(m);}}
  /* in place: U(z,s')>=(s'/s)U(z,s), s'>s ; midpoint inequality with w_2=Q+k*ds>Q, m_2=w_2/Q */
  for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)for(int k=1;k<=N;k++)for(int l=0;l<k;l++)if(A(l,i,j)>0){
     L y=fl((LL)A(l,i,j)*((LL)N*Qq+(LL)k*(Qp-Qq)),(LL)N*Qq+(LL)l*(Qp-Qq));if(y>A(k,i,j)+1024){A(k,i,j)=y;ch=1;}}
  for(int i=1;i<=n;i++)for(int j=1;j<=i;j++)for(int l=0;l<=N;l++)for(int k=1;k<=N;k++){int l1=2*l-N-k;if(l1<0)break;
     for(int d=-n;d<=n;d++)for(int c=0;c<2;c++){int i1=c?i:i-d,j1=c?j-d:j,i2=c?i:i+d,j2=c?j+d:j;if(i1<0||j1<0||i2<0||j2<0||i1>n||j1>n||i2>n||j2>n)continue;
      /* (1/2)U(z1,s_l1)+(1/2)(1+k ds/Q)U(z2,Q) */
      L y=fl((LL)A(l1,i1,j1)*((LL)N*Qp)+(LL)A(N,i2,j2)*((LL)N*Qp+(LL)k*(Qp-Qq)),(LL)2*N*Qp);
      if(y>A(l,i,j)+1024){A(l,i,j)=A(l,j,i)=y;ch=1;}}}
 }
 printf("Q=%lld/%lld h=%lld/%lld n=%d N=%d qm=%d it=%d, lower bounds D(c)*2^40:\n",Qp,Qq,hp,hq,n,N,qm,it);
 for(int i=1;i<=n;i++)if(A(N,i,i)>0)printf(" c=%.4f D>=%lld (%.6f)\n",(double)i*hp/hq,A(N,i,i),(double)A(N,i,i)/S);
 return 0;}
