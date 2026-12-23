// Curated by Paata Ivanisvili
// Limit problem of constructor_A_asymptotics.md on a lattice (numerical evidence only; not used in the proofs).
// States (x,s), x=0..N (even in x), s=k/Ks in [0,1]; u(0,s)=0; one step u(x,s) >= (e(x+X,s+D)+e(x-X,s-D))/2+|X|D, e(x,s)=u(x,s) for s<=1 and, for s>1,
// e(x,s)=s*u(x,1) (JUMP=1: dyadic overshoot of w=Qm) or -infinity (JUMP=0); u>=-kappa*x.  k_crit(N)=least kappa for which u(0,s)=0 is consistent.
// Prediction: slope of k_crit against log N tends to 4/(8-e)=0.7573 (JUMP=1), 1/2 (JUMP=0).   gcc -O3 -march=native -o reduced_lattice reduced_lattice.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int N,Ks,JUMP; static double *u;
#define U(j,k) u[(size_t)(j)*(2*Ks+1)+(k)]
static void ext(int j){for(int k=Ks+1;k<=2*Ks;k++)U(j,k)=JUMP?(double)k/Ks*U(j,Ks):-1e30;}
static int feasible(double kap,double tol){
  for(int j=0;j<=N;j++){for(int k=0;k<=Ks;k++)U(j,k)=-kap*j; ext(j);}
  for(int it=0;it<100000;it++){double ch=0;
    for(int jj=1;jj<N;jj++){int j=(it&1)?N-jj:jj;
      for(int k=1;k<=Ks;k++){double best=U(j,k);
        for(int X=-N;X<=N;X++){int a=abs(j+X),b=abs(j-X); if(a>N||b>N)continue; double aX=abs(X); double*A=&U(a,k),*B=&U(b,k);
          for(int D=(X==0);D<=k;D++){double t=0.5*(A[D]+B[-D])+aX*D/Ks; if(t>best)best=t;}}
        double d=best-U(j,k); if(d>0){U(j,k)=best; if(k==Ks)ext(j); if(d>ch)ch=d;} if(best>1e-9)return 0; }}
    for(int k=1;k<=Ks;k++)for(int X=1;X<=N;X++)for(int D=0;D<=k;D++){double t=0.5*(U(X,k+D)+U(X,k-D))+(double)X*D/Ks; if(t>1e-9)return 0;}
    if(ch<tol)return 1; }
  return 1; }
int main(int argc,char**argv){JUMP=atoi(argv[1]);Ks=atoi(argv[2]);double prev=0;
  for(int z=3;z<argc;z++){N=atoi(argv[z]);u=malloc(sizeof(double)*(size_t)(N+1)*(2*Ks+1)); double lo=0,hi=20; if(z>3){lo=prev+0.2;hi=prev+0.7;}
    for(int it=0;it<(z>3?11:14);it++){double mid=(lo+hi)/2; if(feasible(mid,1e-6))hi=mid;else lo=mid;} double kc=(lo+hi)/2;
    printf("JUMP=%d Ks=%d N=%d k_crit=%.4f",JUMP,Ks,N,kc); if(z>3)printf("  slope=%.4f",(kc-prev)/log((double)N/atoi(argv[z-1]))); printf("\n"); fflush(stdout); prev=kc; free(u);}
  return 0;}
