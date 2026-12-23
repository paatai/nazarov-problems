/* Curated by Paata Ivanisvili
   Adversarial search (evidence only): projected gradient ascent with the exact discrete adjoint of RK4 over all controls f(t) in [0,1]
   (piecewise constant on time steps) and all data u_k(0) in [0,1].
   mode 0: maximize the excess  sum_{k=i+1}^{i+n} u_k(T)^2 - n  of a window of n sites that ends at site X;
   mode 1: maximize the inflow excess  int_0^T f u_0 dt - T.
   Compile: gcc -O3 -march=native -ffast-math -o adjoint adjoint.c -lm ; run: ./adjoint mode n X T restarts iterations seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int N,S; static double dt; static double *st; /* stages: st[(4*s+j)*N + k] */
static unsigned long long sd=1; static double rnd(void){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)*(1.0/9007199254740992.0);}
static void rhs(const double*v,double f,double*d){ d[0]=f-v[0]*v[1]; for(int i=1;i<N-1;i++) d[i]=v[i-1]*v[i-1]-v[i]*v[i+1]; d[N-1]=v[N-2]*v[N-2]-v[N-1]*v[N-1]; }
/* l -> (D rhs(v))^T l */
static void adj(const double*v,const double*l,double*o){
  for(int k=1;k<N-1;k++) o[k]=-v[k+1]*l[k]+2*v[k]*l[k+1]-v[k-1]*l[k-1];
  o[0]=-v[1]*l[0]+2*v[0]*l[1]; o[N-1]=-2*v[N-1]*l[N-1]-v[N-2]*l[N-2]; }
static double *k1,*k2,*k3,*k4,*w,*L,*a1,*a2,*a3,*a4;
static int mode,n,X; static double T;
static double forward(const double*u0,const double*f,double*uT){
  double*u=uT; memcpy(u,u0,8*N); double infl=0;
  for(int s=0;s<S;s++){ double*b=st+(size_t)4*s*N; memcpy(b,u,8*N); rhs(b,f[s],k1);
    for(int i=0;i<N;i++)b[N+i]=u[i]+.5*dt*k1[i]; rhs(b+N,f[s],k2); for(int i=0;i<N;i++)b[2*N+i]=u[i]+.5*dt*k2[i]; rhs(b+2*N,f[s],k3);
    for(int i=0;i<N;i++)b[3*N+i]=u[i]+dt*k3[i]; rhs(b+3*N,f[s],k4);
    infl+=dt/6*f[s]*(b[0]+2*b[N]+2*b[2*N]+b[3*N]);
    for(int i=0;i<N;i++)u[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]); }
  if(mode==1) return infl-T; double e=-n; for(int k=X-n+1;k<=X;k++) if(k>=0) e+=u[k]*u[k]; return e; }
static void backward(const double*f,const double*uT,double*g0,double*gf){
  for(int i=0;i<N;i++)L[i]=0; if(mode==0) for(int k=X-n+1;k<=X;k++) if(k>=0) L[k]=2*uT[k];
  for(int s=S-1;s>=0;s--){ double*b=st+(size_t)4*s*N; double c=mode==1?dt/6*f[s]:0;
    /* w = cotangent of k4: dt/6 L */
    for(int i=0;i<N;i++)w[i]=dt/6*L[i]; double gs=w[0]; adj(b+3*N,w,a4); a4[0]+=c;
    for(int i=0;i<N;i++)w[i]=dt/3*L[i]+dt*a4[i]; gs+=w[0]; adj(b+2*N,w,a3); a3[0]+=2*c;
    for(int i=0;i<N;i++)w[i]=dt/3*L[i]+.5*dt*a3[i]; gs+=w[0]; adj(b+N,w,a2); a2[0]+=2*c;
    for(int i=0;i<N;i++)w[i]=dt/6*L[i]+.5*dt*a2[i]; gs+=w[0]; adj(b,w,a1); a1[0]+=c;
    for(int i=0;i<N;i++)L[i]+=a1[i]+a2[i]+a3[i]+a4[i];
    if(mode==1) gs+=dt/6*(b[0]+2*b[N]+2*b[2*N]+b[3*N]); gf[s]=gs/dt; }
  memcpy(g0,L,8*N); }
static double cl(double x){return x<0?0:x>1?1:x;}
int main(int argc,char**argv){
  mode=atoi(argv[1]);n=atoi(argv[2]);X=atoi(argv[3]);T=atof(argv[4]);int R=atoi(argv[5]),IT=atoi(argv[6]);sd=88172645463325252ULL^(unsigned long long)(atoi(argv[7])*7919+1);
  dt=0.05;S=lround(T/dt); N=(mode==1?20:X+20)+(int)(0.6*T); if(N>700)N=700;
  st=malloc((size_t)8*4*S*N); double**p[]={&k1,&k2,&k3,&k4,&w,&L,&a1,&a2,&a3,&a4}; for(int i=0;i<10;i++)*p[i]=malloc(8*N);
  double*x=malloc(8*N),*f=malloc(8*S),*x2=malloc(8*N),*f2=malloc(8*S),*g=malloc(8*N),*gf=malloc(8*S),*uT=malloc(8*N),*u2=malloc(8*N); double best=-1e9,bm=0,bx=0,bf=0;
  /* gradient test */
  for(int i=0;i<N;i++)x[i]=rnd(); for(int s=0;s<S;s++)f[s]=rnd(); double v0=forward(x,f,uT); backward(f,uT,g,gf); double d=0,h=1e-6;
  for(int i=0;i<N;i++){double q=rnd()-.5;x2[i]=x[i]+h*q;d+=g[i]*q;} for(int s=0;s<S;s++){double q=rnd()-.5;f2[s]=f[s]+h*q;d+=dt*gf[s]*q;} double v1=forward(x2,f2,u2);
  fprintf(stderr,"gradient test: %.8f %.8f\n",(v1-v0)/h,d);
  for(int r=0;r<R;r++){ int kind=r%4; double pr=.3+.7*rnd(); int per=1+(int)(rnd()*80);
    for(int i=0;i<N;i++)x[i]=kind==0?1.0:kind==1?(rnd()<pr):kind==2?rnd():(i%2==0); int c=1; for(int s=0;s<S;s++){ if(s%per==0)c=rnd()<pr; f[s]=kind==0?1.0:kind==2?rnd():c; }
    double v=forward(x,f,uT),step=.5; int fail=0;
    for(int it=0;it<IT&&step>1e-7;it++){ if(!fail) backward(f,uT,g,gf); double m=1e-300; for(int i=0;i<N;i++){double q=fabs(g[i]); if((x[i]<=0&&g[i]<0)||(x[i]>=1&&g[i]>0))q=0; if(q>m)m=q;}
      double mf=1e-300; for(int s=0;s<S;s++){double q=fabs(gf[s]); if((f[s]<=0&&gf[s]<0)||(f[s]>=1&&gf[s]>0))q=0; if(q>mf)mf=q;} if(mf>m)m=mf;
      for(int i=0;i<N;i++)x2[i]=cl(x[i]+step*g[i]/m); for(int s=0;s<S;s++)f2[s]=cl(f[s]+step*gf[s]/m);
      double vv=forward(x2,f2,u2); if(vv>v){ v=vv; double*q;q=x;x=x2;x2=q;q=f;f=f2;f2=q;q=uT;uT=u2;u2=q; step*=1.4; if(step>50)step=50; fail=0; } else { step*=.4; fail=1; forward(x,f,uT);} }
    double mx=0; forward(x,f,uT); for(size_t q=0;q<(size_t)4*S*N;q+=1) if(st[q]>mx)mx=st[q];
    double sx=0,sf=0; for(int i=0;i<N;i++)sx+=x[i]; for(int s=0;s<S;s++)sf+=f[s]; if(v>best){best=v;bm=mx;bx=sx/N;bf=sf/S;} }
  if(mode==0) printf("excess   n=%4d X=%4d T=%5g restarts=%d: best excess %.4f (largest u on the way %.4f, mean data %.3f, mean f %.3f)\n",n,X,T,R,best,bm,bx,bf);
  else printf("inflow   T=%5g restarts=%d: max of int f u_0 - T = %.4f (largest u %.4f, mean data %.3f, mean f %.3f)\n",T,R,best,bm,bx,bf); return 0; }
