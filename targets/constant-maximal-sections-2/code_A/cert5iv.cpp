// Curated by Paata Ivanisvili
// Interval arithmetic verification of inequality (I) of constructor_A5.md (bodies with an SO(3) acting on a five-dimensional subspace); all sigma in R.
// Every arithmetic operation is widened outwards by more than one unit in the last place, every libm value by 4 units.
// modes:  cert5iv main Pfrom Pto dP dA rA M verbose      boxes in Psi = 3 psi, a, phi
//         cert5iv wall P0 rA M                            0 < Psi <= P0, all T in (0, sqrt 3]          (Section 6)
//         cert5iv wall2 P0 rA M                           pi-P0 <= Psi < pi, T <= tan((pi-Psi)/3)      (Section 6)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef double D;
static inline D dn(D x){return x-fabs(x)*2.3e-16-1e-300;}
static inline D up(D x){return x+fabs(x)*2.3e-16+1e-300;}
struct I{D l,h;I(D x=0):l(x),h(x){}I(D a,D b):l(a),h(b){}};
static inline I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));}
static inline I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));}
static inline I operator-(I a){return I(-a.h,-a.l);}
static inline I operator*(I a,I b){D p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline I operator/(I a,I b){if(b.l<=0&&b.h>=0){printf("division by zero\n");exit(1);}D p=a.l/b.l,q=a.l/b.h,r=a.h/b.l,s=a.h/b.h;return I(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static inline I sq(I a){D x=fabs(a.l),y=fabs(a.h),m=max(x,y),n=(a.l<=0&&a.h>=0)?0:min(x,y);return I(max(0.0,dn(n*n)),up(m*m));}
static inline I Sqrt(I a){D l=max(a.l,0.0),h=max(a.h,0.0);return I(max(0.0,dn(sqrt(l))),up(sqrt(h)));}
static inline D w4(D f){return fabs(f)*1e-15+1e-300;}
static inline I around(D f,D r){return I(dn(dn(f-w4(f))-r),up(up(f+w4(f))+r));}
static inline I Sin(I a){D m=0.5*(a.l+a.h),r=up(max(a.h-m,m-a.l));I s=around(sin(m),r);return I(max(s.l,-1.0),min(s.h,1.0));}
static inline I Cos(I a){D m=0.5*(a.l+a.h),r=up(max(a.h-m,m-a.l));I s=around(cos(m),r);return I(max(s.l,-1.0),min(s.h,1.0));}
static inline I Tan(I a){return I(around(tan(a.l),0).l,around(tan(a.h),0).h);}          // increasing on (-pi/2,pi/2)
static inline I Atan(I a){return I(around(atan(a.l),0).l,around(atan(a.h),0).h);}
static inline D hi(I a){return a.h;} static inline D lo(I a){return a.l;}
static inline I Max(I a,I b){return I(max(a.l,b.l),max(a.h,b.h));} static inline I Min(I a,I b){return I(min(a.l,b.l),min(a.h,b.h));}
static inline I Abs(I a){if(a.l>=0)return a;if(a.h<=0)return -a;return I(0,max(-a.l,a.h));}
const I PI(3.141592653589793,3.1415926535897936), K0=I(2)/(PI*Sqrt(I(3))), KAP=I(2)/I(5), S2=Sqrt(I(2)), BB=I(3)/(I(4)*PI);
const int J0=8;
static I al(I N){return Sqrt(I(2)/(PI*N));}
static void leg(int n,I x,I*P){P[0]=I(1);P[1]=x;for(int l=1;l<n;l++)P[l+1]=(I(2*l+1)*x*P[l]-I(l)*P[l-1])/I(l+1);}
static I th[64];
static I theta(int n){I P[64];leg(n+1,I(0),P);I N=I(n)+I(0.5);return n%2==0?Abs(P[n])/al(N)-I(1):Abs(I(n)*P[n-1])/(N*al(N))-I(1);}
struct Xb{I Xl,Xh,P1,P2;};
static I Gv(I X,I z){return (I(1)+X)*Sin(z/I(2))-S2*Sqrt(X-Cos(z));}
static I qf(I z){I c=Cos(z/I(2));return I(2)*c*c*Sin(z/I(2));}
static const D ZS=2*asin(1/sqrt(3.0)); static const I QM=I(4)/(I(3)*Sqrt(I(3)));          // max q = 4/(3 sqrt 3)
static D gsup(const Xb&x,D z1,D z2){
  if(z2<=x.P1.l)return hi((I(1)+x.Xh)*Sin(I(z2)/I(2)));
  if(z1>=x.P2.h)return max(hi(Gv(x.Xh,I(z1))),hi(Gv(x.Xl,I(z1))));
  D a=max(z1,x.P1.l),b=max(a,min(z2,x.P2.h)); if(a<=ZS+1e-9&&b>=ZS-1e-9)return QM.h; return a>ZS?hi(qf(I(a))):hi(qf(I(b)));}
static D gminat(I Xl,I Xh,D z){
  D m=min(lo(Gv(Xl,I(z))),lo(Gv(Xh,I(z))));I S=Sin(I(z)/I(2)),S22=sq(S);if(S22.h>0.5){I Xs=I(1)-I(2)*(S22-I(1)/(I(4)*S22));if(Xs.h>=Xl.l&&Xs.l<=Xh.h)m=min(m,lo(I(2)*S-I(2)*S*S22-I(1)/(I(2)*S)));}return m;}
static D ginf(const Xb&x,D z1,D z2){
  if(z2<=x.P1.l)return lo((I(1)+x.Xl)*Sin(I(z1)/I(2)));
  if(z1>=x.P2.h)return gminat(x.Xl,x.Xh,z2);
  I c=Cos(I(z2));I X1=I(max(x.Xl.l,c.l),max(x.Xl.h,c.h));return min(lo((I(1)+x.Xl)*Sin(I(z1)/I(2))),gminat(X1,x.Xh,z2));}
static D Gsup(const Xb&x,D z1,D z2){
  D r=-1e9;const D p=PI.h;
  if(z2>=0){D a=max(z1,0.0),b=z2; if(a<p)r=max(r,gsup(x,a,min(b,p))); if(b>PI.l)r=max(r,gsup(x,max(0.0,lo(I(2)*PI-I(b))),min(p,hi(I(2)*PI-I(max(a,PI.l))))));}
  if(z1<0){D a=max(-z2,0.0),b=-z1; if(a<p)r=max(r,-ginf(x,a,min(b,p))); if(b>PI.l)r=max(r,-ginf(x,max(0.0,lo(I(2)*PI-I(b))),min(p,hi(I(2)*PI-I(max(a,PI.l))))));}
  return r;}
static D vbd(int j,D om,D smin){D a=hi(I(2*j+1)*I(om)),b=hi(Sqrt(I(2)/(PI*I(smin)))*(I(1)/Sqrt(I(j)-I(0.5))+I(1)/Sqrt(I(j)+I(1.5))));return min(a,b);}
static I betaf(I p){return BB*(I(1)-KAP*Cos(I(6)*p));}
static I hf(I p){return (I(1)-Cos(I(3)*p))/I(8)-BB*(p-KAP/I(6)*Sin(I(6)*p));}
static I Qf(I p,I d){return I(319)/I(320)*(I(1)-Cos(d))-I(3)/I(320)*(Cos(I(6)*(p+d))-Cos(I(6)*p)*Cos(d)+I(6)*Sin(I(6)*p)*Sin(d));}
static const I E316=I(3)/I(16);
// compare: LHS bounds L[t] at Tb[t] (L[0] bounds LHS/T^2 for all T<=Tb[0]) with the right side on Psi-box (centre pc, half width dp, sin Psi>=smin); sg=+1 or -1: sign of delta
static D compare(const vector<D>&Tb,const vector<D>&L,I pc,D dp,D smin,int sg,D*r0,D*wT){
  int nT=Tb.size();D w;I d0=Atan(I(Tb[0]));I W2=-I(35)*Cos(I(6)*pc)+I(258)*(I(dp)+d0),q2=I(319)/I(320)*Cos(d0)-I(3)/I(320)*W2;
  I R=E316*I(smin)*I(0.5)*q2*Cos(d0);if(R.l<=0)return 99;w=hi(I(L[0])/I(R.l));*r0=w;*wT=0;
  D Ta=Tb[0],La=hi(I(L[0])*I(Ta)*I(Ta));
  for(int t=1;t<nT;t++){D T=Tb[t];const int ns=40;if(L[t]<La)return 98;for(int i=0;i<ns;i++){D t1=Ta+(T-Ta)*i/ns,t2=i==ns-1?T:Ta+(T-Ta)*(i+1)/ns;I d1=Atan(I(t1)),d2=Atan(I(t2));
      I ch=I(La)+(I(L[t])-I(La))*(I(t2)-I(Ta))/(I(T)-I(Ta)),q=Qf(pc,sg>0?d1:-d1)-I(1.21)*sq(d2)*I(dp);I rh=E316*I(smin)*q/Cos(d1);if(rh.l<=0)return 99;
      D r=hi(I(ch.h)/I(rh.l));if(r>w){w=r;*wT=t2;}}
    Ta=T;La=L[t];}
  return w;}
static int mainmode(int argc,char**argv){
  D Pfrom=atof(argv[2]),Pto=atof(argv[3]),dP=atof(argv[4]),dA=atof(argv[5]),rA=atof(argv[6]);int M=atoi(argv[7]),vb=atoi(argv[8]);
  D thu[64];for(int n=1;n<=3*J0+1;n++){th[n]=Abs(theta(n));thu[n]=th[n].h;}
  const D AE=1.53,FE=1.53,T0=0.005,RT=1.15;D worst=0;long boxes=0;
  for(D P1=Pfrom;P1<Pto-1e-12;){
    D P2=min(Pto,P1+dP*min(1.0,2*min(P1,3.14159-P1)));
    Xb x,y;x.Xl=Cos(I(P2));x.Xh=Cos(I(P1));x.P1=I(P1);x.P2=I(P2);y.Xl=-x.Xh;y.Xh=-x.Xl;y.P1=PI-I(P2);y.P2=PI-I(P1);
    bool mid=(P1<=1.5708&&P2>=1.5707);I Xc=(x.Xh+x.Xl)*I(0.5);D dX=hi((x.Xh-x.Xl)*I(0.5));
    D smin=min(lo(Sin(I(P1))),lo(Sin(I(P2)))),smax=mid?1.0:max(hi(Sin(I(P1))),hi(Sin(I(P2))));
    I p1=I(P1)/I(3),p2=I(P2)/I(3),pc=(p1+p2)*I(0.5);D dp=hi((p2-p1)*I(0.5)),bhi=hi(E316*I(smax));
    D blo=min(lo(betaf(p1)),lo(betaf(p2))),hlo=min(lo(I(min(lo(hf(p1)),lo(hf(p2))))-I(0.4)*I(dp)),0.0);
    D om1=mid?1.0:hi(I(1)-Min(Abs(x.Xh),Abs(x.Xl)));
    I sgI(0),sAI(0);for(int j=1;j<=4000;j++){D v=vbd(j,om1,smin);I N=I(j)+I(0.5);if(j>J0)sgI=sgI+I(v)/sq(N);sAI=sAI+I(min(v,2.0))/N;}
    I cB=I(2)*Sqrt(I(2)/(PI*I(smin)));I r5=Sqrt(I(3999.5));sgI=sgI+cB*I(2)/I(3)/(I(3999.5)*r5);sAI=sAI+cB*I(2)/r5;D sg=sgI.h,sA=sAI.h;
    I PX[64];leg(J0+1,Xc,PX);I vc[J0+1];D vm[J0+1];for(int j=1;j<=J0;j++){vc[j]=PX[j-1]-PX[j+1];vm[j]=hi(Abs(vc[j])+I(2*j+1)*I(dX));}
    D Tmax=hi(Tan((PI-I(P1))/I(3)));
    vector<D> Tb(1,min(T0,Tmax));while(Tb.back()<Tmax)Tb.push_back(min(Tb.back()*RT,Tmax));
    int nT=Tb.size();vector<D> L(nT,0.0),Bt(nT);D a0=1e-4*smin;
    for(int t=0;t<nT;t++){Bt[t]=lo(I(blo)+I(2)*I(Tb[t])*I(hlo));if(Bt[t]<=bhi){printf("B<=b\n");return 1;}}
    D B2=lo(I(blo)-I(bhi)+I(4)*I(Tmax)*I(hlo));if(B2<=0){printf("beta-b+4hT<=0\n");return 1;}      // beta-b+4hT >= B2 for all T<=Tmax
    // a<=a0, 3 phi<=0.6 min(Psi,pi-Psi): coefficient of -phi^2 (see (B5))
    D ph1=0.2*min(P1,lo(PI-I(P2))),X0=x.Xl.l,co=hi(I(1.5)*I(max(-X0,0.0))-I(1.4)*I(max(X0,0.0))+I(0.42)),Bf=lo(I(0.96)*(I(blo)-I(bhi)*sq(I(ph1)))+Min(I(0),I(Tmax)*(I(2)*I(hlo)-K0*I(0.5)*I(co))));
    if(Bf<0.1){printf("Bf %.4f too small at Psi %.4f\n",Bf,P1);return 1;}
    vector<D> f,P[2],F[2];
    for(D a1=0;a1<AE;){                                  // the first box is [0,a0]: only the sign for phi>=ph1 is checked there
      bool first=a1==0;D a2=first?a0:min(AE,a1+min(dA,rA*a1)),ac=0.5*(a1+a2),da=hi(I(max(a2-ac,ac-a1)));
      D om=0;if(!first){I s1=Sin(I(a1));om=hi(I(2)+I(1)/sq(s1)-I(3)*sq(s1));}
      D c1=hi(Cos(I(a1))),c2=lo(Cos(I(a2))),ta=hi(Tan(I(a2)));
      f.clear();D fm=min(0.7*a2,FE);for(int m=0;m<=M;m++)f.push_back(m==M?fm:fm*pow((D)m/M,1.5));while(f.back()<FE)f.push_back(min(FE,f.back()+min(0.03,0.06*f.back())));
      f.push_back(up(PI.h/2));int Mc=f.size()-1;for(int sd=0;sd<2;sd++){P[sd].assign(Mc+1,0.0);F[sd].assign(Mc,0.0);}
      I PA[64],wa[J0+1],tr[J0+1];leg(J0,Sin(I(ac)),PA);I rc=Sqrt(Cos(I(ac)));for(int j=1;j<=J0;j++){I N=I(j)+I(0.5);wa[j]=rc*PA[j];tr[j]=(j%2)?Sin(N*I(ac)):Cos(N*I(ac));}
      for(int m=0;m<Mc;m++){D f1=f[m],f2=f[m+1];
        if(m==Mc-1){D u=hi(K0*I(sA)*Sqrt(Cos(I(f1))));for(int sd=0;sd<2;sd++){F[sd][m]=u;P[sd][m+1]=hi(I(P[sd][m])+I(u)*(I(f2)-I(f1)));}break;}   // |Phi-hat|<=K0 sum |v_j|/N
        D fc=0.5*(f1+f2),df=up(max(f2-fc,fc-f1)),te=hi(Tan(I(f2))),mx=up(max(a2,up(3*f2)));
        I PE[64];leg(3*J0+1,Sin(I(fc)),PE);I sc=Sqrt(Cos(I(fc))),So(0),Se(0);D err=0;
        for(int j=1;j<=J0;j++){I N=I(j)+I(0.5),N1=I(3)*N,A=K0/N;int n1=3*j+1;I e=wa[j]*sc*PE[n1]-A*tr[j]*((j%2)?Cos(N1*I(fc)):Sin(N1*I(fc)));if(j%2)So=So+vc[j]*e;else Se=Se+vc[j]*e;
          I t1(thu[j]),t2(thu[n1]),vt=t1+t2+t1*t2,r1=(I(1)+t1)*I(te)/(I(4)*N1);
          D e0=min(hi(I(2)*A),hi(A*(vt*I(min(1.0,hi(N*I(mx))))+r1+I(ta)/(I(4)*N))));
          I ea=A*(N*(vt+r1)+I(ta)/I(4)),ee=A*(N1*(vt+(I(1)+t2)*I(ta)/(I(4)*N))+I(te)/I(4));
          err=hi(I(err)+I(vm[j])*(ea*I(da)+ee*I(df))+I(2*j+1)*I(dX)*I(e0));}
        I R=K0*I(sg)*(I(ta)/I(4)+I(1.01)*I(te)/I(12)+I(0.18)*I(mx));
        D zl=lo(I(a1)-I(3)*I(f2)),zh=hi(I(a2)-I(3)*I(f1)),yl=lo(I(a1)+I(3)*I(f1)),yh=min(hi(I(a2)+I(3)*I(f2)),2*PI.h);
        D g0=hi(I(Gsup(x,zl,zh))+I(Gsup(y,yl,yh))),g1=hi(I(Gsup(x,-yh,-yl))+I(Gsup(y,-zh,-zl)));
        D cap=hi(K0*I(sA)),u0=min(cap,hi(K0*I(g0)+So-Se+I(err)+R)),u1=min(cap,hi(K0*I(g1)-So-Se+I(err)+R));
        I q1=Sqrt(Cos(I(f1))),q2=Sqrt(Cos(I(f2)));
        D uu[2]={u0,u1};for(int sd=0;sd<2;sd++){D u=uu[sd];u=u>0?up(u*q1.h):up(u*q2.l);F[sd][m]=u;P[sd][m+1]=hi(I(P[sd][m])+I(u)*(I(f2)-I(f1)));}}
      D sc1=hi(Sqrt(I(c1)));
      auto cell=[&](int sd,int m,D c,D Bv)->D{D f1=f[m],f2=f[m+1],Fm=F[sd][m],Pm=P[sd][m],Pn=P[sd][m+1];I sn2=sq(Sin(I(min(f2,1.5707))));   // sup over [f1,f2] of c max(Pm+Fm(phi-f1),0)-C phi^2
        D C=lo(sn2/sq(I(f2))*(I(Bv)-I(bhi))*I(c2)); D C1=lo(sn2/sq(I(f2))*(I(Bv)-I(bhi)*min(1.0,up(sn2.h)))*I(c2));C=f2<1.5?C1:C;
        D v=max(hi(I(c)*I(max(Pm,0.0))-I(C)*sq(I(f1))),hi(I(c)*I(max(Pn,0.0))-I(C)*sq(I(f2))));
        if(Fm>0){D X=c*Fm/(2*C);if(X>f1-1e-12&&X<f2+1e-12)v=max(v,hi(I(c)*(I(Pm)-I(Fm)*I(f1))+sq(I(c)*I(Fm))/(I(4)*I(C))));}return v;};
      D cT=hi(I(Tmax)*I(0.5)*I(sc1));vector<pair<int,int>> act;bool big[2];
      for(int sd=0;sd<2;sd++){for(int m=0;m<Mc;m++)if((F[sd][m]>0||P[sd][m]>0)&&(!first||f[m+1]>ph1)){if(cell(sd,m,cT,Bt[nT-1])>0)act.push_back(make_pair(sd,m));}
        big[sd]=hi(I(cT)*I(max(P[sd][Mc],0.0))-I(c2)*I(B2))>0;                 // |sigma|>=1 has to be considered only if this is positive
        if(big[sd]&&(first||hi(I(Tb[0])*I(0.5)*I(sc1)*I(max(P[sd][Mc],0.0))-I(c2)*I(B2))>0)){printf("|sigma|>=1: positive value for small T or a, Psi %.4f a %.6f\n",P1,a1);return 1;}}
      if(first){if(!act.empty()){printf("box [0,a0]: positive value at Psi %.4f, phi %.5f\n",P1,f[act[0].second]);return 1;}a1=a2;continue;}
      D wt=hi(I(om)*(I(a2)-I(a1)));
      for(int t=0;t<nT;t++){D T=Tb[t],c=hi(I(T)*I(0.5)*I(sc1)),best=0;
        for(auto&q:act){int sd=q.first,m=q.second;
          if(t==0){D f1=f[m],f2=f[m+1];I sn2=sq(Sin(I(min(f2,1.5707))));D C=lo(sn2/sq(I(f2))*(I(Bt[0])-I(bhi)*I(min(1.0,sn2.h)))*I(c2)),r=m==0?F[sd][0]:max(hi(I(P[sd][m])/I(f1)),hi(I(P[sd][m+1])/I(f2)));
            if(r>0&&(m==0||up(c*r)>dn(C*f1)))best=max(best,hi(sq(I(r))*I(c1)/(I(16)*I(C))));}
          else best=max(best,cell(sd,m,c,Bt[t]));}
        if(t>0)for(int sd=0;sd<2;sd++)if(big[sd])best=max(best,hi(I(c)*I(max(P[sd][Mc],0.0))-I(c2)*(I(blo)-I(bhi)+I(4)*I(T)*I(hlo))));
        L[t]=hi(I(L[t])+I(wt)*I(best));}
      a1=a2;boxes++;}
    for(int t=0;t<nT;t++){D T=Tb[t];I sT=t==0?I(1):sq(I(T)),d=I(16)*(I(Bt[t])-I(bhi)),d2=I(16)*I(min(lo(I(Bt[t])-I(bhi)),B2));
      L[t]=hi(I(L[t])+sT*I(1.02)*sq(I(5.5)*K0)*I(a0)/(d*I(0.99))+sT*sq(K0*I(sA))*sq(PI)/(I(4)*d2)*I(4.01)/I(3)*(PI*I(0.5)-I(AE))*sq(PI*I(0.5)-I(AE)));}
    D r0,wT,wb=compare(Tb,L,pc,dp,smin,1,&r0,&wT);
    if(vb)printf("Psi [%.5f,%.5f] nT %d  T->0 %.4f  max %.4f at T=%.3f\n",P1,P2,nT,r0,wb,wT),fflush(stdout);
    worst=max(worst,wb);P1=P2;}
  printf("main: Psi from %.4f to %.7f, dP %g dA %g rA %g M %d: worst ratio %.5f, boxes (Psi,a) %ld\n",Pfrom,Pto,dP,dA,rA,M,worst,boxes);return 0;}
static I gg(I z){return z.h<=1?z:z-Sqrt(sq(z)-I(1));}
static int wallmode(int argc,char**argv,int sg){  // sg=+1: Psi near 0, sigma<0: argument alpha-kappa ; sg=-1: Psi near pi, argument alpha+kappa, small T
  D P0=atof(argv[2]),rA=atof(argv[3]);int M=atoi(argv[4]);const D ALE=20;I p0(P0),p02=sq(p0),p15=p0*Sqrt(p0);
  I S(0);for(int j=1;j<=200000;j++){I N=I(j)+I(0.5);D v=min(hi(I(2*j+1)*p02*I(0.5)),hi(I(1.0639)*Sqrt(N)*p15));S=S+I(v)/sq(N);}S=S+I(1.0639)*p15*I(2)/Sqrt(I(200000));D Sg=S.h;
  D B0=lo(BB*(I(1)-KAP)-I(2)*Sqrt(I(3))*I(0.15)*p0/I(3)-I(0.0188)*p0);
  D Tm=sg>0?hi(Sqrt(I(3))):hi(Tan(p0/I(3)));
  vector<D> Tb(1,sg>0?0.005:Tm);while(Tb.back()<Tm)Tb.push_back(min(Tb.back()*1.05,Tm));int nT=Tb.size();vector<D> L(nT,0.0);D al0=1e-3;
  for(D a1=al0;a1<ALE;){D a2=min(ALE,a1*(1+rA));if(a1<1&&a2>1)a2=1;D ca=lo(Cos(p0*I(a2))),ta=hi(Tan(p0*I(a2))/(p0*I(a2))),km=2.03*a2;
    vector<D> P(M+1,0.0),F(M),f(M+1);for(int m=0;m<=M;m++)f[m]=m==M?km:km*pow((D)m/M,1.5);D cx=lo(Cos(p0*I(km)/I(3)));
    for(int m=0;m<M;m++){D k1=f[m],k2=f[m+1],z1=sg>0?dn(a1-k2):dn(a1+k1),z2=sg>0?up(a2-k1):up(a2+k2),u=-1e9;
      if(z2>0){D b=max(z1,0.0);if(z2<=1)u=z2;else if(b>=1){I xx=p0*I(z2)*I(0.5),t=I(1)-sq(xx)/I(6);u=hi(gg(I(max(1.0,lo(I(b)*t)))));u=min(u,1.0);}else u=1;}
      if(z1<0){D y1=max(-z2,0.0),y2=-z1;D l;if(y2<=1)l=y1;else if(y1>=1)l=lo(gg(I(y2)));else l=min(y1,lo(gg(I(y2))));l=max(l,0.0);
        D un=hi(-((I(1)-p02/I(3))*I(l))*I(cx)+p02*I(0.25)*I(y2));u=max(u,un);}
      I e=p02*I(0.25)*(I(a2)+I(k2))+I(Sg)*(I(0.25)*I(a2)*I(ta)+I(0.0301)*I(k2)+I(0.18)*I(max(a2,k2)));
      F[m]=hi(I(u)+e);P[m+1]=hi(I(P[m])+I(F[m])*(I(k2)-I(k1)));}
    I xm=p0*I(km)/I(3);D C=lo(sq(Sin(xm)/xm)*I(B0)/I(9)),wt=hi((I(1)/sq(I(a1))+I(2)*p02)*(I(a2)-I(a1)));
    for(int t=0;t<nT;t++){D T=Tb[t],c=hi(I(T)*K0/(I(6)*Sqrt(I(ca)))),best=0;
      for(int m=0;m<M;m++){D k1=f[m],k2=f[m+1];if(F[m]<=0&&P[m]<=0)continue;
        if(t==0){D r=m==0?F[0]:max(hi(I(P[m])/I(k1)),hi(I(P[m+1])/I(k2)));if(r>0&&(m==0||up(c*r)>dn(C*k1)))best=max(best,hi(sq(K0*I(r)/I(6))/I(ca)/(I(4)*I(C))));}
        else{D v1=hi(I(c)*I(max(P[m],0.0))-I(C)*sq(I(k1))),v2=hi(I(c)*I(max(P[m+1],0.0))-I(C)*sq(I(k2)));best=max(best,max(v1,v2));
          if(F[m]>0){D X=c*F[m]/(2*C);if(X>k1-1e-12&&X<k2+1e-12)best=max(best,hi(I(c)*(I(P[m])-I(F[m])*I(k1))+sq(I(c)*I(F[m]))/(I(4)*I(C))));}}}
      L[t]=hi(I(L[t])+I(wt)*I(best));}
    a1=a2;}
  I e2=I(3)*p02+I(1.5)*I(Sg);
  for(int t=0;t<nT;t++){I s=t==0?I(1):sq(I(Tb[t])),k=s*sq(K0)/(I(16)*I(B0));L[t]=hi(I(L[t])+k*I(1.2)*I(al0)+k*I(1.2)*sq(e2)*I(ALE+3)+k*I(0.02));}
  // both sides are divided by Psi (by pi-Psi); sin Psi/Psi >= 1-P0^2/6
  D r0,wT,w=compare(Tb,L,I(0),hi(p0/I(3)),lo(I(1)-p02/I(6)),sg,&r0,&wT);
  printf("%s: P0 %g, Sigma_1 <= %.5f, B0 %.5f, T->0 %.4f, worst ratio %.5f at T=%.3f\n",sg>0?"wall":"wall2",P0,Sg,B0,r0,w,wT);return 0;}
int main(int argc,char**argv){
  if(argc>8&&!strcmp(argv[1],"main"))return mainmode(argc,argv);
  if(argc>4&&!strcmp(argv[1],"wall"))return wallmode(argc,argv,1);
  if(argc>4&&!strcmp(argv[1],"wall2"))return wallmode(argc,argv,-1);
  printf("see the header\n");return 1;}
