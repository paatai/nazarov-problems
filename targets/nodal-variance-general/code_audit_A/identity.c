/* Curated by Paata Ivanisvili
   Test of the variance identity used in Theorems 1 and 2:
     Cov(N(X),N(X^{t0})) = int_0^{t0} dt  iint K(p-q) E[ j_p(X) j_q(X^t) |det H_X(p)||det H_{X^t}(q)| | U_X(p)=0, U_{X^t}(q)=0 ] dens(0) dp dq
   on T^2 = R^2/2piZ^2 for f = D^{-1/2} sum_{k in Lambda} (random trigonometric polynomial, Lambda = {|k|^2 <= R2}).
   N = number of components of the zero set; the topology is read off the signs on a triangulated grid.
   j_p = N(f + eps bump at p) - N(f - eps bump at p): the signs in a small disc around p are set to + or -.
   usage: identity R2 t0 M nA nB seed c  (nA samples for the direct side, nB for the formula; samples whose weight without
   the jumps is w0 < c are kept with probability w0/c and then get the weight c: this changes no mean value) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s0,s1;
static uint64_t nxt(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
static double U(void){return ((nxt()>>11)+0.5)/9007199254740992.0;}
static double G(void){static int h=0;static double g;if(h){h=0;return g;}double u=sqrt(-2*log(U())),v=2*M_PI*U();h=1;g=u*sin(v);return u*cos(v);}
#define MAXK 64
static int nk,kx[MAXK],ky[MAXK],D,M,Kmax;      /* half set of nonzero k */
static double *ct,*st;                          /* tables */
/* coefficient vector: c[0] for k=0, c[1+2i], c[2+2i] for cos, sin of k_i; all basis functions scaled so that Var f = 1 */
static double nrm0,nrm1;
static void signs(const double*c,double px,double py,signed char*S){
  /* sign of f(p + grid) */
  static double Are[2*32+1][4096],Aim[2*32+1][4096];
  int K=Kmax;
  for(int a=0;a<=K;a++)for(int j=0;j<M;j++){Are[a][j]=0;Aim[a][j]=0;}
  for(int i=0;i<nk;i++){
    double ph=kx[i]*px+ky[i]*py,cp=cos(ph),sp=sin(ph);
    double re=nrm1*(c[1+2*i]*cp+c[2+2*i]*sp), im=nrm1*(-c[1+2*i]*sp+c[2+2*i]*cp);
    /* contribution re*cos(k.y)+im*sin(k.y) = Re((re - i im) e^{i k.y}) ; kx>=0 */
    for(int j=0;j<M;j++){int t=((ky[i]*j)%M+M)%M;double C=ct[t],Sn=st[t];
      Are[kx[i]][j]+=re*C+im*Sn; Aim[kx[i]][j]+=re*Sn-im*C;}
  }
  for(int j=0;j<M;j++)Are[0][j]+=nrm0*c[0];
  for(int j=0;j<M;j++)for(int i=0;i<M;i++){double v=Are[0][j];
    for(int a=1;a<=K;a++){int t=(a*i)%M;v+=Are[a][j]*ct[t]-Aim[a][j]*st[t];}
    S[j*M+i]=v>0?1:-1;}
}
/* number of closed curves separating + and - on the triangulated torus (diagonal (i,j)-(i+1,j+1)) */
static int count(const signed char*S){
  static unsigned char*vis=NULL;static int vm=0;
  if(vm<3*M*M){free(vis);vis=malloc(3*M*M);vm=3*M*M;}
  memset(vis,0,3*M*M);
  int n=0;
#define ID(i,j) ((((j)+M)%M)*M+(((i)+M)%M))
  /* edges: type0 (i,j)-(i+1,j); type1 (i,j)-(i,j+1); type2 (i,j)-(i+1,j+1). triangles: lower (i,j),(i+1,j),(i+1,j+1); upper (i,j),(i,j+1),(i+1,j+1) */
  for(int j=0;j<M;j++)for(int i=0;i<M;i++)for(int ty=0;ty<3;ty++){
    int a=ID(i,j),b=ty==0?ID(i+1,j):ty==1?ID(i,j+1):ID(i+1,j+1);
    if(S[a]==S[b]||vis[3*a+ty])continue;
    n++;
    int ci=i,cj=j,ct_=ty,tri=0; /* go through triangles; tri = which side to enter next */
    int first=1;
    while(1){
      int id=ID(ci,cj);
      if(!first&&vis[3*id+ct_])break;
      vis[3*id+ct_]=1;first=0;
      /* triangles that contain the edge: type0 (i,j): lower(i,j), upper(i,j-1). type1 (i,j): upper(i,j), lower(i-1,j). type2: lower(i,j), upper(i,j) */
      int ti,tj,tu;
      if(ct_==0){if(tri==0){ti=ci;tj=cj;tu=0;}else{ti=ci;tj=cj-1;tu=1;}}
      else if(ct_==1){if(tri==0){ti=ci;tj=cj;tu=1;}else{ti=ci-1;tj=cj;tu=0;}}
      else {ti=ci;tj=cj;tu=tri==0?0:1;}
      /* the other crossing edge of this triangle */
      int e[3][3];
      if(tu==0){int q[3][3]={{ti,tj,0},{ti+1,tj,1},{ti,tj,2}};memcpy(e,q,sizeof e);}
      else {int q[3][3]={{ti,tj,1},{ti,tj+1,0},{ti,tj,2}};memcpy(e,q,sizeof e);}
      int fi=-1;
      for(int r=0;r<3;r++){int ei=(e[r][0]+M)%M,ej=(e[r][1]+M)%M,et=e[r][2];
        if(ei==(ci+M)%M&&ej==(cj+M)%M&&et==ct_)continue;
        int A=ID(ei,ej),B=et==0?ID(ei+1,ej):et==1?ID(ei,ej+1):ID(ei+1,ej+1);
        if(S[A]!=S[B]){fi=r;break;}}
      int ni=(e[fi][0]+M)%M,nj=(e[fi][1]+M)%M,nt=e[fi][2];
      /* choose the other triangle of the new edge */
      int thistri;
      if(nt==0)thistri=(tu==0)?0:1; else if(nt==1)thistri=(tu==1)?0:1; else thistri=(tu==0)?0:1;
      tri=1-thistri;ci=ni;cj=nj;ct_=nt;
    }
  }
  return n;
}
static int jump(const double*c,double px,double py,double rad){
  static signed char*S=NULL,*Q;static int m=0;if(m<M*M){S=malloc(M*M);Q=malloc(M*M);m=M*M;}
  signs(c,px,py,S);
  int R=(int)rad;int np,nm;
  memcpy(Q,S,M*M);for(int j=-R;j<=R;j++)for(int i=-R;i<=R;i++)if(i*i+j*j<=rad*rad)Q[ID(i,j)]=1;
  np=count(Q);
  for(int j=-R;j<=R;j++)for(int i=-R;i<=R;i++)if(i*i+j*j<=rad*rad)Q[ID(i,j)]=-1;
  nm=count(Q);
  return np-nm;
}
static void jet(const double*c,double px,double py,double*u,double*H){ /* f,fx,fy ; Hxx,Hxy,Hyy */
  u[0]=nrm0*c[0];u[1]=u[2]=0;H[0]=H[1]=H[2]=0;
  for(int i=0;i<nk;i++){double ph=kx[i]*px+ky[i]*py,C=nrm1*cos(ph),S=nrm1*sin(ph);
    double v=c[1+2*i]*C+c[2+2*i]*S,d=-c[1+2*i]*S+c[2+2*i]*C;
    u[0]+=v;u[1]+=kx[i]*d;u[2]+=ky[i]*d;H[0]-=kx[i]*kx[i]*v;H[1]-=kx[i]*ky[i]*v;H[2]-=ky[i]*ky[i]*v;}
}
static void rows(double px,double py,double*R){ /* 3 x D matrix of the jet map */
  for(int d=0;d<3*D;d++)R[d]=0;
  R[0]=nrm0;
  for(int i=0;i<nk;i++){double ph=kx[i]*px+ky[i]*py,C=nrm1*cos(ph),S=nrm1*sin(ph);
    R[1+2*i]=C;R[2+2*i]=S;R[D+1+2*i]=-kx[i]*S;R[D+2+2*i]=kx[i]*C;R[2*D+1+2*i]=-ky[i]*S;R[2*D+2+2*i]=ky[i]*C;}
}
static double invert(double*A,int n){ /* in place inverse, returns determinant (Gauss-Jordan) */
  double B[36],det=1;for(int i=0;i<n*n;i++)B[i]=0;for(int i=0;i<n;i++)B[i*n+i]=1;
  for(int c=0;c<n;c++){int p=c;for(int r=c;r<n;r++)if(fabs(A[r*n+c])>fabs(A[p*n+c]))p=r;
    if(p!=c){for(int k=0;k<n;k++){double t=A[c*n+k];A[c*n+k]=A[p*n+k];A[p*n+k]=t;t=B[c*n+k];B[c*n+k]=B[p*n+k];B[p*n+k]=t;}det=-det;}
    double d=A[c*n+c];det*=d;for(int k=0;k<n;k++){A[c*n+k]/=d;B[c*n+k]/=d;}
    for(int r=0;r<n;r++)if(r!=c){double m=A[r*n+c];for(int k=0;k<n;k++){A[r*n+k]-=m*A[c*n+k];B[r*n+k]-=m*B[c*n+k];}}}
  memcpy(A,B,n*n*sizeof(double));return det;
}
int main(int ac,char**av){
  int R2=atoi(av[1]);double t0=atof(av[2]);M=atoi(av[3]);long nA=atol(av[4]),nB=atol(av[5]);s0=atol(av[6])*2654435761u+12345;s1=s0^0x9E3779B97F4A7C15ull;for(int i=0;i<20;i++)nxt();
  nk=0;Kmax=0;for(int a=0;a*a<=R2;a++)for(int b=-R2;b<=R2;b++)if(a*a+b*b<=R2&&(a>0||b>0)){kx[nk]=a;ky[nk]=b;nk++;if(a>Kmax)Kmax=a;}
  D=1+2*nk;nrm0=1/sqrt(D);nrm1=sqrt(2.0/D);
  ct=malloc(M*sizeof(double));st=malloc(M*sizeof(double));for(int i=0;i<M;i++){ct[i]=cos(2*M_PI*i/M);st[i]=sin(2*M_PI*i/M);}
  signed char*S=malloc(M*M);
  double c1[2*MAXK+1],c2[2*MAXK+1];
  double m1=0,m2=0,m12=0,m11=0,m1212=0;double sum[8]={0};
  for(long n=0;n<nA;n++){for(int d=0;d<D;d++){c1[d]=G();c2[d]=t0*c1[d]+sqrt(1-t0*t0)*G();}
    signs(c1,0,0,S);int a=count(S);signs(c2,0,0,S);int b=count(S);
    m1+=a;m2+=b;m11+=0.5*((double)a*a+(double)b*b);m12+=(double)a*b;sum[0]+=((double)a*b)*((double)a*b);}
  double mu=0.5*(m1+m2)/nA,cov=m12/nA-mu*mu,var=m11/nA-mu*mu;
  /* error of the covariance by a plain estimate */
  double se=sqrt((var*var+cov*cov)/nA)*1.3;
  printf("D=%d K=%d t0=%.3f grid=%d: E N=%.4f Var N=%.4f  direct Cov(N(X),N(X^t0))=%.4f +- %.4f (n=%ld)\n",D,Kmax,t0,M,mu,var,cov,se,nA);fflush(stdout);
  double w1=0,w2=0,wa=0,cc=atof(av[7]);long nj=0;double rad=M*0.17/(2*M_PI);
  double Ra[3*(2*MAXK+1)],Rb[3*(2*MAXK+1)];
  for(long n=0;n<nB;n++){
    double t=t0*U(),qx=2*M_PI*U(),qy=2*M_PI*U(),st_=sqrt(1-t*t);
    rows(0,0,Ra);rows(qx,qy,Rb);
    double Sg[36];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){double aa=0,ab=0,bb=0;for(int d=0;d<D;d++){aa+=Ra[i*D+d]*Ra[j*D+d];ab+=Ra[i*D+d]*Rb[j*D+d];bb+=Rb[i*D+d]*Rb[j*D+d];}
      Sg[i*6+j]=aa;Sg[(i+3)*6+j+3]=bb;Sg[i*6+j+3]=t*ab;Sg[(j+3)*6+i]=t*ab;}
    double det=invert(Sg,6);
    double Kq=0;for(int d=0;d<D;d++)Kq+=Ra[d]*Rb[d];
    for(int d=0;d<D;d++){c1[d]=G();c2[d]=t*c1[d]+st_*G();}
    double V[6]={0};for(int i=0;i<3;i++)for(int d=0;d<D;d++){V[i]+=Ra[i*D+d]*c1[d];V[i+3]+=Rb[i*D+d]*c2[d];}
    double z[6]={0};for(int i=0;i<6;i++)for(int j=0;j<6;j++)z[i]+=Sg[i*6+j]*V[j];
    for(int d=0;d<D;d++){double a=0,b=0;for(int i=0;i<3;i++){a+=Ra[i*D+d]*z[i]+t*Rb[i*D+d]*z[i+3];b+=t*Ra[i*D+d]*z[i]+Rb[i*D+d]*z[i+3];}c1[d]-=a;c2[d]-=b;}
    double u[3],H[3],h[3];jet(c1,0,0,u,H);jet(c2,qx,qy,u,h);
    double d1=fabs(H[0]*H[2]-H[1]*H[1]),d2=fabs(h[0]*h[2]-h[1]*h[1]);
    double w0=t0*pow(2*M_PI,4)*Kq*d1*d2/(pow(2*M_PI,3)*sqrt(det)),aw=fabs(w0);
    wa+=aw;
    if(aw<cc){if(U()*cc>aw)continue;w0=w0>0?cc:-cc;}
    nj++;
    int j1=jump(c1,0,0,rad),j2=jump(c2,qx,qy,rad);
    double w=w0*j1*j2;w1+=w;w2+=w*w;
  }
  printf("   formula: %.4f +- %.4f (n=%ld, jumps computed: %ld);  bound with |K| and |j|<=1: %.3f\n",w1/nB,sqrt((w2/nB-(w1/nB)*(w1/nB))/nB),nB,nj,wa/nB);
  return 0;
}
