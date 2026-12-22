// Audit test of Theorem 3 of constructor_A.md (floating output, evidence only).
// For nu = law of x + lambda*y (x ~ mu_a, y ~ mu_b) and random z ~ nu, compute
//   q(z) = lambda^{d_b} * min_{r_lo <= r <= r_hi} nu(B(z,r)) / (2r)^s .
// Theorem 3 predicts: as r_lo -> 0 with r_hi fixed, q(z) decreases to a limit <= 1/F*, and
// liminf_{r->0} lambda^{d_b} nu(B(z,r))/(2r)^s = 1/F*, the same number for a.e. lambda and nu-a.e. z.
// Prefix sums are kept as differences to the digits of z in 128-bit fixed point (2^-118).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
#include <quadmath.h>
typedef __int128 I;
int main(int argc,char**argv){
  double a=atof(argv[1]), b=atof(argv[2]), lam=atof(argv[3]); int npts=atoi(argv[4]); double lo=atof(argv[5]), hi=atof(argv[6]);
  unsigned seed=argc>7?atoi(argv[7]):1; const double EPS=0.004;
  __float128 qa=strtoflt128(argv[1],0), qb=strtoflt128(argv[2],0), ql=strtoflt128(argv[3],0), S=powq(2,118);
  double da=log(2)/log(1/a), db=log(2)/log(1/b), s=da+db;
  struct D{__float128 v;}; std::vector<__float128> d; __float128 t=1-qa; while(t>1e-34Q){d.push_back(t);t*=qa;} t=ql*(1-qb); while(t>1e-34Q){d.push_back(t);t*=qb;}
  std::sort(d.begin(),d.end(),[](const __float128&x,const __float128&y){return x>y;});
  int N=d.size(); std::vector<I> di(N); std::vector<double> dd(N), rem(N+1,0); for(int i=0;i<N;i++){di[i]=(I)(d[i]*S+0.5Q); dd[i]=(double)d[i];}
  for(int i=N-1;i>=0;i--) rem[i]=rem[i+1]+dd[i];            // rem[t] = sum of digits with index >= t
  double SS=(double)S; std::mt19937_64 g(seed); std::vector<double> q; double gm=1e300; size_t big=0; double sumM=0; long cntM=0;
  double c=pow(lam,db);
  for(int p=0;p<npts;p++){
    std::vector<I> L{0}, M; double best=1e300;
    for(int k=0;k<N;k++){
      int w0=g()&1; M.clear();
      double rmax=rem[k]/EPS;                                  // radii evaluated after this step are <= rmax
      I W=(I)((rmax+rem[k+1])*SS); if(rmax>4) W=(I)(4*SS+ (lam>1?4*lam*SS:0));
      for(I x:L) for(int w=0;w<2;w++){ I y=x+(I)(w-w0)*di[k]; if(y<=W&&y>=-W) M.push_back(y);} L.swap(M); big=std::max(big,L.size());
      double r1=rem[k+1]/EPS, r2=rem[k]/EPS;                   // window [r1,r2): atoms known up to relative error EPS
      if(r2<lo||r1>hi) continue; double u=std::max(r1,lo), v=std::min(r2,hi); if(u>=v) continue;
      std::vector<double> m; for(I x:L){double y=std::fabs((double)x)/SS; m.push_back(y);} std::sort(m.begin(),m.end());
      double wt=pow(0.5,k+1);
      size_t j=std::upper_bound(m.begin(),m.end(),u)-m.begin();
      for(;j<m.size()&&m[j]<v;j++) if(j+1==m.size()||m[j+1]>m[j]) best=std::min(best, wt*j/pow(2*m[j],s));
      best=std::min(best, wt*(double)(std::lower_bound(m.begin(),m.end(),v)-m.begin())/pow(2*v,s));
      sumM+=wt*(std::lower_bound(m.begin(),m.end(),v)-m.begin())/pow(2*v,s)*c; cntM++;
    }
    q.push_back(c*best); gm=std::min(gm,c*best);
  }
  std::sort(q.begin(),q.end()); auto Q=[&](double x){return q[(size_t)(x*(q.size()-1))];};
  printf("a=%g b=%g lambda=%-9g r in [%g,%g] pts=%d | lambda^db*min: min %.4f  1%% %.4f  10%% %.4f  50%% %.4f  90%% %.4f  max %.4f | mean of lambda^db*nu(B)/(2r)^s %.3f | max list %zu\n",a,b,lam,lo,hi,npts,gm,Q(.01),Q(.1),Q(.5),Q(.9),q.back(),sumM/cntM,big);
}
