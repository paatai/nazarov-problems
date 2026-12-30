// Curated by Paata Ivanisvili
// n=1, m=2: weights of Section 7 (case a or b), norms L^r(w)xL^r(w)->L^p(w), r=2p, by alternating maximization
// kernels: 0: (y2-y1)/|.|^3 (vanishes at (u,u)); 1: (x-y1)/|.|^3 (does not); 2: phi vanishing on the first quadrant (case b, u=1)
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <omp.h>
using namespace std; typedef vector<double> V;
int main(int argc,char**argv){ int k=atoi(argv[1]), ker=atoi(argv[2]); char cs=argv[3][0]; double p=atof(argv[4]); int q=argc>5?atoi(argv[5]):4; double ext=argc>6?atof(argv[6]):4;
 double r=2*p, rp=r/(r-1), pp=p/(p-1); int oct=(int)(ext*k)+6, M=oct*q, n=2*M; V x(n),dx(n),w(n),s(n);
 double v=(cs=='a')?1:-1; // u=1
 for(int i=0;i<M;i++){ double a=pow(2,-(double)(i+1)/q), b=pow(2,-(double)i/q); for(int e=0;e<2;e++){int j=e*M+i; x[j]=(e?-1:1)*sqrt(a*b); dx[j]=b-a;
   double th=(x[j]*v>0)?0:1, tau=max(th,1.0/k); double Q=(cs=='a')?p:rp; double Th=pow(tau,-Q)*(pow(k*tau,-.5)+sqrt(tau));
   if(cs=='a'){ s[j]=pow(fabs(x[j]),-1+1.0/k)*pow(Th,-1/(r-1)); w[j]=pow(s[j],-(r-1)); } else { w[j]=pow(fabs(x[j]),-1+1.0/k)*pow(Th,-(r-1)); s[j]=pow(w[j],-1/(r-1)); } } }
 auto K=[&](double X,double a,double b)->double{ double z1=X-a,z2=X-b,R2=z1*z1+z2*z2; if(ker==0) return (b-a)/(R2*sqrt(R2)); if(ker==1) return z1/(R2*sqrt(R2));
   double c1=z1/sqrt(R2),c2=z2/sqrt(R2); double A=min(c1,0.0),B=min(c2,0.0); // C^1 on the circle, zero for z1,z2>0, mean zero
   double f=A*A*c2; return f/R2; };   // z1^-^2 * z2 : odd in z2, mean zero
 double L=pow(2,1.01/q); auto near=[&](int i,int j){ return x[i]*x[j]>0 && max(x[i]/x[j],x[j]/x[i])<L*1.0001; };
 double best=0; for(int st=0;st<3;st++){ V f(n),g(n),h(n); srand(st+1);
  for(int i=0;i<n;i++){ f[i]=s[i]*(st==0?1:(0.2+rand()/(double)RAND_MAX)); g[i]=s[i]*(st==0?1:(0.2+rand()/(double)RAND_MAX)); }
  auto nr=[&](V&f){double S=0;for(int i=0;i<n;i++)S+=pow(fabs(f[i]),r)*w[i]*dx[i]; S=pow(S,-1/r); for(auto&t:f)t*=S;}; nr(f);nr(g); double val=0;
  for(int it=0;it<14;it++){ V T(n,0.0),F(n,0.0),G(n,0.0);
   #pragma omp parallel for schedule(static)
   for(int i=0;i<n;i++){ double S=0; for(int a=0;a<n;a++){ double fa=f[a]*dx[a]; if(fa==0)continue; bool na=near(i,a); double t=0; for(int b=0;b<n;b++){ if(na&&near(i,b))continue; t+=K(x[i],x[a],x[b])*g[b]*dx[b]; } S+=t*fa; } T[i]=S; }
   double S=0; for(int i=0;i<n;i++)S+=pow(fabs(T[i]),p)*w[i]*dx[i]; val=pow(S,1/p); for(int i=0;i<n;i++)h[i]=(T[i]>0?1:-1)*pow(fabs(T[i]),p-1)*w[i]*dx[i];
   #pragma omp parallel for schedule(static)
   for(int a=0;a<n;a++){ double S=0; for(int i=0;i<n;i++){ bool na=near(i,a); double t=0; for(int b=0;b<n;b++){ if(na&&near(i,b))continue; t+=K(x[i],x[a],x[b])*g[b]*dx[b]; } S+=t*h[i]; } F[a]=S; }
   for(int a=0;a<n;a++)f[a]=(F[a]>0?1:-1)*pow(fabs(F[a]),rp-1)*s[a]; nr(f);
   #pragma omp parallel for schedule(static)
   for(int b=0;b<n;b++){ double S=0; for(int i=0;i<n;i++){ bool nb=near(i,b); double t=0; for(int a=0;a<n;a++){ if(nb&&near(i,a))continue; t+=K(x[i],x[a],x[b])*f[a]*dx[a]; } S+=t*h[i]; } G[b]=S; }
   for(int b=0;b<n;b++)g[b]=(G[b]>0?1:-1)*pow(fabs(G[b]),rp-1)*s[b]; nr(g); }
  if(val>best)best=val; }
 printf("case %c ker %d p %.2f k %3d grid %4d  norm %10.4g  norm/k^2 %8.4f  norm/k^3 %8.4f\n",cs,ker,p,k,n,best,best/pow(k,2),best/pow(k,3)); }
