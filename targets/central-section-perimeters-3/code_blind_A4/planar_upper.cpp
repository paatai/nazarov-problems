// Rigorous upper bounds for A(M), blind_reconstruction_A4.md, Section 4 (Proposition 2). Interval arithmetic: iv.hpp.
// Certificate for a cell of rho0 and a cell of the slope q of a support line at P0: kap>0, direction alpha, T1<0, jump at t=0 (t=log tan(r/2)); psi piecewise linear in t with
//   -dpsi/dt >= kap/cos(zeta), zeta=psi+r, psi(T1)=alpha, psi(T2)=alpha-pi.   Then A <= U = (pi-J*r2)/kap - rho0*log(4 (sinh(-T1)-q)(sinh(T2)+q)),  J = drop of sin(zeta) at t=0 (>=0).
// U is affine in rho0 and convex in q, so the values at the corners of a cell bound U by bilinear interpolation. Output: table of node values (maximum over the adjacent cells).
#include "iv.hpp"
#include <vector>
#include <cstdlib>
using std::vector; using std::min; using std::max;
const I RIN=rat(5778,10000), Rr=isqrt(sqr(PI)*rat(1,4)-I(1)), HPI=PI*rat(1,2);
struct C{double kap,T1,del;};
static double T2f(const C&c,double al,double h){double t=c.T1,psi=al; bool jumped=c.del<=0; auto F=[&](double t,double p){double co=std::cos(p+2*std::atan(std::exp(t)));return co>.01?-c.kap/co:-1e9;}; for(int i=0;i<20000;i++){double hh=h; if(!jumped&&t+h>=0){hh=-t;} double k1=F(t,psi),k2=F(t+hh/2,psi+hh/2*k1),k3=F(t+hh/2,psi+hh/2*k2),k4=F(t+hh,psi+hh*k3),d=hh*(k1+2*k2+2*k3+k4)/6; if(!(d>-1.))return -1e9; if(psi+d<=al-M_PI)return t+hh*(psi-al+M_PI)/(-d); psi+=d;t+=hh; if(!jumped&&t>=-1e-14){psi-=c.del;jumped=true;t=0; if(psi<=al-M_PI)return -1e9;}} return -1e9;}
static double Jf(const C&c,double al,double h){ if(c.del<=0)return 0; double t=c.T1,psi=al; auto F=[&](double t,double p){double co=std::cos(p+2*std::atan(std::exp(t)));return co>.01?-c.kap/co:-1e9;}; int n=std::ceil(-c.T1/h); h=-c.T1/n; for(int i=0;i<n;i++){double k1=F(t,psi),k2=F(t+h/2,psi+h/2*k1),k3=F(t+h/2,psi+h/2*k2),k4=F(t+h,psi+h*k3);psi+=h*(k1+2*k2+2*k3+k4)/6;t+=h;} double z=psi+M_PI/2; return std::sin(z)-std::sin(z-c.del);}
static double Uf(const C&c,double al,double q,double rho,double r2){ if(c.kap<.05||c.T1>-.05||c.del<0)return 1e9; double T2=T2f(c,al,.02); if(T2<-1e8)return 1e9; double a=std::sinh(-c.T1)-q,b=std::sinh(T2)+q; if(a<=0||b<=0)return 1e9; return (M_PI-Jf(c,al,.02)*r2)/c.kap-rho*std::log(4*a*b);}
int main(int argc,char**argv){
 vector<double> B; for(int i=0;i<52;i++)B.push_back(i==0?0.5778:0.58+0.01*i); for(double r=1.1;r<1.2085;r+=.005)B.push_back(r); B.push_back(1.2085); B.push_back(up(Rr.hi)); int nr=B.size()-1; const double dq=.16; const int NQ=12; vector<double> H((nr+1)*(NQ+1),-1e9); C st{1.9,-.73,0}; 
 for(int i=0;i<nr;i++){ double ra=B[i],rb=B[i+1],s=min(Rr.hi,isqrt(sqr(HPI)-sqr(I(ra))).hi),r2=RIN.lo; if(ra>=1.0){double a=RIN.lo,b=min(1.0,s);for(int k=0;k<60;k++){double m=.5*(a+b);I f=isqrt(sqr(I(s))-sqr(I(m)))+I(s)*iasin(I(m)/I(s))-HPI;(f.hi<0?a:b)=m;}r2=max(r2,a);}
  double qm=min(isqrt(sqr(I(rb)/RIN)-I(1)).hi,(I(rb)/I(r2)).hi); C cur=st;
  for(int k=0;k<NQ&&k*dq<qm;k++){ double q0=k*dq,q1=(k+1)*dq,al=std::atan(.5*(q0+q1)),rm=.5*(ra+rb); auto f=[&](const C&c){return max(Uf(c,al,q0,rm,r2),Uf(c,al,q1,rm,r2));}; double best=f(cur); if(best>1e8){cur=C{cur.kap,cur.T1*1.3,cur.del};best=f(cur);}
   double s1=.08,s2=.1,s3=.05; for(int it=0;it<60&&s1>2e-4;it++){bool im=false; C tr[6]={{cur.kap*(1+s1),cur.T1,cur.del},{cur.kap*(1-s1),cur.T1,cur.del},{cur.kap,cur.T1*(1+s2),cur.del},{cur.kap,cur.T1*(1-s2),cur.del},{cur.kap,cur.T1,cur.del+s3},{cur.kap,cur.T1,max(0.,cur.del-s3)}}; for(int e=0;e<(ra>=1.09?6:4);e++){double v=f(tr[e]);if(v<best-1e-7){best=v;cur=tr[e];im=true;}} 
     if(!im)for(int a=-1;a<2;a+=2)for(int b=-1;b<2;b+=2){C t{cur.kap*(1+a*s1),cur.T1*(1+b*s2),cur.del};double v=f(t);if(v<best-1e-7){best=v;cur=t;im=true;break;}} if(!im){s1*=.5;s2*=.5;s3*=.5;}}
   if(k==0)st=cur;
   // rigorous verification of the certificate
   double h=.0025; int n1=std::ceil(-cur.T1/h); vector<double> t,p; I K(cur.kap); double psi=al; I J(0),T2(0); bool okc=false,fail=false; double tt=cur.T1; I ALP=I(al)-PI;
   for(int e=0;e<200000;e++){ double tn=e<n1?(e==n1-1?0.:cur.T1*(1-(e+1.)/n1)):tt+h; I r0=I(2)*iatan(iexp(I(tt))),r1=I(2)*iatan(iexp(I(tn))),dt=I(tn)-I(tt); double c0=std::cos(psi+mid(r0)); if(c0<=.01){fail=true;break;} double m=1.03*cur.kap/c0+.02; I zl=I(psi)-I(m)*dt+r0,zh=I(psi)+r1; double cm=min(icos(zl).lo,icos(zh).lo); if(cm<=0){fail=true;break;} I need=K/I(cm); if(need.hi>m){fail=true;break;} double pn=(I(psi)-need*dt).lo; I slope=(I(psi)-I(pn))/dt;
     if(pn<=ALP.hi){ T2=I(tt)+(I(psi)-ALP)/I(slope.hi); okc=true; break; }   // lower bound of the crossing time
     psi=pn; tt=tn; if(e==n1-1&&cur.del>0){I z=I(psi)+HPI; J=isin(z)-isin(z-I(cur.del)); psi=dn(psi-cur.del); if(J.lo<0){fail=true;break;} if(psi<=ALP.hi){fail=true;break;}} }
   if(!okc||fail){printf("certificate failed for cell %d %d (%.3f %.3f)\n",i,k,ra,q0);return 1;}
   I E1=(iexp(I(-cur.T1))-iexp(I(cur.T1)))*rat(1,2),E2=(iexp(I(T2.lo))-iexp(I(-T2.lo)))*rat(1,2); I c0=(PI-I(max(0.,J.lo))*I(r2))/K;
   for(int a=0;a<2;a++)for(int b=0;b<2;b++){I q(b?q1:q0),u=E1-q,w=E2+q; if(u.lo<=0||w.lo<=0){printf("sign failed\n");return 1;} double v=(c0-I(a?rb:ra)*ilog(I(4)*u*w)).hi; double&x=H[(i+a)*(NQ+1)+k+b]; x=max(x,v);}
  }}
 printf("# rho0 then node values for q=0,%.2f,...; upper bounds, rounded up to 4 decimals; -9 = not needed\n",dq); for(int i=0;i<=nr;i++){printf("%.17g",B[i]);for(int k=0;k<=NQ;k++){double v=H[i*(NQ+1)+k];if(v<-1e8)printf(" -9");else printf(" %.4f",std::ceil(v*1e4+1e-6)/1e4);}printf("\n");}
}
