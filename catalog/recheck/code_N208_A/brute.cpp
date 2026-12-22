// Attempts to refute: exhaustive for n<=4 (all sets) and n=5 (A0 up to the 384 symmetries of the 4-cube, A1 arbitrary),
// simulated annealing for n=6..11.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <random>
static double erfinv_q(double p){ // quantile by bisection (floating point, only for tests)
  double a=-9,b=9; for(int i=0;i<200;i++){ double m=(a+b)/2; if(0.5*std::erfc(-m/std::sqrt(2.0))<p) a=m; else b=m; } return (a+b)/2; }
static double Iprof(double t){ if(t<=0||t>=1) return 0; double s=erfinv_q(t); return std::exp(-s*s/2)/std::sqrt(2*M_PI); }
static double Bw(double x){ const double w=29/32.; if(x<=0||x>=1) return 0; if(x<=.25) return x*std::sqrt(std::log2(1/x));
  if(x<=.5) return 2./3*x*(1-x)*(4*std::sqrt(2.)-3+4*(3-2*std::sqrt(2.))*x); return 0.5*Iprof((1-x)/w)/Iprof(1/(2*w)); }
int main(){
  double sq[40]; for(int i=0;i<40;i++) sq[i]=std::sqrt((double)i);
  for(int n=1;n<=4;n++){ int V=1<<n; std::vector<double> best(V+1,1e9); double bw=1e9;
    for(uint32_t A=0;A<(1u<<V);A++){ double s=0,t=0; int k=0; for(int v=0;v<V;v++){ int in=(A>>v)&1; k+=in; int d=0; for(int i=0;i<n;i++) d+=(((A>>(v^(1<<i)))&1)!=in); if(in) s+=sq[d]; t+=sq[d]; }
      s/=V; t/=V; best[k]=std::min(best[k],s); if(2*k==V) bw=std::min(bw,t); }
    double g=1e9; int gk=0; for(int k=0;k<=V;k++){ double e=best[k]-Bw((double)k/V); if(k>0&&k<V&&e<g){g=e;gk=k;} }
    printf("n=%d: min over A of E sqrt(h_A)-B(|A|) (0<|A|<1) = %.6g at |A|=%d/%d;  min E sqrt(w_A) at |A|=1/2: %.12f;  min E sqrt(h_A) at 1/2: %.12f\n",n,g,gk,V,bw,best[V/2]); }
  { // n=5
    const int n=4,V=16; std::vector<uint8_t> seen(1<<16,0); std::vector<uint32_t> reps;
    std::vector<std::vector<int>> G; int p[4]={0,1,2,3}; do{ for(int f=0;f<16;f++){ std::vector<int> g(16); for(int v=0;v<16;v++){ int u=0; for(int i=0;i<4;i++) if((v>>i)&1) u|=1<<p[i]; g[v]=u^f; } G.push_back(g);} }while(std::next_permutation(p,p+4));
    for(uint32_t A=0;A<65536;A++) if(!seen[A]){ reps.push_back(A); for(auto&g:G){ uint32_t B=0; for(int v=0;v<16;v++) if((A>>v)&1) B|=1u<<g[v]; seen[B]=1; } }
    std::vector<uint8_t> H(65536*16); for(uint32_t A=0;A<65536;A++) for(int v=0;v<16;v++){ int in=(A>>v)&1,d=0; for(int i=0;i<4;i++) d+=(((A>>(v^(1<<i)))&1)!=in); H[A*16+v]=d; }
    std::vector<double> best(33,1e9); double bw=1e9; long cnt=0;
    for(uint32_t A0:reps) for(uint32_t A1=0;A1<65536;A1++){ double s=0,t=0; uint32_t X=A0^A1; const uint8_t*h0=&H[A0*16],*h1=&H[A1*16]; for(int v=0;v<16;v++){ int e=(X>>v)&1; double a=sq[h0[v]+e],b=sq[h1[v]+e]; t+=a+b; if((A0>>v)&1) s+=a; if((A1>>v)&1) s+=b; }
      int k=__builtin_popcount(A0)+__builtin_popcount(A1); s/=32; t/=32; cnt++; if(s<best[k]) best[k]=s; if(k==16&&t<bw) bw=t; }
    double g=1e9; int gk=0; printf("n=5: classes of 4-cube subsets %zu, pairs %ld\n k: min E sqrt(h_A), B(k/32), difference\n",reps.size(),cnt);
    for(int k=1;k<32;k++){ double b=Bw(k/32.),e=best[k]-b; printf(" %2d %.8f %.8f %.3g\n",k,best[k],b,e); if(e<g){g=e;gk=k;} }
    printf("n=5: smallest difference %.6g at k=%d; min E sqrt(w_A) at 1/2: %.12f; min E sqrt(h_A) at 1/2: %.12f\n",g,gk,bw,best[16]); }
  // annealing, |A|=1/2, functional E sqrt(w_A) (swap moves), random and structured starts
  std::mt19937_64 rng(12345); 
  for(int n=6;n<=11;n++){ int V=1<<n; double glob=1e9,globh=1e9; 
    for(int rep=0;rep<12;rep++){ std::vector<uint8_t> A(V,0); std::vector<int> ord(V); for(int i=0;i<V;i++) ord[i]=i;
      if(rep%3==0) std::shuffle(ord.begin(),ord.end(),rng);
      else if(rep%3==1){ std::shuffle(ord.begin(),ord.end(),rng); std::stable_sort(ord.begin(),ord.end(),[](int a,int b){return __builtin_popcount(a)<__builtin_popcount(b);}); }
      else { int m=3+2*(rep/3)%6; if(m>n) m=(n&1)?n:n-1; std::shuffle(ord.begin(),ord.end(),rng); std::stable_sort(ord.begin(),ord.end(),[m](int a,int b){int M=(1<<m)-1; return __builtin_popcount(a&M)<__builtin_popcount(b&M);}); }
      for(int i=0;i<V/2;i++) A[ord[i]]=1;
      std::vector<int> d(V); auto deg=[&](int v){ int s=0; for(int i=0;i<n;i++) s+=A[v^(1<<i)]!=A[v]; return s; };
      double S=0; for(int v=0;v<V;v++){ d[v]=deg(v); S+=sq[d[v]]; }
      double best=S; long IT=(long)400000; 
      for(long it=0;it<IT;it++){ double T=0.6*std::pow(0.01,(double)it/IT); int a,b; do a=rng()%V; while(!A[a]); if(rng()%2){ b=rng()%V; if(A[b]) continue; } else { b=a^(1<<(rng()%n)); if(rng()%2) b^=(1<<(rng()%n)); if(A[b]) continue; }
        double dS=0; int aff[70],na=0; aff[na++]=a; aff[na++]=b; for(int i=0;i<n;i++){ aff[na++]=a^(1<<i); aff[na++]=b^(1<<i);} std::sort(aff,aff+na); na=std::unique(aff,aff+na)-aff;
        A[a]=0;A[b]=1; int nd[70]; for(int i=0;i<na;i++){ nd[i]=deg(aff[i]); dS+=sq[nd[i]]-sq[d[aff[i]]]; }
        if(dS<=0||std::exp(-dS/T)*(1ull<<32)>(double)(rng()>>32)){ for(int i=0;i<na;i++) d[aff[i]]=nd[i]; S+=dS; if(S<best) best=S; } else { A[a]=1;A[b]=0; } }
      double sh=0; for(int v=0;v<V;v++) if(A[v]) sh+=sq[d[v]]; glob=std::min(glob,best/V); globh=std::min(globh,sh/V); }
    printf("n=%d annealing: smallest E sqrt(w_A) found %.9f; smallest final E sqrt(h_A) %.9f (|A|=1/2)\n",n,glob,globh); fflush(stdout); }
  // Hamming balls and majority-type sets
  for(int n=1;n<=25;n+=2){ double s=0,b=1; std::vector<double> c(n+1); c[0]=1; for(int i=1;i<=n;i++) c[i]=c[i-1]*(n-i+1)/i; int m=(n-1)/2; s=c[m]*std::sqrt((double)(n-m))+c[m+1]*std::sqrt((double)(m+1)); (void)b; if(n<=9||n==25) printf("majority n=%d: E sqrt(w)=%.6f\n",n,s/std::pow(2.0,n)); }
  return 0; }
