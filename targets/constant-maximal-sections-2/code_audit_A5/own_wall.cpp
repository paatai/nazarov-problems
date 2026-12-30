// Curated by Paata Ivanisvili
// own_wall.cpp : inequality (I) of constructor_A5 (N110) for ALL distances lambda in (0,lam1] of Psi to a wall (0 or pi), one computation
// in scaled variables a=2p alpha, 3phi=2p kappa, p=sin(lambda/2). Derivation: report n110_A5_audit_hostile.md, Step F5.
// use: own_wall side lam1 [alphaI stepalpha stepkappa_rel stepkappa_abs qT T0]
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<double> V;
static const double PI=3.14159265358979323846,K0=2/(PI*sqrt(3.0)),UP=1+1e-11,DN=1-1e-11;
static double sq(double x){return x*x;}
static double g(double z){return z<=1?z:1/(z+sqrt(z*z-1));}      // z>=0
static double supg(double a,double b){return b<=1?b:(a>=1?g(a):1);} // on [a,b]
static double infg(double a,double b){return min(g(a),g(b));}
#define CHECK(c,name) if(!(c)){printf("FAIL %s\n",name);return 1;}
int main(int argc,char**argv){
  int side=atoi(argv[1]);double lam=atof(argv[2]);auto A=[&](int i,double d){return argc>i?atof(argv[i]):d;};
  double aI=A(3,50),sa=A(4,.015),sk=A(5,.02),ska=A(6,.01),qT=A(7,1.02),T0=A(8,.003);
  CHECK(lam<=.021,"lam1<=0.021"); double p=sin(lam/2)*UP,l=log(1/lam);
  double Tm=side?tan(lam/3)*UP:sqrt(3.0)*UP; if(side)T0=Tm;
  double B0=3/(4*PI)*.6*DN-(side?0:.1655*lam)-.1875*lam, B1=B0-(side?0:.1655*lam); // beta+2hT-b, beta-b+4hT
  double S1=5.4*lam,S2=lam*lam*(l+1.8),S3=.96*lam*lam;                             // sums |v_j|/N^i
  double amax=2*p*aI,ca=sqrt(cos(amax))*DN;
  auto eps=[&](double al,double ka){double ta=tan(2*p*al),tf=tan(2*p*ka/3),c=ta/4+tf/12;                     // bound of |E|/(2K0p)
    double e1=(al+ka)*(.1045*S2+c*S1)+ka*(.094+ta/4)*(.0105+tf/12)*S2,e2=(.1045*S3+c*S2)/(lam*(1-lam*lam/24));return min(e1,e2)*UP;};
  V al; double a0=.01; al.push_back(a0);while(al.back()<aI)al.push_back(min(aI,al.back()*(1+sa)));int K=al.size()-1;
  // right side / p : (3/8) sqrt(1-p^2) sec d (d^2/2) q ; c6>=cos 2lam, s6<= sin 2lam (side 0) or 0 (side 1)
  double c6=cos(2*lam)*DN,s6=side?0:sin(2*lam)*UP;
  auto rhs=[&](double T){double d=atan(T)*(1-1e-15),z1=sq(sin(d/2)/(d/2)),z2=4*sin(3.5*d)*sin(2.5*d)/(d*d),z3=d<.05?72*d:2*(6*sin(d)-sin(6*d))/(d*d)+1e-11;
    double q=319./320*z1+3./320*((z2>=0?c6:1)*z2-s6*z3);return 3./8*sqrt(1-p*p)/cos(d)*d*d/2*q*DN;};
  double d0=atan(T0),R0=3./16*sqrt(1-p*p)*(319./320*(1-d0*d0/12)+3./320*(c6*(35-108*d0*d0)-s6*72*d0))*sq(1-T0*T0/3)*DN;
  // outer region a>=2p alphaI : contribution/p <= T^2 Cout
  double Cout=K0*K0/(16*B1)*2.0001*((4*(1.4/pow(aI*.9999,3)+13*lam*lam/aI/.9999+1.6*lam*lam*lam)+.457*lam*lam*lam*sq(l+1.8))/.9729+.482*lam)*UP;
  {double c=.8661*K0/sqrt(cos(1.4)),r=side?Tm*K0/(2*sqrt(cos(1.4)))*5.4*lam/(aI*.9999*lam/6):c*(12*(.5423+log(aI))/sq(aI*.9999)+(1.11*lam+1.45*S2/lam)*6/(aI*.9999)+.0684*S2);
   CHECK(r<=.4052*B0,"outer, phi>=a/6"); CHECK(aI>=2,"aI");
   double e=side?Tm*K0/(2*sqrt(cos(1.4)))*5.4*lam*1.2:c*(lam*lam/3*(.5423+log(1.4/lam))+(1.11*lam*lam+1.45*S2)*1.571+.0684*2.468*S2);CHECK(e<=B1,"outer sigma>=1");}
  // small cell alpha<=a0
  double small; {double e=eps(a0,2*a0+4)/(3*a0+4),X=.1045*S2+(tan(2*p*a0)/4+tan(2*p*(2*a0+4)/3)/12)*S1+.1*.02*S2,eta=p*p*3+2.1*X; (void)e;
    CHECK(infg(0.9,2*3*a0+4+1)>40*(eta)+p*p*10,"small cell sign"); double f=2*p*(2*a0+4)/3; double Be=B0*(1-f*f/3)/9-(side?Tm*K0/12*(1+eta)/ca:0);CHECK(Be>0,"Be");
    small=K0*K0*sq((1+eta)/ca)/(144*Be)*a0*UP;}
  vector<vector<double>> D(2*K),NN(K); V lim0(K),U0(K),k1s(K); double T0sum=0;
  for(int k=0;k<K;k++){double x1=al[k],x2=al[k+1],km=2*x2+4;V ka;ka.push_back(0);ka.push_back(min(1e-3,x1*.01));while(ka.back()<km)ka.push_back(min(km,ka.back()+min(max(ska,ka.back()*.004),ka.back()*sk)));
    int L=ka.size()-1;D[2*k].resize(L);D[2*k+1].resize(L);NN[k].resize(L);double P[2]={0,0};V kc(L);double kap=0;
    for(int i=0;i<L;i++){double y1=ka[i],y2=ka[i+1],e=eps(x2,y2)+1e-13,U[2];
      auto lo=[&](double x){return x*(1-p*p*x*x/6);}; double zp1=lo(x1+y1),zp2=x2+y2,xm1=x1-y2,xm2=x2-y1; // z_+ range; x=alpha-kappa range
      double Gm=-9,Gp=-9; // sup of +g~(z_-), sup of -g~(z_-) , g~ odd
      if(xm2>0){double u=lo(max(xm1,0.0)),v=xm2;Gm=max(Gm,supg(u,v));Gp=max(Gp,-infg(u,v)+p*p*v);}
      if(xm1<0){double u=lo(max(-xm2,0.0)),v=-xm1;Gm=max(Gm,-infg(u,v)+p*p*v);Gp=max(Gp,supg(u,v));}
      if(side==0){U[0]=Gm+p*p*zp2+e;U[1]=-infg(zp1,zp2)+p*p*zp2+p*p*max(y2-x1,0.0)+e;}
      else {U[0]=p*p*max(xm2,0.0)+supg(zp1,zp2)+e;U[1]=Gp+e;}
      double f2=2*p*y2/3,cw=sqrt(cos(f2))*DN; kap=max(kap,max(U[0],U[1]));kc[i]=kap; if(i==0)U0[k]=kap;
      for(int c=0;c<2;c++){double Pn=P[c]+(U[c]>=0?U[c]/ca:U[c]*cw)*(y2-y1);Pn+=1e-14*(fabs(Pn)+1e-3);D[2*k+c][i]=max(P[c],Pn)+1e-14;P[c]=Pn;}
      NN[k][i]=y1*y1/9*(1-sq(2*p*y1/3)/3)*B0*DN; // sigma^2 B/(2p)^2 at the left end (increasing in kappa)
    }
    // phi beyond kappa_max : (T K0/(2 ca)){P/3+[1.11 lam+tan(aI)/4 S2/lam] y+0.0684 S2 y^2}<=0.4052 B0 y^2 at y=kappa_max/3
    double y=km/3*.9999,Pb=max(0.0,max(P[0],P[1])); if(side==0){double c=Tm*K0/(2*ca);CHECK(c*(Pb/3+(1.11*lam+tan(amax)/4*S2/lam)*y+.0684*S2*y*y)<=.4052*B0*y*y,"beyond kappa_max");
      CHECK(c*(lam*lam*Pb/3+(1.11*lam*lam+tan(amax)/4*S2)*1.571+.0684*S2*2.468)<=B1,"sigma>=1");}
    else {double c=Tm*K0/(2*ca);CHECK(c*((2*lam+.1*lam*lam+tan(amax)/4*S2)+.0684*S2*1.571)*lam<=.4052*B0*y*lam*lam*1.0,"beyond kappa_max");CHECK(c*(2.2*lam+S2)*1.571<=B1,"sigma>=1");}
    // T<=T0
    auto Bk=[&](double kk){return B0/9*(1-sq(2*p*kk/3)/3)*DN;}; int i1=L; double kk=kc[L-1];
    for(int it=0;it<60;it++){double nd=T0*K0/6*kk/ca*UP;int m=i1;while(m>1&&Bk(ka[m-1])*ka[m-1]>=nd)m--;if(m==i1)break;i1=m;kk=kc[i1-1];}
    lim0[k]=sq(K0*kk/ca/6)/(4*Bk(ka[i1]))*UP; T0sum+=lim0[k]*(1/x1-1/x2)*UP; NN[k][0]=0; k1s[k]=ka[1];
  }
  double c3=2*(1+3*amax*amax); double q0=(c3*(T0sum+small)+Cout)*UP/R0,qm=q0,Tq=0;
  for(double T=T0;T<Tm;){double Tn=min(Tm,T*qT),S=0,cc=Tn*K0/6*UP; for(int k=0;k<K;k++){
      double B=B0/9*(1-sq(2*p*k1s[k]/3)/3)*DN,Aa=cc*U0[k]/ca,m=Aa>2*B*k1s[k]?Aa*k1s[k]-B*sq(k1s[k]):Aa*Aa/(4*B);
      for(int c=0;c<2;c++){const V&d=D[2*k+c];const V&n=NN[k];for(size_t i=1;i<d.size();i++)m=max(m,cc*d[i]-n[i]);} S+=m*(1/al[k]-1/al[k+1]);}
    double q=(c3*(S+small*Tn*Tn)+Cout*Tn*Tn)*UP/rhs(T); CHECK(rhs(T)>0,"rhs"); if(q>qm){qm=q;Tq=Tn;} T=Tn;}
  printf("RESULT side %d (%s), all lambda in (0,%g]: B0 %.5f, T->0 (T<=%.4g): %.4f; largest quotient for 0<T<=%.4g: %.4f (at T=%.4f); small %.4f, outer %.4f; %d alpha-cells\n",side,side?"Psi=pi-lambda":"Psi=lambda",lam,B0,T0,q0,Tm,qm,Tq,c3*small/R0,Cout/R0,K);
}
