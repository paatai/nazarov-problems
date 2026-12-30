/* Curated by Paata Ivanisvili
   paper audit 1: the whole construction of Section 3, with the more general period P_k = L_k + g - b_k (g = 1 is the paper).
   f = sum_k sigma_k n_k^{-1} e(R_k t) h_k(t); h_k evaluated by D_n(y)E(tau) (checked against direct sums in block_lemma.py / exact_lists.py).
   Integral over I by the midpoint rule; W = sum |a_j|/j with exact ranks; for g >= 2 the g-1 inserted frequencies of
   coefficient 0 in every gap between runs are counted in the ranks. usage: whole_construction p q K g samples_per_period nsigns seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
int main(int c,char**v){
  int p=atoi(v[1]),q=atoi(v[2]),K=atoi(v[3]),g=atoi(v[4]);double spp=atof(v[5]);int S=atoi(v[6]);srand48(atoi(v[7]));
  double al=(double)p/q;int n[64];double L[64],b[64],P[64],R[65];R[1]=0;double M=0;
  for(int k=1;k<=K;k++){L[k]=pow(2,k);b[k]=al/k;n[k]=(int)ceil(k*(double)q*q/((double)p*p)-1e-9);P[k]=L[k]+g-b[k];
    R[k+1]=R[k]+(4.*n[k]-4)*P[k]+L[k];M+=1./n[k];}
  /* W with exact ranks */
  long rank=0;double W=0;
  for(int k=1;k<=K;k++){int m=4*n[k]-3;double*x=calloc(m+4*n[k],8),*y=calloc(m+4*n[k],8);
    double*a=calloc(m,8);for(int i=0;i<n[k];i++)for(int j=0;j<n[k];j++)x[i+j]+=1;
    for(int i=0;i<2*n[k]-1;i++)for(int j=0;j<2*n[k]-1;j++)a[i+j]+=x[i]*x[j];
    double n3=pow(n[k],3);
    for(int i=0;i<m;i++){for(long l=0;l<(long)L[k];l++){rank++;W+=a[i]/n3/n[k]/rank;} if(i<m-1)rank+=g-1;}
    free(x);free(y);free(a);}
  long T=(long)(spp*R[K+1]);if(T<200000)T=200000;
  double*sg=malloc(S*(K+1)*8);for(int s=0;s<S;s++)for(int k=1;k<=K;k++)sg[s*(K+1)+k]=drand48()<.5?-1:1;
  double*Iv=calloc(S,8);double iu2=0,iv=0;double vk[64]={0};
  #pragma omp parallel
  {double*J=calloc(S,8);double ju=0,jv=0;double vv[64]={0};
   #pragma omp for schedule(static)
   for(long r=0;r<T;r++){double tau=(r+.5)/T,t=tau-.5;double complex z[64];double su2=0;
     for(int k=1;k<=K;k++){double y=P[k]*tau+b[k]/2;double yy=y-floor(y+.5);double sy=sin(M_PI*yy),dn;
       if(fabs(sy)<1e-12)dn=n[k];else{dn=sin(M_PI*n[k]*yy)/sy;}
       double dd=dn*dn;dd=dd*dd/pow(n[k],3); /* modulus of D_n; phase e(2(n-1)y) */
       
       double ph1=2.*(n[k]-1)*yy; ph1-=floor(ph1);
       double lt=L[k]*tau;double e0=sin(M_PI*(lt-2*floor(lt/2)))/sin(M_PI*tau);double ph2=(L[k]-1)*tau/2;ph2-=floor(ph2);
       double ph3=R[k]*t;ph3-=floor(ph3);double tot=2*M_PI*(ph1+ph2+ph3);
       double Eabs=fabs(e0),cut=M_PI/2*g,E2=Eabs>cut?Eabs-cut:0,E1=Eabs-E2;
       su2+=dd*dd*E1*E1/((double)n[k]*n[k]);vv[k]+=dd*E2;
       z[k]=dd*e0/n[k]*(cos(tot)+_Complex_I*sin(tot));}
     ju+=su2;
     for(int s=0;s<S;s++){double re=0,im=0;double*w=sg+s*(K+1);for(int k=1;k<=K;k++){re+=w[k]*creal(z[k]);im+=w[k]*cimag(z[k]);}J[s]+=sqrt(re*re+im*im);}
   }
   #pragma omp critical
   {for(int s=0;s<S;s++)Iv[s]+=J[s];iu2+=ju;for(int k=1;k<=K;k++)vk[k]+=vv[k];}
   free(J);}
  double mn=1e99,av=0;for(int s=0;s<S;s++){Iv[s]/=T;if(Iv[s]<mn)mn=Iv[s];av+=Iv[s]/S;}
  for(int k=1;k<=K;k++){vk[k]/=T;iv+=vk[k]/n[k];}
  double boundf=2*g*sqrt(M)+16*al*M;
  printf("alpha=%d/%d K=%2d g=%d N=%ld M=%.4f W=%.4f W/M=%.3f mean-sq part %.4f (<=4g^2M=%.4f) sum int|v|/n %.5f (<=16aM=%.4f) int|f| min %.4f mean %.4f (bound %.3f) quotient min %.4f mean %.4f\n",
   p,q,K,g,rank,M,W,W/M,iu2/T,4*g*g*M,iv,16*al*M,mn,av,boundf,mn/W,av/W);
  return 0;}
