// Curated by Paata Ivanisvili
// First-order problem Q->1: least Phi on [0,1]^2, zero on the boundary, concave in u and in v, Phi(u,v) >= Phi(u,2v)/2 + uv(1-u), Phi(u,v) >= Phi(2u,v)/2 + uv(1-v).
// (1) one-pass march in u from 1 down to 0; (2) full iteration.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; int N; vector<D> A,B; 
static void hull(D*y,int n,int st){ static vector<int> H(1<<15); int m=0; for(int j=0;j<=n;j++){ while(m>=2){int u=H[m-2],w=H[m-1]; if((y[w*st]-y[u*st])*(j-u)<=(y[j*st]-y[u*st])*(w-u)) m--; else break;} H[m++]=j;} for(int t=0;t+1<m;t++){int u=H[t],w=H[t+1]; for(int j=u+1;j<w;j++) y[j*st]=y[u*st]+(y[w*st]-y[u*st])*(j-u)/(w-u);} }
int main(int c,char**v){ N=1<<atoi(v[1]); int W=N+1; A.assign(W*W,0); B.assign(W*W,0); D h=1.0/N; 
  // march: A[i*W+j], u=i h, v=j h
  for(int i=N-1;i>=1;i--){ D u=i*h; D*y=&A[i*W]; for(int j=i+1;j<=N;j++) y[j]=A[j*W+i]; y[0]=0; 
    // iterate jumps + hull on the line until stationary (values at v<=u unknown)
    for(int j=1;j<=i;j++) y[j]=0; for(int it=0;it<200;it++){ D ch=0; vector<D> o(y,y+W); for(int j=N/2;j>=1;j--){ D s=.5*y[2*j]+u*j*h*(1-u); if(s>y[j]) y[j]=s; } hull(y,N,1); for(int j=0;j<=N;j++) ch=max(ch,y[j]-o[j]); if(ch<1e-15) break; } 
    }
  // symmetrize march: value at (u,v), v<=u is A[i][j]
  vector<D> Msym(W*W,0); for(int i=0;i<=N;i++) for(int j=0;j<=i;j++){ Msym[i*W+j]=A[i*W+j]; Msym[j*W+i]=A[i*W+j]; }
  B=Msym; // start full iteration from the march (lower values)
  int it; for(it=0;it<20000;it++){ D ch=0; vector<D> o; if(it%10==0) o=B; for(int i=N-1;i>=1;i--){ D u=i*h; D*y=&B[i*W]; for(int j=N/2;j>=1;j--){ D s=.5*y[2*j]+u*j*h*(1-u); if(s>y[j]) y[j]=s; } hull(y,N,1);} 
    for(int i=0;i<=N;i++) for(int j=0;j<i;j++){ D m=max(B[i*W+j],B[j*W+i]); B[i*W+j]=B[j*W+i]=m; }
    if(it%10==0){ for(int k=0;k<W*W;k++) ch=max(ch,B[k]-o[k]); if(ch<1e-14) break; } }
  D mx=0; int a=0,b=0; for(int i=1;i<N;i++) for(int j=1;j<=i;j++){ D d=(B[i*W+j]-Msym[i*W+j]); if(d>mx){mx=d;a=i;b=j;} }
  printf("N=%d iterations %d: max(true-march)=%.3e at u=%.4f v=%.4f (value %.4f)\n",N,it,mx,a*h,b*h,B[a*W+b]);
  D mr=0; for(int i=1;i<N;i++) for(int j=1;j<=i;j++){ D d=(B[i*W+j]-Msym[i*W+j])/(i*h*j*h); if(d>mr){mr=d;a=i;b=j;} } printf("  max (true-march)/(uv)=%.3e at u=%.5f v=%.5f, Gamma=%.4f\n",mr,a*h,b*h,B[a*W+b]/(a*h*b*h));
  // positive second differences in u of the march
  D ms=0; for(int i=2;i<N;i++) for(int j=1;j<i-1;j++){ D d=(Msym[(i+1)*W+j]+Msym[(i-1)*W+j]-2*Msym[i*W+j])/(h*h)*(i*1.0/j); if(d>ms){ms=d;a=i;b=j;} } printf("  max d_uu(march)*u/v=%.3e at u=%.5f v=%.5f\n",ms,a*h,b*h);
  if(c>2){ FILE*f=fopen(v[2],"wb"); fwrite(&N,4,1,f); fwrite(Msym.data(),8,W*W,f); fwrite(B.data(),8,W*W,f); fclose(f);} }
