/* Equilibrium Monte Carlo in the space of ZEROS of the truncated series P_N(w)=sum_{k<=N} zeta_k w^k/sqrt(k!),
   conditioned on  E_t = {n(t)>=m} (mode +1)  or  {n(t)<=m} (mode -1).
   Law of the zeros: |Delta(z)|^2 * S^{-(N+1)},  S = sum_k |B_k|^2,  B_k = b_k sqrt(k!/N!),  prod(w-z_j)=sum b_k w^k.
   Exact identity (scaling w -> t w):   G(t) := d log P(E_t)/d log t = 2(N+1) E[ sum k|B_k|^2/S | E_t ] - N(N+1).
   Constraint is trivial in this space (a count of |z_j|<t); no winding numbers, no lemma of the audited proof.
   usage: zmc m mode N seed burn meas burnF measF t_1 t_2 ... t_n  (warm start from node to node; burnF, measF for the last node);
   prints t, G(t), standard error (20 batch means) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <complex.h>
typedef double complex C;
static uint64_t s_[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s_[0]+s_[3],23)+s_[0],t=s_[1]<<17;s_[2]^=s_[0];s_[3]^=s_[1];s_[1]^=s_[2];s_[0]^=s_[3];s_[2]^=t;s_[3]=rotl(s_[3],45);return r;}
static inline double U(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedit(uint64_t s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;uint64_t z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s_[i]=z^(z>>31);}}
static double g_sv;static int g_has=0;
static double G01(void){if(g_has){g_has=0;return g_sv;}double e=sqrt(-2*log(U())),t=2*M_PI*U();g_sv=e*sin(t);g_has=1;return e*cos(t);}
static int N; static double *zr,*zi,*Br,*Bi,*Cr,*Ci,*Nr,*Ni,*sq,*isq,*gk; static double S;
/* C = B/(w-z) in scaled form: C_{k-1}=(B_k+z C_k)/sqrt k (top), C_k=(C_{k-1} sqrt k - B_k)/z (bottom); junction at the max of |b_k z^k| */
static void deflate(double x,double y){
  double r2=x*x+y*y,p=1,mx=-1;int K=0;
  if(r2<=N)for(int k=0;k<=N;k++){double g=(Br[k]*Br[k]+Bi[k]*Bi[k])*p;if(g>mx){mx=g;K=k;}p*=r2/(k+1);}
  else for(int k=N;k>=0;k--){double g=(Br[k]*Br[k]+Bi[k]*Bi[k])*p;if(g>mx){mx=g;K=k;}p*=k/r2;}
  Cr[N]=Ci[N]=0;
  for(int k=N;k>K;k--){double a=Br[k]+x*Cr[k]-y*Ci[k],b=Bi[k]+x*Ci[k]+y*Cr[k];Cr[k-1]=a*isq[k];Ci[k-1]=b*isq[k];}
  if(K>0){double ix=x/r2,iy=-y/r2;double a=-Br[0],b=-Bi[0];Cr[0]=a*ix-b*iy;Ci[0]=a*iy+b*ix;
    for(int k=1;k<K;k++){a=Cr[k-1]*sq[k]-Br[k];b=Ci[k-1]*sq[k]-Bi[k];Cr[k]=a*ix-b*iy;Ci[k]=a*iy+b*ix;}}
}
static double build(double x,double y){ /* N_ = C*(w-z') */
  double s=0;Nr[0]=-(x*Cr[0]-y*Ci[0]);Ni[0]=-(x*Ci[0]+y*Cr[0]);s=Nr[0]*Nr[0]+Ni[0]*Ni[0];
  for(int k=1;k<=N;k++){Nr[k]=Cr[k-1]*sq[k]-(x*Cr[k]-y*Ci[k]);Ni[k]=Ci[k-1]*sq[k]-(x*Ci[k]+y*Cr[k]);s+=Nr[k]*Nr[k]+Ni[k]*Ni[k];}
  return s;}
static void ratio(double zx,double zy,double *cx,double *cy){ /* c = B(z)/B'(z), for |z|^2>N summed from the top (no overflow) */
  double fr,fi,dr=0,di=0,r2=zx*zx+zy*zy;
  if(r2<=N){double tr=1,ti=0;fr=Br[0];fi=Bi[0];
    for(int k=1;k<=N;k++){double pr=tr,pi=ti;tr=(pr*zx-pi*zy)*isq[k];ti=(pr*zy+pi*zx)*isq[k];
      fr+=Br[k]*tr-Bi[k]*ti;fi+=Br[k]*ti+Bi[k]*tr;dr+=(Br[k]*pr-Bi[k]*pi)*sq[k];di+=(Br[k]*pi+Bi[k]*pr)*sq[k];}
    double q=dr*dr+di*di;*cx=(fr*dr+fi*di)/q;*cy=(fi*dr-fr*di)/q;}
  else{double ix=zx/r2,iy=-zy/r2,tr=1,ti=0;fr=Br[N];fi=Bi[N];dr=N*Br[N];di=N*Bi[N];
    for(int k=N;k>=1;k--){double a=(tr*ix-ti*iy)*sq[k],b=(tr*iy+ti*ix)*sq[k];tr=a;ti=b;
      double ur=Br[k-1]*tr-Bi[k-1]*ti,ui=Br[k-1]*ti+Bi[k-1]*tr;fr+=ur;fi+=ui;dr+=(k-1)*ur;di+=(k-1)*ui;}
    double q=dr*dr+di*di,a=(fr*dr+fi*di)/q,b=(fi*dr-fr*di)/q;*cx=a*zx-b*zy;*cy=a*zy+b*zx;}}
static double newton(int it){ /* zeros <- zeros of the reference polynomial B; returns the largest first correction */
  double mxc=0;for(int j=0;j<N;j++)for(int q=0;q<it;q++){double cx,cy;ratio(zr[j],zi[j],&cx,&cy);double ac=hypot(cx,cy);
    if(ac>0.5){cx*=0.5/ac;cy*=0.5/ac;}zr[j]-=cx;zi[j]-=cy;double rel=ac/fmax(1.0,hypot(zr[j],zi[j])/sqrt((double)N));if(q==0&&rel>mxc)mxc=rel;}
  return mxc;}
static double polish1(double *x,double *y){ /* one Newton step for a single zero */
  double cx,cy;ratio(*x,*y,&cx,&cy);double ac=hypot(cx,cy);if(ac<1e-3){*x-=cx;*y-=cy;}return ac/fmax(1.0,hypot(*x,*y)/sqrt((double)N));}
static void aberth(void){ /* all zeros of B from scratch */
  for(int j=0;j<N;j++){double r=sqrt(j+0.5),a=2.399963*j;zr[j]=r*cos(a);zi[j]=r*sin(a);}
  for(int it=0;it<1000;it++){double mx=0;for(int j=0;j<N;j++){double cx,cy;ratio(zr[j],zi[j],&cx,&cy);C z=zr[j]+I*zi[j],w=cx+I*cy,s=0;
      for(int i=0;i<N;i++){if(i!=j)s+=1/(z-(zr[i]+I*zi[i]));}
      C c=w/(1-w*s);double ac=cabs(c);double cap=fmax(1.0,0.5*cabs(z));if(ac>cap)c*=cap/ac;z-=c;zr[j]=creal(z);zi[j]=cimag(z);if(ac/fmax(1.0,cabs(z))>mx)mx=ac/fmax(1.0,cabs(z));}
    if(mx<1e-12)break;}}
int main(int ac,char**av){
  int m=atoi(av[1]),mode=atoi(av[2]);N=atoi(av[3]);seedit(strtoull(av[4],0,10));int burn=atoi(av[5]),meas=atoi(av[6]);int burnF=atoi(av[7]),measF=atoi(av[8]);int nt=ac-9;
  zr=malloc(8*(N+2));zi=malloc(8*(N+2));Br=malloc(8*(N+2));Bi=malloc(8*(N+2));Cr=malloc(8*(N+2));Ci=malloc(8*(N+2));Nr=malloc(8*(N+2));Ni=malloc(8*(N+2));sq=malloc(8*(N+2));isq=malloc(8*(N+2));gk=malloc(8*(N+2));
  sq[0]=0;isq[0]=0;for(int k=1;k<=N;k++){sq[k]=sqrt(k);isq[k]=1/sqrt(k);}
  double t=atof(av[9]);
  /* initial configuration from the prior, rescaled so that the constraint holds at the first node */
  for(int k=0;k<=N;k++){Br[k]=G01();Bi[k]=G01();}
  aberth();newton(2);
  {double*r=malloc(8*N);for(int j=0;j<N;j++)r[j]=hypot(zr[j],zi[j]);for(int i=1;i<N;i++){double v=r[i];int j=i-1;while(j>=0&&r[j]>v){r[j+1]=r[j];j--;}r[j+1]=v;}
   double f=1;if(mode>0&&r[m-1]>=t)f=0.999*t/r[m-1];if(mode<0&&m<N&&r[m]<t)f=1.001*t/r[m];
   if(f!=1){double p=1;for(int j=0;j<N;j++){zr[j]*=f;zi[j]*=f;}for(int k=N;k>=0;k--){Br[k]*=p;Bi[k]*=p;p*=f;}}
   free(r);}
  double tcur=t;long prop=0,accs=0,jprop=0,jacc=0;
  for(int in=0;in<nt;in++){t=atof(av[9+in]);if(in==nt-1){burn=burnF;meas=measF;}
    if(t!=tcur){double f=t/tcur,p=1;for(int j=0;j<N;j++){zr[j]*=f;zi[j]*=f;}for(int k=N;k>=0;k--){Br[k]*=p;Bi[k]*=p;p*=f;}tcur=t;}
    S=0;for(int k=0;k<=N;k++)S+=Br[k]*Br[k]+Bi[k]*Bi[k];
    {double f=1/sqrt(S/(N+1));for(int k=0;k<=N;k++){Br[k]*=f;Bi[k]*=f;}S=N+1;}
    int nin=0;for(int j=0;j<N;j++)nin+=(zr[j]*zr[j]+zi[j]*zi[j]<t*t);
    double t2=t*t,sumk=0;int nb=20;double bm[20];memset(bm,0,sizeof bm);double sn=0;double lamw=fmax(1.0,fabs(m-t2))/t; double Rm=sqrt((double)N)+1.5;double driftmax=0,pmax=0;
    for(int sw=0;sw<burn+meas;sw++){
      for(int mv=0;mv<N;mv++){int j=(int)(U()*N);double x=zr[j],y=zi[j],r2=x*x+y*y,nx,ny,lj=0;double u=U();int jump=0;
        double st=exp(log(0.02)+U()*log(60.0));
        if(u<0.35){nx=x+st*G01();ny=y+st*G01();}
        else if(u<0.6){double ph=st*G01()/sqrt(r2),c=cos(ph),s=sin(ph);nx=x*c-y*s;ny=x*s+y*c;}
        else if(u<0.85){double et=st*0.5*G01()/t;double f=exp(et);nx=x*f;ny=y*f;lj=2*et;}
        else{ /* non-local jump: independence proposal; half uniform on |z|<Rm, half in a layer at the wall */
          jump=1;jprop++;double side=(mode>0)?-1:1; /* layer inside the wall for excess, outside for deficiency */
          double h_new,h_old;
          if(U()<0.5){double R=Rm*sqrt(U()),a=2*M_PI*U();nx=R*cos(a);ny=R*sin(a);}
          else{double v=-log(U())/lamw;double R=t+side*v;if(R<=0)continue;double a=2*M_PI*U();nx=R*cos(a);ny=R*sin(a);}
          #define HH(rr) (0.5*((rr)<Rm?1/(M_PI*Rm*Rm):0)+0.5*((side*((rr)-t)>0)?lamw*exp(-lamw*side*((rr)-t))/(2*M_PI*(rr)):0))
          double rn=hypot(nx,ny),ro=sqrt(r2);h_new=HH(rn);h_old=HH(ro);if(h_old<=0)continue;lj=log(h_old/h_new);}
        double n2=nx*nx+ny*ny;int ni=nin-(r2<t2)+(n2<t2);prop++;
        if(mode>0?ni<m:ni>m)continue;
        {double c1=polish1(&x,&y);if(c1>pmax)pmax=c1;}
        double pr=1,lp=0;for(int i=0;i<N;i++)if(i!=j){double a=nx-zr[i],b=ny-zi[i],c=x-zr[i],d=y-zi[i];pr*=(a*a+b*b)/(c*c+d*d);if(pr>1e200||pr<1e-200){lp+=log(pr);pr=1;}}
        lp+=log(pr);
        deflate(x,y);double S2=build(nx,ny);
        double la=lp-(N+1)*log(S2/S)+lj;
        zr[j]=x;zi[j]=y;
        if(la>=0||log(U())<la){zr[j]=nx;zi[j]=ny;double*q;q=Br;Br=Nr;Nr=q;q=Bi;Bi=Ni;Ni=q;S=S2;nin=ni;accs++;if(jump)jacc++;}
      }
      if(sw%10==9){double c=newton(1);if(c>driftmax)driftmax=c;double f=1/sqrt(S/(N+1));for(int k=0;k<=N;k++){Br[k]*=f;Bi[k]*=f;}S=0;for(int k=0;k<=N;k++)S+=Br[k]*Br[k]+Bi[k]*Bi[k];
        nin=0;for(int j=0;j<N;j++)nin+=(zr[j]*zr[j]+zi[j]*zi[j]<t2);}
      if(sw>=burn){double a=0;for(int k=0;k<=N;k++)a+=k*(Br[k]*Br[k]+Bi[k]*Bi[k]);double g=2.0*(N+1)*a/S-(double)N*(N+1);bm[(int)((long)(sw-burn)*nb/meas)]+=g;sumk+=g;sn+=nin;}
    }
    double mean=sumk/meas,v=0;for(int b=0;b<nb;b++){double q=bm[b]/((double)meas/nb);v+=(q-mean)*(q-mean);}
    printf("Z m=%d mode=%d N=%d t=%.5f G=%.3f se=%.3f meanin=%.3f acc=%.3f jumpacc=%.4f drift=%.1e/%.1e\n",m,mode,N,t,mean,sqrt(v/(nb*(nb-1.0))),sn/meas,(double)accs/prop,(double)jacc/(jprop+1),driftmax,pmax);fflush(stdout);
  }
  return 0;
}
