// Curated by Paata Ivanisvili
// N027: does F_phi satisfy its own jump inequality S[F_phi] <= F_phi in zone a (b >= B(a)) ? phi from the F2 certificates (piecewise linear).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; int n; D Q; vector<D> T,Ph,Sg,q; D C;
static void phi(D a,D&f,D&s,D&B){ int i=upper_bound(T.begin(),T.end(),a)-T.begin()-1; if(i>=n) {f=s=0;B=C;return;} f=Ph[i]-q[i]*(a-T[i]); s=Sg[i]-q[i]*q[i]*(a-T[i]); B=a+f/q[i]; }
static D F(D a,D b){ if(a>b) swap(a,b); if(a<=0||b<=0) return Q-fabs(a-b)/2; D f,s,B; if(a<C){ phi(a,f,s,B); if(b<=B) return f*f-(b-a)*s; }
  if(b<=C) return 0; // zone a: node i with c_{i+1} <= b <= c_i, c_{i+1} = T_i + Ph_i/q_i (decreasing in i)
  int lo=0,hi=n-1; while(lo<hi){ int m=(lo+hi)/2; if(T[m]+Ph[m]/q[m]<=b) hi=m; else lo=m+1; } D l=Sg[lo]-Ph[lo]*Ph[lo]/(b-T[lo]); return -l*(b-a); }
static void hull(D*y,int m1){ static vector<int> H(1<<14); int m=0; for(int j=0;j<=m1;j++){ while(m>=2){int u=H[m-2],w=H[m-1]; if((y[w]-y[u])*(j-u)<=(y[j]-y[u])*(w-u)) m--; else break;} H[m++]=j;} for(int t=0;t+1<m;t++){int u=H[t],w=H[t+1]; for(int j=u+1;j<w;j++) y[j]=y[u]+(y[w]-y[u])*(j-u)/(w-u);} }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); int M=atoi(v[2]); D bm=atof(v[3]); int P=atoi(v[4]); if(fscanf(f,"%d %lf",&n,&Q)!=2) return 1; T.resize(n+1);Ph=Sg=q=T; for(int i=0;i<=n;i++) if(fscanf(f,"%lf %lf %lf %lf",&T[i],&Ph[i],&Sg[i],&q[i])!=4) return 1; C=T[n];
  D h=bm/M; int W=M+1; vector<D> G(W*W),X(W*W),Y(W); for(int i=0;i<=M;i++) for(int j=0;j<=M;j++) G[i*W+j]=F(i*h,j*h);
  vector<D> S(W*W,-1e9); vector<D> who(W*W,0),wJ(W*W,0); X=G; 
  for(int k=1;k<=P;k++){ D p=(D)k/P*((D)k/P); D dg=p*(Q-1); for(int j=1;j<=M;j++) X[j*W+j]=max(X[j*W+j],dg); // increasing p: continue from the last X
    for(int it=0;it<3000;it++){ D ch=0; for(int i=1;i<=M;i++){ for(int j=0;j<=M;j++) Y[j]=X[i*W+j]; hull(Y.data(),M); for(int j=1;j<=M;j++) if(Y[j]>X[i*W+j]){ ch=max(ch,Y[j]-X[i*W+j]); X[i*W+j]=X[j*W+i]=Y[j]; } } if(ch<1e-10) break; }
    D y=p*Q; for(int i=1;i<M;i++){ D a=i*h; D*x=&X[i*W]; // J: last b with F(a,b)>=y
      if(F(a,a)<y&&a>0){ } D lo=0,hi=0; bool ok=false; for(int j=M;j>=0;j--) if(G[i*W+j]>=y){ ok=true; lo=j*h; hi=lo+h; break; } D J; if(!ok) continue; for(int t=0;t<50;t++){ D m=(lo+hi)/2; if(F(a,m)>=y) lo=m; else hi=m; } J=lo;
      for(int j=i+1;j<=M;j++){ D b=j*h; if(b<=J) continue; D t=(2*b-J)/h; int m=(int)t; if(m>=M) break; D val=x[m]+(t-m)*(x[m+1]-x[m]); D s=.5*y+.5*val; if(s>S[i*W+j]){S[i*W+j]=s; who[i*W+j]=y; wJ[i*W+j]=J;} } } }
  // report min of (F-S)/a over zone a, and over C<b<B(a)
  D m1=1e9,m2=1e9; int A1=0,B1=0,A2=0,B2=0; for(int i=1;i*h<C;i++){ D a=i*h,ff,ss,B; phi(a,ff,ss,B); for(int j=i+1;j<=M;j++){ D b=j*h; if(S[i*W+j]<-1e8) continue; D d=(G[i*W+j]-S[i*W+j])/a; if(b>=B){ if(d<m1){m1=d;A1=i;B1=j;} } else if(b>=C) { if(d<m2){m2=d;A2=i;B2=j;} } } }
  D ff,ss,BB; phi(A1*h,ff,ss,BB); printf("Q=%.3g C=%.5f M=%d: zone a: min (F-S[F])/a = %.3e at a=%.3f b=%.3f (B(a)=%.3f, y=%.4g J=%.3f)",Q,C,M,m1,A1*h,B1*h,BB,who[A1*W+B1],wJ[A1*W+B1]); phi(A2*h,ff,ss,BB); printf("; C<b<B: min = %.3e at a=%.3f b=%.3f (B=%.3f y=%.4g J=%.3f)\n",m2,A2*h,B2*h,BB,who[A2*W+B2],wJ[A2*W+B2]);
}
