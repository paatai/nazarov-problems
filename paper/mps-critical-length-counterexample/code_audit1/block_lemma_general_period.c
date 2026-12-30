/* Curated by Paata Ivanisvili
   paper audit 1: block lemma with period P = L+g-b (g>=1), E cut at g*pi/2:
   claims int|u|^2 <= 4 g^2 n, int|v| <= 9[(b+1/n)log(L+g)+(nb)^-3], pointwise |E''| <= (|sin pi y|+pi b/2)/(2 tau) on [1/(2P),1/2].
   Composite Gauss rule in y with refinement at the integers. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static const double X[8]={-0.9602898564975363,-0.7966664774136267,-0.5255324099163290,-0.1834346424956498,0.1834346424956498,0.5255324099163290,0.7966664774136267,0.9602898564975363};
static const double Wg[8]={0.1012285362903763,0.2223810344533745,0.3137066458778873,0.3626837833783620,0.3626837833783620,0.3137066458778873,0.2223810344533745,0.1012285362903763};
int main(){double w1=0,w2=0,w3=-1e9;double a1[4],a2[4];
 int Ls[]={2,4,6,8,16,32,64,256,1024,4096,16384},ns[]={1,2,3,5,10,30,100},gs[]={1,2,3,4,6,10};double bs[]={.5,.3,.1,.05,.02,.005};
 #pragma omp parallel for collapse(4) schedule(dynamic)
 for(int ig=0;ig<6;ig++)for(int iL=0;iL<11;iL++)for(int in=0;in<7;in++)for(int ib=0;ib<6;ib++){
  double L=Ls[iL],n=ns[in],b=bs[ib];int g=gs[ig];double P=L+g-b;double U=0,V=0,bad=-1e9;
  double br[80];int nb=0;for(int s=0;s<=30;s++){double d=0.5*pow(0.02/n/0.5,s/30.);br[nb++]=d;} /* 0.5 .. 0.02/n */
  long mmax=(long)(P/2+b/2)+1;
  for(long m=0;m<=mmax;m++)for(int side=-1;side<=1;side+=2)for(int s=0;s<=30;s++){
    double d1=(s<30)?br[s+1]:0,d2=br[s];double lo=side>0?m+d1:m-d2,hi=side>0?m+d2:m-d1;
    if(lo<b/2)lo=b/2;if(hi>P/2+b/2)hi=P/2+b/2;if(hi<=lo)continue;
    int sub=1+(int)((hi-lo)*2*(n<20?n:20)/4);double h=(hi-lo)/sub;
    for(int q=0;q<sub;q++)for(int r=0;r<8;r++){double y=lo+h*(q+(X[r]+1)/2),w=h/2*Wg[r]/P,tau=(y-b/2)/P;
      double z=y-m,sy=sin(M_PI*z),dn=fabs(sy)<1e-13?n:sin(M_PI*n*z)/sy;double D=dn*dn*dn*dn/(n*n*n);
      double lt=L*tau;double E=tau*L<1e-10?L:fabs(sin(M_PI*(lt-2*floor(lt/2))))/sin(M_PI*tau);
      double cut=g*M_PI/2,E2=E>cut?E-cut:0,E1=E-E2;U+=2*w*D*D*E1*E1;V+=2*w*D*E2;
      if(tau>=1/(2*P)){double x=E2-(fabs(sy)+M_PI*b/2)/(2*tau);if(x>bad)bad=x;}}
  }
  double r1=U/(4*g*g*n),r2=V/(9*((b+1/n)*log(L+g)+pow(n*b,-3)));
  _Pragma("omp critical")
  {if(r1>w1){w1=r1;a1[0]=L;a1[1]=n;a1[2]=b;a1[3]=g;}if(r2>w2){w2=r2;a2[0]=L;a2[1]=n;a2[2]=b;a2[3]=g;}if(bad>w3)w3=bad;}
 }
 printf("largest quotients: u %.4f at L=%g n=%g b=%g g=%g ; v %.4f at L=%g n=%g b=%g g=%g ; max of |E''|-bound: %.2e\n",w1,a1[0],a1[1],a1[2],a1[3],w2,a2[0],a2[1],a2[2],a2[3],w3);
 return 0;}
