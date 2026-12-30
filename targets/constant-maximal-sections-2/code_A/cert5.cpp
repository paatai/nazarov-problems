// Curated by Paata Ivanisvili
// Verification on boxes of the calibration inequality (I) for SO(3)-invariant bodies in R^5 (constructor_A5.md).
// For Psi=3 psi in [Pfrom,Pto] and T=tan(delta), 0<delta<=pi/3-psi:
//   int_0^{pi/2} omega(sin a) E(psi,T,a) cos a da  <  (3/16) sin(Psi) sec(delta) Q(psi,delta),
//   E = max_{|sigma|<=2 sin(a/3)} { T D - (beta+2hT) sigma^2 + b sigma^4 }.
// All numbers called "sup", "up" are upper bounds on the whole box, "inf", "lo" lower bounds.
// usage: cert5 Pfrom Pto dP dA rA M verbose
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef double D;
const int J0=8;                                             // terms j<=J0 of the remainder are computed, the others are estimated
const D PI=acos(-1.0), K0=2/(PI*sqrt(3.0)), KAP=0.4, S2=sqrt(2.0);
static D al(D N){return sqrt(2/(PI*N));}
static void leg(int n,D x,D*P){P[0]=1;P[1]=x;for(int l=1;l<n;l++)P[l+1]=((2*l+1)*x*P[l]-l*P[l-1])/(l+1);}
static D legP(int n,D x){D P[64];leg(max(n,1),x,P);return P[n];}
static D th[64];                                            // |theta_n|: relative deviation of the data of w_n at 0 from the main term
static D theta(int n){D N=n+0.5;return n%2==0?fabs(legP(n,0.0))/al(N)-1:fabs(n*legP(n-1,0.0))/(N*al(N))-1;}
struct Xb{D Xl,Xh,P1,P2;};                                   // X-interval, P1=acos(Xh)<=P2=acos(Xl)
static D Gv(D X,D z){return (1+X)*sin(z/2)-S2*sqrt(max(X-cos(z),0.0));}
static D qf(D z){D c=cos(z/2);return 2*c*c*sin(z/2);}
static const D ZS=2*asin(1/sqrt(3.0));
static D gsup(const Xb&x,D z1,D z2){                          // sup of G_X(z), 0<=z1<=z2<=pi
  if(z2<=x.P1)return (1+x.Xh)*sin(z2/2);
  if(z1>=x.P2)return max(Gv(x.Xh,z1),Gv(x.Xl,z1));
  return qf(min(max(ZS,max(z1,x.P1)),min(z2,x.P2)));}
static D gminat(D Xl,D Xh,D z){                               // min over X in [Xl,Xh] (X>=cos z) of the convex function X -> G_X(z)
  D m=min(Gv(Xl,z),Gv(Xh,z));D S=sin(z/2);if(S*S>0.5){D Xs=1-2*(S*S-1/(4*S*S));if(Xs>Xl&&Xs<Xh)m=min(m,2*S-2*S*S*S-1/(2*S));}return m;}
static D ginf(const Xb&x,D z1,D z2){
  if(z2<=x.P1)return (1+x.Xl)*sin(z1/2);
  if(z1>=x.P2)return gminat(x.Xl,x.Xh,z2);
  return min((1+x.Xl)*sin(z1/2),gminat(max(x.Xl,cos(z2)),x.Xh,z2));}
static D Gsup(const Xb&x,D z1,D z2){                          // sup over [z1,z2] in [-2pi,2pi] of the odd extension, G(2pi-z)=G(z)
  D r=-1e9;
  if(z2>=0){D a=max(z1,0.0),b=z2; if(a<PI)r=max(r,gsup(x,a,min(b,PI))); if(b>PI)r=max(r,gsup(x,2*PI-b,2*PI-max(a,PI)));}
  if(z1<0){D a=max(-z2,0.0),b=-z1; if(a<PI)r=max(r,-ginf(x,a,min(b,PI))); if(b>PI)r=max(r,-ginf(x,2*PI-b,2*PI-max(a,PI)));}
  return r;}
static D vbd(int j,D om,D smin){return min((2*j+1)*om,sqrt(2/(PI*smin))*(1/sqrt(max(j-0.5,0.5))+1/sqrt(j+1.5)));}  // |v_j|, om>=1-|X|
static D betaf(D p){return 3/(4*PI)*(1-KAP*cos(6*p));}
static D hf(D p){return (1-cos(3*p))/8-3/(4*PI)*(p-KAP/6*sin(6*p));}
static D Qf(D p,D d){return 319.0/320*(1-cos(d))-3.0/320*(cos(6*(p+d))-cos(6*p)*cos(d)+6*sin(6*p)*sin(d));}
int main(int argc,char**argv){
  if(argc<8){printf("usage: cert5 Pfrom Pto dP dA rA M verbose\n");return 1;}
  D Pfrom=atof(argv[1]),Pto=atof(argv[2]),dP=atof(argv[3]),dA=atof(argv[4]),rA=atof(argv[5]);int M=atoi(argv[6]),vb=atoi(argv[7]);
  for(int n=1;n<=3*J0+1;n++)th[n]=fabs(theta(n));
  const D AE=1.53,T0=0.005,RT=1.15; D worst=0;long boxes=0;
  for(D P1=Pfrom;P1<Pto-1e-12;){
    D P2=min(Pto,P1+dP*min(1.0,2*min(P1,PI-P1)));
    Xb x={cos(P2),cos(P1),P1,P2},y={-cos(P1),-cos(P2),PI-P2,PI-P1};D Xc=(x.Xh+x.Xl)/2,dX=(x.Xh-x.Xl)/2;
    D smin=min(sin(P1),sin(P2)),smax=(P1<=PI/2&&P2>=PI/2)?1.0:max(sin(P1),sin(P2));
    D p1=P1/3,p2=P2/3,pc=(p1+p2)/2,dp=(p2-p1)/2,bhi=3.0/16*smax;
    D blo=min(betaf(p1),betaf(p2)),hlo=min(min(hf(p1),hf(p2))-0.4*dp,0.0);   // beta is monotone on each side of pi/6 (max there); |h'|=|2b-beta|<=0.4
    D om1=1-((P1<=PI/2&&P2>=PI/2)?0.0:min(fabs(x.Xh),fabs(x.Xl)));
    D sg=0,sA=0;for(int j=1;j<=4000;j++){D v=vbd(j,om1,smin),N=j+0.5;if(j>J0)sg+=v/(N*N);sA+=min(v,2.0)/N;}
    D cB=2*sqrt(2/(PI*smin));sg+=cB*(2.0/3)*pow(3999.5,-1.5);sA+=cB*2/sqrt(3999.5);
    D PX[64];leg(J0+1,Xc,PX);D vc[J0+1],vm[J0+1];for(int j=1;j<=J0;j++){vc[j]=PX[j-1]-PX[j+1];vm[j]=fabs(vc[j])+(2*j+1)*dX;}
    D Tmax=tan((PI-P1)/3)*(1+1e-12);
    vector<D> Tb(1,min(T0,Tmax));while(Tb.back()<Tmax)Tb.push_back(min(Tb.back()*RT,Tmax));
    int nT=Tb.size();vector<D> L(nT,0.0);D a0=1e-4*smin;
    vector<D> f(M+1);vector<D> P[2],F[2];for(int sd=0;sd<2;sd++){P[sd].assign(M+1,0.0);F[sd].assign(M,0.0);}
    for(D a1=a0;a1<AE;){
      D a2=min(AE,a1+min(dA,rA*a1)),ac=(a1+a2)/2,da=(a2-a1)/2,s1=sin(a1),om=2+1/(s1*s1)-3*s1*s1,c1=cos(a1),c2=cos(a2),ta=tan(a2);
      D fm=asin(min(1.0,2*sin(a2/3)));for(int m=0;m<=M;m++)f[m]=fm*pow((D)m/M,1.5);
      D PA[64],wa[J0+1],tr[J0+1];leg(J0,sin(ac),PA);for(int j=1;j<=J0;j++){wa[j]=sqrt(cos(ac))*PA[j];tr[j]=(j%2)?sin((j+0.5)*ac):cos((j+0.5)*ac);}
      for(int m=0;m<M;m++){D f1=f[m],f2=f[m+1],fc=(f1+f2)/2,df=(f2-f1)/2,te=tan(min(f2,1.5707)),mx=max(a2,3*f2);
        D PE[64];leg(3*J0+1,sin(fc),PE);D sc=sqrt(cos(fc)),So=0,Se=0,err=0;   // So: odd j (even in eta), Se: even j (odd in eta)
        for(int j=1;j<=J0;j++){D N=j+0.5,N1=3*N,A=K0/N;int n1=3*j+1;D e=wa[j]*sc*PE[n1]-A*tr[j]*((j%2)?cos(N1*fc):sin(N1*fc)); if(j%2)So+=vc[j]*e;else Se+=vc[j]*e;
          D vt=th[j]+th[n1]+th[j]*th[n1],r1=(1+th[j])*te/(4*N1);
          D e0=min(2*A,A*(vt*min(1.0,N*mx)+r1+ta/(4*N))),ea=A*(N*(vt+r1)+ta/4),ee=A*(N1*(vt+(1+th[n1])*ta/(4*N))+te/4);
          err+=vm[j]*(ea*da+ee*df)+(2*j+1)*dX*e0;}
        D R=K0*sg*(ta/4+1.01*te/12+0.18*mx),zl=a1-3*f2,zh=a2-3*f1,yl=a1+3*f1,yh=min(a2+3*f2,2*PI);
        D up[2]={K0*(Gsup(x,zl,zh)+Gsup(y,yl,yh))+So-Se+err+R, K0*(Gsup(x,-yh,-yl)+Gsup(y,-zh,-zl))-So-Se+err+R};
        for(int sd=0;sd<2;sd++){D u=up[sd];u*=u>0?sqrt(cos(f1)):sqrt(max(cos(f2),0.0));F[sd][m]=u;P[sd][m+1]=P[sd][m]+u*(f2-f1);}}
      D wt=om*(a2-a1);
      for(int t=0;t<nT;t++){D T=Tb[t],B=blo+2*T*hlo,c=T/2*sqrt(c1),best=0;if(B<=bhi){printf("B<=b\n");return 1;}
        for(int m=0;m<M;m++){D f1=f[m],f2=f[m+1],sn=sin(f2),C=sn*sn/(f2*f2)*(B-bhi*sn*sn)*c2;
          for(int sd=0;sd<2;sd++){D Fm=F[sd][m],Pm=P[sd][m],Pn=P[sd][m+1];
            if(t==0){D r=m==0?Fm:max(Pm/f1,Pn/f2);if(r>0&&(m==0||c*r>C*f1))best=max(best,r*r*c1/(16*C));}   // E/T^2 for all T<=T0
            else if(Fm>0||Pm>0){D X=min(max(c*Fm/(2*C),f1),f2);best=max(best,c*max(Pm+Fm*(X-f1),0.0)-C*X*X);best=max(best,c*max(Pm,0.0)-C*f1*f1);best=max(best,c*max(Pn,0.0)-C*f2*f2);}}}
        L[t]+=wt*best;}
      a1=a2;boxes++;}
    D wb=0,r0=0;
    for(int t=0;t<nT;t++){D T=Tb[t],B=blo+2*T*hlo,sT=t==0?1.0:T*T;
      L[t]+=sT*1.01*pow(4.95*K0,2)*a0/(16*(B-bhi)*0.99)+sT*pow(K0*sA,2)/(16*(B-bhi)*4/(PI*PI))*4.01/3*pow(PI/2-AE,3);} // a<a0 and a>AE
    {D d0=atan(Tb[0]),W2=-35*cos(6*pc)+258*(dp+d0),q2=319.0/320*cos(d0)-3.0/320*W2;r0=L[0]/(3.0/16*smin*0.5*q2*cos(d0));wb=q2>0?r0:99;}
    D Ta=Tb[0],La=L[0]*Ta*Ta,wT=0;
    for(int t=1;t<nT;t++){D T=Tb[t];const int ns=40;for(int i=0;i<ns;i++){D t1=Ta+(T-Ta)*i/ns,t2=Ta+(T-Ta)*(i+1)/ns,d1=atan(t1),d2=atan(t2);
        D ch=La+(L[t]-La)*(t2-Ta)/(T-Ta),q=Qf(pc,d1)-1.21*d2*d2*dp-1.5*0;            // sec(d) Q is increasing in d (checked below)
        if(Qf(pc,d2)/cos(d2)<Qf(pc,d1)/cos(d1)){printf("not increasing\n");return 1;}
        D r=ch/(3.0/16*smin*q/cos(d1));if(q<=0)r=99;if(r>wb){wb=r;wT=t2;}}
      Ta=T;La=L[t];}
    if(vb)printf("Psi [%.4f,%.4f] nT %d  ratio T->0 %.4f  max %.4f at T=%.3f\n",P1,P2,nT,r0,wb,wT),fflush(stdout);
    worst=max(worst,wb);P1=P2;}
  printf("Pfrom %.4f Pto %.4f worst ratio %.5f boxes(psi,a) %ld\n",Pfrom,Pto,worst,boxes);
}
