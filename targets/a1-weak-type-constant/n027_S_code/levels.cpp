// Curated by Paata Ivanisvili
// N027, d=1 (NUMERICAL): lattice values of g_n (at most n nested jumps), square [0,bm]^2; heavy child: g_{n-1}, light child: X_q[g_n]. Prints C_n from sqrt(g_n(c,c)).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; D Q; int P,M; D h; vector<vector<D>> X; vector<D> G; // G=g_{n-1}
static void hull(D*y,int n){ static vector<int> H(1<<14); int m=0; for(int j=0;j<=n;j++){ while(m>=2){int u=H[m-2],w=H[m-1]; if((y[w]-y[u])*(j-u)<=(y[j]-y[u])*(w-u)) m--; else break;} H[m++]=j;} for(int t=0;t+1<m;t++){int u=H[t],w=H[t+1]; for(int j=u+1;j<w;j++) y[j]=y[u]+(y[w]-y[u])*(j-u)/(w-u);} }
int main(int c,char**v){ Q=atof(v[1]); M=atoi(v[2]); P=atoi(v[3]); D bm=atof(v[4]); int nmax=atoi(v[5]); h=bm/M; int W=M+1; vector<D> p(P+1); for(int k=0;k<=P;k++) p[k]=pow(1-(D)k/P,1.5); X.assign(P+1,vector<D>(W*W,-1e9));
  for(int k=0;k<=P;k++) for(int i=0;i<=M;i++) for(int j=0;j<=M;j++) X[k][i*W+j]=(i==0||j==0)?Q-abs(i-j)*h/2:-(abs(i-j)*h/2)+(p[k]*(Q-1));
  vector<D> Y(W),O(W);
  for(int n=0;n<=nmax;n++){ if(n) G=X[P]; int it; for(it=0;it<400;it++){ D ch=0; for(int i=1;i<=M;i++){ D a=i*h; fill(O.begin(),O.end(),-1e9); const D*g=n?&G[i*W]:0; for(int k=0;k<=P;k++){ D*x=&X[k][i*W]; for(int j=0;j<=M;j++) Y[j]=max(x[j],O[j]); hull(Y.data(),M); for(int j=1;j<=M;j++) if(Y[j]>x[j]){ ch=max(ch,Y[j]-x[j]); x[j]=X[k][j*W+i]=Y[j]; }
          if(!n) continue; D q=p[k]*Q; int jl=-1; for(int j=M;j>=0;j--) if(g[j]>=q-1e-14){jl=j;break;} if(jl<0) continue; D J=jl<M?(jl+max(0.0,g[jl]-q)/max(g[jl]-g[jl+1],1e-300))*h:M*h; for(int j=1;j<=M;j++){ D b=j*h; if(b<=J) continue; D t=(2*b-J)/h; int m=(int)t; if(m>=M) break; D val=Y[m]+(t-m)*(Y[m+1]-Y[m]); O[j]=max(O[j],.5*q+.5*val); } } } if(ch<1e-10) break; }
    // extrapolate zero of sqrt(D_n) from the last points with D_n>0
    int j=0; for(int i=1;i<=M;i++) if(X[P][i*W+i]>1e-9) j=i; D c1=j*h,c0=(j-4)*h; D s1=sqrt(X[P][j*W+j]),s0=sqrt(X[P][(j-4)*W+j-4]); printf("n=%d it=%d last c with D>0: %.4f  extrapolated C_n=%.4f\n",n,it,c1,c1+s1*(c1-c0)/(s0-s1)); if(c>6){ // test of Lemma 1.4: ratios g_n/(uv) and values at b=C_n
      static D Cprev=0; D Cn=c1+s1*(c1-c0)/(s0-s1); D len=Cn-Cprev; auto val=[&](D a,D b){ D x=a/h,y=b/h; int i=(int)x,jj=(int)y; D f=x-i,g2=y-jj; auto&Z=X[P]; return (1-f)*((1-g2)*Z[i*W+jj]+g2*Z[i*W+jj+1])+f*((1-g2)*Z[(i+1)*W+jj]+g2*Z[(i+1)*W+jj+1]); };
      printf("   C_{n-1}=%.3f; g_n(a,C_n)/(k len^2): ",Cprev); D k=0; {D u=.6*len,vv=.15*len; k=val(Cn-u,Cn-vv)/(u*vv);} for(D r:{.9,.6,.3}) printf("%.3f ",val(Cn-r*len,Cn)/(k*len*len)); printf("| g_n/(k u v) at (u,v)/len=(.6,.3),(.9,.3),(.9,.6),(.4,.4): %.3f %.3f %.3f %.3f | outside g_n/(-k x(u+x)), x=.3: %.3f %.3f\n",val(Cn-.6*len,Cn-.3*len)/(k*.18*len*len),val(Cn-.9*len,Cn-.3*len)/(k*.27*len*len),val(Cn-.9*len,Cn-.6*len)/(k*.54*len*len),val(Cn-.4*len,Cn-.4*len)/(k*.16*len*len),-val(Cn-.6*len,Cn+.3*len)/(k*.27*len*len),-val(Cn-.3*len,Cn+.3*len)/(k*.18*len*len)); Cprev=Cn; } fflush(stdout); }
}
