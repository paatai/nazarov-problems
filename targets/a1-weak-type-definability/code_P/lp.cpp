// Curated by Paata Ivanisvili : limit problem at v ~ delta (march in u from 1 to 0). Usage: lp R Lphi phi.bin mode theta0 theta1 nth [Lu]
// mode 0: true outer function; mode 1: outer function u(1-u) times polygon; prints theta, int_0^1 k_0 du, P=6 int k_0
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
int R,M,mode; vector<double> Phi; double theta; 
int nlo,nhi; // eta_n = 2^{theta+n/R}, n=nlo..nhi
int mlo,mhi; vector<double> eta,rho; 
static double wper(int i,int r){ // pi_u at v=2^{tau}2^{-n}, tau=r/R
  double u=pow(2.0,-(double)i/R),tau=(double)r/R; if(i==0)return 0; if(mode==1){double s=pow(2.0,tau);/* polygon L: value at v=2^{tau-n}: 2^{-n}[(2-s)n+(s-1)*2(n-1)] / v */ return u*(1-u)*(tau-2*(s-1)/s);} 
  int n=(i+R+R-1+R-1)/R; int j=n*R-r; double v=pow(2.0,-(double)j/R); return Phi[(long)i*(M+1)+j]/v-u*(1-u)*(n-tau);}
struct St{vector<double> g;double g0;};
static double G(const St&s,double r){ if(r<=0)return s.g0; double x=(log2(r)-theta)*R-mlo; int N=mhi-mlo; if(x<=0){return s.g0+(s.g[0]-s.g0)*r/rho[0];} int k=(int)x; if(k<1){double t=(r-rho[0])/(rho[1]-rho[0]);return s.g[0]*(1-t)+s.g[1]*t;} if(k>N-2)k=N-2; double t=x-k; double a=s.g[k-1],b=s.g[k],c=s.g[k+1],d=s.g[k+2];
  return -t*(t-1)*(t-2)/6*a+(t+1)*(t-1)*(t-2)/2*b-(t+1)*t*(t-2)/2*c+(t+1)*t*(t-1)/6*d;}
static vector<double> f,J,Hn,Gr; static vector<int> st; static double lastnode; static int nst;
static void kfun(int i,const St&s,vector<double>&k,double&k0){ double u=pow(2.0,-(double)i/R); int N=nhi-nlo+1; double uu=u*(1-u),q=u*u*u*(1-u)/2;
  int n0=0; while(n0<N&&eta[n0]<=u*u/4*(1+1e-12))n0++; 
  for(int n=n0;n<N;n++){int jj=n+nlo; int r=((jj%R)+R)%R; Hn[n]=eta[n]*(-uu*(theta+(double)jj/R)+wper(i,r)); Gr[n]=G(s,u*(2*eta[n]-u*u/2));}
  double gam=0; {/*int_u^1 t(1-t)*/ gam=(1-u*u)/2-(1-u*u*u)/3;}
  double c0=u*s.g0; bool first=true; for(int sw=0;sw<200;sw++){double ch=0; for(int n=N-1;n>=n0;n--){double Fj; if(n+R>=N) Fj=u*Gr[n]-u*gam-q; else Fj=.5*(f[n+R]-Hn[n+R])+.5*(u*Gr[n]-q); J[n]=Hn[n]+Fj; if(first)f[n]=J[n];}
    // hull including (0,c0)
    st.clear(); auto X=[&](int a){return a<0?0.0:eta[a];};auto Y=[&](int a){return a<0?c0:J[a];}; st.push_back(-1); for(int n=n0;n<N;n++){while(st.size()>=2){int b=st.back(),a=st[st.size()-2];if((Y(b)-Y(a))*(X(n)-X(a))<=(Y(n)-Y(a))*(X(b)-X(a)))st.pop_back();else break;}st.push_back(n);}
    for(size_t p=0;p+1<st.size();p++){int a=st[p],b=st[p+1];for(int n=(a<0?n0:a);n<b;n++){double z=Y(a)+(Y(b)-Y(a))*(eta[n]-X(a))/(X(b)-X(a));if(n==a)z=Y(a);ch=max(ch,fabs(z-f[n])/(1+eta[n]));f[n]=z;}} f[N-1]=J[N-1]; if(!first&&ch<1e-15)break; first=false;}
  lastnode=st.size()>1?eta[st[1]]:0; nst=st.size();
  // k_rho
  size_t p=1; auto kv=[&](double c){ // two pointer on hull vertices p>=1, increasing c
     while(p+1<st.size()&&(f[st[p+1]]-c)/eta[st[p+1]]>=(f[st[p]]-c)/eta[st[p]])p++; return (f[st[p]]-c)/eta[st[p]];};
  k0=kv(c0); for(int m=0;m<=mhi-mlo;m++)k[m]=kv(rho[m]*(1-u)+u*s.g[m]); }
int main(int c,char**a){R=atoi(a[1]);M=R*atoi(a[2]);mode=atoi(a[4]);double t0=atof(a[5]),t1=atof(a[6]);int nt=atoi(a[7]);int Lu=c>8?atoi(a[8]):atoi(a[2])-3;int pr=c>9?atoi(a[9]):0;
 if(mode==0){Phi.resize((M+1L)*(M+1));FILE*g=fopen(a[3],"rb");if(fread(Phi.data(),8,Phi.size(),g)!=Phi.size())return 1;fclose(g);}
 for(int q=0;q<nt;q++){theta=t0+(t1-t0)*q/max(1,nt); nlo=-2*(Lu+1)*R;nhi=14*R;mlo=-32*R;mhi=16*R;int N=nhi-nlo+1;eta.resize(N);for(int n=0;n<N;n++)eta[n]=pow(2.0,theta+(double)(n+nlo)/R);rho.resize(mhi-mlo+1);for(int m=mlo;m<=mhi;m++)rho[m-mlo]=pow(2.0,theta+(double)m/R);
  f.assign(N,0);J=f;Hn=f;Gr=f;int K=mhi-mlo+1;St s;s.g.assign(K,0);s.g0=0;vector<double>k1(K),k2(K);double k01,k02;
  kfun(0,s,k1,k01); double u=1; double kprev=0;
  for(int i=0;i<Lu*R;i++){double u2=pow(2.0,-(double)(i+1)/R),h=u-u2;St p=s;for(int m=0;m<K;m++)p.g[m]+=h*k1[m];p.g0+=h*k01;kfun(i+1,p,k2,k02);for(int m=0;m<K;m++)s.g[m]+=.5*h*(k1[m]+k2[m]);s.g0+=.5*h*(k01+k02);kfun(i+1,s,k1,k01);u=u2;
    if(pr&&(i+1)%(R/pr)==0)printf("  u %.5f k0 %.7f g0 %.8f last node: log2-theta %.4f hull %d\n",u,k01,s.g0,log2(lastnode)-theta,nst);}
  double tail=.5*u*k01; printf("%.5f int %.9f  tail %.9f P %.8f\n",theta,s.g0+tail,tail,6*(s.g0+tail));fflush(stdout);}
}
