// Curated by Paata Ivanisvili
// Test of thm10_check.cpp: on random boxes the lower bounds for M are <= and the upper bound U is >= the values at random points of the box (fine quadrature at points).
#define main main2
#include "thm10_check.cpp"
#undef main
#include <random>
int main(int ac,char**av){ d=atoi(av[1]);n=d-1;THMAX=1.;GA=tgamma(d/2.)/(sqrt(PI)*tgamma((d+1)/2.));TH=GA/(d-2);E1=(n/(double)d)*sqrt(2.)*tgamma(d/2.)/tgamma((d-1)/2.);E2=((d-2)/(double)d)*sqrt(2.)*tgamma((d-1)/2.)/tgamma((d-2)/2.);
 for(int i=0;i<N;i++){CR[i]=(i==N-1)?0:cos((i+1)*PI2/N);CL[i]=cos(i*PI2/N);SL[i]=sin(i*PI2/N);SR[i]=sin((i+1)*PI2/N);} for(int k=0;k<=NT;k++)TK[k]=4.*k/NT; for(int k=0;k<NT;k++){WK[k]=Phi(TK[k+1])-Phi(TK[k]);MK[k]=phi(TK[k])-phi(TK[k+1]);TM[k]=.5*(TK[k]+TK[k+1]);} nTh=(int)(THMAX/dT)+2; for(int l=0;l<NL;l++)HT[l].assign(nK,vector<double>(nTh,-1.));
 mt19937_64 g(5); uniform_real_distribution<double> R(0,1); double w[8]; for(double&x:w)x=9; const int Z=4000;
 for(int it=0;it<400;it++){ double s=pow(10,-3+2.3*R(g)); auto iv=[&](double lo,double hi,double&a,double&b){double L=(hi-lo)*s*R(g);a=lo+(hi-lo-L)*R(g);b=a+L;}; Box b; iv(0,1,b.ta,b.tb); iv(max(.5,c0(b.ta)),1,b.ca,b.cb); iv(0,1,b.ya,b.yb); iv(0,1,b.ha,b.hb); iv(0,.35,b.ma,b.mb); double bv=.4+.5*R(g); int l=g()%NL; int kk=g()%6; double k=KS[kk],thb=b.tb*b.yb;
  double c=b.ca+(b.cb-b.ca)*R(g),t=b.ta+(b.tb-b.ta)*R(g),y=b.ya+(b.yb-b.ya)*R(g),h=b.ha+(b.hb-b.ha)*R(g),mu=b.ma+(b.mb-b.ma)*R(g),th=t*y,m=h*t*sqrt(1-y*y); double R2=1-th+k*th*(y-t)-k*k*m*m,V=th-k*th*(y-t)-k*k*th*th;
  double J=0,D=0,C=0; for(int i=0;i<Z;i++){double p=(i+.5)*PI2/Z,co=cos(p),si=sin(p); J+=max(t*co,k*th*co+sqrt(max(0.,R2*si*si-V*co*co))); D+=max(max(c*co,sqrt(max(0.,(th>0?m*m/th:0)*si*si-th*co*co))),.5*((c+y)*co+((t>0?m/t:0)-sqrt(1-t*t)/n)*si)); double mm=max(c*co,sqrt(max(0.,SIG[l]*(1-th)*si*si-th*co*co))),a=bv*co,kq=E2*mu; C+=mm>a?mm+sqrt(2/PI)*kq-(mm-a)*erf(kq/(sqrt(2.)*(mm-a))):a+sqrt(2/PI)*kq;} J*=.5*PI2/Z;D*=.5*PI2/Z;C*=.5*PI2/Z;
  // A_T at the point: sup over thresholds, direct 2D quadrature
  double e1=E1*mu; const int X=400,Y=1200; vector<double> pa(X+1,0.),pb(X+1,0.); for(int i=0;i<X;i++){double x=(i+.5)*5./X,a=0; for(int j=0;j<Y;j++){double q=(j+.5)*6./Y;a+=2*phi(q)*6./Y*max(sqrt(max(0.,(1-th)*q*q-th*x*x)),c*x);} pa[i+1]=pa[i]+a*phi(x)*5./X; pb[i+1]=pb[i]+max(c*x,bv*x+e1)*phi(x)*5./X;} double AT=0;for(int i=0;i<=X;i++)AT=max(AT,pa[i]+pb[X]-pb[i]);AT*=sqrt(PI/2);
  double H=0,HK=0,L=min(R2,(1+k*t)*SIG[l]*(1-th)); L=max(L,R2/2); for(int i=0;i<600;i++){double p=(i+.5)*PI2/600,co=cos(p),si=sin(p),q1=0,q2=0;for(int j=0;j<300;j++){double q=(j+.5)*PI2/300,cc=cos(q)*cos(q);q1+=max(c*co,sqrt(max(0.,(1-th)*(SIG[l]*cc+(1-SIG[l])*(1-cc))*si*si-th*co*co)));q2+=max(t*co,k*th*co+sqrt(max(0.,(L*cc+(R2-L)*(1-cc))*si*si-V*co*co)));} H+=si*q1/300*PI2/600;HK+=si*q2/300*PI2/600;}
  Box pt{c,c,t,t,y,y,h,h,mu,mu}; w[0]=min(w[0],J-Jlow(b,k)); w[1]=min(w[1],D-Dlow(b)); w[2]=min(w[2],AT-ATlow(b.ca,thb,E1*b.ma,bv)); w[3]=min(w[3],C-C1low(b.ca,thb,E2*b.ma,bv,SIG[l])); w[4]=min(w[4],H-Hlow(b.ca,thb,l)); if(R2>.05&&thb<.9)w[5]=min(w[5],HK-Hk(b,k,l)); w[6]=min(w[6],Uup(b)-Uup(pt)); }
 const char*nm[7]={"J_kappa","D","A_T","C_1","H","H_kappa","U(box)-U(point)"}; printf("d=%d, 400 random boxes, smallest differences (all should be >= 0):\n",d); for(int i=0;i<7;i++)printf("   %-16s %.2e\n",nm[i],w[i]); }
