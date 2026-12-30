// Curated by Paata Ivanisvili
// entropic pairing D_p(rho,eps)=E_nu gradF_rho(y).E_G[ gradlogF_eps(x) F_eps(x)^{p-1} ], x=y+eps G ; normalised by rho*eps
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long S=88172645463325252ULL; static inline double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
static double G(){double u=U()+1e-300,v=U();return sqrt(-2*log(u))*cos(6.283185307179586*v);}
int main(int c,char**a){ // stdin: d N s ; then N*d floats
  int d,N; double s; if(scanf("%d %d %lf",&d,&N,&s)!=3)return 1; float*Y=malloc(sizeof(float)*N*d); for(long i=0;i<(long)N*d;i++) if(scanf("%f",Y+i)!=1)return 1;
  double base=atof(a[1]),per=atof(a[2]); int M=atoi(a[3]),J=4; double lrs[]={-3,-2,-1.2,-0.7,-0.35,0,0.35,0.7,1.2,2,3}; int nl=11;
  double (*D)[4]=calloc(nl,sizeof(*D)),(*D2)[4]=calloc(nl,sizeof(*D2)); float *w=malloc(4*N),*q=malloc(4*N);
  double ps[4]={1,2,0.5,1.5}; long cnt=0;
  for(int j=0;j<J;j++){ double eps=base*pow(per,(double)j/J-0.5);
   for(int m=0;m<M;m++){ int i=(int)(U()*N); float y[16],x[16]; for(int k=0;k<d;k++){y[k]=Y[(long)i*d+k];x[k]=y[k]+eps*G();}
    float mn=1e30; for(int n=0;n<N;n++){float t=0;for(int k=0;k<d;k++){float e=x[k]-Y[(long)n*d+k];t+=e*e;} q[n]=t; if(t<mn)mn=t;}
    double Z=0,b[16]={0}; float c1=1/(2*eps*eps); for(int n=0;n<N;n++){w[n]=expf(-(q[n]-mn)*c1);} for(int n=0;n<N;n++)Z+=w[n]; for(int k=0;k<d;k++){float t=0;double T=0;for(int n=0;n<N;n++){t+=w[n]*(Y[(long)n*d+k]-x[k]); if((n&1023)==1023){T+=t;t=0;}}T+=t;b[k]=T/Z/eps;}
    double F=Z*exp(-mn*c1)*pow(eps,-s)/N;
    for(int n=0;n<N;n++){float t=0;for(int k=0;k<d;k++){float e=y[k]-Y[(long)n*d+k];t+=e*e;} q[n]=t;}
    for(int l=0;l<nl;l++){ double r=eps*exp(lrs[l]); float c2=1/(2*r*r); double g[16]={0}; for(int n=0;n<N;n++)w[n]=expf(-q[n]*c2);
      for(int k=0;k<d;k++){double T=0;float t=0;for(int n=0;n<N;n++){t+=w[n]*(Y[(long)n*d+k]-y[k]); if((n&1023)==1023){T+=t;t=0;}}T+=t;g[k]=T/N*pow(r,-s-1);}
      double z=0;for(int k=0;k<d;k++)z+=g[k]*b[k]; for(int p=0;p<4;p++){double v=z*pow(F,ps[p]-1);D[l][p]+=v;D2[l][p]+=v*v;} }
    cnt++; } }
  for(int l=0;l<nl;l++){printf("%5.2f ",lrs[l]);for(int p=0;p<4;p++){double m=D[l][p]/cnt;printf(" p=%.1f: %8.4f(%.4f)",ps[p],m,sqrt((D2[l][p]/cnt-m*m)/cnt));}printf("\n");}
}
