// Curated by Paata Ivanisvili
// unweighted traces: A1=E tr(Mh_rho(x) C_eps(x)), A2=E tr(Mh_rho(y) C_eps(x)), Q=E tr Mh_rho(y)^2, TC=E tr C, TC2=E tr C^2, Ty=E tr Mh_rho(y)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static unsigned long long S=88172645463325252ULL; static inline double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
static double G(){double u=U()+1e-300,v=U();return sqrt(-2*log(u))*cos(6.283185307179586*v);}
static int d,N; static float*Y,*w,*q;
static void mom(const float*x,double r,int cen,double*M,double*lF){ // second moment matrix /r^2 about x (or mean)
  float mn=1e30; for(int n=0;n<N;n++){float t=0;for(int k=0;k<d;k++){float e=x[k]-Y[(long)n*d+k];t+=e*e;}q[n]=t;if(t<mn)mn=t;}
  float c=1/(2*r*r);double Z=0,b[16]={0};for(int n=0;n<N;n++){w[n]=expf(-(q[n]-mn)*c);}for(int n=0;n<N;n++)Z+=w[n];
  for(int i=0;i<d*d;i++)M[i]=0; for(int n=0;n<N;n++) if(w[n]>1e-9f){for(int k=0;k<d;k++){double e=(Y[(long)n*d+k]-x[k])/r;b[k]+=w[n]*e;for(int l=0;l<=k;l++)M[k*d+l]+=w[n]*e*(Y[(long)n*d+l]-x[l])/r;}}
  for(int k=0;k<d;k++)b[k]/=Z; for(int k=0;k<d;k++)for(int l=0;l<=k;l++){double v=M[k*d+l]/Z-(cen?b[k]*b[l]:0);M[k*d+l]=M[l*d+k]=v;} *lF=log(Z/N)-mn*c;}
static double tr2(double*A,double*B){double t=0;for(int i=0;i<d*d;i++)t+=A[i]*B[i];return t;}
int main(int c,char**a){double s;if(scanf("%d %d %lf",&d,&N,&s)!=3)return 1;Y=malloc(4L*N*d);w=malloc(4*N);q=malloc(4*N);for(long i=0;i<(long)N*d;i++)if(scanf("%f",Y+i)!=1)return 1;
 double base=atof(a[1]),per=atof(a[2]);int M=atoi(a[3]),J=4;double lr[]={-2,-1,-0.5,0,0.5,1,2};int nl=7;double T[7][4]={{0}},T2[7][4]={{0}},TC=0,TC2=0;long cnt=0;
 for(int j=0;j<J;j++){double eps=base*pow(per,(double)j/J-0.5);for(int m=0;m<M;m++){int i=(int)(U()*N);float y[16],x[16];for(int k=0;k<d;k++){y[k]=Y[(long)i*d+k];x[k]=y[k]+eps*G();}
  double C[256],Mx[256],My[256],lF;mom(x,eps,1,C,&lF);double t=0;for(int k=0;k<d;k++)t+=C[k*d+k];TC+=t;TC2+=tr2(C,C);
  for(int l=0;l<nl;l++){double r=eps*exp(lr[l]),f;mom(x,r,0,Mx,&f);mom(y,r,0,My,&f);double ty=0;for(int k=0;k<d;k++)ty+=My[k*d+k];double v[4]={tr2(Mx,C),tr2(My,C),tr2(My,My),ty};for(int p=0;p<4;p++){T[l][p]+=v[p];T2[l][p]+=v[p]*v[p];}}cnt++;}}
 printf("s=%.3f trC=%.3f trC2=%.3f\n",s,TC/cnt,TC2/cnt);for(int l=0;l<nl;l++){printf("%5.1f",lr[l]);const char*nm[]={"A1","A2","Q","trMy"};for(int p=0;p<4;p++){double m=T[l][p]/cnt;printf("  %s=%.3f(%.3f)",nm[p],m,sqrt((T2[l][p]/cnt-m*m)/cnt));}printf("\n");}}
