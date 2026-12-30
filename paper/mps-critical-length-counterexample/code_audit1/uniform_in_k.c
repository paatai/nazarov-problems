/* Curated by Paata Ivanisvili
   paper audit 1: period P = L+r-b, L = 2^k, b = alpha/k, n = ceil(k/alpha^2). Prints int|v|/alpha (must stay bounded in k),
   int|u|^2/(4 r^2 n) (<= 1) and int|h|, for r = 1 (the paper), 2, 3, 5; and for comparison a fixed b = 1/2. */
#include <stdio.h>
#include <math.h>
static const double X[8]={-0.9602898564975363,-0.7966664774136267,-0.5255324099163290,-0.1834346424956498,0.1834346424956498,0.5255324099163290,0.7966664774136267,0.9602898564975363};
static const double Wg[8]={0.1012285362903763,0.2223810344533745,0.3137066458778873,0.3626837833783620,0.3626837833783620,0.3137066458778873,0.2223810344533745,0.1012285362903763};
static void run(double L,double n,double b,int g,double*U_,double*V_,double*H_){double P=L+g-b,U=0,V=0,H=0;double br[80];int nb=0;
  for(int s=0;s<=40;s++)br[nb++]=0.5*pow(0.02/n/0.5,s/40.);long mmax=(long)(P/2+b/2)+1;
  #pragma omp parallel for reduction(+:U,V,H) schedule(static)
  for(long m=0;m<=mmax;m++)for(int side=-1;side<=1;side+=2)for(int s=0;s<=40;s++){
    double d1=(s<40)?br[s+1]:0,d2=br[s];double lo=side>0?m+d1:m-d2,hi=side>0?m+d2:m-d1;
    if(lo<b/2)lo=b/2;if(hi>P/2+b/2)hi=P/2+b/2;if(hi<=lo)continue;int sub=1+(int)((hi-lo)*(n<60?n:60)/2);double h=(hi-lo)/sub;
    for(int q=0;q<sub;q++)for(int r=0;r<8;r++){double y=lo+h*(q+(X[r]+1)/2),w=h/2*Wg[r]/P,tau=(y-b/2)/P,z=y-m,sy=sin(M_PI*z);
      double dn=fabs(sy)<1e-13?n:sin(M_PI*n*z)/sy,D=dn*dn*dn*dn/(n*n*n),lt=L*tau;
      double E=tau*L<1e-10?L:fabs(sin(M_PI*(lt-2*floor(lt/2))))/sin(M_PI*tau),cut=g*M_PI/2,E2=E>cut?E-cut:0,E1=E-E2;
      U+=2*w*D*D*E1*E1;V+=2*w*D*E2;H+=2*w*D*E;}}
  *U_=U;*V_=V;*H_=H;}
int main(){double U,V,H;int gs[]={1,2,3,5};double as[]={.5,.25};
 for(int ia=0;ia<2;ia++)for(int ig=0;ig<4;ig++){double al=as[ia];printf("alpha=%.2f r=%d: ",al,gs[ig]);
  for(int k=4;k<=16;k+=2){double n=ceil(k/(al*al)-1e-9);run(pow(2,k),n,al/k,gs[ig],&U,&V,&H);printf(" k=%d %.4f/%.3f/%.3f",k,V/al,U/(4.*gs[ig]*gs[ig]*n),H);}printf("\n");}
 for(int ig=0;ig<4;ig++){printf("fixed b=1/2, n=16, r=%d: int|v| ",gs[ig]);for(int k=4;k<=16;k+=2){run(pow(2,k),16,.5,gs[ig],&U,&V,&H);printf(" k=%d %.3f",k,V);}printf("\n");}
 return 0;}
