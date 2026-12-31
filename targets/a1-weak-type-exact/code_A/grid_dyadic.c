// Curated by Paata Ivanisvili
// Reduced two-dimensional problem on a nonuniform grid (clustered at 2Q).  Unknown h(a,b)=g-Q+(a+b)/2, levels t (p=1-t/Q clustered at p=0).
// H_t = least biconcave function >= h, >= b-A(t) on the ray a=b>=2;  2h(P) >= h(P+)+H_{t(P+)}(P-), t(P)=(a+b)/2-h(P), A(t)=1+t(Q-1)/Q.
// All operations use linear interpolation of concave functions along coordinate lines and convexity in t: the result is a lower bound of h (up to rounding).
// gcc -O3 -march=native -o grid_dyadic grid_dyadic.c -lm
// usage: grid_dyadic Q n rmin B K outer ratio [zero-estimate] ; prints the zero of g(b,b), i.e. C(Q) for d=1 (from below, up to extrapolation)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int n,K; static double Q,B; static double *z,*tk; static double *hh,*HH; static int*stk;
#define h(i,j) hh[(size_t)(i)*n+(j)]
#define H(k,i,j) HH[((size_t)(k)*n+(i))*n+(j)]
static double hull(double*v,int inc){int m=0; for(int t=0;t<n;t++){double vt=v[(size_t)t*inc]; while(m>=2){int t1=stk[m-1],t0=stk[m-2];double v0=v[(size_t)t0*inc],v1=v[(size_t)t1*inc]; if((v1-v0)*(z[t]-z[t0])<=(vt-v0)*(z[t1]-z[t0]))m--; else break;} stk[m++]=t;}
  double ch=0; if(m<n)for(int r=0;r+1<m;r++){int t0=stk[r],t1=stk[r+1]; if(t1-t0<2)continue; double v0=v[(size_t)t0*inc],sl=(v[(size_t)t1*inc]-v0)/(z[t1]-z[t0]); for(int t=t0+1;t<t1;t++){double y=v0+sl*(z[t]-z[t0]);double*p=&v[(size_t)t*inc]; if(y>*p){if(y-*p>ch)ch=y-*p;*p=y;}}} return ch;}
static int cmp(const void*a,const void*b){double x=*(double*)a-*(double*)b; return x<0?-1:x>0;}
static double AA(double t){return 1+t*(Q-1)/Q;}
int main(int argc,char**argv){ Q=atof(argv[1]); int nu=atoi(argv[2]); double rmin=atof(argv[3]); B=atof(argv[4]); K=atoi(argv[5]); int outer=atoi(argv[6]); double ratio=argc>7?atof(argv[7]):1.35;
  z=malloc(sizeof(double)*20000); int c=0; for(int i=0;i<=nu;i++)z[c++]=B*i/nu; double cc=2*Q; z[c++]=cc; z[c++]=2; for(double r=rmin;r<B/nu*3;r*=ratio){ if(cc-r>0)z[c++]=cc-r; if(cc+r<B)z[c++]=cc+r; } 
  { // extra points around expected zero
    double de=Q-1, L=log(1/de)/log(2); if(L<0)L=0; double sh=de*de*(L+1)*(L+1)/8; for(int q=1;q<=8;q++)z[c++]=cc+sh*q/4; }
  if(argc>8){double ze=atof(argv[8]); for(double r=rmin*4;r<B/nu*3;r*=ratio){z[c++]=ze-r;if(ze+r<B)z[c++]=ze+r;} z[c++]=ze;}
  qsort(z,c,sizeof(double),cmp); n=0; for(int i=0;i<c;i++) if(n==0||z[i]-z[n-1]>rmin*0.2)z[n++]=z[i];
  double*lp=malloc(sizeof(double)*(K+1)); tk=malloc(sizeof(double)*(K+1)); // p levels
  int Kg=K/2; double pmin=rmin; for(int k=0;k<=Kg;k++) lp[k]= k==0?0:pmin*pow(0.1/pmin,(double)(k-1)/(Kg-1)); for(int k=Kg+1;k<=K;k++)lp[k]=0.1+0.9*(k-Kg)/(K-Kg); for(int k=0;k<=K;k++)tk[K-k]=Q*(1-lp[k]);
  hh=malloc(8*(size_t)n*n); HH=malloc(8*(size_t)(K+1)*n*n); stk=malloc(4*(n+2)); double*nh=malloc(8*(size_t)n*n); double*row=malloc(8*n);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){double a=fmin(z[i],z[j]),b=fmax(z[i],z[j]); h(i,j)=b<=2*Q?a*b/(4*Q):a-a*Q/b; for(int k=0;k<=K;k++){double A=AA(tk[k]);H(k,i,j)=b<=2*A?a*b/(4*A):a-a*A/b;}}
  double zero=0; for(int it=0;it<outer;it++){ double chH=0,chj=0;
    for(int k=0;k<=K;k++){for(size_t q=0;q<(size_t)n*n;q++)if(hh[q]>HH[(size_t)k*n*n+q])HH[(size_t)k*n*n+q]=hh[q]; double cx=0; for(int r=0;r<40;r++){cx=0; for(int i=0;i<n;i++){double y=hull(&H(k,i,0),1);if(y>cx)cx=y;} for(int j=0;j<n;j++){double y=hull(&H(k,0,j),n);if(y>cx)cx=y;} if(cx<1e-14)break;} if(cx>chH)chH=cx;}
    memcpy(nh,hh,8*(size_t)n*n);
    for(int i=1;i<n;i++)for(int jp=0;jp<n;jp++){double hp=h(i,jp),t=(z[i]+z[jp])/2-hp; if(t>Q)continue; if(t<0)t=0; int lo=0,hi=K; while(hi-lo>1){int md=(lo+hi)/2; if(tk[md]<=t)lo=md; else hi=md;} int k1=lo+1,k2=lo+2<=K?lo+2:K; double f=k2>k1?(tk[k1]-t)/(tk[k2]-tk[k1]):0; double*H1=&H(k1,i,0),*H2=&H(k2,i,0); for(int q=0;q<n;q++)row[q]=H1[q]+f*(H1[q]-H2[q]);
        double*out=nh+(size_t)i*n; 
        // P on grid, P- interpolated
        int q=0; for(int j=0;j<n;j++){double zm=2*z[j]-z[jp]; if(zm<0)continue; if(zm>z[n-1])break; while(q<n-2&&z[q+1]<zm)q++; double w=(zm-z[q])/(z[q+1]-z[q]); double v=0.5*(hp+row[q]+w*(row[q+1]-row[q])); if(v>out[j])out[j]=v;} }
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){double v=fmax(nh[(size_t)i*n+j],nh[(size_t)j*n+i]),d=v-h(i,j); if(d>chj)chj=d; if(d>0){h(i,j)=v;h(j,i)=v;}}
    for(int r=0;r<3;r++){for(int i=0;i<n;i++)hull(&h(i,0),1);for(int j=0;j<n;j++)hull(&h(0,j),n);}
    zero=0; int ii=0; for(int i=1;i<n;i++){double g=Q-z[i]+h(i,i); if(g>1e-13*1)ii=i;} { double g1=Q-z[ii]+h(ii,ii),g0=Q-z[ii-1]+h(ii-1,ii-1); double s1=sqrt(g1>0?g1:0),s0=sqrt(g0>0?g0:0); zero=z[ii]+ (s0>s1? s1*(z[ii]-z[ii-1])/(s0-s1):0);} 
    if(it%10==9||it==outer-1)fprintf(stderr,"it %d chH %.1e chj %.1e last positive %.8f zero~ %.8f\n",it,chH,chj,z[ii],zero); if(chj<1e-13)break; }
  double de=Q-1,L=log(1/de)/log(2); printf("Q %.6g n %d levels %d rmin %.1e: C(Q) ~ %.6f  C(Q)-2Q ~ %.4e ; sqrt(8(C-2Q))/(Q-1) = %.4f ; log2(1/(Q-1)) = %.4f\n",Q,n,K,rmin,zero,zero-2*Q,sqrt(8*(zero-2*Q))/de,L);fflush(stdout);
  return 0;}
