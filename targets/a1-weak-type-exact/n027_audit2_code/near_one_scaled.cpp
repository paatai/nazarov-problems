// Curated by Paata Ivanisvili
// Hostile audit 2 of N027 (b).  Own value iteration for Q -> 1 (d = 1) with kappa = 1-1/Q = 2^-L, L up to 80 or more.
// Unknown: E_p(u,v) = (y_p(u,v)-uv)/kappa, y_p = (W_p+pQ)/Q, a = 2Q(1-u), b = 2Q(1-v).  On coordinate lines uv is affine, so
//   E_p is concave in u and in v,  E_p = 0 for u=1 or v=1,  E_p(t,t) >= p-t^2/kappa,  E_p >= E_0,
//   jump:  E_0(P) >= (E_0(P+)+E_{p+}(P-))/2,  p+ = u+ v+ + kappa E_0(P+) > 0,  P=(P+ + P-)/2 on a coordinate line
// (this is (2.4); I checked its derivation).  Iteration from below, linear interpolation in v, convexity in p used in the safe direction:
// so all printed numbers are lower bounds of the true values (up to rounding).
// Theorem 2(c) says:  E_0(u,-delta nu)*kappa/delta^2 -> F*(u,nu), delta = kappa*L.
// g++ -O3 -march=native -fopenmp -o near1 near_one_scaled.cpp ; usage: near1 L Jpos Jneg Jp iterations [d=1]   (class d: jump probability w=2^-d, delta = K_d kappa log(1/kappa) = kappa L (2^d-1)/d)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std; typedef double D;
static int n,MP; static vector<D> x,P; static vector<D> E;
static inline D& e(int m,int i,int j){return E[((size_t)m*n+i)*n+j];}
static void hull(D*v,int m){ static thread_local vector<int> st; st.assign(m,0); int c=0; for(int t=0;t<m;t++){ while(c>=2){int t1=st[c-1],t0=st[c-2]; if((v[t1]-v[t0])*(x[t]-x[t0])<=(v[t]-v[t0])*(x[t1]-x[t0]))c--; else break;} st[c++]=t;}
  for(int r=0;r+1<c;r++){int t0=st[r],t1=st[r+1]; if(t1-t0<2)continue; D sl=(v[t1]-v[t0])/(x[t1]-x[t0]); for(int t=t0+1;t<t1;t++){D y=(x[t]-x[t0]<x[t1]-x[t])?v[t0]+sl*(x[t]-x[t0]):v[t1]-sl*(x[t1]-x[t]); if(y>v[t])v[t]=y;}}}
static inline int loc(const vector<D>&y,D t){int lo=0,hi=(int)y.size()-1; while(hi-lo>1){int md=(lo+hi)/2; if(y[md]<=t)lo=md; else hi=md;} return lo;}
static D Fs(D u,D nu){ if(nu<0) return (u-pow(u,4))/12-u*(1-u)*nu; D s=sqrt(2*nu); if(s<=u)return (u-pow(u,4))/12-u*(1-u)*nu; if(s<=1)return u/12*pow(1-s,3)*(1+3*s)-(1-u)*nu*nu; return -(1-u)*nu*nu; }
int main(int argc,char**argv){ D L=atof(argv[1]); int Jp=atoi(argv[2]),Jn=atoi(argv[3]),Jl=atoi(argv[4]),its=atoi(argv[5]),d=argc>6?atoi(argv[6]):1; D w=pow(2.,-d),kap=pow(2.,-L),del=kap*L*(pow(2.,d)-1)/d;
  x.push_back(0); for(int m=0;m<=(int)L+4;m++)for(int j=0;j<Jp;j++){D t=pow(2.,-m)*(1+(D)j/Jp); if(t<=1)x.push_back(t);} for(D t=6*del;t>kap/16;t/=pow(2.,1./Jn))x.push_back(-t); sort(x.begin(),x.end()); n=x.size();
  P.push_back(0); for(D p=1;p>pow(2.,-2*L-8);p/=pow(2.,1./Jl))P.push_back(p); sort(P.begin(),P.end()); MP=P.size(); fprintf(stderr,"n %d levels %d memory %.0f MB\n",n,MP,8e-6*n*n*MP);
  E.assign((size_t)n*n*MP,0);
  #pragma omp parallel for
  for(int m=0;m<MP;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){D u=max(x[i],x[j]),v=min(x[i],x[j]); D t=v>=0?0:-v*v*(1-u)/(kap*(1-v)); if(i==j&&i<n-1)t=max(t,P[m]-x[i]*x[i]/kap); e(m,i,j)=t;}
  int iz=loc(x,1e-300); while(x[iz]<0)iz++; if(x[iz]!=0)iz=(int)(find(x.begin(),x.end(),0.)-x.begin()); int ih=(int)(find(x.begin(),x.end(),0.5)-x.begin()); D prev=0;
  for(int it=0;it<its;it++){
    #pragma omp parallel for schedule(dynamic)
    for(int m=0;m<MP;m++){ if(m)for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(e(0,i,j)>e(m,i,j))e(m,i,j)=e(0,i,j);
      for(int r=0;r<4;r++){for(int i=0;i<n-1;i++)hull(&e(m,i,0),n); for(int i=0;i<n;i++)for(int j=0;j<i;j++){D v=max(e(m,i,j),e(m,j,i)); e(m,i,j)=e(m,j,i)=v;}} }
    vector<D> N0(E.begin(),E.begin()+(size_t)n*n);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<n-1;i++){ D*row=&N0[(size_t)i*n]; for(int j=n-2;j>=0;j--){ D best=row[j]; for(int q=0;q<n;q++){ D pp=x[i]*x[q]+kap*row[q]; if(pp<=0)continue; D vm=(x[j]-w*x[q])/(1-w); if(vm>1||vm<x[0])continue; int a=loc(x,vm); D f=(vm-x[a])/(x[a+1]-x[a]);
          int k=loc(P,pp); auto val=[&](int m){return e(m,i,a)+f*(e(m,i,a+1)-e(m,i,a));}; D lo=val(k); if(k>=1){D l1=val(k-1); lo+= (pp-P[k])*(lo-l1)/(P[k]-P[k-1]);} D hi=-1e300; if(k+2<MP){D h1=val(k+1),h2=val(k+2); hi=h1-(P[k+1]-pp)*(h2-h1)/(P[k+2]-P[k+1]);} D ep=max(lo,hi);
          D v=w*row[q]+(1-w)*ep; if(v>best)best=v; } row[j]=best; } }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){D v=max(N0[(size_t)i*n+j],N0[(size_t)j*n+i]); if(v>e(0,i,j))e(0,i,j)=v;}
    D cur=e(0,ih,iz)*kap/(del*del); if(it%20==19)fprintf(stderr,"it %d F(1/2,0)=%.6f\n",it+1,cur); if(it>30&&fabs(cur-prev)<1e-9)break; prev=cur; }
  printf("d %d L %g (kappa=2^-L) Jpos %d Jneg %d Jp %d n %d levels %d\n",d,L,Jp,Jn,Jl,n,MP); printf("computed kappa*E_0(u,0)/delta^2 and F*(u,0), and 12*F/u (the theorem: limit F*, sup of 12F/u -> 1)\n");
  for(int i=iz+1;i<n;i++)if(x[i]>=0.03&&(fabs(log2(x[i])-round(log2(x[i])))<1e-9||x[i]>0.5)){D F=e(0,i,iz)*kap/(del*del); printf(" u=%.5f  %.5f  %.5f   %.4f\n",x[i],F,Fs(x[i],0),12*F/x[i]);}
  D best=0; for(int i=iz+1;i<n;i++)best=max(best,12*e(0,i,iz)*kap/(del*del)/x[i]); printf("sup_u 12F(u,0)/u = %.4f, i.e. 6(C(Q)-2Q)/(K_d(Q-1)log(1/(Q-1)))^2 about %.4f (theorem: limit 1)\n",best,best);
  printf("table F(u,nu) computed / F*:\n"); for(D u:{0.25,0.5,0.75}){int i=loc(x,u+1e-12); u=x[i]; for(D nu:{-0.5,0.03,0.12,0.3,0.6}){ int j=loc(x,-del*nu); if(x[j+1]+del*nu<-del*nu-x[j])j++; D nn=-x[j]/del; printf("  u=%.2f nu=%.3f: %.5f / %.5f",u,nn,e(0,i,j)*kap/(del*del),Fs(u,nn)); } printf("\n"); }
  return 0; }
