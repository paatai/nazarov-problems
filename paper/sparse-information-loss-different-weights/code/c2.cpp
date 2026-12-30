// Curated by Paata Ivanisvili
// Appendix A of the paper: proof of (C2), W(y,q) >= 1/200 on [-1,1]x[0,1].
// Interval arithmetic with directed rounding (FE_UPWARD).
// Method: adaptive cells; at the centre W, W_y, W_q as intervals (N0 Taylor coefficients in rho),
// second derivatives bounded by |[rho^n]D^{-s}| <= P^{-s}(s)_n/n! (s>=1, D=P(1-xi1 rho-xi2 rho^2), |xi1|+xi2<=1).
// Coefficients a^{(j)}_n are read from coef_c2.txt (outward rounded, written by c1_c3.py).
// g++ -O2 -march=native -frounding-math -fno-fast-math -ffp-contract=off -pthread -o c2 c2.cpp && ./c2
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <thread>
#include <atomic>
#include <mutex>
#include <algorithm>
using namespace std;
struct I { double nl, u; };                       // the interval [-nl, u]
static inline I mk(double x){ return {-x, x}; }
static inline I operator+(I a, I b){ return {a.nl+b.nl, a.u+b.u}; }
static inline I operator-(I a, I b){ return {a.nl+b.u, a.u+b.nl}; }
static inline I operator*(I a, I b){
  double al=-a.nl, bl=-b.nl, nau=-a.u;
  double u = max(max(al*bl, al*b.u), max(a.u*bl, a.u*b.u));
  double n = max(max(a.nl*bl, a.nl*b.u), max(nau*bl, nau*b.u));
  return {n,u};
}
static inline I divn(I a, double n){ return {a.nl/n, a.u/n}; } // n>0 exact
static inline I inv(I a){                          // a>0
  double al=-a.nl; if(!(al>0)){ fprintf(stderr,"inv\n"); exit(1);} return {(-1.0)/a.u, 1.0/al}; }
static inline I isqrt(I a){ double al=-a.nl; double r=sqrt(al); r=nextafter(r,0.0); return {-r, sqrt(a.u)}; }
static inline double mag(I a){ return max(fabs(a.nl), fabs(a.u)); }
static const int NMAX=240; static const int NJ=5; static const int N0=180;
static const double L[NJ]={1,2,5,13,37};
static I a[NJ][NMAX+1]; static double am[NJ][NMAX+1];
static double S_yy[NJ], S_yq5[NJ], S_yq7[NJ], S_qq[NJ];  // sums with |a| (upper bounds)
static double tailW, tailWy, tailWq;
static int top(int j){ return j<=1? N0 : 24; }
struct Val{ I w, wy, wq; };
static Val eval(double y, double q){
  Val r{mk(0),mk(0),mk(0)}; I Y=mk(y), Q=mk(q), one=mk(1), omq=one-Q;
  static thread_local I d3[N0+4], d5[N0+4];
  for(int j=0;j<NJ;j++){
    I P=one+Q*mk(L[j]-1), iP=inv(P), sP=isqrt(P), iP32=inv(P*sP), iP52=inv(P*P*sP);
    I x1=omq*Y*iP, x2=Q*mk(L[j])*iP;
    int T=top(j); I z=mk(0);
    I *A=d3+3, *B=d5+3; A[-1]=A[-2]=A[-3]=z; B[-1]=B[-2]=B[-3]=z; A[0]=one; B[0]=one;
    for(int n=1;n<=T;n++){
      A[n]=divn(mk(n+0.5)*x1*A[n-1]+mk(n+1.0)*x2*A[n-2], n);
      B[n]=divn(mk(n+1.5)*x1*B[n-1]+mk(n+3.0)*x2*B[n-2], n);
    }
    I s0=z, sy=z, sq=z; I Lm=mk(L[j]-1), Lj=mk(L[j]);
    I e1=z,e2=z; // e_{n-1}, e_{n-2}
    for(int n=0;n<=T;n++){
      I e=B[n]-B[n>=2? n-2 : -1];
      I c=a[j][n];
      s0=s0+c*(A[n]-A[n>=2? n-2 : -1]);
      sy=sy+c*e1;                        // coefficient of rho(1-rho^2)D^{-5/2}
      sq=sq+c*(Lm*e+Y*e1-Lj*e2);
      e2=e1; e1=e;
    }
    r.w=r.w+Lj*iP32*s0;
    r.wy=r.wy+mk(1.5)*Lj*omq*iP52*sy;
    r.wq=r.wq-mk(1.5)*Lj*iP52*sq;
  }
  return r;
}
static double up_pow(double p, int twos){ // upper bound of p^{-twos/2}, p>0 lower bound; twos odd
  I P=mk(p); I s=isqrt(P); I r=s; for(int k=0;k<(twos-1)/2;k++) r=r*P; return inv(r).u; }
struct Box{ double y,q,hy,hq; };
static atomic<long> nev(0), nacc(0); static mutex mtx; static double minLB=1e9,minW=1e9,mwy,mwq; static atomic<int> bad(0);
static const double TARGET_NUM=1, TARGET_DEN=200;
static void work(vector<Box> st, double target){
  fesetround(FE_UPWARD); long ev=0,ac=0; double lbmin=1e9,wmin=1e9,wy_=0,wq_=0;
  while(!st.empty()){
    Box b=st.back(); st.pop_back(); ev++;
    Val v=eval(b.y,b.q);
    double q1=-(b.hq-b.q);                 // lower end (rounded down); clipped at 0
    if(q1<0) q1=0; double om=1-q1;
    double Myy=0,Myq=0,Mqq=0;
    for(int j=0;j<NJ;j++){
      double pl=-((-1.0)+(-(L[j]-1))*q1);  // lower bound of P
      double p5=up_pow(pl,5), p7=up_pow(pl,7);
      Myy+=L[j]*3.75*om*om*p7*S_yy[j];
      Myq+=L[j]*1.5*(p5*S_yq5[j]+2.5*om*p7*S_yq7[j]);
      Mqq+=L[j]*3.75*p7*S_qq[j];
    }
    double ty=(mag(v.wy)+tailWy)*b.hy+0.5*Myy*b.hy*b.hy, tq=(mag(v.wq)+tailWq)*b.hq+0.5*Mqq*b.hq*b.hq, tm=Myq*b.hy*b.hq;
    double neg=v.w.nl+tailW+ty+tq+tm;      // -(lower bound), rounded up
    double wl=-v.w.nl; if(wl<wmin){wmin=wl;wy_=b.y;wq_=b.q;}
    if(-neg>=target){ ac++; if(-neg<lbmin) lbmin=-neg; continue; }
    if(b.hy<1e-7||b.hq<1e-9){ bad++; fprintf(stderr,"cell too small y=%g q=%g W>=%g\n",b.y,b.q,wl); continue; }
    if(ty+tm>tq+tm){ double h=b.hy/2; st.push_back({b.y-h,b.q,h,b.hq}); st.push_back({b.y+h,b.q,h,b.hq}); }
    else { double h=b.hq/2; st.push_back({b.y,b.q-h,b.hy,h}); st.push_back({b.y,b.q+h,b.hy,h}); }
  }
  nev+=ev; nacc+=ac; lock_guard<mutex> g(mtx); if(lbmin<minLB)minLB=lbmin; if(wmin<minW){minW=wmin;mwy=wy_;mwq=wq_;}
}
int main(int argc,char**argv){
  fesetround(FE_UPWARD);
  // self test of the rounding
  { I t=inv(mk(3)); I x=t*mk(3)-mk(1); if(!(t.u>-t.nl) || !(x.nl>=0&&x.u>=0)){puts("rounding test failed");return 1;} }
  FILE*f=fopen("coef_c2.txt","r"); int nn; if(fscanf(f,"%d",&nn)!=1||nn!=NMAX) return 1;
  for(int n=0;n<=NMAX;n++) for(int j=0;j<NJ;j++){ double lo,hi; if(fscanf(f,"%la %la",&lo,&hi)!=2) return 1; a[j][n]={-lo,hi}; am[j][n]=mag(a[j][n]); }
  fclose(f);
  for(int j=2;j<NJ;j++) for(int n=25;n<=NMAX;n++) if(am[j][n]>1e-300){ puts("table"); return 1; }
  // A_s(n)=(s)_n/n!, rounded up
  static double A3[NMAX+1],A5[NMAX+1],A7[NMAX+1]; A3[0]=A5[0]=A7[0]=1;
  for(int n=1;n<=NMAX;n++){ A3[n]=A3[n-1]*(n+0.5)/n; A5[n]=A5[n-1]*(n+1.5)/n; A7[n]=A7[n-1]*(n+2.5)/n; }
  auto g=[](double*A,int n){ return n<0?0.0:A[n]; };
  auto B7=[&](int n){ return g(A7,n)+g(A7,n-2); };
  auto Wn=[&](int j,int n){ (void)j; return g(A3,n)+g(A3,n-2); };
  tailW=tailWy=tailWq=0;
  for(int j=0;j<NJ;j++){ S_yy[j]=S_yq5[j]=S_yq7[j]=S_qq[j]=0; double l=L[j];
    for(int n=0;n<=NMAX;n++){ double c=am[j][n];
      S_yy[j]+=c*(g(A7,n-2)+g(A7,n-4));
      S_yq5[j]+=c*(g(A5,n-1)+g(A5,n-3));
      S_yq7[j]+=c*((l-1)*B7(n-1)+B7(n-2)+l*B7(n-3));
      S_qq[j]+=c*((l-1)*(l-1)*B7(n)+2*(l-1)*B7(n-1)+(1+2*l*(l-1))*B7(n-2)+2*l*B7(n-3)+l*l*B7(n-4));
      if(n>top(j)){ tailW+=l*c*Wn(j,n); tailWy+=1.5*l*c*(g(A5,n-1)+g(A5,n-3)); tailWq+=1.5*l*c*((l-1)*(g(A5,n)+g(A5,n-2))+g(A5,n-1)+g(A5,n-3)+l*(g(A5,n-2)+g(A5,n-4))); }
    } }
  // n > NMAX = 240: |a_n| <= 1.1*0.9^n for j=0 and 0.9^n for j=1 (b_n: |b_n| <= 110 sqrt(n)(5/6)^n < 0.1*0.9^n);
  // all weights above are at most 2000*A7(n) <= 2000*n^3, and sum_{n>240} 2.1*0.9^n*2000*n^3 < 1e1 (checked in c2_tail.py)
  double extra=10.0; for(int j=0;j<2;j++){ S_yy[j]+=extra; S_yq5[j]+=extra; S_yq7[j]+=extra; S_qq[j]+=extra; }
  tailW+=1e-6; tailWy+=1e-3; tailWq+=1e-3;
  printf("tails (W,Wy,Wq): %g %g %g\n",tailW,tailWy,tailWq);
  for(int j=0;j<NJ;j++) printf("j=%d  S_yy %g S_yq5 %g S_yq7 %g S_qq %g\n",j,S_yy[j],S_yq5[j],S_yq7[j],S_qq[j]);
  if(argc>=3){ double y=atof(argv[1]),q=atof(argv[2]); Val v=eval(y,q); printf("W in [%.15g,%.15g] Wy in [%.12g,%.12g] Wq in [%.12g,%.12g]\n",-v.w.nl,v.w.u,-v.wy.nl,v.wy.u,-v.wq.nl,v.wq.u); return 0; }
  double target=TARGET_NUM/TARGET_DEN;                 // rounded up
  int NY=64,NQ=64, NTH=8; vector<vector<Box>> w(NTH);
  int k=0; for(int i=0;i<NQ;i++) for(int l=0;l<NY;l++){ double hy=1.0/NY,hq=0.5/NQ; w[(k++)%NTH].push_back({-1+hy*(2*l+1), hq*(2*i+1), hy, hq}); }
  vector<thread> th; for(int t=0;t<NTH;t++) th.emplace_back(work,w[t],target); for(auto&t:th) t.join();
  printf("evaluations %ld, accepted cells %ld, failures %d\n",(long)nev,(long)nacc,(int)bad);
  printf("target %.17g; smallest certified lower bound on a cell %.6g\n",target,minLB);
  printf("smallest lower bound of W at a centre %.8g at (y,q)=(%.8g,%.8g)\n",minW,mwy,mwq);
  puts(bad==0? "(C2) PROVED":"(C2) NOT PROVED");
}
