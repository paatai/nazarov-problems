// Curated by Paata Ivanisvili
// N027 definability, audit: limit problem (LP) of constructor_S.md, Section 3, for a simple outer datum
//   pi_t(x) = A(t) amp cos(2 pi x)  (amp = 0: no phase).  -dK_rho/dt = sup_{eta >= t^2/4} [J(t,eta)-c_rho(t)]/eta, K_rho(1) = 0.
// J(eta) = J(2 eta)/2 + c_{r_t(2 eta)}/2, r_t(eta) = t(eta-t^2/2), c_rho = rho(1-t)+tK_rho, c_rho = c_0 for rho < 0.
// version with the outer function from full.cpp (mode 1): eta-lattice 2^{theta+j/R}, so that theta-log2 eta is a lattice phase.
// usage: ./lp2 steps R theta file tmin
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static int R; static double amp,theta; static const int E0=-26,E1=34;
static V eta,rho,le; static V S; static int sn; static V SS; /* SS[i*R+m] = S_out(2^{-i/R}, deep height with phase m) */ static double tcur=-1; static V sph;
static void phases(double t){ if(t==tcur)return; tcur=t; double x=-log2(t)*R; int i=min(sn-1,(int)floor(x)); double a=pow(2,-double(i)/R),b=pow(2,-double(i+1)/R); double w=(t-b)/(a-b); sph.resize(R); for(int m=0;m<R;m++)sph[m]=w*SS[i*R+m]+(1-w)*SS[(i+1)*R+m]; }
static double cr(const V&K,double t,double r){ if(r<=0)return t*K[0]; // linear interpolation of K in rho
  int n=rho.size(); if(r>=rho[n-1]){double s=(K[n-1]-K[n-2])/(rho[n-1]-rho[n-2]);return r*(1-t)+t*(K[n-1]+s*(r-rho[n-1])*0+0);} 
  int k; if(r<rho[1])k=0; else {k=1+(int)floor((log2(r)-log2(rho[1]))*R+1e-9); if(k>n-2)k=n-2; while(k>0&&rho[k]>r)k--; while(k<n-2&&rho[k+1]<r)k++;}
  double a=(r-rho[k])/(rho[k+1]-rho[k]); return r*(1-t)+t*((1-a)*K[k]+a*K[k+1]); }
static void slope(const V&K,double t,V&k){ int n=eta.size(); static V J,X; J.assign(n,0); X.clear(); static V Y; Y.clear(); double A=t*(1-t);
  phases(t); auto H=[&](double e,double l){int j=(int)lround((l-theta)*R);int m=((-j)%R+R)%R;return e*(-A*l+sph[m]);};
  for(int j=n-1;j>=n-R;j--) J[j]=H(eta[j],le[j])+cr(K,t,t*eta[j])-t*eta[j]*(1-t);
  double lo=t*t/4; int j0=n-R; for(int j=n-R-1;j>=0&&eta[j]>=lo;j--){ J[j]=0.5*J[j+R]+0.5*cr(K,t,t*(2*eta[j]-t*t/2)); j0=j; }
  // boundary node eta = t^2/4
  { double e2=2*lo; int j=j0; while(eta[j]<e2)j++; double Jb; if(j==0||j==j0)Jb=J[j]; else {double a=(e2-eta[j-1])/(eta[j]-eta[j-1]);Jb=(1-a)*J[j-1]+a*J[j];} X.push_back(lo);Y.push_back(0.5*Jb+0.5*t*K[0]); }
  for(int j=j0;j<n;j++){X.push_back(eta[j]);Y.push_back(J[j]);}
  int m=X.size(); int st=0; // the maximizer is nondecreasing in rho
  for(size_t r=0;r<rho.size();r++){ double c=rho[r]*(1-t)+t*K[r],b=-1e300; int bi=st; for(int j=0;j<m;j++){double v=(Y[j]-c)/X[j]; if(v>b){b=v;bi=j;}} k[r]=b; st=bi; } }
int main(int c,char**v){ int N=atoi(v[1]);R=atoi(v[2]);theta=atof(v[3]);amp=0; {FILE*f=fopen(v[4],"r");int r2;double l2;if(!f||fscanf(f,"%d %d %lf",&sn,&r2,&l2)!=3||r2!=R)return puts("file");S.resize((sn+1)*(sn+1));for(double&x:S)if(fscanf(f,"%lf",&x)!=1)return puts("file");fclose(f);} int imax=sn-2*R; SS.resize((sn+1)*R); for(int i=0;i<=sn;i++)for(int m=0;m<R;m++){int j=sn-((sn-m)%R+R)%R; SS[i*R+m]=i<=imax?S[i*(sn+1)+j]:0;} double tmin=atof(v[5]);
  for(int j=E0*R;j<=E1*R;j++){le.push_back(theta+double(j)/R);eta.push_back(pow(2,theta+double(j)/R));}
  rho.push_back(0); for(int j=-40*R;j<=(E1+2)*R;j++)rho.push_back(pow(2,double(j)/R));
  V K(rho.size(),0.0),k(rho.size()),K2,k2(rho.size()); double t=1; double out=0.5; long it=0;
  while(t>tmin){ double d=min(1.0/N,t/16); if(t-d<out)d=t-out; slope(K,t,k); K2=K; for(size_t i=0;i<K.size();i++)K2[i]+=d*k[i]; slope(K2,t-d,k2); for(size_t i=0;i<K.size();i++)K[i]+=d*(k[i]+k2[i])/2; t-=d; it++;
    if(t<=out*(1+1e-12)){ int i1=1+40*R; printf("t=%.6f  6K_0=%.6f 6K_1=%.6f 6K_4=%.6f k_0=%.5f\n",t,6*K[0],6*K[i1],6*K[i1+2*R],k2[0]); out/=2; } }
  double lt=log2(1/t); printf("steps %ld R=%d amp=%g theta=%.6f : P = 6K_0(0+) ~ %.6f (rest of the integral about %.1e)\n",it,R,amp,theta,6*K[0],6*t*t*(lt+1)); }
