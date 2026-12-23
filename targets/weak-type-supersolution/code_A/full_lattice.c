// Curated by Paata Ivanisvili
// Numerical illustration for constructor_A_asymptotics.md (not used in the proofs): lattice approximation of the exact one-sided function V of section 3.1,
// +-1 transforms, normalization K=1, m=1.  State (p,q,w), p=(1-psi-phi)/2, q=(1-psi+phi)/2 (scaled by K), w in [1,Q]; V=w-|p-q| if p=0 or q=0, V>=-|p-q|;
// V >= half sum over splits in (p,w) with q fixed or in (q,w) with p fixed; for w>Q the value is (w/Q)V(p,q,Q) (dyadic rule: m is raised).
// The zero 2p of V on the diagonal p=q is C(Q); it is extrapolated from the last two positive values (V vanishes quadratically).
// Prints C(Q)/Q and C(Q)/Q - theta* log(Q^2/C(Q)), theta*=4/(8-e).
// usage: full_lattice Q N Kw L tol ;  gcc -O3 -march=native -o full_lattice full_lattice.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int N,Kw; static double hs,Q,h;
#define IDX(i,j,k) (((size_t)(i)*(N+1)+(j))*(2*Kw+1)+(k))
static void ext(double*v,int i,int j){for(int k=Kw+1;k<=2*Kw;k++)v[IDX(i,j,k)]=(1+k*hs)/Q*v[IDX(i,j,Kw)];}
int main(int argc,char**argv){ if(argc<6)return 1; Q=atof(argv[1]);N=atoi(argv[2]);Kw=atoi(argv[3]);double L=atof(argv[4]),tol=atof(argv[5]); h=L/N;hs=(Q-1)/Kw;
  double*v=malloc(sizeof(double)*(size_t)(N+1)*(N+1)*(2*Kw+1));
  for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){for(int k=0;k<=Kw;k++){double c=-abs(i-j)*h; v[IDX(i,j,k)]=(i==0||j==0)?1+k*hs+c:c;} ext(v,i,j);}
  int it; for(it=0;it<3000;it++){double ch=0;
    for(int a0=1;a0<N;a0++)for(int b0=a0;b0<N;b0++){int i=(it&1)?N-b0:a0,j=(it&1)?N-a0:b0; if(i>j){int t=i;i=j;j=t;}
      for(int k=0;k<=Kw;k++){double best=v[IDX(i,j,k)]; int am=i<N-i?i:N-i,cm=j<N-j?j:N-j;
        for(int a=0;a<=am;a++){double*A=v+IDX(i+a,j,k),*B=v+IDX(i-a,j,k); for(int b=(a?-k:1);b<=k;b++){double t=0.5*(A[b]+B[-b]); if(t>best)best=t;}}
        for(int a=1;a<=cm;a++){double*A=v+IDX(i,j+a,k),*B=v+IDX(i,j-a,k); for(int b=-k;b<=k;b++){double t=0.5*(A[b]+B[-b]); if(t>best)best=t;}}
        double d=best-v[IDX(i,j,k)]; if(d>0){if(d>ch)ch=d; v[IDX(i,j,k)]=best;v[IDX(j,i,k)]=best; if(k==Kw){ext(v,i,j);ext(v,j,i);}} } }
    if(ch<tol)break; }
  double r1=0,p1=0,r2=0,p2=0; for(int i=1;i<=N;i++){double mx=0; for(int k=0;k<=Kw;k++)if(v[IDX(i,i,k)]>mx)mx=v[IDX(i,i,k)]; if(mx>1e-7){p2=p1;r2=r1;p1=2*i*h;r1=sqrt(mx);}}
  double C=p1+r1*(p1-p2)/(r2-r1), k=C/Q, th=4/(8-exp(1)); printf("Q=%g N=%d Kw=%d mesh=%.3f: C(Q)/Q ~ %.3f, C(Q)/Q - theta* log(Q^2/C(Q)) = %.3f\n",Q,N,Kw,h,k,k-th*log(Q*Q/C)); return 0;}
