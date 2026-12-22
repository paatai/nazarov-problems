/* Curated by Paata Ivanisvili
   Hostile audit A: complete enumeration for d=2, n=4 sites, a two-valued law (all 2^25 configurations of the ball |x|_1<=3).
   For every configuration: number a of sites of top value, M=max weight, N=number of maximal paths.  Checked for several p_1, t, L:
   (1) P(M>n-t, N<L) <= sum_{j<t} C(n,j) p_1^{-(t-1)} P(M=n, N<L)      (raising map with the first maximal path; no factor L)
   (2) P(M<=n-m) <= (1-theta_n)^m <= (1-theta)^{m-1}, theta_n=P(0 joined to distance n-1 by sites of top value) (S14' with n sites; theta<=theta_n)
   (3) the number of configurations with M=n and N<L etc. is exact (integers); probabilities are evaluated in long double.   gcc -O2 -o exact_n4 exact_n4.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int main(void){ int id[9][9],S=0,X[25],Y[25]; memset(id,-1,sizeof id);
 for(int x=-3;x<=3;x++)for(int y=-3;y<=3;y++)if(abs(x)+abs(y)<=3){X[S]=x;Y[S]=y;id[x+4][y+4]=S++;}
 int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1}; unsigned P[40];int np=0,far[40];
 for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++){int x[4]={0,dx[a],dx[a]+dx[b],dx[a]+dx[b]+dx[c]},y[4]={0,dy[a],dy[a]+dy[b],dy[a]+dy[b]+dy[c]};int ok=1;for(int i=0;i<4;i++)for(int j=0;j<i;j++)if(x[i]==x[j]&&y[i]==y[j])ok=0;
  if(ok){unsigned m=0;for(int i=0;i<4;i++)m|=1u<<id[x[i]+4][y[i]+4];P[np]=m;far[np++]=(abs(x[3])+abs(y[3])==3);}}
 static unsigned long long cnt[26][5][40],conn[26]; for(unsigned c=0;c<(1u<<25);c++){int M=-1,N=0,f=0;for(int i=0;i<np;i++){int k=__builtin_popcount(P[i]&c);if(k>M){M=k;N=1;}else if(k==M)N++;if(k==4&&far[i])f=1;}int a=__builtin_popcount(c);cnt[a][M][N]++;conn[a]+=f;}
 printf("%d sites, %d paths, %u configurations\n",S,np,1u<<25); double ps[6]={.3,.5,.7,.9,.97,.999}; int rows=0; double worst=1e9,w2=1e9; int C[5]={1,4,6,4,1};
 for(int q=0;q<6;q++){long double p=ps[q],w[26],th=0;for(int a=0;a<=25;a++){w[a]=powl(p,a)*powl(1-p,25-a);th+=w[a]*conn[a];}
  for(int t=2;t<=4;t++)for(int L=2;L<=37;L++){long double l=0,r=0;for(int a=0;a<=25;a++)for(int N=1;N<L;N++){for(int M=4-t+1;M<=4;M++)l+=w[a]*cnt[a][M][N];r+=w[a]*cnt[a][4][N];}long double s=0;for(int j=0;j<t;j++)s+=C[j];s*=powl(p,-(t-1));if(l>s*r*(1+1e-15L)){puts("FAIL 1");return 1;}rows++;if(l>0&&s*r/l<worst)worst=s*r/l;}
  for(int m=1;m<=4;m++){long double l=0;for(int a=0;a<=25;a++)for(int M=0;M<=4-m;M++)for(int N=1;N<40;N++)l+=w[a]*cnt[a][M][N];long double b=powl(1-th,m);if(l>b*(1+1e-15L)){puts("FAIL 2");return 1;}if(l>0&&b/l<w2)w2=b/l;}
  printf("p_1=%.3f: P(N_4>=1)=%.6Lf, theta_4=%.6Lf\n",ps[q],({long double z=0;for(int a=0;a<=25;a++)for(int N=1;N<40;N++)z+=w[a]*cnt[a][4][N];z;}),th);}
 printf("(1) %d inequalities without a factor for the number of maximal paths: OK, smallest quotient %.3f\n(2) low maximum, n=4 sites: OK, smallest quotient %.3f\nALL CHECKS PASSED\n",rows,worst,w2);return 0;}
