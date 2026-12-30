// Curated by Paata Ivanisvili
// particles on a circle of length T: dt_i = (1/M) sum_j k_T(t_i-t_j); prints drift c, spread, gaps
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int cmp(const void*a,const void*b){double x=*(double*)a-*(double*)b;return x>0?1:x<0?-1:0;}
int main(int c,char**a){int ng,M=atoi(a[1]);long steps=atol(a[2]);double T,c0;if(scanf("%d %lf %lf",&ng,&T,&c0)!=3)return 1;double*r=malloc(8*(ng+1));for(int i=0;i<ng;i++)if(scanf("%lf",r+i)!=1)return 1;r[ng]=r[ng-1];
 double*t=malloc(8*M),*F=malloc(8*M);srand(1);for(int i=0;i<M;i++)t[i]=(i+0.6*sin(6.2831853*i/M)*M/12.+0.2*(rand()/(double)RAND_MAX-.5))*T/M;
 double h=T/(ng-1),dt=0.12*(T/M)*(T/M)*M/(c0*3.3),lim=0.25*T/M,tot=0;double pi=M_PI;
 for(long it=0;it<=steps;it++){for(int i=0;i<M;i++)F[i]=0;for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(i!=j){double z=t[i]-t[j];z-=T*floor(z/T+.5);double x=(z+T/2)/h;int k=(int)x;double v=r[k]+(x-k)*(r[k+1]-r[k]);F[i]+=v+c0*pi/T/tan(pi*z/T);}
  double m=0;for(int i=0;i<M;i++){F[i]/=M;m+=F[i];}m/=M;if(it==steps)break;for(int i=0;i<M;i++){double s=dt*(F[i]-m);if(s>lim)s=lim;if(s<-lim)s=-lim;t[i]+=s;t[i]-=T*floor(t[i]/T);}tot+=dt;if(it%20==0)qsort(t,M,8,cmp);}
 qsort(t,M,8,cmp);for(int i=0;i<M;i++)F[i]=0;for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(i!=j){double z=t[i]-t[j];z-=T*floor(z/T+.5);double x=(z+T/2)/h;int k=(int)x;F[i]+=r[k]+(x-k)*(r[k+1]-r[k])+c0*pi/T/tan(pi*z/T);}
 double m=0,s=0;for(int i=0;i<M;i++){F[i]/=M;m+=F[i];}m/=M;for(int i=0;i<M;i++)s+=(F[i]-m)*(F[i]-m);printf("drift %.6f sd %.6f time %.1f gaps/T:",m,sqrt(s/M),tot);int ngp=0;for(int i=0;i<M;i++){double g=(i<M-1?t[i+1]:t[0]+T)-t[i];if(g>6*T/M){printf(" %.3f@%.3f",g/T,t[i]/T);ngp++;}}printf(" (n=%d)\n",ngp);
 if(c>3){FILE*f=fopen(a[3],"w");for(int i=0;i<M;i++)fprintf(f,"%.8f %.8f\n",t[i],F[i]);fclose(f);}}
