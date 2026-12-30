// Curated by Paata Ivanisvili
// Greedy ("Leja") sequences on abstract finite networks.
// Network: symmetric conductances c_kl > 0, probability vector mu.  State nu = N - n mu, V = -L^+ nu.
// Step: k = argmax V, N_k += 1.  We look for networks with large (max V - min V)/R_max,
// R_max = the largest effective resistance.  Random search / hill climbing.  Evidence only.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <cstring>
using namespace std;
typedef vector<double> vd;
static mt19937_64 rng(12345);
double U(){ return uniform_real_distribution<double>(0,1)(rng);} 
double G(){ return normal_distribution<double>(0,1)(rng);} 
// invert symmetric matrix (Gauss-Jordan)
bool inv(vector<vd>&A){int n=A.size(); vector<vd> B(n,vd(n,0)); for(int i=0;i<n;i++)B[i][i]=1; for(int i=0;i<n;i++){int p=i; for(int r=i;r<n;r++) if(fabs(A[r][i])>fabs(A[p][i]))p=r; if(fabs(A[p][i])<1e-300) return false; swap(A[i],A[p]); swap(B[i],B[p]); double d=1/A[i][i]; for(int j=0;j<n;j++){A[i][j]*=d;B[i][j]*=d;} for(int r=0;r<n;r++) if(r!=i){double f=A[r][i]; if(f!=0) for(int j=0;j<n;j++){A[r][j]-=f*A[i][j];B[r][j]-=f*B[i][j];}}} A=B; return true;}
struct Net{int p; vector<vd> x; vd y;};
struct Res{double q3; double q1; int n; int k,l;};
Res evalnet(const Net&N,int T){int p=N.p; vector<vd> L(p,vd(p,0)); for(int i=0;i<p;i++)for(int j=0;j<p;j++) if(i!=j){double c=exp(N.x[min(i,j)][max(i,j)]); L[i][j]-=c; L[i][i]+=c;} 
  double s=0; for(int i=0;i<p;i++) s+=L[i][i]; double e=s/p/p; for(int i=0;i<p;i++)for(int j=0;j<p;j++)L[i][j]+=e; 
  if(!inv(L)) return {0,0,0,0,0};
  vd mu(p); double z=0; for(int i=0;i<p;i++){mu[i]=exp(N.y[i]); z+=mu[i];} for(int i=0;i<p;i++)mu[i]/=z;
  double Rm=0; vector<vd> R(p,vd(p,0)); for(int i=0;i<p;i++)for(int j=0;j<p;j++){R[i][j]=L[i][i]+L[j][j]-2*L[i][j]; Rm=max(Rm,R[i][j]);}
  vd gm(p,0); for(int i=0;i<p;i++)for(int j=0;j<p;j++)gm[i]+=L[i][j]*mu[j];
  Res best={0,0,0,0,0}; vd V(p,0);
  int start=0;
  for(int n=0;n<T;n++){int k=0; if(n==0)k=start; else for(int i=1;i<p;i++) if(V[i]>V[k]+1e-12) k=i; 
    for(int i=0;i<p;i++) V[i]+=gm[i]-L[i][k];
    double mx=-1e300,mn=1e300; int a=0,b=0; for(int i=0;i<p;i++){ if(V[i]>mx){mx=V[i];a=i;} if(V[i]<mn){mn=V[i];b=i;} }
    double q=(mx-mn)/Rm; if(q>best.q3){best.q3=q;best.n=n+1;best.k=a;best.l=b;}
    double q1=(mx-mn)/R[a][b]; for(int i=0;i<p;i++) if(i!=a) q1=max(q1,(mx-V[i])/R[a][i]); if(q1>best.q1)best.q1=q1; }
  return best;}
int main(int argc,char**argv){int p=atoi(argv[1]); int T=atoi(argv[2]); int iters=atoi(argv[3]); int seed=atoi(argv[4]); int restarts=atoi(argv[5]); rng.seed(seed);
  double overall=0; for(int r=0;r<restarts;r++){ Net N; N.p=p; N.x.assign(p,vd(p,0)); N.y.assign(p,0); double sg=3*U(); for(int i=0;i<p;i++){for(int j=i+1;j<p;j++)N.x[i][j]=sg*G()*1.5; N.y[i]=G()*U()*2;} Res b=evalnet(N,T); double temp=0.02; Res bestr=b; Net Nb=N;
    for(int it=0;it<iters;it++){Net M=N; int m=1+(int)(U()*3); double st=exp(G()*1.0)*0.5; for(int q=0;q<m;q++){ if(U()<0.7){int i=(int)(U()*p),j=(int)(U()*p); if(i==j)continue; if(i>j)swap(i,j); M.x[i][j]+=st*G(); if(M.x[i][j]>12)M.x[i][j]=12; if(M.x[i][j]<-12)M.x[i][j]=-12;} else {int i=(int)(U()*p); M.y[i]+=st*G(); if(M.y[i]>6)M.y[i]=6; if(M.y[i]<-6)M.y[i]=-6;}} Res c=evalnet(M,T); double tt=temp*(1-(double)it/iters)+1e-5; if(c.q3>b.q3||U()<exp((c.q3-b.q3)/tt)){N=M;b=c;} if(b.q3>bestr.q3){bestr=b;Nb=N;} }
    if(bestr.q3>overall){overall=bestr.q3; printf("p=%d restart=%d q3=%.4f q1=%.4f n=%d k=%d l=%d\n",p,r,bestr.q3,bestr.q1,bestr.n,bestr.k,bestr.l); fflush(stdout); if(argc>6){ printf("y:"); for(int i=0;i<p;i++)printf(" %.2f",Nb.y[i]); printf("\n"); for(int i=0;i<p;i++){for(int j=0;j<p;j++)printf(" %6.2f",i==j?0:Nb.x[min(i,j)][max(i,j)]); printf("\n");} } }
  }
}
