// Curated by Paata Ivanisvili
// Own simulation of the finite construction (Sections 1 to 4 of the text on Theorem 12): sites, clusters, leaves from Q = h_I with Q = K0 prod (z-c_J)^{D_J}, then the TRUE Leja process on all leaves.
// usage: wave p P0 M kappa sfac D_min theta g0 start   (level falls by kappa per layer; radius of a cluster = sfac*d(c); start: 0 centre, 1 outermost layer, 2 random, 3 layer 1)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <random>
using namespace std; typedef complex<double> cd; typedef vector<double> vd;
int main(int ac, char** av){
  int p=atoi(av[1]); double P0=atof(av[2]); int M=atoi(av[3]); double kap=atof(av[4]), sf=atof(av[5]); double Dmin=atof(av[6]), th=atof(av[7]), g0=atof(av[8]); int start=atoi(av[9]);
  double al=2/sqrt((double)p), b=cos(al/2), X=1+P0/p; vector<cd> c; vector<int> lay; vd d;
  c.push_back(0); lay.push_back(-1); d.push_back(0);
  for(int l=0;l<M;l++) for(int r=0;r<p;r++){ double v=M_PI*(r+.5)/p, t=2*acos(b*cos(v)), R=pow(X,l-M); c.push_back(polar(R,t)); lay.push_back(l); d.push_back(R*sin(v)/(p*sin(t/2))); }
  int n=c.size(); vd s(n); s[0]=0.03*pow(X,-M); for(int i=1;i<n;i++) s[i]=sf*d[i];
  // equilibrium of the discs (monopoles): sum_J w_J log|c_I-c_J| = L, sum w = 1
  vector<vd> A(n+1,vd(n+2,0)); for(int i=0;i<n;i++){ for(int j=0;j<n;j++) A[i][j]=i==j?log(s[i]):log(abs(c[i]-c[j])); A[i][n]=-1; } for(int j=0;j<n;j++) A[n][j]=1; A[n][n+1]=1;
  for(int k=0;k<=n;k++){ int q=k; for(int i=k;i<=n;i++) if(fabs(A[i][k])>fabs(A[q][k])) q=i; swap(A[k],A[q]); for(int i=0;i<=n;i++) if(i!=k){ double f=A[i][k]/A[k][k]; if(f) for(int j=k;j<=n+1;j++) A[i][j]-=f*A[k][j]; } }
  vd w(n); double wm=9; for(int i=0;i<n;i++){ w[i]=A[i][n+1]/A[i][i]; wm=min(wm,w[i]); } double L=A[n][n+1]/A[n][n];
  double N0=Dmin/wm; vector<long> D(n); long N=0; for(int i=0;i<n;i++){ D[i]=lround(N0*w[i]); N+=D[i]; }
  vd be(n); be[0]=g0; for(int i=1;i<n;i++){ be[i]=-kap*lay[i]; for(int j=1;j<n;j++) if(lay[j]<lay[i]) be[i]+=log(abs(1.-c[i]/c[j])); }
  double K0=-N0*L; // log of the constant of Q
  printf("p=%d P0=%g X=%.3f M=%d kappa=%g: clusters %d, min/max harmonic measure %.2e %.2e (centre %.2e), N=%ld leaves, log N=%.2f, max beta=%.1f\n",p,P0,X,M,kap,n,wm,*max_element(w.begin(),w.end()),w[0],N,log((double)N),*max_element(be.begin(),be.end()));
  const int m=5; vector<cd> z; vector<int> leaf,cl; vector<int> lc; double rmin=9,rmax=0;
  for(int I=0;I<n;I++) for(long l=0;l<D[I];l++){ int id=lc.size(); lc.push_back(I); cd u=polar(s[I],2*M_PI*l/D[I]);
    for(int q=0;q<m;q++){ double rho=-1+2.*q/(m-1); cd rhs0(D[I]*log1p(rho*th/D[I])-K0-be[I],2*M_PI*l);
      for(int it=0;it<200;it++){ cd R=rhs0; for(int J=0;J<n;J++) if(J!=I){ cd e=c[I]-c[J], lg=log(1.+u/e); R-=(double)D[J]*(log(abs(e))+lg); if(J>0&&lay[J]<lay[I]) R-=lg; } cd un=exp(R/(double)D[I]); double er=abs(un-u)/s[I]; u=un; if(er<1e-14) break; }
      if(q==m/2){ rmin=min(rmin,abs(u)/s[I]); rmax=max(rmax,abs(u)/s[I]); } z.push_back(c[I]+u); leaf.push_back(id); cl.push_back(I); } }
  long T=z.size(); printf("leaf circles: |z-c_I|/s_I between %.3f and %.3f; %ld candidate points\n",rmin,rmax,T);
  vd zx(T),zy(T),U(T,0); for(long i=0;i<T;i++){ zx[i]=z[i].real(); zy[i]=z[i].imag(); }
  mt19937 rng(7); long k; do k=rng()%T; while((start==0&&cl[k]!=0)||(start==1&&lay[cl[k]]!=M-1)||(start==3&&lay[cl[k]]!=1));
  vector<int> cnt(N,0), sec(n,0); vector<long> nodes; vector<int> unv(M+1,0); for(long i=0;i<N;i++) unv[lay[lc[i]]+1]++;
  double wb=0; for(int i=0;i<n;i++) wb+=w[i]*be[i]; double Emax=-1e9; long tE=0; // E_t = log||w_t|| - t log cap K = mean of h_t over the equilibrium measure, up to O(1)
  int ns=0, target=p*M; bool good=true; int cur=0, incur=0; double yfirst=0; long tlim=N+2*target;
  for(long t=0;t<tlim;t++){
    if(t){ double best=-1e300; for(long i=0;i<T;i++) if(U[i]>best){ best=U[i]; k=i; } }
    double E=(t?U[k]:0)+(double)t/N*(K0+wb); if(t>10&&E>Emax){ Emax=E; tE=t; }
    int f=leaf[k], I=cl[k]; if(cnt[f]==0) unv[lay[I]+1]--; else { ns++; sec[I]++;
      if(ns<=target){ bool ok=I>0&&lay[I]==cur&&sec[I]==1; if(!ok) good=false; if(++incur==p){ incur=0; cur++; }
        if(ns%p==1||!ok||ns==target){ printf("second visit %d at t=%ld: layer %d site %d%s; unvisited per layer (centre,0,1,..):",ns,t,lay[I],I>0?(I-1)%p:-1,ok?"":"  <-- NOT IN THE PLANNED ORDER"); for(int a=0;a<=M;a++) printf(" %d",unv[a]); printf("; mean of h_t = %.2f\n",E); }
        if(ns==target){ double mx=U[k]; double worst=-1e9,bestc=1e9; for(size_t a=0;a<nodes.size();a++) if(cl[nodes[a]]==0){ double sm=0; for(size_t q=0;q<nodes.size();q++) if(q!=a) sm+=log(abs(z[nodes[a]]-z[nodes[q]])); worst=max(worst,mx-sm); bestc=min(bestc,mx-sm); }
          double uS=0; for(int j=1;j<n;j++) if(lay[j]==M-1&&j!=I) uS+=log(abs(1.-c[I]/c[j])); double pred=kap*(M-1)+g0+uS+log(2*th*s[0]/D[0]);
          printf("==> n=%ld, order as planned: %s; log(max|w_n|/|w_n'(x_k)|), nodes of the centre: %.2f to %.2f; prediction kappa(M-1)+g0+log|u_S|+log(2 theta s_0/D_0) = %.2f; without the scale term log(s_0/D_0): %.2f\n",t,good?"YES":"no",bestc,worst,pred,worst-log(s[0]/D[0])); printf("mean of beta over the equilibrium measure: %.2f; largest mean of h_t over all t: %.2f at t=%ld; (log t)^2 = %.1f\n",wb,Emax,tE,pow(log((double)t),2)); break; } } }
    cnt[f]++; nodes.push_back(k); double x0=zx[k], y0=zy[k]; double *a=zx.data(), *bb=zy.data(), *u=U.data();
    #pragma omp simd
    for(long i=0;i<T;i++){ double e=a[i]-x0, h=bb[i]-y0; u[i]+=0.5*log(e*e+h*h+1e-300); }
  }
}
