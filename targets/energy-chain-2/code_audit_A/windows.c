/* Curated by Paata Ivanisvili
   Largest window averages A(n) of u_k^2 for the chain u_0' = f - u_0 u_1, u_k' = u_{k-1}^2 - u_k u_{k+1}, for many forcings and data.
   Evidence only.  Compile: gcc -O3 -march=native -o windows windows.c -lm ;  run: ./windows N T
   Printed: max u, and for n = 1,2,4,...,1024 the excess E(n) = max over times and windows of (sum of u_k^2 over n sites) - n.
   The truncated chain uses u_N := u_{N-1}; only sites k <= N - 1 - 3.2 T are used, which the right end does not influence visibly. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int N; static double *u,*k1,*k2,*k3,*k4,*w; static double *cs;
static unsigned long long st=88172645463325252ULL; static double rnd(void){st^=st<<13;st^=st>>7;st^=st<<17;return (st>>11)*(1.0/9007199254740992.0);}
static void rhs(const double*v,double f,double*d){ d[0]=f-v[0]*v[1]; for(int i=1;i<N-1;i++) d[i]=v[i-1]*v[i-1]-v[i]*v[i+1]; d[N-1]=v[N-2]*v[N-2]-v[N-1]*v[N-1]; }
#define NS 11
static double E[NS],umax,inflow;
static int ftype; static double P,D,cc; static double nextsw; static int cur;
static double force(double t){
  switch(ftype){
    case 0: return 1.0;
    case 1: return fmod(t,P)<D*P?1.0:0.0;                       /* square wave */
    case 2: if(t>=nextsw){cur=rnd()<D; nextsw=t+P*(-log(1e-12+rnd()));} return cur; /* random switching */
    case 3: return u[0]<cc*u[1]?1.0:0.0;                         /* feedback rules */
    case 4: return u[1]<cc?1.0:0.0;
    case 5: return u[1]<cc*u[2]?1.0:0.0;
    case 6: return u[0]>cc*u[1]?1.0:0.0;
    case 7: return u[2]<cc?1.0:0.0;
    case 8: return 0.5*(1+sin(2*M_PI*t/P));
    case 9: { double s=0; for(int k=0;k<(int)P;k++) s+=u[k]*u[k]; return s<cc*P?1.0:0.0; }  /* keep the energy of the first P sites at cc */
  } return 0; }
static void data(int type,double L){
  for(int k=0;k<N;k++){ double v=0;
    if(type==1) v=1; else if(type==2) v=rnd()<L; else if(type==3) v=((int)(k/L))%2==0; else if(type==4) v=k%2==0;
    else if(type==5) v=rnd(); else if(type==6) v=k<L?1-k/L:0; else if(type==7) v=0.5*(1+cos(2*M_PI*k/L)); else if(type==8) v=(k%3!=2);
    u[k]=v; } if(type==9){ const char*s="101000000000010101010101010101"; for(int k=0;k<N;k++) u[k]=s[k%30]-'0'; } }
static void measure(int M){ cs[0]=0; for(int k=0;k<M;k++){ cs[k+1]=cs[k]+u[k]*u[k]; if(u[k]>umax) umax=u[k]; }
  for(int j=0;j<NS;j++){ int n=1<<j; if(n>M) break; double m=E[j]; for(int i=0;i+n<=M;i++){ double e=cs[i+n]-cs[i]-n; if(e>m) m=e; } E[j]=m; } }
static void run(const char*name,int ft,double p,double d,double c,int dt_,double L,double T,double dt){
  ftype=ft;P=p;D=d;cc=c;nextsw=0;cur=1; data(dt_,L); for(int j=0;j<NS;j++)E[j]=-1e9; umax=0;inflow=0;
  int M=N; long steps=lround(T/dt); measure(N/2);
  for(long s=0;s<steps;s++){ double f=force(s*dt+1e-9); inflow+=f*u[0]*dt;
    rhs(u,f,k1); for(int i=0;i<N;i++)w[i]=u[i]+.5*dt*k1[i]; rhs(w,f,k2); for(int i=0;i<N;i++)w[i]=u[i]+.5*dt*k2[i]; rhs(w,f,k3);
    for(int i=0;i<N;i++)w[i]=u[i]+dt*k3[i]; rhs(w,f,k4); for(int i=0;i<N;i++)u[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
    if(s%5==4){ M=N-1-(int)(3.2*(s+1)*dt); if(M<20) break; measure(M); } }
  printf("%-46s %6.4f %6.3f |",name,umax,inflow/T); for(int j=0;j<NS;j++) printf(" %8.3f",E[j]); printf("\n"); fflush(stdout); }
int main(int argc,char**argv){
  N=atoi(argv[1]); double T=atof(argv[2]),dt=0.025; u=malloc(8*N);k1=malloc(8*N);k2=malloc(8*N);k3=malloc(8*N);k4=malloc(8*N);w=malloc(8*N);cs=malloc(8*(N+1));
  printf("N=%d T=%g dt=%g. Columns: max u, mean of f u_0, excess E(n) for n=1,2,4,...,1024\n",N,T,dt); char b[99];
  run("f=1, data 0",0,0,0,0,0,0,T,dt); run("f=1, data 1010..",0,0,0,0,4,0,T,dt); run("f=1, data 110110..",0,0,0,0,8,0,T,dt); run("f=1, random 0/1 (0.7)",0,0,0,0,2,.7,T,dt); run("f=1, first-pass pattern",0,0,0,0,9,0,T,dt);
  run("f=1, uniform random",0,0,0,0,5,0,T,dt); run("f=1, ramp 1->0 on 300",0,0,0,0,6,300,T,dt); run("f=1, cosine 100",0,0,0,0,7,100,T,dt); run("f=1, cosine 1000",0,0,0,0,7,1000,T,dt);
  double Ps[]={0.5,1,1.5,2,2.5,3,4,5,7,10,20,50,100,300}; double Ds[]={0.5,0.8,0.95};
  for(int i=0;i<14;i++) for(int j=0;j<3;j++){ sprintf(b,"square P=%g duty=%g, data 0",Ps[i],Ds[j]); run(b,1,Ps[i],Ds[j],0,0,0,T,dt); }
  for(int i=0;i<14;i+=2){ sprintf(b,"sine P=%g, data 1",Ps[i]); run(b,8,Ps[i],0,0,1,0,T,dt); }
  double Ls[]={10,40,150,500}; for(int i=0;i<4;i++){ sprintf(b,"blocks %g, square P=%g",Ls[i],Ls[i]); run(b,1,Ls[i],.5,0,3,Ls[i],T,dt); }
  double Rs[]={0.5,2,10,50}; for(int i=0;i<4;i++) for(int j=0;j<2;j++){ sprintf(b,"random switching %g (%g), random data",Rs[i],Ds[j+1]); run(b,2,Rs[i],Ds[j+1],0,2,.7,T,dt); }
  double Cs[]={0.8,0.95,1.0,1.05,1.2}; for(int i=0;i<5;i++) for(int q=3;q<=7;q++){ sprintf(b,"feedback %d c=%g, data 1010..",q,Cs[i]); run(b,q,0,0,Cs[i],4,0,T,dt); }
  double Qs[]={3,10,40}; for(int i=0;i<3;i++) for(int j=1;j<4;j++){ sprintf(b,"energy of first %g sites kept at %g",Qs[i],Cs[j]); run(b,9,Qs[i],0,Cs[j],0,0,T,dt); }
  return 0; }
