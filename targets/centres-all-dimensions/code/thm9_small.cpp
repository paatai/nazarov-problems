// Curated by Paata Ivanisvili
// Proposition 9.3: for d=4,...,7 and all c, t, y, h: F_d*(max_k Jlow+max(A,D)) > upper bound of rho (right side of (9.5)). Same method as thm9_check.cpp.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
const int N=720; const double MARG=1e-7, PI2=M_PI/2; double CR[N],SL[N]; const double KS[6]={0,.2,.4,.6,.8,1.}; int d,n; double GA;
struct Box{double ca,cb,ta,tb,ya,yb,ha,hb;}; static double sq(double x){return x*x;}
double Jlow(const Box&b,double k){ double tha=b.ta*b.ya,thb=b.tb*b.yb,df=b.ya-b.tb,lb=df>=0?tha*df:thb*df,mm=sq(b.hb*b.tb)*(1-sq(b.ya)); double R2=max(0.,1-thb+k*lb-k*k*mm),V=max(0.,thb-k*lb-k*k*tha*tha),S=0;
  for(int i=0;i<N;i++){double c=CR[i],s=SL[i],cl=(i==0?1.0:CR[i-1]),Z=R2*s*s-V*cl*cl; S+=max(b.ta*c,k*tha*c+(Z>0?sqrt(Z):0));} return .5*S*PI2/N;}
double A(const Box&b){ double thb=b.tb*b.yb,S=0; for(int i=0;i<N;i++){double Z=sq(SL[i])-thb; S+=max(b.ca*CR[i],Z>0?sqrt(Z):0);} return .5*S*PI2/N;}
double D(const Box&b){ double thb=b.tb*b.yb,q=sqrt(max(0.,1-sq(b.yb))),R=b.yb>0?sq(b.ha)*b.ta*q*q/b.yb:0,mt=b.ha*q-sqrt(max(0.,1-sq(b.ta)))/n,S=0;
  for(int i=0;i<N;i++){double c=CR[i],s=SL[i],cl=(i==0?1.0:CR[i-1]),sr=(i==N-1?1.0:SL[i+1]); double Z=R*s*s-thb*cl*cl,L3=.5*((b.ca+b.ya)*c+(mt>=0?mt*s:mt*sr)); S+=max(max(b.ca*c,L3),Z>0?sqrt(Z):0);} return .5*S*PI2/N;}
double R(const Box&b){ double ze=max((n*b.cb-b.ta)/(d-2),(n*b.cb-b.tb)/(d-2)),x1=(n*b.ca-b.ta)*b.ta,x2=(n*b.ca-b.tb)*b.tb,X0=1+min(x1,x2)/d,best=0; const int K=700; for(int i=0;i<K;i++){double m0=i*.7/K,m1=(i+1)*.7/K,mc=min(max(1./d,m0),m1); double q=1-mc*mc-(2./(d+1))*(X0-(1+1./d)*mc); best=max(best,min(ze+m1/(d-2),d/(d-2.)*sqrt(max(0.,q))));} return min(best,ze/(1-GA/(d-2))); }
int main(){ for(int i=0;i<N;i++){CR[i]=(i==N-1)?0:cos((i+1)*PI2/N);SL[i]=sin(i*PI2/N);} double F[4]={1.37,1.18,1.10,1.07};
  for(d=4;d<=7;d++){ n=d-1; GA=tgamma(d/2.)/(sqrt(M_PI)*tgamma((d+1)/2.))+1e-9; double f=F[d-4]; vector<Box> st; for(int i=0;i<50;i++){double a=i*.02,b=(i+1)*.02,cl=max(0.,(d-2-GA+a)/n); for(int j=0;j<10;j++)for(int p=0;p<10;p++)for(int q=0;q<4;q++)st.push_back({cl+(1-cl)*j/10,cl+(1-cl)*(j+1)/10,a,b,p/10.,(p+1)/10.,q/4.,(q+1)/4.});}
    long ok=0,nb=0,op=0; while(!st.empty()){Box b=st.back();st.pop_back();nb++; double tar=R(b); bool good=tar<f-1e-7; if(!good){double up=max(A(b),D(b)),lo=-1; for(double k:KS){lo=max(lo,Jlow(b,k)); if(f*(lo+up)>tar+MARG){good=true;break;}}} if(good){ok++;continue;}
      double wc=(b.cb-b.ca)*.8,wt=(b.tb-b.ta)*.6,wy=(b.yb-b.ya)*.35,wh=(b.hb-b.ha)*.25; if(max(max(wc,wt),max(wy,wh))<3e-4){op++; if(op<5)printf("OPEN d=%d c=%.4f t=%.4f y=%.4f h=%.4f\n",d,b.ca,b.ta,b.ya,b.ha); if(op>1000)break; continue;}
      Box x=b,z=b; if(wc>=wt&&wc>=wy&&wc>=wh){x.cb=z.ca=(b.ca+b.cb)/2;} else if(wt>=wy&&wt>=wh){x.tb=z.ta=(b.ta+b.tb)/2;} else if(wy>=wh){x.yb=z.ya=(b.ya+b.yb)/2;} else {x.hb=z.ha=(b.ha+b.hb)/2;} st.push_back(x);st.push_back(z);}
    printf("d=%d factor %.3f: %ld boxes examined, %ld verified, %ld open; so |b-o| < %.4f * W/(2 gamma_d); thin cones give %.4f\n",d,f,nb,ok,op,f*(d-2)/d,(d-2.)/d); fflush(stdout);} }
