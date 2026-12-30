// Curated by Paata Ivanisvili
// LOWER bound for C'_1 (true class): heavy child value y = h_0(z+) (closed form), p rounded DOWN to the grid; only valid inequalities at lattice points.
// N027, d=1: levels of nested jumps. Two recursions on a lattice in [0,L]^2 (lower bounds, monotone iteration):
//  T: text      heavy child value y = g_{n-1}(z+)
//  W: weights   heavy child value y = Q*sup_s U_{n-1}(z+,s)/s  (= max{qQ : X_q[g_{n-1}](z+) >= qQ})
// X_p[f] = least biconcave function >= f, with >= p(Q-1)-|a-b|/2 for a,b>0 (stop with weight 1).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
typedef vector<double> V;
int N,P; double Q,L,h;
inline double& at(V&f,int i,int j){return f[i*(N+1)+j];}
static void hull(double*y,int n){ // least concave majorant on 0..n
  static vector<int> st; st.clear();
  for(int i=0;i<=n;i++){ while(st.size()>=2){int a=st[st.size()-2],b=st.back();
      if((y[b]-y[a])*(i-a)<=(y[i]-y[a])*(b-a)) st.pop_back(); else break;} st.push_back(i);}
  for(size_t k=1;k<st.size();k++){int a=st[k-1],b=st[k];for(int i=a+1;i<b;i++)y[i]=y[a]+(y[b]-y[a])*(i-a)/(b-a);}
}
void bicon(V&f){ // symmetric f
  vector<double> r(N+1);
  for(int it=0;it<4000;it++){ double ch=0;
    for(int i=0;i<=N;i++){ for(int j=0;j<=N;j++)r[j]=at(f,i,j); hull(r.data(),N);
      for(int j=0;j<=N;j++){ch=max(ch,r[j]-at(f,i,j));at(f,i,j)=r[j];} }
    for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(at(f,i,j),at(f,j,i));at(f,i,j)=at(f,j,i)=m;}
    if(ch<1e-11)break; }
}
V base(double p){ V f((N+1)*(N+1)); for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double d=fabs(i-j)*h/2;
   at(f,i,j)=(i==0||j==0)?Q-d:p*(Q-1)-d;} return f;}
void Xall(const V&f,vector<V>&X){ X.resize(P+1);
  for(int k=0;k<=P;k++){ V b=base(double(k)/P); for(size_t t=0;t<b.size();t++){b[t]=max(b[t],f[t]); if(k&&X[k-1].size())b[t]=max(b[t],X[k-1][t]);} bicon(b); X[k]=b; } }
double interp(vector<V>&X,double p,int t){ int k=min(P,(int)floor(p*P+1e-12)); if(double(k)/P>p)k--; return X[max(k,0)][t]; }
V solve(const V&y,V start){ // least f >= start with the jumps y
  V f=start; vector<V> X;
  for(int it=0;it<400;it++){ Xall(f,X); V g=f; double ch=0;
    for(int i=1;i<=N;i++)for(int j=0;j<=N;j++){ double yy=y[i*(N+1)+j]; if(yy<=0)continue; double p=min(1.0,yy/Q);
      for(int l=0;l<=N;l++){ if((j+l)&1||l==j)continue; int m=(j+l)/2; double v=0.5*yy+0.5*interp(X,p,i*(N+1)+l);
        if(v>at(g,i,m)){ch=max(ch,v-at(g,i,m));at(g,i,m)=at(g,m,i)=v;} } }
    bicon(g); f=g; if(ch<1e-9)break; }
  return f; }
double h0(double a,double b){ // largest qQ with X^0_q(z) >= qQ, X^0_q = T+(2R-a)(2R-b)/(4R), T = q(Q-1), R = Q-T, for a,b <= 2R (else 0 is returned: valid lower bound)
  double lo=0,hi=1; for(int it=0;it<100;it++){double q=(lo+hi)/2,T=q*(Q-1),R=Q-T; bool ok=a<=2*R&&b<=2*R&&T+(2*R-a)*(2*R-b)/(4*R)>=q*Q+1e-13; if(ok)lo=q;else hi=q;} return lo*Q;}
void rep(const char*nm,int n,V&f){ // zero of D from sqrt
  int i=N; while(i>0&&at(f,i,i)<=1e-7)i--; double c0=i*h; int k1=i-2,k2=i-6; double z=-1; if(k2>0){double s1=sqrt(at(f,k1,k1)),s2=sqrt(at(f,k2,k2)); z=k1*h+s1*(k1-k2)*h/(s2-s1);} 
  int m=(int)lround(2.0/h), q=(int)lround(3.0/h); printf("%s n=%d last positive c=%.3f sqrt-extrapolated zero=%.4f  g(2,2)=%.6f g(3,3)=%.6f g(2,3)=%.6f\n",nm,n,c0,z,at(f,m,m),at(f,q,q),at(f,m,q)); fflush(stdout);}
int main(int c,char**v){ Q=atof(v[1]);L=atof(v[2]);N=atoi(v[3]);P=atoi(v[4]);h=L/N;
  V g0=base(0); bicon(g0); V y(g0.size(),0.0); for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double a=i*h,b=j*h; if(a<2*Q&&b<2*Q)y[i*(N+1)+j]=h0(a,b);}
  printf("h_0(2,2)=%.8f\n",h0(2,2)); V w=solve(y,g0); rep("lower bound for G_1",1,w);
  for(int i=(int)lround(4.0/h);i<=N&&i*h<4.3;i++)printf("  G_1(%.4f,%.4f) >= %.3e\n",i*h,i*h,at(w,i,i)); }
