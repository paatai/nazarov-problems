// Curated by Paata Ivanisvili
// Section 3.2(a), d = 1: the one-pass "march" against the full recursion (Theorem "slope"(b)), same lattice, same p-grid.
// X_l ~ X_p, p = l/P.  full: X_l = least biconcave function with the boundary values, >= p(Q-1) on the diagonal and
//   >= (X_q(P+)+X_q(P-))/2 for q > p, X_q(P+) >= qQ.  march: a upwards, p downwards, only V-hulls, chords to the diagonal with end value p(Q-1), V-jumps.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double Q,L,h; static int N,P;
static int st[20000];
static double hull(double*y,int n){int k=0;double ch=0;for(int i=0;i<=n;i++){while(k>=2){int a=st[k-2],b=st[k-1];if((y[b]-y[a])*(i-a)<=(y[i]-y[a])*(b-a))k--;else break;}st[k++]=i;}
  for(int q=1;q<k;q++){int a=st[q-1],b=st[q];for(int i=a+1;i<b;i++){double v=y[a]+(y[b]-y[a])*(i-a)/(b-a);if(v>y[i]){ch=max(ch,v-y[i]);y[i]=v;}}}return ch;}
static double E(int i,int j){return Q-abs(i-j)*h/2;}
static void vjump(const vector<V>&X,int l,int i,double*y){ // jumps on the line a = ih with q > p_l; X_q(line) known for q > p_l
  for(int jp=0;jp<=N;jp++){ int q=-1; for(int m=P;m>l;m--) if(X[m][i*(N+1)+jp]>=double(m)/P*Q-1e-12){q=m;break;} if(q<0)continue; double u=X[q][i*(N+1)+jp];
    for(int jm=jp&1;jm<=N;jm+=2){double v=0.5*u+0.5*X[q][i*(N+1)+jm];int m=(jp+jm)/2;if(v>y[m])y[m]=v;} } }
int main(int c,char**v){Q=atof(v[1]);L=atof(v[2]);N=atoi(v[3]);P=atoi(v[4]);h=L/N;int W=N+1;
  vector<V> X(P+1,V(W*W,-1e3)),Y=X; V y(W);
  for(int l=P;l>=0;l--){double T=double(l)/P*(Q-1);V&g=X[l];
    for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double&w=g[i*W+j]; if(i==0||j==0)w=E(i,j); else {double d=abs(i-j)*h,b=max(i,j)*h,a=b-d; w=(d*E(0,max(i,j))+a*T)/b;} }
    for(int i=1;i<=N;i++){for(int j=0;j<=N;j++)y[j]=g[i*W+j]; vjump(X,l,i,y.data()); for(int j=0;j<=N;j++)g[i*W+j]=y[j];}
    for(int it=0;it<20000;it++){double ch=0;for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(g[i*W+j],g[j*W+i]);g[i*W+j]=g[j*W+i]=m;} for(int i=0;i<=N;i++)ch=max(ch,hull(&g[i*W],N)); if(ch<1e-12)break;}
    for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(g[i*W+j],g[j*W+i]);g[i*W+j]=g[j*W+i]=m;} }
  for(int l=0;l<=P;l++)for(int j=0;j<=N;j++)Y[l][j]=Y[l][j*W]=E(0,j);
  for(int i=1;i<=N;i++)for(int l=P;l>=0;l--){double T=double(l)/P*(Q-1);V&g=Y[l]; for(int j=0;j<i;j++)y[j]=g[j*W+i]; y[i]=T;
    for(int j=i+1;j<=N;j++){double m=-1e3;for(int k=0;k<i;k++)m=max(m,((j-i)*g[k*W+j]+(i-k)*T)/(j-k));y[j]=m;}
    for(int rep=0;rep<50;rep++){ for(int j=0;j<=N;j++)g[i*W+j]=y[j]; vjump(Y,l,i,y.data()); hull(y.data(),N); double ch=0; for(int j=0;j<=N;j++)ch=max(ch,y[j]-g[i*W+j]); if(ch<1e-13)break; }
    for(int j=0;j<i;j++)y[j]=g[j*W+i]; for(int j=0;j<=N;j++){g[i*W+j]=y[j]; if(j>=i)g[j*W+i]=y[j];} }
  printf("Q=%g L=%g h=%g P=%d\n",Q,L,h,P);
  for(int l:{0,P/2}){double m=-1,mn=1;int mi=0,mj=0;for(int i=1;i<=N;i++)for(int j=i;j<=N&&j*h<=0.7*L;j++){double d=X[l][i*W+j]-Y[l][i*W+j];if(d>m){m=d;mi=i;mj=j;}mn=min(mn,d);}
    printf("  p=%.2f: max(full-march)=%.3e at (%.3f,%.3f), values %.5f %.5f, min %.1e;  at (1.55,1.65): %.2e, at (1.60,1.85): %.2e\n",double(l)/P,m,mi*h,mj*h,X[l][mi*W+mj],Y[l][mi*W+mj],mn,
      X[l][(int)lround(1.55/h)*W+(int)lround(1.65/h)]-Y[l][(int)lround(1.55/h)*W+(int)lround(1.65/h)],X[l][(int)lround(1.6/h)*W+(int)lround(1.85/h)]-Y[l][(int)lround(1.6/h)*W+(int)lround(1.85/h)]);}
}
