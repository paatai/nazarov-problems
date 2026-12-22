/* Multilevel splitting for  P{n(r) >= m}  (mode +1)  or  P{n(r) <= m}  (mode -1),
   n(r) = number of zeros of the Gaussian entire function in |z|<r.
   No lemma of the audited proof is used.  Level variable: rho = modulus of the m-th smallest zero (mode +1) or of
   the (m+1)-st smallest zero (mode -1); {n(r)>=m} = {rho_m < r}, {n(r)<=m} = {rho_{m+1} >= r}.
   Moves: single-coefficient Metropolis steps + a global scale move; winding numbers of the polygon through L points.
   Lines "C t logP" give the estimate of log P{n(t)>=m} (resp. <=m) at every intermediate radius t.
   usage: split r m mode P sweeps seed Lfactor  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t S[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(S[0]+S[3],23)+S[0],t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rotl(S[3],45);return r;}
static inline double U(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedit(uint64_t s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;uint64_t z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;S[i]=z^(z>>31);}}
static void cgauss(double *a,double *b){double e=sqrt(-log(U())),t=2*M_PI*U();*a=e*cos(t);*b=e*sin(t);} /* E|.|^2=1 */

static int N,L,P; static double *lgf;           /* 0.5*log k! */
static double *tr,*ti;                          /* e^{ik theta_j}, (N+1) x L */
static double *zr,*zi;                          /* P x (N+1) coefficients zeta_k */
static int *rev; static double *cw,*sw;
static void fft(double *a,double *b){           /* sign +: sum c_k e^{+2 pi i jk/L} */
  for(int i=0;i<L;i++){int j=rev[i];if(j>i){double t=a[i];a[i]=a[j];a[j]=t;t=b[i];b[i]=b[j];b[j]=t;}}
  for(int len=2;len<=L;len<<=1){int h=len/2,st=L/len;
    for(int i=0;i<L;i+=len)for(int k=0;k<h;k++){double wr=cw[k*st],wi=sw[k*st];
      double xr=a[i+k+h]*wr-b[i+k+h]*wi,xi=a[i+k+h]*wi+b[i+k+h]*wr;
      a[i+k+h]=a[i+k]-xr;b[i+k+h]=b[i+k]-xi;a[i+k]+=xr;b[i+k]+=xi;}}}
static inline int wind(const double *x,const double *y){ /* arrays have x[L]=x[0] */
  int w=0;
  for(int j=0;j<L;j++){double c=x[j]*y[j+1]-x[j+1]*y[j];
    int a=(y[j]<=0)&(y[j+1]>0)&(c>0), b=(y[j]>0)&(y[j+1]<=0)&(c<0); w+=a-b;}
  return w;}
static double *gx,*gy,*hx,*hy;
static int count_at(const double *a,const double *b,double t){
  double lt=log(t);
  memset(gx,0,sizeof(double)*(L+1));memset(gy,0,sizeof(double)*(L+1));
  for(int k=0;k<=N;k++){double w=exp(k*lt-lgf[k]-0.5*t*t);gx[k]=a[k]*w;gy[k]=b[k]*w;}
  fft(gx,gy);gx[L]=gx[0];gy[L]=gy[0];return wind(gx,gy);}
static double rho(const double *a,const double *b,int cnt,double lo,double hi){ /* inf{t: n(t)>=cnt} in (lo,hi) */
  if(count_at(a,b,hi)<cnt) return hi*1.0000001;
  for(int i=0;i<26;i++){double md=0.5*(lo+hi);if(count_at(a,b,md)>=cnt)hi=md;else lo=md;}
  return 0.5*(lo+hi);}
static int cmpd(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
int main(int ac,char**av){
  double r=atof(av[1]);int m=atoi(av[2]),mode=atoi(av[3]);P=atoi(av[4]);int sweeps=atoi(av[5]);seedit(strtoull(av[6],0,10));int Lf=atoi(av[7]);
  double R=fmax(r,sqrt((double)m))+1.0; N=(int)ceil(R*R+6*R+14);
  L=256;while(L<Lf*N)L<<=1;
  lgf=malloc(sizeof(double)*(N+1));for(int k=0;k<=N;k++)lgf[k]=0.5*lgamma(k+1.0);
  rev=malloc(sizeof(int)*L);int lg=0;while((1<<lg)<L)lg++;for(int i=0;i<L;i++){int x=0;for(int b=0;b<lg;b++)if(i>>b&1)x|=1<<(lg-1-b);rev[i]=x;}
  cw=malloc(sizeof(double)*L);sw=malloc(sizeof(double)*L);for(int j=0;j<L;j++){cw[j]=cos(2*M_PI*j/L);sw[j]=sin(2*M_PI*j/L);}
  tr=aligned_alloc(64,sizeof(double)*(size_t)(N+1)*L);ti=aligned_alloc(64,sizeof(double)*(size_t)(N+1)*L);
  for(int k=0;k<=N;k++)for(int j=0;j<L;j++){int q=(int)(((long)k*j)%L);tr[(size_t)k*L+j]=cw[q];ti[(size_t)k*L+j]=sw[q];}
  gx=malloc(sizeof(double)*(L+1));gy=malloc(sizeof(double)*(L+1));hx=malloc(sizeof(double)*(L+1));hy=malloc(sizeof(double)*(L+1));
  int D=N+1;zr=malloc(sizeof(double)*(size_t)P*D);zi=malloc(sizeof(double)*(size_t)P*D);
  double *nr=malloc(sizeof(double)*(size_t)P*D),*ni=malloc(sizeof(double)*(size_t)P*D);
  for(size_t i=0;i<(size_t)P*D;i++)cgauss(&zr[i],&zi[i]);
  double *rh=malloc(sizeof(double)*P),*so=malloc(sizeof(double)*P);
  double *sig=malloc(sizeof(double)*D);for(int k=0;k<D;k++)sig[k]=1.0;   /* step in units of zeta */
  double *acc=malloc(sizeof(double)*D),*w=malloc(sizeof(double)*D);
  int *surv=malloc(sizeof(int)*P);
  int cnt=(mode>0)?m:m+1; double logP=0,var=0; double p0=0.35; double Rmax=R; int lev=0; double t=(mode>0)?Rmax:0;
  for(;;){
    for(int i=0;i<P;i++){double lo=(mode>0)?r*0.999:fmax(t,1e-3)*0.999999,hi=(mode>0)?t*1.000001:Rmax; if(mode>0&&lev==0)hi=Rmax;
      rh[i]=rho(zr+(size_t)i*D,zi+(size_t)i*D,cnt,lo,hi);}
    memcpy(so,rh,sizeof(double)*P);qsort(so,P,sizeof(double),cmpd);
    double tn; if(mode>0){tn=so[(int)(p0*P)];if(tn<r)tn=r;}else{tn=so[P-1-(int)(p0*P)];if(tn>r)tn=r;}
    int ns=0;for(int i=0;i<P;i++)if(mode>0?rh[i]<tn:rh[i]>=tn)surv[ns++]=i;
    if(ns==0){printf("extinct at t=%g\n",tn);return 1;}
    double p=(double)ns/P;logP+=log(p);var+=(1-p)/(p*P);lev++;t=tn;printf("C %.8f %.4f\n",t,logP);
    if(t==r){printf("RESULT r=%g m=%d mode=%d N=%d L=%d P=%d sweeps=%d levels=%d logP=%.3f naive_sd=%.3f\n",r,m,mode,N,L,P,sweeps,lev,logP,sqrt(var));
      /* mean conditional profile log10(|zeta_k|^2 lambda_k(r)) for information */
      fflush(stdout);return 0;}
    for(int i=0;i<P;i++){int s=(i<ns)?surv[i]:surv[(int)(U()*ns)];memcpy(nr+(size_t)i*D,zr+(size_t)s*D,sizeof(double)*D);memcpy(ni+(size_t)i*D,zi+(size_t)s*D,sizeof(double)*D);}
    {double*q=zr;zr=nr;nr=q;q=zi;zi=ni;ni=q;}
    double lt=log(t);for(int k=0;k<D;k++)w[k]=exp(k*lt-lgf[k]-0.5*t*t);
    for(int sw_=0;sw_<sweeps;sw_++){
      memset(acc,0,sizeof(double)*D);
      for(int i=0;i<P;i++){double*a=zr+(size_t)i*D,*b=zi+(size_t)i*D;
        /* scale move */
        {double S2=0;for(int k=0;k<D;k++)S2+=a[k]*a[k]+b[k]*b[k];double eta=0.3*(U()-0.5)*4/sqrt((double)D);double f=exp(eta);
         if(log(U())<-(f*f-1)*S2+2.0*D*eta)for(int k=0;k<D;k++){a[k]*=f;b[k]*=f;}}
        memset(gx,0,sizeof(double)*(L+1));memset(gy,0,sizeof(double)*(L+1));
        for(int k=0;k<D;k++){gx[k]=a[k]*w[k];gy[k]=b[k]*w[k];}
        fft(gx,gy);gx[L]=gx[0];gy[L]=gy[0];
        for(int kk=0;kk<D;kk++){int k=(int)(U()*D);
          double x,y;cgauss(&x,&y);double da=sig[k]*x,db=sig[k]*y;double na=a[k]+da,nb=b[k]+db;
          double dl=-(na*na+nb*nb)+(a[k]*a[k]+b[k]*b[k]);
          if(dl<0&&log(U())>dl){acc[k]-=1e-9;continue;}
          double ux=da*w[k],uy=db*w[k];const double*cr=tr+(size_t)k*L,*ci=ti+(size_t)k*L;
          for(int j=0;j<L;j++){hx[j]=gx[j]+ux*cr[j]-uy*ci[j];hy[j]=gy[j]+ux*ci[j]+uy*cr[j];}
          hx[L]=hx[0];hy[L]=hy[0];int wn=wind(hx,hy);
          if(mode>0?wn>=m:wn<=m){a[k]=na;b[k]=nb;double*q=gx;gx=hx;hx=q;q=gy;gy=hy;hy=q;acc[k]+=1;}
        }}
      for(int k=0;k<D;k++){double ra=acc[k]/P;if(ra>0.45)sig[k]=fmin(sig[k]*1.25,2.0);else if(ra<0.25)sig[k]*=0.8;}
    }
    if(lev%200==0){fprintf(stderr,"lev %d t=%.6f logP=%.2f\n",lev,t,logP);}
  }
}
