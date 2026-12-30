/* Curated by Paata Ivanisvili
   Stable test of (M1) for p=4 (e=4/3, r=2), D=2, V=(1,q), chain S_j={j,..,N-1}.
   With Pi = orthogonal projection onto sqrt(t)*span(1,q), t=sigma F^(e-2), l=diag Pi, F^e=l/sigma,
   the matrix of P_Q in L^2(sigma) is Pi_{yz}^2/sqrt(l_y l_z) (directional); scalar version sqrt(l_y l_z)/2. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 64
static double rnd(void){return rand()/(RAND_MAX+1.0);} static double gs(void){return sqrt(-2*log(rnd()+1e-18))*cos(6.283185307179586*rnd());}
static double M[NM][NM][NM];
static int build(int N,const double*ls,const double*q,int sc){
  for(int j=0;j<N;j++){int n=N-j; double a[NM],b[NM],l[NM],lt[NM];
    for(int i=0;i<n;i++)l[i]=1.0*(n>1?2.0/n:1);
    for(int it=0;it<80;it++){ /* t = sigma^(2/e) l^((e-2)/e) = sigma^1.5 l^-0.5 */
      double mx=-1e300; for(int i=0;i<n;i++){lt[i]=1.5*ls[j+i]-0.5*log(l[i]+1e-280); if(lt[i]>mx)mx=lt[i];}
      double s=0,c=0; for(int i=0;i<n;i++){a[i]=exp(0.5*(lt[i]-mx)); s+=a[i]*a[i];} s=sqrt(s); for(int i=0;i<n;i++)a[i]/=s;
      for(int i=0;i<n;i++)c+=a[i]*a[i]*q[j+i]; double sb=0; for(int i=0;i<n;i++){b[i]=a[i]*(q[j+i]-c); sb+=b[i]*b[i];}
      double d=0; for(int i=0;i<n;i++)d+=a[i]*b[i]; sb=0; for(int i=0;i<n;i++){b[i]-=d*a[i]; sb+=b[i]*b[i];}
      sb=sqrt(sb); if(!(sb>1e-200)){for(int i=0;i<n;i++)b[i]=0;} else for(int i=0;i<n;i++)b[i]/=sb;
      double ch=0; for(int i=0;i<n;i++){double nl=a[i]*a[i]+b[i]*b[i]; ch+=fabs(nl-l[i]); l[i]=nl;} if(ch<1e-10)break; }
    for(int y=0;y<n;y++)for(int z=0;z<n;z++){double p=a[y]*a[z]+b[y]*b[z],g=sqrt(l[y]*l[z])+1e-290; double v=sc?g/2:p*p/g; if(!isfinite(v))return 0; M[j][j+y][j+z]=v;} }
  return 1;}
static double nrm(int N,double*u,int K){double best=0,v[NM],w[NM]; int J[NM];
  for(int k=0;k<K;k++){for(int y=0;y<N;y++){double m=-1;for(int j=0;j<=y;j++){double s=0;for(int z=j;z<N;z++)s+=M[j][y][z]*u[z]; if(s>m){m=s;J[y]=j;}} v[y]=m;}
    double b=0,c=0; for(int y=0;y<N;y++)b+=v[y]*v[y]; b=sqrt(b); if(b>best)best=b;
    for(int z=0;z<N;z++){w[z]=0;for(int y=0;y<N;y++)if(z>=J[y])w[z]+=M[J[y]][y][z]*v[y]; c+=w[z]*w[z];} c=sqrt(c); for(int z=0;z<N;z++)u[z]=w[z]/c;}
  return best;}
int main(int ac,char**av){int seed=atoi(av[1]),steps=atoi(av[2]); int Ns[]={4,8,12,16,24};
  for(int sc=0;sc<2;sc++)for(int in=0;in<5;in++){int N=Ns[in]; double top=0; srand(seed+17*in);
    for(int r=0;r<4;r++){double ls[NM],q[NM],l2[NM],q2[NM],u[NM],uu[NM]; for(int i=0;i<N;i++){ls[i]=4*gs();q[i]=gs()*exp(3*gs());u[i]=1/sqrt(N);}
      double b=build(N,ls,q,sc)?nrm(N,u,20):0;
      for(int t=0;t<steps;t++){memcpy(l2,ls,sizeof ls);memcpy(q2,q,sizeof q);memcpy(uu,u,sizeof u); int i=rand()%N; double h=(t<steps/2)?1:0.2;
        if(rnd()<.5)l2[i]+=2*h*gs(); else if(rnd()<.7)q2[i]*=exp(2*h*gs())*(rnd()<.2?-1:1); else {double c=q[i]*(rnd()<.5?1:rnd()); for(int k=0;k<N;k++)q2[k]-=c;}
        if(!build(N,l2,q2,sc))continue; double c=nrm(N,uu,6); if(c>b){b=c;memcpy(ls,l2,sizeof ls);memcpy(q,q2,sizeof q);memcpy(u,uu,sizeof u);}}
      if(b>top)top=b;}
    printf("%s N=%2d  norm >= %.3f\n",sc?"scalar     ":"directional",N,top); fflush(stdout);}
  return 0;}
