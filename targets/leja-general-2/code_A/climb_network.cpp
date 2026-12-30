// Curated by Paata Ivanisvili
// Hill climbing for tau=1 greedy sequences on networks built on a base graph (3D/2D lattice, complete graph,
// random geometric): maximise (max V - min V)/R_max over conductances and mu.  Evidence only.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
using namespace std; typedef vector<double> vd; static mt19937_64 rng(1);
double U(){return uniform_real_distribution<double>(0,1)(rng);} double G(){return normal_distribution<double>(0,1)(rng);} 
static bool cholinv(vector<double>&A,int n){ // row-major SPD inverse
  for(int j=0;j<n;j++){ double s=A[j*n+j]; for(int k=0;k<j;k++) s-=A[j*n+k]*A[j*n+k]; if(s<=1e-14) return false; double d=sqrt(s); A[j*n+j]=d; for(int i=j+1;i<n;i++){ double t=A[i*n+j]; double*ai=&A[i*n],*aj=&A[j*n]; for(int k=0;k<j;k++) t-=ai[k]*aj[k]; A[i*n+j]=t/d; } }
  static vector<double> Li; Li.assign(n*n,0); for(int i=0;i<n;i++){ Li[i*n+i]=1/A[i*n+i]; for(int k=0;k<i;k++){ double f=A[i*n+k]/A[i*n+i]; double*li=&Li[i*n],*lk=&Li[k*n]; for(int j=0;j<=k;j++) li[j]-=f*lk[j]; } }
  for(int i=0;i<n;i++) for(int j=0;j<=i;j++) A[i*n+j]=0; for(int k=0;k<n;k++){ double*lk=&Li[k*n]; for(int i=0;i<=k;i++){ double f=lk[i]; double*ai=&A[i*n]; for(int j=0;j<=i;j++) ai[j]+=f*lk[j]; } }
  for(int i=0;i<n;i++) for(int j=0;j<i;j++) A[j*n+i]=A[i*n+j]; return true; }
int main(int argc,char**argv){ string type=argv[1]; int N=atoi(argv[2]); int iters=atoi(argv[3]); int seed=atoi(argv[4]); double rounds=atof(argv[5]); rng.seed(seed); int p; vector<pair<int,int>> E; auto add=[&](int a,int b){ if(a!=b) E.push_back({min(a,b),max(a,b)});};
  if(type=="torus3"){p=N*N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){int a=(i*N+j)*N+k; add(a,(((i+1)%N)*N+j)*N+k); add(a,(i*N+(j+1)%N)*N+k); add(a,(i*N+j)*N+(k+1)%N);} }
  else if(type=="torus2"){p=N*N; for(int i=0;i<N;i++)for(int j=0;j<N;j++){add(i*N+j,((i+1)%N)*N+j);add(i*N+j,i*N+(j+1)%N);} }
  else if(type=="complete"){p=N; for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)add(i,j);} else return 1;
  sort(E.begin(),E.end()); E.erase(unique(E.begin(),E.end()),E.end()); int ne=E.size(); vd x(ne,0),y(p,0); int T=(int)(rounds*p); vector<double> A(p*p); vd V(p),gm(p),mu(p);
  auto eval=[&](const vd&x,const vd&y,int*nb)->double{ fill(A.begin(),A.end(),1.0/p); for(int e=0;e<ne;e++){double c=exp(x[e]); int a=E[e].first,b=E[e].second; A[a*p+b]-=c;A[b*p+a]-=c;A[a*p+a]+=c;A[b*p+b]+=c;} if(!cholinv(A,p)) return 0; double z=0; for(int i=0;i<p;i++){mu[i]=exp(y[i]);z+=mu[i];} for(auto&q:mu)q/=z; double Rm=0; for(int i=0;i<p;i++)for(int j=0;j<i;j++)Rm=max(Rm,A[i*p+i]+A[j*p+j]-2*A[i*p+j]); for(int i=0;i<p;i++){double s=0;for(int j=0;j<p;j++)s+=A[i*p+j]*mu[j];gm[i]=s;} fill(V.begin(),V.end(),0); double best=0; int k=0; for(int n=0;n<T;n++){ if(n>0){k=0;for(int i=1;i<p;i++)if(V[i]>V[k]+1e-12)k=i;} double*Ak=&A[k*p]; double mx=-1e300,mn=1e300; for(int i=0;i<p;i++){V[i]+=gm[i]-Ak[i]; mx=max(mx,V[i]);mn=min(mn,V[i]);} if(mx-mn>best){best=mx-mn;if(nb)*nb=n+1;} } return best/Rm; };
  int nb=0; double cur=eval(x,y,&nb); double best=cur; int nbest=nb; printf("%s N=%d p=%d start %.4f\n",type.c_str(),N,p,cur); double temp=0.01; for(int it=1;it<=iters;it++){ vd x2=x,y2=y; double st=exp(G())*0.3; int m=1+(int)(U()*4); if(U()<0.15)m=1+(int)(U()*ne/4); for(int q=0;q<m;q++){ if(U()<0.6){int e=(int)(U()*ne);x2[e]=max(-8.0,min(8.0,x2[e]+st*G()));} else {int i=(int)(U()*p);y2[i]=max(-6.0,min(6.0,y2[i]+st*G()));} } int n2; double c=eval(x2,y2,&n2); double tt=temp*(1-(double)it/iters)+1e-6; if(c>cur||U()<exp((c-cur)/tt)){x=x2;y=y2;cur=c;} if(cur>best){best=cur;nbest=n2;} if(it%(iters/4)==0){printf("  it=%d cur=%.4f best=%.4f n=%d\n",it,cur,best,nbest);fflush(stdout);} } printf("%s N=%d p=%d rounds=%.1f best H/Rmax=%.4f at n=%d\n",type.c_str(),N,p,rounds,best,nbest); }
