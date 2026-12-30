// Curated by Paata Ivanisvili
// tau-greedy sequences with an adversary: at each step any site with V >= max V - tol may be chosen.
// Heuristic adversaries try to make V(l) at a fixed site l as low as possible.  Evidence only.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
using namespace std; typedef vector<double> vd; static mt19937_64 rng(1);
double U(){return uniform_real_distribution<double>(0,1)(rng);} double G(){return normal_distribution<double>(0,1)(rng);} 
bool cholinv(vector<vd>&A){ int n=A.size(); for(int j=0;j<n;j++){ double s=A[j][j]; for(int k=0;k<j;k++) s-=A[j][k]*A[j][k]; if(s<=0) return false; double d=sqrt(s); A[j][j]=d; for(int i=j+1;i<n;i++){ double t=A[i][j]; double*ai=&A[i][0],*aj=&A[j][0]; for(int k=0;k<j;k++) t-=ai[k]*aj[k]; A[i][j]=t/d; } }
  vector<vd> Li(n,vd(n,0)); for(int i=0;i<n;i++){ Li[i][i]=1/A[i][i]; for(int j=0;j<i;j++){ double t=0; for(int k=j;k<i;k++) t-=A[i][k]*Li[k][j]; Li[i][j]=t/A[i][i]; } }
  for(int i=0;i<n;i++) for(int j=0;j<=i;j++){ double t=0; for(int k=i;k<n;k++) t+=Li[k][i]*Li[k][j]; A[i][j]=A[j][i]=t; } return true; }
int main(int argc,char**argv){ string type=argv[1]; int N=atoi(argv[2]); double tol=atof(argv[3]); int rounds=atoi(argv[4]); int strat=atoi(argv[5]); int seed=atoi(argv[6]); rng.seed(seed); int p; vector<vector<int>> E; auto add=[&](int a,int b){E.push_back({a,b});};
  if(type=="torus2"){p=N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++){add(i*N+j,((i+1)%N)*N+j);add(i*N+j,i*N+(j+1)%N);} }
  else if(type=="torus3"){p=N*N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){int a=(i*N+j)*N+k; add(a,(((i+1)%N)*N+j)*N+k); add(a,(i*N+(j+1)%N)*N+k); add(a,(i*N+j)*N+(k+1)%N);} }
  else if(type=="cycle"){p=N; for(int i=0;i<N;i++)add(i,(i+1)%N);} else if(type=="complete"){p=N; for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)add(i,j);} else if(type=="tree"){p=N; for(int i=1;i<N;i++)add(i,(i-1)/2);} else return 1;
  vector<vd> L(p,vd(p,1.0/p)); for(auto&e:E){double c=1; int a=e[0],b=e[1]; L[a][b]-=c;L[b][a]-=c;L[a][a]+=c;L[b][b]+=c;} if(!cholinv(L)){printf("fail\n");return 1;}
  vd mu(p,1.0/p); double Rm=0,Rn=1e300; for(int i=0;i<p;i++)for(int j=0;j<i;j++){double r=L[i][i]+L[j][j]-2*L[i][j];Rm=max(Rm,r);Rn=min(Rn,r);} vd gm(p,0);for(int i=0;i<p;i++)for(int j=0;j<p;j++)gm[i]+=L[i][j]*mu[j];
  int l=0; vd V(p,0); double H=0; int nh=0; double Hl=0; long T=(long)rounds*p; for(long n=0;n<T;n++){ double mx=-1e300; for(int i=0;i<p;i++)mx=max(mx,V[i]); int k=-1; double bs=-1e300; 
     for(int i=0;i<p;i++) if(V[i]>=mx-tol-1e-12){ double s; if(strat==0) s=U(); else if(strat==1) s=L[l][i]; /* nearest to l */ else if(strat==2) s=-V[i]; /* lowest allowed */ else if(strat==3) s=-V[i]+0.5*L[l][i]; else if(strat==4){ /* maximise resulting energy-like well at l relative to neighbours */ s=L[l][i]-0.3*V[i]; } else s=(i==l?-1:0)+U(); if(strat==1&&i==l&&false)s=-1; if(s>bs){bs=s;k=i;} }
     double*Lk=&L[k][0]; for(int i=0;i<p;i++)V[i]+=gm[i]-Lk[i]; mx=-1e300; double mn=1e300; for(int i=0;i<p;i++){mx=max(mx,V[i]);mn=min(mn,V[i]);} if(mx-mn>H){H=mx-mn;nh=n+1;} Hl=max(Hl,mx-V[l]); }
  printf("%s N=%d p=%d tol=%.2f strat=%d: Rmax=%.3f Rmin=%.3f H=%.3f (n=%d) H_l=%.3f H/(Rmax+tol)=%.3f\n",type.c_str(),N,p,tol,strat,Rm,Rn,H,nh,Hl,H/(Rm+tol)); }
