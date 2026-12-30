// Curated by Paata Ivanisvili
// The calibration inequality (I) for 0 < Psi <= PSI0 (all T in (0, sqrt 3]) in the scaled variables a = Psi*al, 3 phi = Psi*ka (constructor_A5.md, Section 6).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef double D;
const D PI=acos(-1.0),K0=2/(PI*sqrt(3.0)),KAP=0.4;
static D g(D z){return z<=1?z:z-sqrt(z*z-1);}                 // z - sqrt(z^2-1)_+
static D Qf(D p,D d){return 319.0/320*(1-cos(d))-3.0/320*(cos(6*(p+d))-cos(6*p)*cos(d)+6*sin(6*p)*sin(d));}
int main(int argc,char**argv){
  D P0=atof(argv[1]),rA=atof(argv[2]);int M=atoi(argv[3]); const D ALE=20;
  D S=0;for(int j=1;j<=200000;j++){D N=j+0.5;S+=min((2*j+1)*P0*P0/2,1.0639*sqrt(N)*pow(P0,1.5))/(N*N);} S+=1.0639*pow(P0,1.5)*2/sqrt(200000.0);   // Sigma_1(Psi) <= S for Psi<=P0
  D beta0=3/(4*PI)*(1-KAP),B0=beta0-2*sqrt(3.0)*0.15*P0/3-0.0188*P0;                                      // beta+2hT - b sigma^2 >= B0  (|h|<=0.15 psi, b sigma^2<=3/16*P0*0.1)
  printf("Sigma1 %.5f B0 %.5f\n",S,B0);
  vector<D> Tb(1,0.005);while(Tb.back()<sqrt(3.0))Tb.push_back(min(Tb.back()*1.05,sqrt(3.0)*(1+1e-12)));int nT=Tb.size();vector<D> L(nT,0.0);
  D al0=1e-3;
  for(D a1=al0;a1<ALE;){D a2=min(ALE,a1*(1+rA));if(a1<1&&a2>1)a2=1; D ca=cos(P0*a2),ta=tan(P0*a2)/(P0*a2),km=2.03*a2;
    vector<D> P(M+1,0.0),F(M),f(M+1);for(int m=0;m<=M;m++)f[m]=km*pow((D)m/M,1.5);
    for(int m=0;m<M;m++){D k1=f[m],k2=f[m+1],z1=a1-k2,z2=a2-k1,u=-1e9;
      if(z2>0){D b=max(z1,0.0); if(z2<=1)u=z2; else if(b>=1){D x=P0*z2/2,t=1-x*x/6;u=g(max(1.0,b*t));} else u=1;}
      if(z1<0){D y1=max(-z2,0.0),y2=-z1;D lo=min(y1<1?y1:1e9,y2>1?g(y2):1e9);if(y1>=1)lo=g(y2);if(y2<=1)lo=y1;u=max(u,-(1-P0*P0/3)*lo+P0*P0/4*y2);}
      D e=P0*P0/4*(a2+k2)+S*(0.25*a2*ta+1.04/36*1.04*k2+0.18*max(a2,k2));
      F[m]=u+e;P[m+1]=P[m]+F[m]*(k2-k1);}
    D xm=P0*km/3,C=pow(sin(xm)/xm,2)*B0/9,wt=(1/(a1*a1)+2*P0*P0)*(a2-a1);
    for(int t=0;t<nT;t++){D T=Tb[t],c=T*K0/(6*sqrt(ca)),best=0;
      for(int m=0;m<M;m++){D k1=f[m],k2=f[m+1];
        if(t==0){D r=m==0?F[0]:max(P[m]/k1,P[m+1]/k2);if(r>0&&(m==0||c*r>C*k1))best=max(best,pow(K0*r/6,2)/ca/(4*C));}
        else if(F[m]>0||P[m]>0){D x=min(max(c*F[m]/(2*C),k1),k2);best=max(best,c*max(P[m]+F[m]*(x-k1),0.0)-C*x*x);best=max(best,c*max(P[m],0.0)-C*k1*k1);best=max(best,c*max(P[m+1],0.0)-C*k2*k2);}}
      L[t]+=wt*best;}
    a1=a2;}
  D worst=0;D e2=P0*P0+S*0.5*3; // sigma>0 : |Phi-hat| <= K0*Psi*e2*alpha
  for(int t=0;t<nT;t++){D s=t==0?1:Tb[t]*Tb[t];L[t]+=s*K0*K0/(16*B0)*1.2*al0 + s*K0*K0/(16*B0)*1.2*e2*e2*ALE + s*K0*K0/(16*B0)*2e-3;}   // al<al0, sigma>0, tail al>20
  D sinl=1-P0*P0/6;
  {D d0=atan(Tb[0]),W2=-35+258*(P0/3+d0)+0*1.0,q2=319.0/320*cos(d0)-3.0/320*W2;D r=L[0]/(3.0/16*sinl*0.5*q2*cos(d0));worst=r;printf("T->0 ratio %.4f\n",r);}
  D Ta=Tb[0],La=L[0]*Ta*Ta;
  for(int t=1;t<nT;t++){D T=Tb[t];for(int i=0;i<40;i++){D t1=Ta+(T-Ta)*i/40,t2=Ta+(T-Ta)*(i+1)/40,d1=atan(t1),d2=atan(t2);D q=Qf(0,d1)-1.21*d2*d2*P0/3;D r=(La+(L[t]-La)*(t2-Ta)/(T-Ta))/(3.0/16*sinl*q/cos(d1));if(q<=0)r=99;if(i==39&&t%12==0)printf("T %.3f ratio %.4f\n",t2,r);worst=max(worst,r);}Ta=T;La=L[t];}
  printf("PSI0 %.4f worst %.5f\n",P0,worst);
}
