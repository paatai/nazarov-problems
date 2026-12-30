// Curated by Paata Ivanisvili
// Constructor F, N027: RIGOROUS lower bounds of X_q (q = q_0 > ... > q_K = 0) at lattice points, d = 1, multipliers +-1.
// Every stored number is <= the true value: each new value is an admissible operation applied to stored lower bounds, minus DEL = 2e-13.
// All numbers are < 64 in absolute value (Q <= 8, B <= 50), slopes <= 1, every formula has < 12 operations; so its rounding error is < 12*64*2^-53 = 8.6e-14 < DEL.
// Operations used (true for X_q = max_s [U(.,s)+q(Q-s)]): (1) concavity on grid lines, (2) X_q >= X_q' - (Q-1)(q'-q) for q < q',
// (3) X_q(b,b) >= q(Q-1), (4) chord between (0,b,Q) and (b,b,1), (5) jump: X_q(z) >= q'Q/2 + X_q'(z-)/2 if q < q', X_q'(z+) >= q'Q.
// In (5) the point z+ is computed with error; if X_q'(z+) >= q'Q-e, use the level q'-e: the loss is <= e(Q-1/2) < DEL/4.
// usage: lowcert Q K PW out.bin B h1 e1 h2 e2 ...
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; typedef vector<D> V; static int N; static D Q,B; static V x; static const D DEL=2e-13;
#define I(i,j) ((size_t)(i)*(N+1)+(j))
static inline D far_(D a,D b,D q){ return (1-a/b)*(Q-b/2)+q*(Q-1)*(a/b)-DEL; }
static bool hull(D*v,int n){ static vector<int> st; if((int)st.size()<n)st.resize(n); int c=0; bool ch=false;
  for(int t=0;t<n;t++){ D vt=v[t]; while(c>=2){ int b=st[c-1],a=st[c-2]; if((v[b]-v[a])*(x[t]-x[a])<=(vt-v[a])*(x[b]-x[a]))c--; else break; } st[c++]=t; }
  for(int r=0;r+1<c;r++){ int a=st[r],b=st[r+1]; if(b==a+1)continue; D va=v[a],sl=(v[b]-va)/(x[b]-x[a]); for(int t=a+1;t<b;t++){ D y=va+sl*(x[t]-x[a])-DEL; if(y>v[t]+1e-12){v[t]=y;ch=true;} } } return ch; }
static vector<int> loc; static D lh; static inline int find(D t){ int m=loc[min((int)(t/lh),(int)loc.size()-1)]; while(m<N-1&&x[m+1]<=t)m++; while(m>0&&x[m]>t)m--; return m; }
int main(int argc,char**argv){ Q=atof(argv[1]); int K=atoi(argv[2]); D PW=atof(argv[3]); x.push_back(0); for(int a=6;a+1<argc;a+=2){ D hh=atof(argv[a]),e=atof(argv[a+1]),s0=x.back(); int c=(int)lround((e-s0)/hh); for(int t=1;t<=c;t++)x.push_back(ldexp(round(ldexp(s0+(e-s0)*t/c,24)),-24)); } N=x.size()-1; B=x[N];
  lh=B/(4*N); loc.resize(4*N+2); for(size_t t=0;t<loc.size();t++){ int m=upper_bound(x.begin(),x.end(),t*lh)-x.begin()-1; loc[t]=max(0,min(m,N-1)); }
  size_t n2=(size_t)(N+1)*(N+1); V X(n2),S(n2,-1e300),Y,sel(n2,-1),bt(n2,-1),sm(n2,-1),X2; long tot=0; auto QQ=[&](int k){return k>=K?0.0:ldexp(round(ldexp(pow(1-(D)k/K,PW),30)),-30);};
  for(int k=0;k<=K;k++){ D q=QQ(k),d1=k>=1?QQ(k-1)-q:0; V Z(n2);
    for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){ D a=min(x[i],x[j]),b=max(x[i],x[j]),v; if(i==0||j==0)v=Q-b/2-DEL; else { v=max(S[I(i,j)],S[I(j,i)]); if(b>=2)v=max(v,far_(a,b,q)); if(i==j)v=max(v,q*(Q-1)-DEL); if(k>=1)v=max(v,X[I(i,j)]-(Q-1)*d1-DEL); v=max(v,-(b-a)/2-DEL); } Z[I(i,j)]=v; }
    vector<char> act(N+1,1); int it; for(it=0;it<100000;it++){ bool any=false; Y=Z; for(int i=0;i<=N;i++)if(act[i])act[i]=hull(&Y[I(i,0)],N+1); vector<char> na(N+1,0);
      for(int i=0;i<=N;i++)if(act[i])for(int j=0;j<=N;j++)if(Y[I(i,j)]>Z[I(i,j)]){ if(Y[I(i,j)]>Z[I(j,i)]){Z[I(j,i)]=Y[I(i,j)];na[j]=1;} Z[I(i,j)]=max(Z[I(i,j)],Y[I(i,j)]); any=true; } act=na; if(!any)break; } tot+=it;
    X2=X; X=Z; D lev=q*Q; if(k==K)break;
    for(int i=0;i<=N;i++){ D*y=&X[I(i,0)]; const D*y2=&X2[I(i,0)]; int jm=0; for(int j=1;j<=N;j++)if(y[j]>y[jm])jm=j; if(y[jm]<lev)continue; int j2=jm; while(j2<N&&y[j2+1]>=lev)j2++; if(j2>=N)continue; D b2=x[j2]+(y[j2]-lev)/(y[j2]-y[j2+1])*(x[j2+1]-x[j2]);
      for(int j=j2+1;j<=N;j++){ D bm=2*x[j]-b2,v,s=-1; if(bm>=B){ D a=x[i]; if(a>=bm)continue; v=far_(a,bm,q); s=Q-(Q-1)*a/bm; } else { int m=find(bm); D f=(bm-x[m])/(x[m+1]-x[m]); v=(1-f)*y[m]+f*y[m+1]; if(k>=1)s=Q-((1-f)*(y2[m]-y[m])+f*(y2[m+1]-y[m+1]))/d1; } v=0.5*(lev+v)-DEL; if(v>S[I(i,j)]){S[I(i,j)]=v; sel[I(i,j)]=q; bt[I(i,j)]=b2; sm[I(i,j)]=s;} } } }
  int z=0; for(int i=0;i<=N&&X[I(i,i)]>1e-9;i++)z=i; printf("Q %.17g N %d K %d its %ld | last c with g(c,c)>1e-9: %.5f\n",Q,N,K,tot,x[z]); FILE*f=fopen(argv[4],"wb"); int hd[2]={N,K}; fwrite(hd,4,2,f); fwrite(&Q,8,1,f); fwrite(x.data(),8,N+1,f); for(V*p:{&X,&S,&sel,&bt,&sm,&sm})fwrite(p->data(),8,n2,f); fclose(f); return 0; }
