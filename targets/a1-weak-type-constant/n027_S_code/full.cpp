// Curated by Paata Ivanisvili
// N027, d=1: lattice family X_p, square [0,bm]^2, symmetric. (1) one-pass march; (2) full iteration (both directions, jumps in both directions), started from the march.
// Reports max(full - march) for p=0 and over all p. Linear interpolation for jumps along lattice lines only.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; D Q; int P,M; D h; vector<D> p; vector<vector<D>> X;
static void hull(D*y,int n){ static thread_local vector<int> H(1<<14); int m=0; for(int j=0;j<=n;j++){ while(m>=2){int u=H[m-2],w=H[m-1]; if((y[w]-y[u])*(j-u)<=(y[j]-y[u])*(w-u)) m--; else break;} H[m++]=j;} for(int t=0;t+1<m;t++){int u=H[t],w=H[t+1]; for(int j=u+1;j<w;j++) y[j]=y[u]+(y[w]-y[u])*(j-u)/(w-u);} }
// process a line a=i h for all p (descending): y_k given (lower values incl. chords), apply jumps + hull
static void line(int i,vector<vector<D>>&Y){ D a=i*h; vector<D> O(M+1,-1e9); for(int k=0;k<=P;k++){ D*y=Y[k].data(); for(int j=1;j<=M;j++) if(O[j]>y[j]) y[j]=O[j]; hull(y,M);
    D qQ=p[k]*Q; int jl=-1; for(int j=M;j>=0;j--) if(y[j]>=qQ-1e-14){jl=j;break;} if(jl<0) continue; D J=(jl<M)?(jl+max(0.0,y[jl]-qQ)/max(y[jl]-y[jl+1],1e-300))*h:M*h;
    for(int j=1;j<=M;j++){ D b=j*h; if(b<=J) continue; D t=(2*b-J)/h; int m=(int)t; if(m>=M) break; D val=y[m]+(t-m)*(y[m+1]-y[m]); D s=.5*qQ+.5*val; if(s>O[j]) O[j]=s; } } }
int main(int c,char**v){ Q=atof(v[1]); M=atoi(v[2]); P=atoi(v[3]); D bm=atof(v[4]); int maxit=atoi(v[5]); h=bm/M; p.resize(P+1); for(int k=0;k<=P;k++) p[k]=1-(D)k/P; int W=M+1; X.assign(P+1,vector<D>(W*W,-1e9));
  for(int k=0;k<=P;k++) for(int j=0;j<=M;j++) X[k][j]=X[k][j*W]=Q-j*h/2;
  vector<vector<D>> Y(P+1,vector<D>(W)); vector<vector<D>> lam(P+1,vector<D>(W,1e9)); for(int k=0;k<=P;k++) for(int j=1;j<=M;j++) lam[k][j]=(p[k]*(Q-1)-(Q-j*h/2))/(j*h);
  for(int i=1;i<=M;i++){ D a=i*h; for(int k=0;k<=P;k++){ D dg=p[k]*(Q-1); for(int j=0;j<=M;j++) Y[k][j]= j<i?X[k][j*W+i]:(j==i?dg:dg-lam[k][j]*(j*h-a)); } line(i,Y); for(int k=0;k<=P;k++){ D dg=p[k]*(Q-1); for(int j=i;j<=M;j++){ X[k][i*W+j]=X[k][j*W+i]=Y[k][j]; if(j>i) lam[k][j]=min(lam[k][j],(dg-Y[k][j])/(j*h-a)); } } }
  vector<vector<D>> S=X; int it; for(it=0;it<maxit;it++){ D ch=0; vector<vector<D>> old=X; for(int i=1;i<=M;i++){ for(int k=0;k<=P;k++) for(int j=0;j<=M;j++) Y[k][j]=X[k][i*W+j]; line(i,Y); for(int k=0;k<=P;k++) for(int j=1;j<=M;j++) if(Y[k][j]>X[k][i*W+j]) X[k][i*W+j]=X[k][j*W+i]=Y[k][j]; }
    for(int k=0;k<=P;k++) for(int t=0;t<W*W;t++) ch=max(ch,X[k][t]-old[k][t]); if(ch<1e-11) break; }
  { vector<vector<D>> F=X, E(P+1,vector<D>(W*W)); for(int k=0;k<=P;k++) for(int j=0;j<=M;j++) E[k][j]=E[k][j*W]=Q-j*h/2;
    for(int k=0;k<=P;k++) for(int j=1;j<=M;j++) lam[k][j]=(F[k][j*W+j]-(Q-j*h/2))/(j*h);
    for(int i=1;i<=M;i++){ D a=i*h; for(int k=0;k<=P;k++) for(int j=0;j<=M;j++){ D dg=F[k][j*W+j]; Y[k][j]= j<i?E[k][j*W+i]:(j==i?dg:dg-lam[k][j]*(j*h-a)); } line(i,Y); for(int k=0;k<=P;k++) for(int j=i;j<=M;j++){ D dg=F[k][j*W+j]; E[k][i*W+j]=E[k][j*W+i]=Y[k][j]; if(j>i) lam[k][j]=min(lam[k][j],(dg-Y[k][j])/(j*h-a)); } }
    for(int k:{P,P-P/10,P/2,P/4}){ D mx=0; int A=0,B=0; for(int i=1;i<=M;i++) for(int j=i;j<=M;j++){ D d=F[k][i*W+j]-E[k][i*W+j]; if(d>mx){mx=d;A=i;B=j;} } printf("  extended march p=%.2f: max(full-ext)=%.2e at a=%.3f b=%.3f\n",p[k],mx,A*h,B*h);} }
  auto rep=[&](int k){ D mx=0; int A=0,B=0; for(int i=1;i<=M;i++) for(int j=i;j<=M;j++){ D d=X[k][i*W+j]-S[k][i*W+j]; if(d>mx){mx=d;A=i;B=j;} } printf("  p=%.2f: max(full-march)=%.2e at a=%.3f b=%.3f value %.4f\n",p[k],mx,A*h,B*h,X[k][A*W+B]); };
  printf("Q=%g M=%d P=%d h=%.4g it=%d\n",Q,M,P,h,it); rep(P); rep(P-P/10); rep(P/2); rep(P/4);
  // bands: distance from the diagonal and zone a check for p=0
  D mxz=0; int A=0,B=0; for(int i=1;i<=M;i++) for(int j=i;j<=M;j++) if(j*h>=2*Q){ D d=X[P][i*W+j]-S[P][i*W+j]; if(d>mxz){mxz=d;A=i;B=j;} } printf("  p=0, b>=2Q: max %.2e at a=%.3f b=%.3f\n",mxz,A*h,B*h); 
  if(c>6){ FILE*f=fopen(v[6],"wb"); fwrite(S[P].data(),8,W*W,f); fwrite(X[P].data(),8,W*W,f); fclose(f);} }
