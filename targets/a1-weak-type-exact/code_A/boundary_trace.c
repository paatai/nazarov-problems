// Curated by Paata Ivanisvili
// Test of Theorem 9 (class d, N=2^d, probability w=1/N of the jump over w=Qm): iteration of the inequality
//   h(P) >= w*h(P+)+(1-w)*H_{t(P+)}(P-),  P=w*P+ +(1-w)*P-,  t(P)=(a+b)/2-h(P),
// from below (d=1: this is (2.4)) on a grid that is fine near a=0 and contains the points b_n=2(1-w)^n and the midpoints between them.
// Prints (ab/4-h(a,b))/(kappa a^2) for small a, to be compared with q_d(b).  Every step gives a lower bound of h, i.e. an upper bound of the printed number.
// gcc -O3 -march=native -o boundary_trace boundary_trace.c -lm ;  usage: boundary_trace d Q amin ratio amax step B outer
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int n,K; static double Q; static double z[2000],tk[2000]; static double *hh,*HH; static int stk[2000];
#define h(i,j) hh[(size_t)(i)*n+(j)]
#define H(k,i,j) HH[((size_t)(k)*n+(i))*n+(j)]
static double hull(double*v,int inc){int m=0; for(int t=0;t<n;t++){double vt=v[(size_t)t*inc]; while(m>=2){int t1=stk[m-1],t0=stk[m-2];double v0=v[(size_t)t0*inc],v1=v[(size_t)t1*inc]; if((v1-v0)*(z[t]-z[t0])<=(vt-v0)*(z[t1]-z[t0]))m--; else break;} stk[m++]=t;}
  double ch=0; for(int r=0;r+1<m;r++){int t0=stk[r],t1=stk[r+1]; if(t1-t0<2)continue; double v0=v[(size_t)t0*inc],sl=(v[(size_t)t1*inc]-v0)/(z[t1]-z[t0]); for(int t=t0+1;t<t1;t++){double y=v0+sl*(z[t]-z[t0]);double*p=&v[(size_t)t*inc]; if(y>*p){if(y-*p>ch)ch=y-*p;*p=y;}}} return ch;}
static int cmp(const void*a,const void*b){double x=*(double*)a-*(double*)b; return x<0?-1:x>0;}
static int uniq(double*x,int c,double tol){qsort(x,c,sizeof(double),cmp); int m=0; for(int i=0;i<c;i++) if(m==0||x[i]-x[m-1]>tol) x[m++]=x[i]; return m;}
static double AA(double t){return 1+t*(Q-1)/Q;}
int main(int argc,char**argv){ int d=atoi(argv[1]); double w=pow(2,-d),rho=1/(1-w); Q=atof(argv[2]); double amin=atof(argv[3]),ra=atof(argv[4]),amax=atof(argv[5]),st=atof(argv[6]),B=atof(argv[7]); int outer=atoi(argv[8]);
  double bs[64],qs[64]; int nb=0; int c=0; z[c++]=0; for(int i=0;i<=8;i++){double b=2*pow(1-w,i); if(b<0.2)break; z[c++]=b; z[c++]=b*(2-w)/2; if(i>=1&&nb<14){double q=b/16*(1+1.0/i),q1=b*(1-w)/16*(1+1.0/(i+1)); bs[nb]=b;qs[nb++]=q; bs[nb]=b*(2-w)/2; qs[nb++]=(q+q1)/2;}}
  for(double a=amin;a<=amax*1.0001;a*=ra)z[c++]=a; for(double b=st;b<=B+1e-9;b+=st)z[c++]=b; n=uniq(z,c,1e-6);
  int m=0; tk[m++]=0; for(double a=amin/2;a<=amax;a*=sqrt(ra))tk[m++]=a; for(int i=0;i<=24;i++)tk[m++]=Q*i/24.; K=uniq(tk,m,1e-9)-1; double kap=1-1/Q;
  hh=malloc(8*(size_t)n*n); HH=malloc(8*(size_t)(K+1)*n*n); double*nh=malloc(8*(size_t)n*n),*row=malloc(8*n);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){double a=fmin(z[i],z[j]),b=fmax(z[i],z[j]); h(i,j)=b<=2*Q?a*b/(4*Q):a-a*Q/b; for(int k=0;k<=K;k++){double A=AA(tk[k]);H(k,i,j)=b<=2*A?a*b/(4*A):a-a*A/b;}}
  for(int it=0;it<outer;it++){ double chj=0;
    for(int k=0;k<=K;k++){for(size_t q=0;q<(size_t)n*n;q++)if(hh[q]>HH[(size_t)k*n*n+q])HH[(size_t)k*n*n+q]=hh[q]; for(int r=0;r<60;r++){double cx=0; for(int i=0;i<n;i++){double y=hull(&H(k,i,0),1);if(y>cx)cx=y;} for(int j=0;j<n;j++){double y=hull(&H(k,0,j),n);if(y>cx)cx=y;} if(cx<1e-14)break;}}
    memcpy(nh,hh,8*(size_t)n*n);
    for(int i=1;i<n;i++)for(int jp=0;jp<n;jp++){double hp=h(i,jp),t=(z[i]+z[jp])/2-hp; if(t>Q)continue; if(t<0)t=0; int lo=0; while(lo<K&&tk[lo+1]<=t)lo++;
        // H_t is convex and nonincreasing in t: extrapolation from two larger levels is a lower bound; exact levels are used directly
        int k1=lo+1<=K?lo+1:K,k2=k1+1<=K?k1+1:K; double f=k2>k1?(tk[k1]-t)/(tk[k2]-tk[k1]):0; double*H1=&H(k1,i,0),*H2=&H(k2,i,0); if(fabs(tk[lo]-t)<1e-12){H1=H2=&H(lo,i,0);f=0;} for(int q=0;q<n;q++)row[q]=H1[q]+f*(H1[q]-H2[q]);
        double*out=nh+(size_t)i*n; int q=0; for(int j=0;j<n;j++){double zm=(z[j]-w*z[jp])*rho; if(zm<0)continue; if(zm>z[n-1]+1e-12)break; if(z[jp]>z[j]){ /* the other order: P+ above P */ } q=0; int hi=n-1; while(hi-q>1){int md=(q+hi)/2; if(z[md]<=zm+1e-12)q=md; else hi=md;} double u=(zm-z[q])/(z[q+1]-z[q]); double v=w*hp+(1-w)*(row[q]+u*(row[q+1]-row[q])); if(v>out[j])out[j]=v;} }
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){double v=fmax(nh[(size_t)i*n+j],nh[(size_t)j*n+i]),dd=v-h(i,j); if(dd>chj)chj=dd; if(dd>0){h(i,j)=v;h(j,i)=v;}}
    for(int r=0;r<6;r++){for(int i=0;i<n;i++)hull(&h(i,0),1);for(int j=0;j<n;j++)hull(&h(0,j),n);}
    if(it%10==9)fprintf(stderr,"it %d chj %.1e\n",it,chj); if(chj<1e-12){fprintf(stderr,"converged it %d\n",it);break;} }
  printf("d %d  Q %.4g  (grid: %d points, %d levels, amin %.4g, ratio %.4g, step %.4g, B %.3g)\n",d,Q,n,K+1,amin,ra,st,B);
  printf("       b  "); for(int q=0;q<nb;q++)printf("%8.4f",bs[q]); printf("\n   q_d(b) "); for(int q=0;q<nb;q++)printf("%8.5f",qs[q]); printf("\n"); double next=0;
  for(int i=1;i<n&&z[i]<=amax*1.0001;i++){ if(z[i]<next)continue; next=z[i]*1.4; printf("a=%7.5f ",z[i]); for(int q=0;q<nb;q++){int j=0; while(j<n-1&&z[j]<bs[q]-1e-6)j++; printf("%8.5f",(z[i]*z[j]/4-h(i,j))/(kap*z[i]*z[i]));} printf("\n"); }
  return 0;}
