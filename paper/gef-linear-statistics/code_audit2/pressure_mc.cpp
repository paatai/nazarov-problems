// Curated by Paata Ivanisvili
// Paper audit 2, gef-linear-statistics: numerical values of (p-q)'(s) on (-2/pi,0) and test of p(-2/pi)-q(-2/pi) = (log 2pi-1-gamma)/pi. Evidence only.
// Law: zeros z_1..z_n (n=N-1) of the Taylor polynomial F_N under the density exp(s int_{D_sqrtN} U dA), Section 4.3 of the paper:
//   log density = sum_{i<j} 2 log|z_i-z_j| - (N-beta) log||T||^2 - (1-tau) sum V(z_i),   beta = (1-tau) N,
//   and |alpha|^2 ||T||^2 is an independent Gamma(N-beta) variable.  p'(s) is approximated by the mean of U over the inner disc D_rho.
// The radial part is subtracted exactly for finite N: (p-q)'(s) = lim ( E_s[mean of U] - (psi(N-beta) - log N)/2 );  as N -> infinity the subtracted term tends to q'(s) = (1/2) log tau.
#include <complex>
#include <vector>
#include <random>
#include <cstdio>
#include <cmath>
#include <algorithm>
typedef long double R; typedef std::complex<R> Z; using std::vector;
static R dig(R x){ R s=0; while(x<30){ s-=1/x; x+=1; } R y=1/(x*x); return s+logl(x)-0.5L/x-y*(1.L/12-y*(1.L/120-y/252)); }
int main(int argc,char**argv){
  int N=atoi(argv[1]); long sweeps=atol(argv[2]); R rho=atof(argv[3]); int n=N-1; unsigned seed=argc>4?atoi(argv[4]):1; std::mt19937_64 g(seed); std::uniform_real_distribution<double> u(0,1); std::normal_distribution<double> nd;
  const R pi=acosl(-1.L), gam=0.57721566490153286061L; vector<R> sq(N+1); for(int k=1;k<=N;k++) sq[k]=sqrtl((R)k);
  // scaled coefficients c_k = t_k sqrt(k!/n!), so ||T||^2 = n! sum |c_k|^2;  multiplication by (z-a): c'_k = c_{k-1} sqrt(k)-type factors
  auto build=[&](vector<Z> z){ std::sort(z.begin(),z.end(),[](Z a,Z b){ return std::norm(a)<std::norm(b); }); // increasing modulus: numerically stable
    // coefficients d_k = t_k sqrt(k!) up to a common scale, kept in log-safe form by dividing by sqrt(m) at each step
    vector<Z> d(1,Z(1)); for(int m=1;m<=n;m++){ vector<Z> e(m+1); // degree m polynomial, normalized by sqrt(m!)
      for(int k=0;k<=m;k++){ Z v=0; if(k>0) v+=d[k-1]*sq[k]/sq[m]; if(k<m) v-=z[m-1]*d[k]/sq[m]; e[k]=v; } d=e; } return d; };
  auto divide=[&](const vector<Z>&c,Z a,vector<Z>&q){ // T=(z-a)Q ; q_k = Q_k sqrt(k!/(n-1)!) ; c_k = (q_{k-1} sqrt k - a q_k)/sqrt n
    int m=std::min(n-1,std::max(0,(int)std::norm(a))); q.assign(n,Z(0)); R sn=sq[n]; q[n-1]=c[n]*sn/sq[n]; for(int k=n-1;k>m;k--) q[k-1]=(c[k]*sn+a*q[k])/sq[k];
    if(m>0){ q[0]=-c[0]*sn/a; for(int k=1;k<m;k++) q[k]=(q[k-1]*sq[k]-c[k]*sn)/a; } };
  auto mult=[&](const vector<Z>&q,Z a,vector<Z>&c){ c.assign(N,Z(0)); R sn=sq[n]; for(int k=0;k<=n;k++){ Z v=0; if(k>0) v+=q[k-1]*sq[k]; if(k<n) v-=a*q[k]; c[k]=v/sn; } };
  auto nrm=[&](const vector<Z>&c){ R s=0; for(auto&x:c) s+=std::norm(x); return s; };
  auto V=[&](Z w){ R t=std::norm(w); return t<=N? t-N+N*logl((R)N): N*logl(t); };
  auto W=[&](Z w){ R t=std::norm(w),r2=rho*rho; return t<=r2? 0.5L*(t-r2+r2*logl(r2)):0.5L*r2*logl(t); }; // (1/pi) int_{D_rho} log|z-w| dA(z)
  R lnfact=lgammal((R)n+1);
  vector<Z> z(n); { // start: independent points in the disc, equilibrated below
    for(int i=0;i<n;i++){ R r=sqrtl((i+0.5L)); R t=2*pi*u(g); z[i]=std::polar(r,t); } }
  double fr[]={0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.875,0.925,0.96,0.985,0.996}; printf("Curated by Paata Ivanisvili\nN=%d, inner radius %.1f, %ld sweeps per value, seed %u\n",N,(double)rho,sweeps,seed); vector<double> xs,ds; R step=0.7;
  for(double x:fr){ R tau=1-x; R beta=(1-tau)*N; vector<Z> c=build(z),q,cn; R l2=logl(nrm(c)); long acc=0,tot=0; double S=0,S2=0; long cnt=0; vector<double> blocks; double bs=0; long bn=0; double maxerr=0; long burn=sweeps/5;
    for(long sw=0;sw<sweeps+burn;sw++){
      for(int j=0;j<n;j++){ int i=(int)(u(g)*n); if(i>=n) i=n-1; Z a=z[i], b=a+Z(step*nd(g),step*nd(g)); if(std::norm(b)>9.0L*N) { tot++; continue; }
        R d=0; for(int k=0;k<n;k++) if(k!=i){ d+=logl(std::norm(b-z[k])/std::norm(a-z[k])); }
        divide(c,a,q); mult(q,b,cn); R l2n=logl(nrm(cn)); d-=(N-beta)*(l2n-l2)+(1-tau)*(V(b)-V(a)); tot++; if(d>=0||u(g)<expl(d)){ z[i]=b; c.swap(cn); l2=l2n; acc++; } }
      { vector<Z> c2=build(z); R e=0,m=0; Z ph=c2[n]/c[n]; for(int k=0;k<N;k++){ e+=std::norm(c2[k]-ph*c[k]); m+=std::norm(c2[k]); } maxerr=std::max(maxerr,(double)sqrtl(e/m)); c=c2; l2=logl(nrm(c)); }
      if(sw>=burn){ R s=0; for(auto&w:z) s+=W(w); s-=rho*rho*rho*rho/4; // (1/pi) int_{D_rho} log|T^|
        R logal=0.5L*(dig(N-beta)-l2-lnfact); double U=(double)(s/(rho*rho)+logal+gam/2); S+=U; S2+=U*U; cnt++; bs+=U; if(++bn==sweeps/20){ blocks.push_back(bs/bn); bs=0; bn=0; } } }
    double m=S/cnt,v=0; for(double b:blocks) v+=(b-m)*(b-m); double se=sqrt(v/blocks.size()/(blocks.size()-1)); double dq=0.5*(dig(N-beta)-logl((R)N));
    printf("tau=%.3f s=%.4f  p'(s)=%.4f +- %.4f   radial part=%.4f (q'=%.4f)   (p-q)'(s)=%.4f   acc %.2f  err %.0e\n",(double)tau,(double)(-(1-tau)*2/pi),m,se,dq,(double)(0.5L*logl(tau)),m-dq,(double)acc/tot,maxerr); fflush(stdout); xs.push_back((double)((1-tau)*2/pi)); ds.push_back(-(m-dq)); }
  { double a=2/3.14159265358979, b=xs.back(), y1=ds[ds.size()-2], y2=ds.back(), t1=1-xs[xs.size()-2]/a, t2=1-b/a, k=(y2-y1)/log(t1/t2); xs.push_back(a); ds.push_back(y2+2*k); } // last step: logarithmic extrapolation, exact for y2 + k log(t2/t)
  double I=0; for(size_t i=1;i<xs.size();i++){ I+=(xs[i]-xs[i-1])*(ds[i]+ds[i-1])/2; printf("p-q at s=-%.4f: %.4f   bound |s|/2 (log 2pi-1-gamma) = %.4f\n",xs[i],I,xs[i]/2*0.2606614015); }
}
