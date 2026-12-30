// Curated by Paata Ivanisvili
// Greedy sequences on larger networks: 2D torus / box / 3D torus / trees etc. with uniform or random mu and
// (optionally) random conductances.  Reports max_n (max V - min V) and R_max.  Evidence only.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
using namespace std; typedef vector<double> vd; static mt19937_64 rng(1);
double U(){return uniform_real_distribution<double>(0,1)(rng);} double G(){return normal_distribution<double>(0,1)(rng);} 
bool cholinv(vector<vd>&A){ // SPD inverse via Cholesky
  int n=A.size(); for(int j=0;j<n;j++){ double s=A[j][j]; for(int k=0;k<j;k++) s-=A[j][k]*A[j][k]; if(s<=0) return false; double d=sqrt(s); A[j][j]=d; for(int i=j+1;i<n;i++){ double t=A[i][j]; double*ai=&A[i][0],*aj=&A[j][0]; for(int k=0;k<j;k++) t-=ai[k]*aj[k]; A[i][j]=t/d; } }
  // invert L
  vector<vd> Li(n,vd(n,0)); for(int i=0;i<n;i++){ Li[i][i]=1/A[i][i]; for(int j=0;j<i;j++){ double t=0; for(int k=j;k<i;k++) t-=A[i][k]*Li[k][j]; Li[i][j]=t/A[i][i]; } }
  for(int i=0;i<n;i++) for(int j=0;j<=i;j++){ double t=0; for(int k=i;k<n;k++) t+=Li[k][i]*Li[k][j]; A[i][j]=A[j][i]=t; } return true; }
int main(int argc,char**argv){ string type=argv[1]; int N=atoi(argv[2]); double sc=atof(argv[3]); double sm=atof(argv[4]); int rounds=atoi(argv[5]); int seed=atoi(argv[6]); double tol=argc>7?atof(argv[7]):0; rng.seed(seed); int p; vector<vector<int>> E; 
  auto add=[&](int a,int b){E.push_back({a,b});};
  if(type=="torus2"){p=N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++){add(i*N+j,((i+1)%N)*N+j);add(i*N+j,i*N+(j+1)%N);} }
  else if(type=="box2"){p=N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++){if(i+1<N)add(i*N+j,(i+1)*N+j);if(j+1<N)add(i*N+j,i*N+j+1);} }
  else if(type=="torus3"){p=N*N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){int a=(i*N+j)*N+k; add(a,(((i+1)%N)*N+j)*N+k); add(a,(i*N+(j+1)%N)*N+k); add(a,(i*N+j)*N+(k+1)%N);} }
  else if(type=="cycle"){p=N; for(int i=0;i<N;i++)add(i,(i+1)%N);} 
  else if(type=="path"){p=N; for(int i=0;i+1<N;i++)add(i,i+1);} 
  else if(type=="complete"){p=N; for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)add(i,j);} 
  else if(type=="tree"){p=N; for(int i=1;i<N;i++)add(i,(i-1)/2);} 
  else if(type=="rtree"){p=N; for(int i=1;i<N;i++)add(i,(int)(U()*i));}
  else return 1;
  vector<vd> L(p,vd(p,1.0/p)); for(auto&e:E){double c=exp(sc*G()); int a=e[0],b=e[1]; if(a==b)continue; L[a][b]-=c;L[b][a]-=c;L[a][a]+=c;L[b][b]+=c;}
  if(!cholinv(L)){printf("fail\n");return 1;}
  vd mu(p);double z=0;for(int i=0;i<p;i++){mu[i]=exp(sm*G());z+=mu[i];}for(auto&x:mu)x/=z;
  double Rm=0;for(int i=0;i<p;i++)for(int j=0;j<i;j++)Rm=max(Rm,L[i][i]+L[j][j]-2*L[i][j]);
  vd gm(p,0);for(int i=0;i<p;i++)for(int j=0;j<p;j++)gm[i]+=L[i][j]*mu[j];
  vd V(p,0); double H=0,Mx=0; int nh=0; double muavgV; long T=(long)rounds*p; double lastH=0; for(long n=0;n<T;n++){int k=0; if(n==0)k=(int)(U()*p); else {for(int i=1;i<p;i++)if(V[i]>V[k]+1e-11)k=i; if(tol>0){ double mx=V[k]; int cnt=0; for(int i=0;i<p;i++) if(V[i]>=mx-tol){cnt++; if(U()*cnt<1)k=i;} } }
    double*Lk=&L[k][0]; for(int i=0;i<p;i++)V[i]+=gm[i]-Lk[i]; double mx=-1e300,mn=1e300,av=0;for(int i=0;i<p;i++){mx=max(mx,V[i]);mn=min(mn,V[i]);av+=mu[i]*V[i];} if(mx-mn>H){H=mx-mn;nh=n+1;} Mx=max(Mx,mx-av); if(n+1==p||n+1==4*p||n+1==16*p||n+1==T) printf("  n=%ld H=%.3f (at %d) maxM=%.3f\n",n+1,H,nh,Mx);} 
  printf("%s N=%d p=%d sc=%.1f sm=%.1f: Rmax=%.3f H=%.3f H/Rmax=%.3f maxM=%.3f at n=%d\n",type.c_str(),N,p,sc,sm,Rm,H,H/Rm,Mx,nh); }
