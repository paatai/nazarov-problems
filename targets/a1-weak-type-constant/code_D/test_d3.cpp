// Curated by Paata Ivanisvili
// lattice test of (9) in constructor_D2.md: y_{k-} - e- <= y^-_{N+1} <= y_k <= y^+_{N+1} <= y_{k+} + e+   (all functions on the same lattice, jumps between lattice points)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; int n; double B,hh; typedef vector<double> V;
#define A(M,i,j) M[(size_t)(i)*(n+1)+(j)]
static bool hull(double*v,int inc,int*st){ int m=0; for(int t=0;t<=n;t++){ double vt=v[(size_t)t*inc]; while(m>=2){int b=st[m-1],a=st[m-2]; double va=v[(size_t)a*inc],vb=v[(size_t)b*inc]; if((vb-va)*(t-a)<=(vt-va)*(b-a)) m--; else break;} st[m++]=t;} double ch=0; for(int r=0;r+1<m;r++){int a=st[r],b=st[r+1]; double va=v[(size_t)a*inc],s=(v[(size_t)b*inc]-va)/(b-a); for(int t=a+1;t<b;t++){double y=va+s*(t-a); double&q=v[(size_t)t*inc]; if(y>q){ch=max(ch,y-q);q=y;}}} return ch>1e-13; }
static void biconc(V&M){ vector<int> st(n+2); for(int r=0;r<400;r++){ bool c=false; for(int i=0;i<=n;i++)c|=hull(&A(M,i,0),1,st.data()); for(int j=0;j<=n;j++)c|=hull(&A(M,0,j),n+1,st.data()); if(!c)break; } }
static V base(double dg){ V M((size_t)(n+1)*(n+1)); for(int i=0;i<=n;i++)for(int j=0;j<=n;j++) A(M,i,j)= (i==0||j==0)?1-hh*abs(i-j)/2:(i==j?dg:-1e6); return M; }
static V solve(double kap){ V y=base(0); biconc(y); size_t N2=y.size(); for(int it=0;it<2000;it++){ V N=y; 
#pragma omp parallel for schedule(dynamic,1) collapse(2)
    for(int i=0;i<=n;i++) for(int jp=0;jp<=n;jp++){ double p=A(y,i,jp); if(p<=0||i==0) continue; V X=y; for(int t=0;t<=n;t++)A(X,t,t)=max(A(X,t,t),t==0?1.0:kap*p); biconc(X);
        for(int jm=(jp&1);jm<=n;jm+=2){ int j=(jp+jm)/2; double v=0.5*(p+A(X,i,jm)); if(v>A(N,i,j)){
#pragma omp critical
          { if(v>A(N,i,j))A(N,i,j)=v; } } } }
    for(int i=0;i<=n;i++)for(int j=0;j<i;j++){double v=max(A(N,i,j),A(N,j,i));A(N,i,j)=A(N,j,i)=v;} biconc(N); double c=0; for(size_t q=0;q<N2;q++)c=max(c,N[q]-y[q]); y=N; if(c<1e-11){fprintf(stderr,"kappa %.4f iterations %d\n",kap,it);break;} } return y; }
static V rec(double kap,double h,int N,bool up){ vector<double> p(N+2); for(int k=0;k<=N;k++)p[k]=pow(1-h,k); p[N+1]=0; V S=base(-1e6); V Y; for(int k=0;k<=N+1;k++){ Y=base(kap*p[k]); for(size_t q=0;q<Y.size();q++)Y[q]=max(Y[q],S[q]); biconc(Y); if(k==N+1)break; double th=up?p[k+1]:p[k]; for(int i=1;i<=n;i++)for(int jp=0;jp<=n;jp++){ if(A(Y,i,jp)<th-(up?0:1e-14)) continue; for(int jm=(jp&1);jm<=n;jm+=2){int j=(jp+jm)/2; double v=0.5*(A(Y,i,jp)+A(Y,i,jm)); if(v>A(S,i,j)){A(S,i,j)=v;} } } for(int i=0;i<=n;i++)for(int j=0;j<i;j++){double v=max(A(S,i,j),A(S,j,i));A(S,i,j)=A(S,j,i)=v;} } return Y; }
int main(int argc,char**argv){ n=atoi(argv[1]); B=atof(argv[2]); hh=B/n; double kap=atof(argv[3]); double Q=1/(1-kap); V y=solve(kap); auto zero=[&](V&M,double lev){int z=0; for(int i=1;i<=n;i++){ if(A(M,i,i)>lev) z=i; else break;} return z*hh;};
  for(int a=4;a<argc;a++){ double h=atof(argv[a]); int N=(int)ceil(2/h*log(Q/h)); double pN=pow(1-h,N); double km=kap*(1-h),kp=kap/(1-h); V ym=solve(km),yp=solve(kp); V lo=rec(kap,h,N,false),up=rec(kap,h,N,true); double em=km*pN/(1-km),ep=kap*pN; double m1=1e9,m2=1e9,m3=1e9,m4=1e9; for(size_t q=0;q<y.size();q++){ m1=min(m1,lo[q]-(ym[q]-em)); m2=min(m2,y[q]-lo[q]); m3=min(m3,up[q]-y[q]); m4=min(m4,yp[q]+ep-up[q]); }
    double w=0; for(size_t q=0;q<y.size();q++)w=max(w,up[q]-lo[q]); printf("kappa %.3f h %.3f N %d: min margins %.2e %.2e %.2e %.2e ; max(y+ - y-) %.4f ; last positive diagonal point: y- %.3f, y %.3f ; y+ > h^2: %.3f\n",kap,h,N,m1,m2,m3,m4,w,zero(lo,1e-10),zero(y,1e-10),zero(up,h*h)); fflush(stdout);} }
