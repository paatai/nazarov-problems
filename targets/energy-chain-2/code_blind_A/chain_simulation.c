/* Curated by Paata Ivanisvili
   Simulations of the forced chain (RK4, outflow at the right end): the largest value for several families of data and forces.
   Usage: ./chain_simulation seed mode T; mode 0: f = 1, zero data; 1-3: random data in [0,1]; 4: zero data; 1-4 with random forces 0/1. Evidence only. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 6000
static double u[NM+2],k1[NM+2],k2[NM+2],k3[NM+2],k4[NM+2],v[NM+2];
static int N;
static void rhs(const double*w,double*d,double f){ d[0]=f-w[0]*w[1]; for(int j=1;j<N;j++) d[j]=w[j-1]*w[j-1]-w[j]*w[j+1]; d[N]=0; }
static void step(double f,double h){
  u[N]=u[N-1]; rhs(u,k1,f); for(int j=0;j<=N;j++) v[j]=u[j]+h/2*k1[j]; v[N]=v[N-1]; rhs(v,k2,f);
  for(int j=0;j<=N;j++) v[j]=u[j]+h/2*k2[j]; v[N]=v[N-1]; rhs(v,k3,f); for(int j=0;j<=N;j++) v[j]=u[j]+h*k3[j]; v[N]=v[N-1]; rhs(v,k4,f);
  for(int j=0;j<N;j++) u[j]+=h/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]);
}
static double U(){ return rand()/(RAND_MAX+1.0); }
int main(int argc,char**argv){
  int seed=atoi(argv[1]); int mode=atoi(argv[2]); double T=atof(argv[3]); srand(seed);
  double h=0.02; N=(int)(3.2*T)+60; if(N>NM) N=NM; double best=0; int bj=0; double bt=0;
  for(int j=0;j<=N;j++) u[j]=0;
  if(mode==1){ int L=1+rand()%8; double x=0; for(int j=0;j<N;j++){ if(j%L==0) x=(U()<0.5)?0:1; u[j]=x; } }
  if(mode==2){ for(int j=0;j<N;j++) u[j]=U()<0.5?0:U(); }
  if(mode==3){ int j=0; while(j<N){ int a=1+rand()%30,b=1+rand()%30; for(int i=0;i<a&&j<N;i++) u[j++]=1; for(int i=0;i<b&&j<N;i++) u[j++]=0; } }
  double f=1,next=0; double dens[12]={0};
  for(long n=0;n*h<T;n++){ double t=n*h; if(t>=next){ f=(U()<0.5)?0:1; double sc=pow(10,2*U()-0.5); next=t+sc*U(); if(mode==0) {f=1;next=1e9;} }
    step(f,h); for(int j=0;j<N;j++) if(u[j]>best){best=u[j];bj=j;bt=t;} }
  printf("mode %d seed %d T %.0f max %.4f at j=%d t=%.2f\n",mode,seed,T,best,bj,bt); return 0; }
