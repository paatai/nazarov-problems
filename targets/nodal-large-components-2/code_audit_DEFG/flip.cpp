// Curated by Paata Ivanisvili
// Test of Theorem F (N091, R2): for a 4-dimensional space V of spherical harmonics of odd degree n
// and every y in S^2 there is (up to sign) one g_y in V with g_y(y)=0, grad g_y(y)=0.
// J(y) = smallest angular radius at which two sectors of g_y at y are joined.
// Theorem F: for generic V there is y with J(y) >= 1/2 (radian; distance n/2 on the sphere of radius n).
// Mode "rand": random V.  Mode "adv": random local search for a V that minimises the share of y with J(y) >= 1/2.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <numeric>
#include <string>
using namespace std;
typedef vector<double> vd;
static const double PI=acos(-1.0);
int n,D; // D=2n+1, index m=-n..n -> m+n
// normalised associated Legendre: Y_{n,m} real basis: m>0: sqrt2 Pbar cos, m<0: sqrt2 Pbar sin, orthonormal
void pbar(double x,vd&p){ // p[m], m=0..n, Pbar_n^m(x), normalised so that int Y^2=1, sign (+)
  double s=sqrt(max(0.0,1-x*x)); p.assign(n+1,0.0);
  double pmm=sqrt(1/(4*PI));
  for(int m=0;m<=n;m++){
    if(m>0) pmm*=s*sqrt((2.0*m+1)/(2.0*m));
    double p0=pmm; if(m==n){p[m]=p0;break;}
    double p1=x*sqrt(2.0*m+3)*pmm; double pk=p1;
    for(int l=m+2;l<=n;l++){
      double a=sqrt((4.0*l*l-1)/((double)l*l-m*m));
      double b=sqrt(((l-1.0)*(l-1.0)-m*m)/(4.0*(l-1)*(l-1)-1));
      pk=a*(x*p1-b*p0); p0=p1;p1=pk;
    }
    p[m]=(m+1==n)?p1:pk;
  }
}
void ylm(double X,double Y,double Z,vd&v){ vd p; pbar(Z,p); double ph=atan2(Y,X); v.assign(D,0.0); v[n]=p[0];
  for(int m=1;m<=n;m++){ v[n+m]=sqrt(2.0)*p[m]*cos(m*ph); v[n-m]=sqrt(2.0)*p[m]*sin(m*ph);} }
vector<vd> XR; // matrix of g -> g(Rx(-90) .) etc.
// f'(x)=f(R x). Matrix A with coefficients c'=A c found by least squares through orthogonality (quadrature).
void gauss(int N,vd&x,vd&w){ x.resize(N);w.resize(N); for(int i=0;i<N;i++){ double z=cos(PI*(i+0.75)/(N+0.5)); for(int it=0;it<100;it++){ double p0=1,p1=z; for(int k=2;k<=N;k++){double p2=((2.0*k-1)*z*p1-(k-1.0)*p0)/k;p0=p1;p1=p2;} double dp=N*(z*p1-p0)/(z*z-1); double dz=p1/dp; z-=dz; if(fabs(dz)<1e-15)break;} double p0=1,p1=z; for(int k=2;k<=N;k++){double p2=((2.0*k-1)*z*p1-(k-1.0)*p0)/k;p0=p1;p1=p2;} double dp=N*(z*p1-p0)/(z*z-1); x[i]=z;w[i]=2/((1-z*z)*dp*dp);} }
void buildX(){ // R: rotation about x-axis by +90: (x,y,z)->(x,-z,y)
  XR.assign(D,vd(D,0.0)); vd gx,gw; gauss(n+2,gx,gw); int Np=2*n+4; vd a,b;
  for(size_t i=0;i<gx.size();i++) for(int j=0;j<Np;j++){ double s=sqrt(1-gx[i]*gx[i]),ph=2*PI*j/Np; double X=s*cos(ph),Y=s*sin(ph),Z=gx[i];
    ylm(X,Y,Z,a); ylm(X,-Z,Y,b); double w=gw[i]*2*PI/Np; for(int r=0;r<D;r++) for(int c=0;c<D;c++) XR[r][c]+=w*a[r]*b[c]; } }
// f'(x)=f(Rz(al) x): (cos,sin) blocks
void zrot(vd&c,double al){ for(int m=1;m<=n;m++){ double C=c[n+m],S=c[n-m],co=cos(m*al),si=sin(m*al); c[n+m]=C*co+S*si; c[n-m]=-C*si+S*co; } }
void mul(const vector<vd>&A,const vd&c,vd&o,bool tr){ o.assign(D,0.0); if(!tr) for(int r=0;r<D;r++){double s=0; for(int k=0;k<D;k++) s+=A[r][k]*c[k]; o[r]=s;} else for(int r=0;r<D;r++) for(int k=0;k<D;k++) o[k]+=A[r][k]*c[r]; }
// f'(x)=f(Rz(phi)Ry(theta) x): then f'(north pole)=f(point with colatitude theta, longitude phi)
void rotto(const vd&c,double th,double ph,vd&o){ vd t=c,u; zrot(t,ph); // f1(x)=f(Rz(ph)x)
  // Ry(th)=Rx(-90)... conjugation: Rx(90) Rz(th) Rx(-90) maps z-axis: check numerically below
  mul(XR,t,u,false); zrot(u,-th); mul(XR,u,o,true); }
int K0,KK,NP; vd rr; vector<vd> PT; vector<vd> CT,ST;
void grid(double rmax,int perwave,int nphi){ rr.clear(); double h=PI/(n*perwave); double r=0.02/n; while(r<h){rr.push_back(r); r*=1.5;} for(r=h;r<=rmax+1e-12;r+=h) rr.push_back(r); if(rr.back()<rmax) rr.push_back(rmax); KK=rr.size(); NP=nphi; PT.resize(KK); for(int k=0;k<KK;k++){ pbar(cos(rr[k]),PT[k]); for(int m=1;m<=n;m++) PT[k][m]*=sqrt(2.0);} CT.assign(NP,vd(n+1)); ST=CT; for(int l=0;l<NP;l++) for(int m=0;m<=n;m++){ CT[l][m]=cos(m*2*PI*(l+0.37)/NP); ST[l][m]=sin(m*2*PI*(l+0.37)/NP);} }
struct UF{ vector<int>p; void init(int N){p.resize(N); iota(p.begin(),p.end(),0);} int f(int a){ while(p[a]!=a){p[a]=p[p[a]];a=p[a];} return a;} void u(int a,int b){a=f(a);b=f(b); if(a!=b) p[a]=b;} };
// returns J (joining radius) or >rmax if not joined
double joinR(const vd&g){ static thread_local UF uf; static thread_local vector<signed char> s; uf.init(KK*NP); s.assign(KK*NP,0); int rep[4]; int nr=0; vector<double> A(n+1),B(n+1);
  for(int k=0;k<KK;k++){ for(int m=2;m<=n;m++){A[m]=g[n+m]*PT[k][m];B[m]=g[n-m]*PT[k][m];}
    for(int l=0;l<NP;l++){ double v=0; const vd&c=CT[l],&q=ST[l]; for(int m=2;m<=n;m++) v+=A[m]*c[m]+B[m]*q[m]; s[k*NP+l]=(v>0)?1:-1; }
    for(int l=0;l<NP;l++){ int a=k*NP+l,b=k*NP+(l+1)%NP; if(s[a]==s[b]) uf.u(a,b); if(k>0&&s[a]==s[a-NP]) uf.u(a,a-NP); }
    if(k==0){ nr=0; for(int l=0;l<NP;l++){ int a=l,b=(l+1)%NP; if(s[a]!=s[b]){ if(nr<4) rep[nr]=b; nr++; } } if(nr!=4) return -1; }
    if(uf.f(rep[0])==uf.f(rep[2])||uf.f(rep[1])==uf.f(rep[3])) return rr[k]; }
  return 1e9; }
struct Pt{double th,ph;};
vector<Pt> fib(int N){ vector<Pt> v; double ga=PI*(3-sqrt(5.0)); for(int i=0;i<N;i++){ double z=1-(i+0.5)/N; v.push_back({acos(z),fmod(i*ga,2*PI)}); } return v; }
void kernel(const vector<vd>&W,double th[4]){ // rows m=0,1,-1 of the 4 rotated vectors
  double M[3][4]; for(int i=0;i<4;i++){M[0][i]=W[i][n];M[1][i]=W[i][n+1];M[2][i]=W[i][n-1];}
  for(int i=0;i<4;i++){ int c[3],q=0; for(int j=0;j<4;j++) if(j!=i) c[q++]=j; double d=M[0][c[0]]*(M[1][c[1]]*M[2][c[2]]-M[1][c[2]]*M[2][c[1]])-M[0][c[1]]*(M[1][c[0]]*M[2][c[2]]-M[1][c[2]]*M[2][c[0]])+M[0][c[2]]*(M[1][c[0]]*M[2][c[1]]-M[1][c[1]]*M[2][c[0]]); th[i]=(i%2?-1:1)*d; }
  double s=0; for(int i=0;i<4;i++) s+=th[i]*th[i]; s=sqrt(s); for(int i=0;i<4;i++) th[i]/=s; }
double share(const vector<vd>&V,const vector<Pt>&pts,double*maxJ,int*bad){ int cnt=0; double mj=0; int bd=0;
  #pragma omp parallel for schedule(dynamic,64) reduction(+:cnt,bd) reduction(max:mj)
  for(size_t i=0;i<pts.size();i++){ vector<vd> W(4); for(int j=0;j<4;j++) rotto(V[j],pts[i].th,pts[i].ph,W[j]); double t[4]; kernel(W,t); vd g(D,0.0); for(int j=0;j<4;j++) for(int k=0;k<D;k++) g[k]+=t[j]*W[j][k]; double J=joinR(g); if(J<0){bd++;continue;} if(J>1e8){cnt++;J=rr.back();} if(J>mj) mj=J; }
  if(maxJ)*maxJ=mj; if(bad)*bad=bd; return cnt/(double)pts.size(); }
void ortho(vector<vd>&V){ for(int i=0;i<4;i++){ for(int j=0;j<i;j++){ double s=0; for(int k=0;k<D;k++) s+=V[i][k]*V[j][k]; for(int k=0;k<D;k++) V[i][k]-=s*V[j][k]; } double s=0; for(int k=0;k<D;k++) s+=V[i][k]*V[i][k]; s=sqrt(s); for(int k=0;k<D;k++) V[i][k]/=s; } }
int main(int argc,char**argv){ string mode=argv[1]; n=atoi(argv[2]); D=2*n+1; int seed=atoi(argv[3]); int N=atoi(argv[4]); int steps=atoi(argv[5]); double rmax=argc>6?atof(argv[6]):0.5; int pw=argc>7?atoi(argv[7]):20; int np=argc>8?atoi(argv[8]):128; mt19937_64 G(seed); normal_distribution<double> g(0,1); uniform_real_distribution<double> U(0,1);
  buildX();
  { // self test of rotto
    vd c(D); for(auto&x:c) x=g(G); double er=0; for(int t=0;t<20;t++){ double th=acos(2*U(G)-1),ph=2*PI*U(G); vd o; rotto(c,th,ph,o); double a=acos(2*U(G)-1),b=2*PI*U(G); vd y; double X=sin(a)*cos(b),Y=sin(a)*sin(b),Z=cos(a); ylm(X,Y,Z,y); double l=0; for(int k=0;k<D;k++) l+=o[k]*y[k]; double X1=cos(th)*X+sin(th)*Z,Z1=-sin(th)*X+cos(th)*Z,Y1=Y; double X2=cos(ph)*X1-sin(ph)*Y1,Y2=sin(ph)*X1+cos(ph)*Y1; ylm(X2,Y2,Z1,y); double r=0; for(int k=0;k<D;k++) r+=c[k]*y[k]; er=max(er,fabs(l-r)); } printf("# rotation self test: max error %.2e\n",er); }
  grid(rmax,pw,np); vector<Pt> pts=fib(N);
  if(mode=="rand"){ double mn=1,av=0; for(int s=0;s<steps;s++){ vector<vd> V(4,vd(D)); for(auto&v:V) for(auto&x:v) x=g(G); ortho(V); int bad; double mj; double sh=share(V,pts,&mj,&bad); mn=min(mn,sh);av+=sh; if(s<5) printf("V%d share %.5f maxJ %.3f bad %d\n",s,sh,mj,bad); } printf("n=%d rmax=%.3f samples=%d N=%d mean share %.5f min share %.5f\n",n,rmax,steps,N,av/steps,mn); }
  else { vector<vd> V(4,vd(D)); for(auto&v:V) for(auto&x:v) x=g(G); ortho(V); double cur=share(V,pts,0,0); printf("start %.5f\n",cur); double sig=0.3; int acc=0; for(int s=1;s<=steps;s++){ vector<vd> Vn=V; for(auto&v:Vn) for(auto&x:v) x+=sig*g(G)/sqrt(D); ortho(Vn); double sh=share(Vn,pts,0,0); if(sh<=cur){ if(sh<cur) acc++; cur=sh; V=Vn; } if(s%200==0){ double rate=acc/200.0; if(rate<0.05) sig*=0.7; else if(rate>0.2) sig*=1.3; acc=0; if(sig<1e-3) sig=0.1; printf("step %d share %.5f sig %.4f\n",s,cur,sig); fflush(stdout);} if(cur==0) break; }
    vector<Pt> fine=fib(200000); int bad; double mj; grid(rmax,2*pw,2*np); double sh=share(V,fine,&mj,&bad); printf("final V: coarse share %.6f, fine share (N=200000, finer polar grid) %.6f maxJ %.3f bad %d\n",cur,sh,mj,bad); }
}
