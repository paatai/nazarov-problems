/* Curated by Paata Ivanisvili
   Consistency test of Theorem B on the test model (uniform spanning tree of Z^2 and its dual), for which (a) fails and p = 0.
   Theorem B then requires  m * a4(2R,(K-1)R) >= 1  for all R and K, m = ceil(2 pi (K+1)).
   Wilson's algorithm in an N x N box with wired boundary; a4(r,R') = probability that at least two components of
   (tree restricted to the closed annulus r <= |x-c| <= R') join the two boundary circles.  Edges are kept if both end points lie in the annulus. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long s[2];
static inline unsigned long long rotl(unsigned long long x,int k){return (x<<k)|(x>>(64-k));}
static inline unsigned long long nxt(void){unsigned long long a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,24)^b^(b<<16);s[1]=rotl(b,37);return r;}
static int N; static signed char *dir; static char *in; static int *uf;
static const int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1};
static int find(int a){while(uf[a]!=a){uf[a]=uf[uf[a]];a=uf[a];}return a;}
static void wilson(void){
  memset(in,0,(size_t)N*N);
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i==0||j==0||i==N-1||j==N-1)in[i*N+j]=1;
  for(int q=0;q<N*N;q++){ if(in[q])continue; int u=q; while(!in[u]){int d=nxt()>>62;dir[u]=d;u+=dx[d]*N+dy[d];}
    u=q; while(!in[u]){in[u]=1;u+=dx[(int)dir[u]]*N+dy[(int)dir[u]];} } }
static int crossing(double cx,double cy,double r,double R){
  int x0=(int)floor(cx-R),x1=(int)ceil(cx+R),y0=(int)floor(cy-R),y1=(int)ceil(cy+R);
  #define ANN(x,y) (d2=((x)-cx)*((x)-cx)+((y)-cy)*((y)-cy), d2>=r*r&&d2<=R*R)
  double d2; static int inn[4096],out[4096]; int ni=0,no=0;
  for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++)uf[x*N+y]=x*N+y;
  for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++){ if(!ANN(x,y))continue; int u=x*N+y,d=dir[u],a=x+dx[d],b=y+dy[d]; if(ANN(a,b)){int p=find(u),q=find(a*N+b);if(p!=q)uf[p]=q;} }
  for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++){ if(!ANN(x,y))continue; int u=x*N+y,i=0,o=0;
    for(int d=0;d<4;d++){double e2=(x+dx[d]-cx)*(x+dx[d]-cx)+(y+dy[d]-cy)*(y+dy[d]-cy); if(e2<r*r)i=1; if(e2>R*R)o=1;}
    if(i&&ni<4096)inn[ni++]=find(u); if(o&&no<4096)out[no++]=find(u); }
  int c=0; for(int i=0;i<ni;i++){int seen=0;for(int k=0;k<i;k++)if(inn[k]==inn[i]){seen=1;break;} if(seen)continue; for(int k=0;k<no;k++)if(out[k]==inn[i]){c++;break;}}
  return c; }
int main(int argc,char**argv){ N=600; int reps=atoi(argv[1]); s[0]=0x9E3779B97F4A7C15ULL^atoi(argv[2]); s[1]=0xD1B54A32D192ED03ULL;
  dir=malloc((size_t)N*N); in=malloc((size_t)N*N); uf=malloc(sizeof(int)*(size_t)N*N);
  double Ks[7]={3.5,4,5,7,10,15,25}; double Rs[2]={4,8}; long n[2][7]={{0}},f[2][7]={{0}},one[2][7]={{0}};
  for(int t=0;t<reps;t++){ wilson(); for(int a=0;a<2;a++)for(int b=0;b<7;b++){ double r=2*Rs[a],R=(Ks[b]-1)*Rs[a]; if(R>200)continue;
      for(int g=0;g<9;g++){ double cx=N/2+(g/3-1)*60+(nxt()>>11)*0x1p-53, cy=N/2+(g%3-1)*60+(nxt()>>11)*0x1p-53; int c=crossing(cx,cy,r,R); n[a][b]++; f[a][b]+=c>=2; one[a][b]+=c>=1; } } }
  printf("R   K    ratio  m    a4       m*a4   P(tree crosses)  samples\n");
  for(int a=0;a<2;a++)for(int b=0;b<7;b++)if(n[a][b]){int m=(int)ceil(2*M_PI*(Ks[b]+1)); double q=(double)f[a][b]/n[a][b]; printf("%2.0f %5.1f %5.2f %4d  %.4f  %6.2f   %.4f   %ld\n",Rs[a],Ks[b],(Ks[b]-1)/2,m,q,m*q,(double)one[a][b]/n[a][b],n[a][b]);}
}
