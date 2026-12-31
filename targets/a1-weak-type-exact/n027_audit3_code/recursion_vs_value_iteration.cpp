// Curated by Paata Ivanisvili
// Hostile audit 3 of N027 (b): numerical test of Theorem 10 (constructor_A_recursion.md) on a lattice of mesh eta in [0,B]^2.
// A) recursion (4) from below (condition W_j(P+)>=0) and from above (condition W_j(P+)>=-hQ), written from the statement;
// B) own value iteration in the ORIGINAL variables (a,b,s) (no p, no W_p): fixed-m segments and all jumps over w=Qm; s-levels with linear
//    interpolation (a lower bound because U is concave in s).  On the lattice problem:  g_VI <= W_0 <= g_up(K),  g_low(K) <= W_0 <= g_low(K)+Q(Q-1)/K.
// class d: P=w P+ +(1-w)P-, w=2^-d, i.e. P+=P+(2^d-1)v, P-=P-v.   DIAG=1: all admissible directions v1*v2<=0 (|eps|<=1), only for d=1 (midpoint concavity).
// g++ -O3 -march=native -fopenmp -o rec recursion_vs_value_iteration.cpp ; usage: rec d Q eta B Lsteps viters K1 K2 ...
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std; typedef double D; typedef vector<D> V;
static int N,M,d; static D Q,eta,w; static bool diag_;
#define I(i,j) ((size_t)(i)*(N+1)+(j))
static void hull(D*v,int n,int inc,const D*x=nullptr){ static thread_local vector<int> st; st.assign(n,0); int c=0; auto X=[&](int t){return x?x[t]:(D)t;}; for(int t=0;t<n;t++){D vt=v[(size_t)t*inc]; while(c>=2){int b=st[c-1],a=st[c-2]; D va=v[(size_t)a*inc],vb=v[(size_t)b*inc]; if((vb-va)*(X(t)-X(a))<=(vt-va)*(X(b)-X(a)))c--; else break;} st[c++]=t;}
  for(int r=0;r+1<c;r++){int a=st[r],b=st[r+1]; D va=v[(size_t)a*inc],sl=(v[(size_t)b*inc]-va)/(X(b)-X(a)); for(int t=a+1;t<b;t++){D y=va+sl*(X(t)-X(a)); D&p=v[(size_t)t*inc]; if(y>p)p=y;}}}
static void majorant(V&W){ for(int it=0;it<20000;it++){ V o(W);
    if(!diag_){ for(int i=0;i<=N;i++)hull(&W[I(i,0)],N+1,1); for(int j=0;j<=N;j++)hull(&W[I(0,j)],N+1,N+1); }
    else {
      #pragma omp parallel for schedule(dynamic)
      for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){D b=o[I(i,j)]; for(int p=0;p<=min(i,N-i);p++)for(int q=(p?-min(j,N-j):0);q<=(p?0:min(j,N-j));q++){D v=0.5*(o[I(i+p,j+q)]+o[I(i-p,j-q)]); if(v>b)b=v;} W[I(i,j)]=b;} }
    D ch=0; for(size_t t=0;t<W.size();t++)ch=max(ch,W[t]-o[t]); if(ch<1e-13)break; } }
static void jumps(const V&W,D pj,D thr,V&S){
  #pragma omp parallel for schedule(dynamic)
  for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){ D b=S[I(i,j)]; int R=N; for(int p=-R;p<=R;p++){ int ip=i+M*p,im=i-p; if(ip<0||ip>N||im<0||im>N)continue; for(int q=(diag_?-R:0);q<=(diag_?R:0);q++){ if(p*q>0)continue; int jp=j+M*q,jm=j-q; if(jp<0||jp>N||jm<0||jm>N)continue; D wp=W[I(ip,jp)]; if(wp<thr)continue; D v=pj*Q+w*wp+(1-w)*W[I(im,jm)]; if(v>b)b=v; } }
    if(!diag_)for(int q=-R;q<=R;q++){int jp=j+M*q,jm=j-q; if(jp<0||jp>N||jm<0||jm>N)continue; D wp=W[I(i,jp)]; if(wp<thr)continue; D v=pj*Q+w*wp+(1-w)*W[I(i,jm)]; if(v>b)b=v;}
    S[I(i,j)]=b; } }
static V rec(int K,bool up,const V*ss,vector<V>*Uh){ D h=1.0/K; int n=(up||getenv("NK"))?K:K+(int)ceil(Q-1-1e-12);  // NK=1: stop the lower recursion already at p_K=0 (improvement found in this audit)
  V S((N+1)*(size_t)(N+1),-1e300),W; D thr=up?-h*Q-1e-12:-1e-12;
  for(int k=0;k<=n;k++){ D p=1-k*h; if(k)jumps(W,1-(k-1)*h,thr,S); V Z(S); for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){D v=S[I(i,j)]>-1e299?S[I(i,j)]-p*Q:-1e9; if(i==0||j==0)v=max(v,Q*(1-p)-fabs((D)i-j)*eta/2); if(i==j)v=max(v,-p); v=max(v,-1e9); Z[I(i,j)]=v;} majorant(Z); W=Z;
    if(Uh)for(size_t l=0;l<ss->size();l++)for(size_t t=0;t<W.size();t++)(*Uh)[l][t]=min((*Uh)[l][t],W[t]+p*(*ss)[l]); }
  V g(W); D p=1-n*h; for(D&t:g)t+=p*Q; return g; }
int main(int argc,char**argv){ d=atoi(argv[1]); Q=atof(argv[2]); eta=atof(argv[3]); D B=atof(argv[4]); int L=atoi(argv[5]),vit=atoi(argv[6]); w=pow(2.,-d); M=(1<<d)-1; N=(int)lround(B/eta); diag_=getenv("DIAG")!=nullptr;
  V s; for(int l=0;l<=L;l++){D t=(D)l/L; s.push_back(1+(Q-1)*(1-(1-t)*(1-t)));} int K0=L+1; size_t n2=(size_t)(N+1)*(N+1); vector<V> U(K0,V(n2)); // U[l][z], s-levels denser near Q
  for(int l=0;l<K0;l++)for(int i=0;i<=N;i++)for(int j=0;j<=N;j++)U[l][I(i,j)]=(i==0||j==0)?s[l]-fabs((D)i-j)*eta/2:-fabs((D)i-j)*eta/2;
  if(!diag_)for(int it=0;it<vit;it++){ vector<V> O(U); D ch=0;
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<=N;i++){ V c((size_t)(N+1)*K0); for(int j=0;j<=N;j++)for(int l=0;l<K0;l++)c[(size_t)j*K0+l]=O[l][I(i,j)]; for(int l=0;l<K0;l++)hull(&c[l],N+1,K0); for(int j=0;j<=N;j++)hull(&c[(size_t)j*K0],K0,1,s.data());
      V r(c); for(int j=1;j<=N;j++)for(int l=0;l<K0;l++){ D b=c[(size_t)j*K0+l]; for(int e=0;e<2;e++){int le=e?L:0; if(l==le)continue; for(int q=0;q<=N;q++)if(q!=j)for(int q2=(q<j?j+1:0);q2<=(q<j?N:j-1);q2++){D la=(D)(j-q)/(q2-q); D sb=(s[l]-(1-la)*s[le])/la; if(sb<1-1e-12||sb>Q+1e-12)continue; int a=(int)(upper_bound(s.begin(),s.end(),sb)-s.begin())-1; a=max(0,min(a,L-1)); D f=(sb-s[a])/(s[a+1]-s[a]); D v=(1-la)*c[(size_t)q*K0+le]+la*(c[(size_t)q2*K0+a]*(1-f)+f*c[(size_t)q2*K0+a+1]); if(v>b)b=v;}} r[(size_t)j*K0+l]=b; }
      for(int j=0;j<=N;j++)for(int q=-N;q<=N;q++){int jp=j+M*q,jm=j-q; if(jp<0||jp>N||jm<0||jm>N)continue; D gp=c[(size_t)jp*K0+L]/Q; for(int l=0;l<K0;l++){D wp=(Q-(1-w)*s[l])/w; D v=w*wp*gp+(1-w)*c[(size_t)jm*K0+l]; if(v>r[(size_t)j*K0+L])r[(size_t)j*K0+L]=v;}}
      for(int j=0;j<=N;j++)for(int l=0;l<K0;l++)U[l][I(i,j)]=max(U[l][I(i,j)],r[(size_t)j*K0+l]); }
    for(int l=0;l<K0;l++)for(int i=0;i<=N;i++)for(int j=0;j<i;j++){D v=max(U[l][I(i,j)],U[l][I(j,i)]); U[l][I(i,j)]=U[l][I(j,i)]=v;} for(int l=0;l<K0;l++)for(size_t t=0;t<n2;t++)ch=max(ch,U[l][t]-O[l][t]); if(it%25==24)fprintf(stderr,"it %d %.1e\n",it+1,ch); if(ch<1e-11)break; }
  if(getenv("NEST")){ // Corollary 12: U^[N] (at most N nested jumps): one jump step from the frozen U^[N-1], then fixed-m concavity until convergence
    vector<V> F(U),A(K0,V(n2)); for(int l=0;l<K0;l++)for(int i=0;i<=N;i++)for(int j=0;j<=N;j++)A[l][I(i,j)]=(i==0||j==0)?s[l]-fabs((D)i-j)*eta/2:(i==j?0:-fabs((D)i-j)*eta/2);
    printf("Corollary 12, Q=%g d=%d: N, max over the lattice of U(.,Q)-U^[N](.,Q), bound Q(Q-1)/(N-ceil(Q-1)):\n",Q,d); int NN=atoi(getenv("NEST"));
    for(int nn=0;nn<=NN;nn++){ if(nn){ V top(A[L]); 
        #pragma omp parallel for schedule(dynamic)
        for(int i=0;i<=N;i++)for(int j=0;j<=N;j++)for(int q=-N;q<=N;q++){int jp=j+M*q,jm=j-q; if(jp<0||jp>N||jm<0||jm>N)continue; for(int l1=0;l1<K0;l1++){D v1=A[l1][I(i,jp)]/s[l1]; for(int l=0;l<K0;l++){D wp=(Q-(1-w)*s[l])/w; D v=w*wp*v1+(1-w)*A[l][I(i,jm)]; if(v>top[I(i,j)])top[I(i,j)]=v;}}}
        for(int i=0;i<=N;i++)for(int j=0;j<=N;j++)A[L][I(i,j)]=max(top[I(i,j)],top[I(j,i)]); }
      for(int it=0;it<300;it++){ vector<V> O(A); D ch=0;
        #pragma omp parallel for schedule(dynamic)
        for(int i=0;i<=N;i++){ V c((size_t)(N+1)*K0); for(int j=0;j<=N;j++)for(int l=0;l<K0;l++)c[(size_t)j*K0+l]=O[l][I(i,j)]; for(int l=0;l<K0;l++)hull(&c[l],N+1,K0); for(int j=0;j<=N;j++)hull(&c[(size_t)j*K0],K0,1,s.data()); V r(c);
          for(int j=1;j<=N;j++)for(int l=0;l<K0;l++){ D b=c[(size_t)j*K0+l]; for(int e=0;e<2;e++){int le=e?L:0; if(l==le)continue; for(int q=0;q<=N;q++)if(q!=j)for(int q2=(q<j?j+1:0);q2<=(q<j?N:j-1);q2++){D la=(D)(j-q)/(q2-q); D sb=(s[l]-(1-la)*s[le])/la; if(sb<1-1e-12||sb>Q+1e-12)continue; int a=(int)(upper_bound(s.begin(),s.end(),sb)-s.begin())-1; a=max(0,min(a,L-1)); D f=(sb-s[a])/(s[a+1]-s[a]); D v=(1-la)*c[(size_t)q*K0+le]+la*(c[(size_t)q2*K0+a]*(1-f)+f*c[(size_t)q2*K0+a+1]); if(v>b)b=v;}} r[(size_t)j*K0+l]=b; }
          for(int j=0;j<=N;j++)for(int l=0;l<K0;l++)A[l][I(i,j)]=max(A[l][I(i,j)],r[(size_t)j*K0+l]); }
        for(int l=0;l<K0;l++)for(int i=0;i<=N;i++)for(int j=0;j<i;j++){D v=max(A[l][I(i,j)],A[l][I(j,i)]); A[l][I(i,j)]=A[l][I(j,i)]=v;} for(int l=0;l<K0;l++)for(size_t t=0;t<n2;t++)ch=max(ch,A[l][t]-O[l][t]); if(ch<1e-11)break; }
      D m=0; for(size_t t=0;t<n2;t++)m=max(m,F[L][t]-A[L][t]); int cq=(int)ceil(Q-1-1e-12); printf("  N %2d  %.6f",nn,m); if(nn>cq)printf("   %.4f",Q*(Q-1)/(nn-cq)); printf("\n"); fflush(stdout); } return 0; }
  printf("d %d Q %g eta %g B %g s-levels %d %s\n",d,Q,eta,B,K0,diag_?"all admissible directions (|eps|<=1), no value iteration":"coordinate directions");
  for(int a=7;a<argc;a++){ int K=atoi(argv[a]); vector<V> Uh(K0,V(n2,1e300)); V lo=rec(K,false,&s,&Uh),up=rec(K,true,nullptr,nullptr); D c=Q*(Q-1)/K,m1=1e9,m2=-1e9,m3=1e9,m4=-1e9,m5=-1e9,m6=1e9; for(size_t t=0;t<n2;t++){D x=up[t]-lo[t]; m1=min(m1,x);m2=max(m2,x); if(!diag_){m3=min(m3,up[t]-U[L][t]); m4=max(m4,U[L][t]-lo[t]); for(int l=0;l<K0;l++){m5=max(m5,U[l][t]-Uh[l][t]); m6=min(m6,U[l][t]-Uh[l][t]);}}}
    printf(" K %4d bound c=%.4f | g_up-g_low in [%.1e, %.4f]",K,c,m1,m2); if(!diag_)printf(" | min(g_up-g_VI) %.1e  max(g_VI-g_low) %.4f | U_VI-U_h over all s in [%.4f, %.4f]",m3,m4,m6,m5); printf(" | g_low/g_VI/g_up at (1,1): %.4f %.4f %.4f, (2,3): %.4f %.4f %.4f",lo[I((int)lround(1/eta),(int)lround(1/eta))],diag_?0:U[L][I((int)lround(1/eta),(int)lround(1/eta))],up[I((int)lround(1/eta),(int)lround(1/eta))],lo[I((int)lround(2/eta),(int)lround(3/eta))],diag_?0:U[L][I((int)lround(2/eta),(int)lround(3/eta))],up[I((int)lround(2/eta),(int)lround(3/eta))]);
    D z=0; for(int i=0;i<=N&&lo[I(i,i)]>1e-9;i++)z=i*eta; D z2=0; if(!diag_)for(int i=0;i<=N&&U[L][I(i,i)]>1e-9;i++)z2=i*eta; printf(" | last b with g(b,b)>0: rec %.3f VI %.3f\n",z,z2); fflush(stdout); }
  return 0; }
