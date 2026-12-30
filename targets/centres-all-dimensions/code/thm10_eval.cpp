// Curated by Paata Ivanisvili
// Theorem 10 (b and o relative to the mean width, d=7; n=6). Verification of (10.7) for 0<=t<=T2.
// Variables c, t, y, h, mu.  theta=t*y, m=h*t*sqrt(1-y^2).
//   rho <= U := min( zeta+mu/(d-2), zeta/(1-gamma_d/(d-2)), (d/(d-2))*sqrt(min(q1,q2)) ),  zeta=(nc-t)/(d-2),  q1=1-mu^2-(2/(d+1))(1-mu+(nc-t)t/d),
//      q2=1-((d-2)/d)mu^2-(2/(d+1))(1+(nc-t)t/d-Cs mu)-(1+B^2+2Bt)/d^2, B=(d-2)zeta/d, Cs=sqrt(1+K0^2)+1/(4d), K0=(1+1/d)l-(1+Bt)/l, l^2=1+B^2+2Bt
//   bv := sqrt(((d-2)U/d)^2-mu^2/d^2)
//   M >= Jk + max(AT, D); and for a level s of the largest eigenvalue sigma of T'/(1-theta):
//   sigma>=s: M >= Jk + max(AT,C1(s));   sigma<=s: M >= max(Jk,H(t),Hk) + max(AT,H(c)) with the eigenvalues (s,1-s)
// AT = sup_{t0} sqrt(pi/2) { int_0^{t0} phi(x) E_g max( sqrt((1-theta)g^2-theta x^2)_+, c x ) dx + int_{t0}^inf phi(x) max(c x, bv x+e1) dx },  e1=((d-1)/d) mu E|G'| (G' in R^{d-1})
// C1 = 1/2 int_0^{pi/2} L(m(p), bv cos p, e2) dp, m(p)=max(c cos p, sqrt(s(1-theta) sin^2 p-theta cos^2 p)_+), e2=((d-2)/d) mu E|G''| (G'' in R^{d-2}),
//      L(m,a,K)=m+sqrt(2/pi)K-(m-a)erf(K/(sqrt2 (m-a))) (m>a), a+sqrt(2/pi)K (m<=a)
// H(K) = E-type integral for the eigenvalues (s,1-s):  int_0^{pi/2} sin p dp (2/pi) int_0^{pi/2} dq max(K cos p, sqrt((1-theta)w(q)^2 sin^2 p-theta cos^2 p)_+), w^2=s cos^2 q+(1-s) sin^2 q
// Branch and bound; lower Riemann sums; double precision, every inequality with the margin 1e-7.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;
const double MARG=1e-7,PI=M_PI,PI2=M_PI/2; const int N=720,NT=100; double CR[N],CL[N],SL[N],SR[N]; double TK[NT+1],WK[NT],MK[NT],TM[NT];
int d,n; double GA,TH,E1,E2,TCASE; const int NL=8; double SIG[NL]={.82,.85,.87,.89,.905,.92,.94,.965};   // levels for the largest eigenvalue of T'/(1-theta)
const double KS[6]={0,.2,.4,.6,.8,1.};
static double sq(double x){return x*x;} static double Phi(double x){return .5*erfc(-x/sqrt(2.));} static double phi(double x){return exp(-x*x/2)/sqrt(2*PI);}
struct Box{double ca,cb,ta,tb,ya,yb,ha,hb,ma,mb;};
double Jlow(const Box&b,double k){ double tha=b.ta*b.ya,thb=b.tb*b.yb,df=b.ya-b.tb; double lb=df>=0?tha*df:thb*df; double mm=sq(b.hb*b.tb)*(1-sq(b.ya)); double R2=1-thb+k*lb-k*k*mm,V=max(0.,thb-k*lb-k*k*tha*tha),S=0; if(R2<0)R2=0;
  for(int i=0;i<N;i++){double Z=R2*SL[i]*SL[i]-V*CL[i]*CL[i]; S+=max(b.ta*CR[i],k*tha*CR[i]+(Z>0?sqrt(Z):0));} return .5*S*PI2/N;}
double Dlow(const Box&b){ double thb=b.tb*b.yb,q=sqrt(max(0.,1-sq(b.yb))),R=b.yb>0?sq(b.ha)*b.ta*q*q/b.yb:0,mt=b.ha*q-sqrt(max(0.,1-sq(b.ta)))/n,S=0;
  for(int i=0;i<N;i++){double Z=R*SL[i]*SL[i]-thb*CL[i]*CL[i],L3=.5*((b.ca+b.ya)*CR[i]+(mt>=0?mt*SL[i]:mt*SR[i])); S+=max(max(b.ca*CR[i],L3),Z>0?sqrt(Z):0);} return .5*S*PI2/N;}
double ATlow(double c,double th,double e1,double bv){ double al=1-th,sa=sqrt(al),st=sqrt(th),tail=c*phi(TK[NT]); double sum2[NT+1]; sum2[NT]=max(tail,bv*phi(TK[NT])+e1*(1-Phi(TK[NT])));
  for(int k=NT-1;k>=0;k--)sum2[k]=sum2[k+1]+max(c*MK[k],bv*MK[k]+e1*WK[k]);
  double best=sum2[0],s1=0;
  for(int k=0;k<NT;k++){double K=c*TM[k],be=st*TK[k+1],r=sqrt(K*K+be*be),g0=al>1e-12?r/sa:1e9,P=Phi(g0); double a=K*(2*P-1)+2*sa*phi(g0)-2*(r-K)*(1-P); a=max(a,K); double sl=(a>K)?(2*P-1)*c:c; s1+=a*WK[k]+sl*(MK[k]-TM[k]*WK[k]); best=max(best,s1+sum2[k+1]);} return sqrt(PI/2)*best;}
double C1low(double c,double th,double e2,double bv,double S0){ double S=0,s=S0*(1-th),r2=sqrt(2/PI)*e2; for(int i=0;i<N;i++){double Z=s*SL[i]*SL[i]-th*CL[i]*CL[i],m=max(c*CR[i],Z>0?sqrt(Z):0),a=bv*CR[i],D=m-a; S+=D>1e-9?m+r2-D*erf(e2/(sqrt(2.)*D)):a+r2;} return .5*S*PI2/N;}
// table of H: K grid step dK, theta grid step dT (theta<=THMAX); H increasing in K, decreasing in theta
const int NP=360,NQ=400; double THMAX; vector<vector<double>> HT[NL]; double dK=.001,dT=.001; int nK=1001,nTh;
double Hval(double K,double th,double S0){ double S=0; static double Cp[NP+1],Sp[NP+1]; static bool init=false; if(!init){for(int i=0;i<=NP;i++){Cp[i]=i==NP?0:cos(i*PI2/NP);Sp[i]=sin(i*PI2/NP);}init=true;} static double w2[NQ]; for(int j=0;j<NQ;j++){double q=(j+1)*PI2/NQ;w2[j]=(1-th)*(S0*sq(cos(q))+(1-S0)*sq(sin(q)));}
  for(int i=0;i<NP;i++){double k=K*Cp[i+1],u=sq(Sp[i]),v=th*sq(Cp[i]),T=0; for(int j=0;j<NQ;j++){double Z=w2[j]*u-v; T+=max(k,Z>0?sqrt(Z):0);} S+=(Cp[i]-Cp[i+1])*T/NQ;} return S;}
double Hlow(double K,double th,int l){int i=(int)floor(K/dK),j=(int)ceil(th/dT); if(i>=nK)i=nK-1; if(j>=nTh)return 0; if(HT[l][i][j]<0)HT[l][i][j]=Hval(i*dK,j*dT,SIG[l]); return HT[l][i][j];}
// second half with the parameter k and the eigenvalues (L, R2-L), L = min(R2,(1+k t)s(1-theta)) >= R2/2:  int sin p dp (2/pi) int dq max( t cos p, k theta cos p + sqrt((L cos^2 q+(R2-L) sin^2 q) sin^2 p - V cos^2 p)_+ )
double Hk(const Box&b,double k,int l){ const int P=180,Q=160; static double Cp[P+1],Sp[P+1],Cq[Q]; static bool init=false; if(!init){for(int i=0;i<=P;i++){Cp[i]=i==P?0:cos(i*PI2/P);Sp[i]=sin(i*PI2/P);}for(int j=0;j<Q;j++)Cq[j]=sq(cos((j+1)*PI2/Q));init=true;}
  double tha=b.ta*b.ya,thb=b.tb*b.yb,df=b.ya-b.tb,lb=df>=0?tha*df:thb*df,mm=sq(b.hb*b.tb)*(1-sq(b.ya)),R2=1-thb+k*lb-k*k*mm,V=max(0.,thb-k*lb-k*k*tha*tha); if(R2<=0)return 0; double L=min(R2,(1+k*b.tb)*SIG[l]*(1-tha)); if(L<R2/2)L=R2/2; double S=0;
  for(int i=0;i<P;i++){double u=sq(Sp[i]),v=V*sq(Cp[i]),a=b.ta*Cp[i+1],e=k*tha*Cp[i+1],T=0; for(int j=0;j<Q;j++){double Z=((2*L-R2)*Cq[j]+R2-L)*u-v; T+=max(a,e+(Z>0?sqrt(Z):0));} S+=(Cp[i]-Cp[i+1])*T/Q;} return S;}
double Uup(const Box&b){ double za=max(0.,(n*b.ca-b.tb)/(d-2)),zb=(n*b.cb-b.ta)/(d-2),x=min((n*b.ca-b.ta)*b.ta,(n*b.ca-b.tb)*b.tb),mc=min(max(1./(d+1),b.ma),b.mb); double q=1-mc*mc-(2./(d+1))*(1-mc+x/d);
  double ba=(d-2)*za/d,bb=(d-2)*zb/d,l2a=1+ba*ba+2*ba*b.ta,lb=sqrt(1+bb*bb+2*bb*b.tb),K0=(1+1./d)*lb-(1+bb*b.tb)/lb,Cs=sqrt(1+K0*K0)+.25/d,g=(d-2.)/d; mc=min(max(Cs/((d+1)*g),b.ma),b.mb); double qV=1-g*mc*mc-(2./(d+1))*(1+x/d-Cs*mc)-l2a/(d*d); q=min(q,qV);
  return min(min(zb+b.mb/(d-2),d/(d-2.)*sqrt(max(0.,q))),zb/(1-TH)); }
double c0(double t){return ((d-2)*(1-TH)+t)/n;}
long cA=0,cC=0;
bool test(const Box&b,double&ex){ double U=Uup(b); if(U<1-1e-9||b.ma>GA*U+1e-9){ex=1;return true;} double bv=sqrt(max(0.,sq((d-2)*U/d)-sq(b.mb/d))); double tar=U+MARG,lo=-1; for(double k:KS)lo=max(lo,Jlow(b,k)); double thb=b.tb*b.yb,thA=ATlow(b.ca,thb,E1*b.ma,bv); double up=thA; if(lo+up<=tar)up=max(up,Dlow(b)); ex=lo+up-U; if(lo+up>tar){cA++;return true;}
  if(b.tb<=TCASE+1e-12){ // sigma = largest eigenvalue of T'/(1-theta): sigma<=SIG[0], SIG[l-1]<=sigma<=SIG[l], sigma>=SIG[NL-1]
    double w=1e9; for(int l=NL;l>=0&&w>tar;l--){ double f=l>0?max(thA,C1low(b.ca,thb,E2*b.ma,bv,SIG[l-1])):thA,g=lo; if(l<NL&&(f+g<=tar||l==0)){f=max(f,Hlow(b.ca,thb,l));g=max(g,Hlow(b.ta,thb,l)); for(int i=5;i>0&&f+g<=tar&&f+g>tar-.04;i--)g=max(g,Hk(b,KS[i],l));} w=min(w,f+g);} ex=max(ex,w-U); if(w>tar){cC++;return true;}}
  return false; }
int main2(int ac,char**av){ d=atoi(av[1]);n=d-1;double T1=atof(av[2]),T2=atof(av[3]);int nt=atoi(av[4]);TCASE=atof(av[5]);double lim=ac>6?atof(av[6]):280; THMAX=1.;
  GA=tgamma(d/2.)/(sqrt(PI)*tgamma((d+1)/2.));GA*=1+1e-12;TH=GA/(d-2);E1=(n/(double)d)*sqrt(2.)*tgamma(d/2.)/tgamma((d-1)/2.)*(1-1e-12);E2=((d-2)/(double)d)*sqrt(2.)*tgamma((d-1)/2.)/tgamma((d-2)/2.)*(1-1e-12);
  for(int i=0;i<N;i++){CR[i]=(i==N-1)?0:cos((i+1)*PI2/N);CL[i]=cos(i*PI2/N);SL[i]=sin(i*PI2/N);SR[i]=sin((i+1)*PI2/N);} for(int k=0;k<=NT;k++)TK[k]=4.*k/NT; for(int k=0;k<NT;k++){WK[k]=Phi(TK[k+1])-Phi(TK[k]);MK[k]=phi(TK[k])-phi(TK[k+1]);TM[k]=.5*(TK[k]+TK[k+1]);}
  nTh=(int)(THMAX/dT)+2; for(int l=0;l<NL;l++)HT[l].assign(nK,vector<double>(nTh,-1.));
  double mumax=GA*(1+1./(d-2))/(1-TH); vector<Box> st; for(int i=0;i<nt;i++){double a=T1+(T2-T1)*i/nt,b=T1+(T2-T1)*(i+1)/nt,cl=c0(a),cu=1; for(int j=0;j<6;j++)for(int p=0;p<5;p++)for(int q=0;q<2;q++)for(int r=0;r<8;r++)st.push_back({cl+(cu-cl)*j/6,cl+(cu-cl)*(j+1)/6,a,b,p/5.,(p+1)/5.,q/2.,(q+1)/2.,mumax*r/8,mumax*(r+1)/8});}
  long ok=0,nb=0,op=0;double worst=9;clock_t t0=clock(); while(!st.empty()){Box b=st.back();st.pop_back();nb++; if(b.cb<c0(b.ta))continue; double ex; if(test(b,ex)){ok++;worst=min(worst,ex);} else { double wc=(b.cb-b.ca)*1.,wt=(b.tb-b.ta)*.8,wy=(b.yb-b.ya)*(.05+.5*b.tb),wh=(b.hb-b.ha)*.25*b.tb,wm=(b.mb-b.ma)*.9; double w=max(max(max(wc,wt),max(wy,wh)),wm); if(w<3e-4){op++; if(op<10)printf("OPEN c=%.4f t=%.4f y=%.4f h=%.4f mu=%.4f ex=%.2e\n",b.ca,b.ta,b.ya,b.ha,b.ma,ex); if(op>200)break; continue;}
      Box x=b,z=b; if(w==wc)x.cb=z.ca=(b.ca+b.cb)/2; else if(w==wt)x.tb=z.ta=(b.ta+b.tb)/2; else if(w==wm)x.mb=z.ma=(b.ma+b.mb)/2; else if(w==wy)x.yb=z.ya=(b.ya+b.yb)/2; else x.hb=z.ha=(b.ha+b.hb)/2; st.push_back(x);st.push_back(z);}
      if(nb%4096==0&&(clock()-t0)/(double)CLOCKS_PER_SEC>lim){printf("TIME LIMIT: stack %zu, next t in [%.4f,%.4f]\n",st.size(),st.back().ta,st.back().tb);break;} }
  printf("d=%d, %.4f<=t<=%.4f: %ld boxes examined, %ld verified (%ld by AT/D, %ld by the case distinction), %ld open, smallest excess %.2e, %.0f s\n",d,T1,T2,nb,ok,cA,cC,op,worst,(clock()-t0)/(double)CLOCKS_PER_SEC); return op>0; }
extern "C" void evalb(int dd,double c,double t,double y,double h,double mu,double bv,double*o){ static int last=0; if(dd!=last){d=dd;n=d-1;THMAX=1.;GA=tgamma(d/2.)/(sqrt(PI)*tgamma((d+1)/2.));TH=GA/(d-2);E1=(n/(double)d)*sqrt(2.)*tgamma(d/2.)/tgamma((d-1)/2.);E2=((d-2)/(double)d)*sqrt(2.)*tgamma((d-1)/2.)/tgamma((d-2)/2.);
  for(int i=0;i<N;i++){CR[i]=(i==N-1)?0:cos((i+1)*PI2/N);CL[i]=cos(i*PI2/N);SL[i]=sin(i*PI2/N);SR[i]=sin((i+1)*PI2/N);} for(int k=0;k<=NT;k++)TK[k]=4.*k/NT; for(int k=0;k<NT;k++){WK[k]=Phi(TK[k+1])-Phi(TK[k]);MK[k]=phi(TK[k])-phi(TK[k+1]);TM[k]=.5*(TK[k]+TK[k+1]);} last=dd;}
  Box b{c,c,t,t,y,y,h,h,mu,mu}; double th=t*y,lo=-1; for(double k:KS)lo=max(lo,Jlow(b,k)); double A=ATlow(c,th,E1*mu,bv); o[0]=lo+max(A,Dlow(b)); double w=1e9; for(int l=NL;l>=0;l--){double f=l>0?max(A,C1low(c,th,E2*mu,bv,SIG[l-1])):A,g=lo; if(l<NL){f=max(f,Hval(c,th,SIG[l]));g=max(g,Hval(t,th,SIG[l]));for(int i=1;i<6;i++)g=max(g,Hk(b,KS[i],l));} w=min(w,f+g);} o[1]=w; o[2]=Uup(b); }
