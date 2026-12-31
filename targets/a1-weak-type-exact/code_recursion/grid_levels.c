// Curated by Paata Ivanisvili
// Iteration of (2.4) from below (d=1) as in code_A/grid_dyadic.c, on a grid that is uniform on [0,B1] and geometric up to B; writes z, t-levels, h, H_t to a file.
// usage: grid_levels Q n1 B1 B ratio K outer out.bin
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int n,K; static double Q; static double z[4000],tk[1000]; static double *hh,*HH; static int stk[4000];
#define h(i,j) hh[(size_t)(i)*n+(j)]
#define H(k,i,j) HH[((size_t)(k)*n+(i))*n+(j)]
static double hull(double*v,int inc){int m=0; for(int t=0;t<n;t++){double vt=v[(size_t)t*inc]; while(m>=2){int t1=stk[m-1],t0=stk[m-2];double v0=v[(size_t)t0*inc],v1=v[(size_t)t1*inc]; if((v1-v0)*(z[t]-z[t0])<=(vt-v0)*(z[t1]-z[t0]))m--; else break;} stk[m++]=t;}
  double ch=0; if(m<n)for(int r=0;r+1<m;r++){int t0=stk[r],t1=stk[r+1]; if(t1-t0<2)continue; double v0=v[(size_t)t0*inc],sl=(v[(size_t)t1*inc]-v0)/(z[t1]-z[t0]); for(int t=t0+1;t<t1;t++){double y=v0+sl*(z[t]-z[t0]);double*p=&v[(size_t)t*inc]; if(y>*p){if(y-*p>ch)ch=y-*p;*p=y;}}} return ch;}
int main(int c,char**v){Q=atof(v[1]);int n1=atoi(v[2]);double B1=atof(v[3]),B=atof(v[4]),ra=atof(v[5]);K=atoi(v[6]);int outer=atoi(v[7]);double kap=1-1/Q;
  n=0;for(int i=0;i<=n1;i++)z[n++]=B1*i/n1; double st=B1/n1; while(z[n-1]<B){z[n]=z[n-1]+st;st*=ra;n++;}
  for(int k=0;k<=K;k++)tk[k]=Q*(double)k/K; // levels t
  hh=malloc(8*(size_t)n*n);HH=malloc(8*(size_t)(K+1)*n*n);double*nh=malloc(8*(size_t)n*n),*row=malloc(8*n);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){double a=fmin(z[i],z[j]),b=fmax(z[i],z[j]);h(i,j)=b<=2*Q?a*b/(4*Q):a-a*Q/b;for(int k=0;k<=K;k++){double A=1+tk[k]*kap;H(k,i,j)=b<=2*A?a*b/(4*A):a-a*A/b;}}
  for(int it=0;it<outer;it++){double chj=0;
    for(int k=0;k<=K;k++){for(size_t q=0;q<(size_t)n*n;q++)if(hh[q]>HH[(size_t)k*n*n+q])HH[(size_t)k*n*n+q]=hh[q];for(int r=0;r<80;r++){double cx=0;for(int i=0;i<n;i++){double y=hull(&H(k,i,0),1);if(y>cx)cx=y;}for(int j=0;j<n;j++){double y=hull(&H(k,0,j),n);if(y>cx)cx=y;}if(cx<1e-13)break;}}
    memcpy(nh,hh,8*(size_t)n*n);
    for(int i=1;i<n;i++)for(int jp=0;jp<n;jp++){double hp=h(i,jp),t=(z[i]+z[jp])/2-hp;if(t>Q)continue;if(t<0)t=0;int lo=(int)(t/Q*K);if(lo>K-1)lo=K-1;int k1=lo+1,k2=lo+2<=K?lo+2:K;double f=k2>k1?(tk[k1]-t)/(tk[k2]-tk[k1]):0;double*H1=&H(k1,i,0),*H2=&H(k2,i,0);for(int q=0;q<n;q++)row[q]=H1[q]+f*(H1[q]-H2[q]);
      double*o=nh+(size_t)i*n;int q=0;for(int j=0;j<n;j++){double zm=2*z[j]-z[jp];if(zm<0)continue;if(zm>z[n-1])break;while(q<n-2&&z[q+1]<zm)q++;double w=(zm-z[q])/(z[q+1]-z[q]),x=.5*(hp+row[q]+w*(row[q+1]-row[q]));if(x>o[j])o[j]=x;}}
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){double x=fmax(nh[(size_t)i*n+j],nh[(size_t)j*n+i]),d=x-h(i,j);if(d>chj)chj=d;if(d>0){h(i,j)=x;h(j,i)=x;}}
    for(int r=0;r<4;r++){for(int i=0;i<n;i++)hull(&h(i,0),1);for(int j=0;j<n;j++)hull(&h(0,j),n);}
    if(it%10==9)fprintf(stderr,"it %d chj %.1e\n",it,chj);if(chj<1e-11){fprintf(stderr,"conv %d\n",it);break;}}
  FILE*f=fopen(v[8],"wb");int hd[2]={n,K};fwrite(hd,4,2,f);fwrite(&Q,8,1,f);fwrite(z,8,n,f);fwrite(tk,8,K+1,f);fwrite(hh,8,(size_t)n*n,f);fwrite(HH,8,(size_t)(K+1)*n*n,f);fclose(f);
  int l=0;for(int i=1;i<n;i++)if(Q-z[i]+h(i,i)>1e-10)l=i;printf("Q %g n %d K %d last positive diagonal point %.5f\n",Q,n,K,z[l]);return 0;}
