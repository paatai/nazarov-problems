// Curated by Paata Ivanisvili
// First-order problem for Q -> 1 (d=1): y = uv + kap*E(u,v) + o(kap) on [0,1]^2.  E = least function with E=0 for u=1 or v=1 or u=0 or v=0,
// concave in u and in v, 2E(P) >= E(P+)+E_p(P-), p = u+ v+, where E_p = least separately concave function >= E, >= p(1-u) on v=0, >= p(1-v) on u=0.
// uniform grid with n steps, levels p = k/m (exact products for m = n^2), iteration from below. usage: first_order n m iterations
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int n,m; static double *E,*W;
#define e(i,j) E[(i)*(n+1)+(j)]
#define w(k,i,j) W[((size_t)(k)*(n+1)+(i))*(n+1)+(j)]
static void env(double*f,int len){ // least concave majorant on 0..len, in place
  static int st[5000]; int t=0; for(int i=0;i<=len;i++){ while(t>=2){int a=st[t-2],b=st[t-1]; if((f[b]-f[a])*(i-a)<=(f[i]-f[a])*(b-a)) t--; else break;} st[t++]=i; }
  for(int s=0;s+1<t;s++){int a=st[s],b=st[s+1]; for(int i=a+1;i<b;i++) f[i]=f[a]+(f[b]-f[a])*(i-a)/(b-a);} }
int main(int c,char**v){ n=atoi(v[1]); m=atoi(v[2]); int it=atoi(v[3]); E=calloc((n+1)*(n+1),8); W=calloc((size_t)(m+1)*(n+1)*(n+1),8); double *f=malloc(8*(n+1));
  double h=1.0/n;
  for(int k=0;k<=m;k++) for(int i=0;i<=n;i++){ double p=(double)k/m; w(k,i,0)=p*(1-i*h); w(k,0,i)=p*(1-i*h);}
  for(int t=0;t<it;t++){
    double ch=0;
    // levels
    for(int k=0;k<=m;k++){ for(int i=0;i<=n;i++)for(int j=0;j<=n;j++) if(w(k,i,j)<e(i,j)) w(k,i,j)=e(i,j);
      for(int s=0;s<200;s++){ double d=0; for(int i=0;i<=n;i++){ for(int j=0;j<=n;j++) f[j]=w(k,i,j); env(f,n); for(int j=0;j<=n;j++){ double q=f[j]-w(k,i,j); if(q>d)d=q; w(k,i,j)=f[j];} }
        // symmetric: use transpose
        for(int i=0;i<=n;i++)for(int j=0;j<i;j++){ double q=fmax(w(k,i,j),w(k,j,i)); w(k,i,j)=w(k,j,i)=q; }
        if(d<1e-13) break; } }
    // jumps in v direction, u fixed
    for(int i=1;i<n;i++) for(int j=1;j<n;j++){ double best=e(i,j); for(int a=j;a<=n && 2*j-a>=0;a++){ int b=2*j-a; double p=i*h*a*h*m; int k=(int)floor(p+1e-12); double th=p-k; if(th<1e-9) th=0; double wp;
          if(th==0) wp=w(k,i,b); else { // lower bound of the convex function of p from two neighbours outside: use max of extrapolations and monotonicity
            wp=w(k,i,b); if(k>=1){ double x=w(k,i,b)+th*(w(k,i,b)-w(k-1,i,b)); if(x>wp) wp=x;} if(k+2<=m){ double x=w(k+1,i,b)-(1-th)*(w(k+2,i,b)-w(k+1,i,b)); if(x>wp) wp=x;} }
          double q=.5*(e(i,a)+wp); if(q>best) best=q; } if(best-e(i,j)>ch) ch=best-e(i,j); e(i,j)=best; }
    for(int i=0;i<=n;i++)for(int j=0;j<i;j++){ double q=fmax(e(i,j),e(j,i)); e(i,j)=e(j,i)=q; }
    for(int s=0;s<50;s++){ double d=0; for(int i=0;i<=n;i++){ for(int j=0;j<=n;j++) f[j]=e(i,j); env(f,n); for(int j=0;j<=n;j++){ double q=f[j]-e(i,j); if(q>d)d=q; e(i,j)=f[j];} } for(int i=0;i<=n;i++)for(int j=0;j<i;j++){ double q=fmax(e(i,j),e(j,i)); e(i,j)=e(j,i)=q; } if(d<1e-13)break; }
    if(t%5==4||ch<1e-12) fprintf(stderr,"it %d change %.2e E(1/2,1/2)=%.6f\n",t+1,ch,e(n/2,n/2)); if(ch<1e-12) break; }
  printf("E/(uv) at dyadic points (rows u=2^-m, columns v=2^-n)\n"); for(int i=n/2;i>=1;i/=2){ for(int j=n/2;j>=1;j/=2) printf("%8.5f ",e(i,j)/(i*h*j*h)); puts(""); }
  for(int q=1;q<=3;q++){ int i=q*n/4; printf("slopes of E(u,.)/(u(1-u)) for u=%.2f on the grid cells:\n",i*h); for(int j=0;j<n;j++) printf("%.3f%s",(e(i,j+1)-e(i,j))*n/(i*h*(1-i*h)),j%16==15?"\n":" "); }
  return 0; }
