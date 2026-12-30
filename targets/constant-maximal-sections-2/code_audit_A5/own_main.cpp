// Curated by Paata Ivanisvili
// own_main.cpp : independent verification of inequality (I) of constructor_A5 (N110, Prop. 24).
//   int_0^{pi/2} cos^3 a (3+1/sin^2 a) E(psi,T,sin a) da  <  b sec(delta) Q(psi,delta),  T=tan(delta),
//   for all Psi=3psi in the given range and all 0<delta<=(pi-Psi)/3.
// Differences to the constructor's program: Legendre values by the positive cosine sum, G_X on boxes by plain
// interval evaluation, own bounds of the remainder (0.094/N^2, all j), M terms exactly, maximum over sigma cell by cell
// (no parabola), no chord in T: LHS(T_{i+1}) against RHS(T_i), own treatment of small T and of a<=a0.
// Rounding: double precision; every quantity gets an explicit inflation that dominates its rounding error (see comments).
// use: own_main L0 L1 [stepPsi_rel stepPsi_abs stepa_rel stepa_abs stepphi_rel stepphi_abs qT M]
//   L0,L1 : range of the distance of Psi to the nearer wall (0 or pi); both sides are treated.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<double> V;
static const double PI=3.14159265358979323846, K0=2/(PI*sqrt(3.0));
static const double TE=1e-9;     // covers all rounding errors in the upper bound of Phi-hat (tables 2e-12, M terms)
static const double UPR=1+1e-11, DNR=1-1e-11;
static double sq(double x){return x*x;}
static double rt(double x){return x>0?sqrt(x):0.0;}
// range of cos on [x,y], -pi*3/2-.. <= x<=y <= 2pi+..
static double cmax(double x,double y){ for(int k=-2;k<=2;k++){double p=2*k*PI; if(x-1e-12<=p&&p<=y+1e-12) return 1;} return min(1.0,max(cos(x),cos(y))+1e-14);}
static double cmin(double x,double y){ for(int k=-2;k<=2;k++){double p=(2*k+1)*PI; if(x-1e-12<=p&&p<=y+1e-12) return -1;} return max(-1.0,min(cos(x),cos(y))-1e-14);}
static double smax(double x,double y){return cmax(x-PI/2,y-PI/2);} // sin t = cos(t-pi/2)
static double smin(double x,double y){return cmin(x-PI/2,y-PI/2);}

static V g_;                      // g_k = binom(2k,k)/4^k
static void initg(int n){g_.assign(n+1,1.0);for(int k=1;k<=n;k++)g_[k]=g_[k-1]*(2*k-1)/(2.0*k);}
// P_n(sin a)=sum_k g_k g_{n-k} cos((n-2k)(pi/2-a)); cos(m(pi/2-a)) is +-cos(ma), +-sin(ma). C[m] must be filled.
static void fillC(double a,int n,V&C){C.resize(n+1);for(int m=0;m<=n;m++){double c=cos(m*a),s=sin(m*a);int r=m&3;C[m]=r==0?c:r==1?s:r==2?-c:-s;}}
static double leg(int n,const V&C){double S=0;for(int k=0;2*k<n;k++)S+=g_[k]*g_[n-k]*C[n-2*k];S*=2;if(n%2==0)S+=g_[n/2]*g_[n/2]*C[0];return S;}

// G_X(zeta)=2[g(S,p)-p^2 S] for 0<=zeta<=2pi, S=sin(zeta/2), p=sqrt((1-X)/2)=sin(Psi/2), g(S,p)=S-sqrt((S^2-p^2)_+)
// (for G_{-X}: p=cos(Psi/2)); G is odd.
struct Box{double a1,a2,b1,b2;}; // S-range [a1,a2] of the part zeta>=0 (a1>a2: empty), S-range [b1,b2] of |zeta| for the part zeta<=0
static void rng(double y1,double y2,double&s1,double&s2){s1=max(0.0,smin(y1/2,y2/2)-1e-15);s2=min(1.0,smax(y1/2,y2/2)+1e-15);}
static Box mk(double z1,double z2){Box b; z1-=1e-15; z2+=1e-15; b.a1=b.b1=1;b.a2=b.b2=0; if(z2>=0)rng(max(z1,0.0),z2,b.a1,b.a2); if(z1<=0)rng(max(-z2,0.0),-z1,b.b1,b.b2); return b;}
// H(S,p)=g(S,p)-p^2 S. For S<=p: (1-p^2)S. For fixed S it is convex in X=1-2p^2 on p<=S (minimum at p^2=S^2-1/(4S^2), value S-S^3-1/(4S)),
// zero at p=0, S-S^3 at p=S; for fixed p it increases for S<=p and decreases for S>=p. So sup and inf on a rectangle are explicit.
static inline double H(double S,double p){return S<=p?(1-p*p)*S:p*p*(1/(S+sqrt(S*S-p*p))-S);}
static inline double q3(double S){return S-S*S*S;}
static inline double sp(double S1,double S2,double p1,double p2){double r;
  if(S2<=p1)r=H(S2,p1); else if(S1>=p2)r=max(H(S1,p1),H(S1,p2));
  else {double a=max(S1,p1),b=min(S2,p2);const double m=0.57735026918962576;r=(a<=m&&m<=b)?q3(m):max(q3(a),q3(b));}
  return 2*r+1e-14*fabs(r)+1e-15*S2;}
static inline double inS(double S,double p1,double p2){double r=9; if(p2>=S)r=(1-p2*p2)*S; if(p1<S){double b=min(p2,S);r=min(r,min(H(S,p1),H(S,b)));double u=S*S-1/(4*S*S);if(u>p1*p1&&u<b*b)r=min(r,S-S*S*S-1/(4*S));} return r;}
static inline double in(double S1,double S2,double p1,double p2){double r=min(inS(S1,p1,p2),inS(S2,p1,p2));return 2*r-1e-14*fabs(r)-1e-15*S2;}
static inline double supG(const Box&b,double p1,double p2){double r=-9;if(b.a1<=b.a2)r=sp(b.a1,b.a2,p1,p2);if(b.b1<=b.b2)r=max(r,-in(b.b1,b.b2,p1,p2));return r;}
static inline double infG(const Box&b,double p1,double p2){double r=9;if(b.a1<=b.a2)r=in(b.a1,b.a2,p1,p2);if(b.b1<=b.b2)r=min(r,-sp(b.b1,b.b2,p1,p2));return r;}

int main(int argc,char**argv){
  double L0=atof(argv[1]),L1=atof(argv[2]);
  auto A=[&](int i,double d){return argc>i?atof(argv[i]):d;};
  double pr=A(3,.01),pa=A(4,.005),ar=A(5,.02),aa=A(6,.01),fr=A(7,.03),fa=A(8,.004),qT=A(9,1.03);int M=(int)A(10,60);
  initg(3*M+2);
  double glob=0,gP=0,gT=0; long nbox=0;
  for(double Lr=L0;Lr<L1;Lr*=2){ double Le=min(L1,2*Lr);
    // grids of this regime
    V a,f; double a0=.02*Lr,aK=1.53; a.push_back(a0); while(a.back()<aK){double s=min(a.back()*ar,aa);a.push_back(min(aK,a.back()+s));}
    double f0=1e-4*Lr; f.push_back(0);f.push_back(f0); while(f.back()<PI/2){double s=min(f.back()*fr,fa);double y=f.back()+s; if(y>=PI/2-1e-3)y=PI/2; f.push_back(y);}
    int K=a.size()-1,L=f.size()-1;
    // tables at the centres; w for sigma=+sin(phi); parity (-1)^{j+1}
    V ac(K),fc(L); for(int k=0;k<K;k++)ac[k]=(a[k]+a[k+1])/2; for(int l=0;l<L;l++)fc[l]=(f[l]+f[l+1])/2;
    vector<V> u(M+1,V(K)),ut(M+1,V(K)),w(M+1,V(L)),wt(M+1,V(L)); V C;
    // index K.. for the cell [0,a0] is not needed (analytic bound of the remainder there)
    for(int k=0;k<K;k++){fillC(ac[k],M,C);double r=sqrt(cos(ac[k]));for(int j=1;j<=M;j++){double N=j+.5;u[j][k]=r*leg(j,C);
        double q=sqrt(2/(PI*N)),c=cos(N*ac[k]),s=sin(N*ac[k]);int m=j&3;ut[j][k]=q*(m==0?c:m==1?s:m==2?-c:-s);}}
    for(int l=0;l<L;l++){fillC(fc[l],3*M+1,C);double r=sqrt(cos(fc[l]));for(int j=1;j<=M;j++){double N=j+.5;w[j][l]=r*leg(3*j+1,C);
        double q=sqrt(2/(3*PI*N)),c=cos(3*N*fc[l]),s=sin(3*N*fc[l]);int m=j&3;wt[j][l]=q*(m==0?s:m==1?c:m==2?-s:-c);}} // sin(3N phi+j pi/2)
    vector<Box> zm((K+1)*L),zp((K+1)*L); // row K = cell [0,a0]
    for(int k=0;k<=K;k++){double x1=k<K?a[k]:0,x2=k<K?a[k+1]:a0;for(int l=0;l<L;l++){zm[k*L+l]=mk(x1-3*f[l+1],x2-3*f[l]);zp[k*L+l]=mk(x1+3*f[l],x2+3*f[l+1]);}}
    V om(K); auto W=[](double x){double s=sin(x);return 2*s-1/s-s*s*s;}; for(int k=0;k<K;k++)om[k]=(W(a[k+1])-W(a[k]))*(1+1e-10);
    V s2(L+1),s4(L+1),cf(L+1); for(int l=0;l<=L;l++){double s=l==L?1:sin(f[l]);s2[l]=s*s*(1-1e-14);s4[l]=s*s*s*s*(1+1e-14);cf[l]=l==L?0:sqrt(cos(f[l]));}
    V sf(L+1);for(int l=0;l<=L;l++)sf[l]=l==L?1:sin(f[l]); V tanf(L); for(int l=0;l<L;l++)tanf[l]=l==L-1?1e300:tan(f[l+1])*(1+1e-13);
    double rworst=0,rP=0,rT=0; long nb=0;
    vector<double> Dm((K)*(size_t)L*2),Nl(L),Eo(L),Ee(L),r0;
    for(double Pd=Lr;Pd<Le;){ double st=min(Pd*pr,pa);double Pe=min(Le,Pd+st);
      for(int side=0;side<2;side++){
        double P1=side?PI-Pe-1e-15:Pd,P2=side?PI-Pd+1e-15:Pe; if(side==1&&Pd>PI/2-1e-9)continue; if(P2>PI)P2=PI;
        double Pc=(P1+P2)/2,rP2=(P2-P1)/2*(1+1e-12)+1e-15; nb++;
        double X1=cos(P2)-1e-15,X2=cos(P1)+1e-15,psi=Pc/3; double p1=sin(P1/2)*(1-1e-14)-(side?1e-15:0),p2=sin(P2/2)*(1+1e-14),q1=side?sin(Pd/2)*(1-1e-14):cos(P2/2)*(1-1e-14),q2_=side?sin(Pe/2)*(1+1e-14):cos(P1/2)*(1+1e-14);
        double smn=min(sin(P1),sin(P2))*(1-1e-13),smx=(P1<=PI/2&&PI/2<=P2)?1:max(sin(P1),sin(P2))*(1+1e-13);
        double b1=3./16*smn*DNR,b2=3./16*smx*UPR,be=3/(4*PI)*(1-.4*cos(2*Pc))-.191*rP2-1e-14;
        double hc=(1-cos(Pc))/8-3/(4*PI)*(psi-sin(2*Pc)/15),h=hc-.4*rP2/3-1e-14; // lower bound of h
        double Tm=tan((PI-P1)/3)*UPR;
        // v_j at the centre, bounds
        V CC;CC.resize(M+2);for(int m=0;m<=M+1;m++)CC[m]=cos(m*Pc);
        V v(M+1),PL(M+2);for(int n=0;n<=M+1;n++)PL[n]=leg(n,CC);
        double om1=2*sq(sin((side?Pe:min(P2,PI-P1))/2))*UPR,ct=1/tan(min(Pd,PI/2))*UPR; if(Pe>PI/2)om1=1;
        // |v_j|<=(2j+1)(1-|X|) and |v_j|<=2N/(N^2-1/4) sqrt(2 sinPsi/(pi N)) [N+0.225/N+|cot Psi|] (energy of sqrt(sin) P_j)
        auto vb=[&](double N){return min(2*N*om1,2*N/(N*N-.25)*sqrt(2*smx/(PI*N))*(N+.225/N+ct))*UPR;};
        double S1=0,S2=0,S3=0,S4=0,Z2=0,Z3=0,q2=0,q3=0; // S_p=sum_{j<=M}|v_j|/N^p, Z_p same with |v_j'|, q_p tails j>M
        double T1=0; // tail of sum |v_j|/N
        for(int j=1;j<=M;j++){double N=j+.5;v[j]=PL[j-1]-PL[j+1];double vp=min(2*N*smx,sqrt(8*N*smx/PI));double av=min(fabs(v[j])+rP2*vp+1e-11,vb(N));
          S1+=av/N;S2+=av/(N*N);S3+=av/(N*N*N);S4+=av/(N*N*N*N);Z2+=vp/(N*N);Z3+=vp/(N*N*N);}
                int J=20000;for(int j=M+1;j<=J;j++){double N=j+.5;double av=vb(N);T1+=av/N;q2+=av/(N*N);q3+=av/(N*N*N);}
        {double cw=2*sqrt(2*smx/PI)*(1+(1+ct)/J)*(1+1e-8);double y=J+.5;T1+=2*cw/sqrt(y);q2+=cw/(1.5*pow(y,1.5));q3+=cw/(2.5*pow(y,2.5));} // sum_{N>J+1/2} N^{-p-1/2}<=int
        double kmax=K0*(S1+T1)*(1+1e-9);          // |Phi-hat| <= K0 sum|v_j|/N
        // --- cell [0,a0] -------------------------------------------------------------
        double Pp=min(P1,PI-P2); int ls=0; while(ls+1<=L&&a0+3*f[ls+1]<=Pp*(1-1e-12))ls++; // a0+3phi_* <= Psi'
        double fs=f[ls],ta0=tan(a0),tfs=tan(fs);
        double Q1=S1+T1,Q2=S2+q2; // sums over all j
        double e1=K0*(.1045*Q2+(ta0/4+tfs/12)*Q1), rtj=0; // sum|v_j|(r_j+t_j)
        rtj=(.094+ta0/4)*(.0105+tfs/12)*Q2;               // sum |v_j| r_j t_j <= (since N>=1) crude
        double e2=3*(e1+K0*rtj);
        double Xm=max(-X1,0.0),c1=K0+e1,c2=3*K0*Xm+e2;
        double Bs=min(be,be+2*h*Tm)-b2*sq(sin(fs))-Tm*c2*sq(fs/sin(fs))/(4*sqrt(cos(a0)));
        if(!(Bs>0)){printf("FAIL Bs Psi %.5f\n",Pc);return 1;}
        double small=sq(c1)/(16*Bs*cos(a0)*cos(fs))*a0*(1+3*a0*a0)*sq(a0/sin(a0))*UPR; // times T^2
        {double D[2];D[0]=D[1]=(c1*a0*fs+c2*fs*fs/2)/(2*sqrt(cos(a0)))*UPR; double ca=1/(2*sqrt(cos(a0)))*UPR; double hh=min(h,0.0);
         auto lim=[&](int l){return (2*hh*s2[l]+(be*s2[l]-b2*s4[l])/Tm)*DNR-1e-15;}; // h<0 worst; for h>0 use 0
         for(int l=ls;l<L;l++){double tt=tanf[l];double er=K0*min(2*Q1,.1045*(S3+q3)+(ta0/4+tt/12)*Q2);
           double Um=K0*(supG(zm[K*L+l],p1,p2)+supG(zp[K*L+l],q1,q2_))+er+TE, Up=-K0*(infG(zp[K*L+l],p1,p2)+infG(zm[K*L+l],q1,q2_))+er+TE;
           Um=min(Um,kmax);Up=min(Up,kmax); if(l==L-1)Um=Up=kmax; double U[2]={Um,Up};
           for(int c=0;c<2;c++){double Dn=D[c]+(U[c]>=0?U[c]*cf[l]*ca:U[c]*cf[l+1]/2)*(f[l+1]-f[l])+1e-16;
             double mx=max(D[c],Dn); if(!(mx<=min(lim(l),lim(l+1)))&&!(l==ls&&mx<=0)){printf("FAIL sign Psi %.5f phi %.5f c %d: %g > %g (Tm %g)\n",Pc,f[l],c,mx,min(lim(l),lim(l+1)),Tm);return 1;}
             D[c]=Dn;}}
         for(int c=0;c<2;c++)if(!(D[c]-4*hh<(be-b2)/Tm)){printf("FAIL sign1\n");return 1;}}
        // --- cells k ------------------------------------------------------------------
        double T0=min(Tm,.04*Lr*(be-b2)/kmax); double Bp=be-b2+2*min(h,0.0)*T0; if(!(Bp>0)){printf("FAIL Bp\n");return 1;}
        double lim0=0; V D1(2*K),kc(L),U0(K);
        for(int k=0;k<K;k++){
          fill(Eo.begin(),Eo.end(),0.0);fill(Ee.begin(),Ee.end(),0.0);
          for(int j=1;j<=M;j++){double x=v[j]*u[j][k],y=v[j]*ut[j][k];double*E=(j&1)?Eo.data():Ee.data();const double*p=w[j].data(),*q=wt[j].data();
            for(int l=0;l<L;l++)E[l]+=x*p[l]-y*q[l];}
          double tt=tan(a[k+1])*(1+1e-13),ra=(a[k+1]-a[k])/2*(1+1e-12)+1e-15,caM=1/(2*sqrt(cos(a[k+1])))*UPR,cam=1/(2*sqrt(cos(a[k])))*DNR;
          double D[2]={0,0};double*d0=&Dm[(size_t)k*2*L],*d1=d0+L; double kap=0,k1=-1; int l1=-1;
          double need=T0*kmax*(PI/4)/sqrt(cos(a[k+1]))*UPR;
          for(int l=0;l<L;l++){double tf=tanf[l],tg=min(tf,1e6),rf=(f[l+1]-f[l])/2*(1+1e-12)+1e-15,co=tt/4+tg/12;
            double R=K0*(rP2*(.1045*Z3+co*Z2)+(ra+3*rf)*(.1045*S2+co*S1)+3*rf*(.001*S4+(.0079*tg+.0027*tt)*S3+tt*tg/48*S2)+.1045*q3+co*q2)*(1+1e-12);
            double Um=K0*(supG(zm[k*L+l],p1,p2)+supG(zp[k*L+l],q1,q2_))+(Eo[l]-Ee[l])+R+TE;
            double Up=-K0*(infG(zp[k*L+l],p1,p2)+infG(zm[k*L+l],q1,q2_))-(Eo[l]+Ee[l])+R+TE;
            Um=min(Um,kmax);Up=min(Up,kmax); if(l==L-1)Um=Up=kmax;
            kap=max(kap,max(Um,Up)); kc[l]=kap; if(l==0)U0[k]=kap; if(l1<0&&Bp*sf[l+1]*DNR>=need){l1=l+1;k1=kap;}
            double g=f[l+1]-f[l];
            double a0m=D[0]+(Um>=0?Um*cf[l]*caM:Um*cf[l+1]*cam)*g, a0p=D[1]+(Up>=0?Up*cf[l]*caM:Up*cf[l+1]*cam)*g;
            a0m+=fabs(a0m)*1e-14;a0p+=fabs(a0p)*1e-14;
            d0[l]=max(D[0],a0m)*(1+0.0);d1[l]=max(D[1],a0p); d0[l]+=fabs(d0[l])*1e-13; d1[l]+=fabs(d1[l])*1e-13; D[0]=a0m;D[1]=a0p;}
          D1[2*k]=D[0]+fabs(D[0])*1e-13;D1[2*k+1]=D[1]+fabs(D[1])*1e-13;
          for(int it=0;it<40&&l1>1;it++){ // for phi<=phi_1: T D<=T k1 sigma/(2 sqrt(cos a cos phi_1)), so only B' sigma<= T k1/(2 sqrt..) matters
            double nd=T0*k1/(2*sqrt(cos(a[k+1])*cos(f[l1])))*UPR; int m=l1; while(m>1&&Bp*sf[m-1]*DNR>=nd)m--; if(m==l1)break; l1=m;k1=kc[l1-1];}
          if(l1<0){ // no admissible phi_1: use crude bound with kmax and phi up to pi/2
            lim0+=om[k]*sq(kmax*PI/2)/(16*cos(a[k+1])*min(Bp,be-b2+4*min(h,0.0)*T0));}
          else {double B=min(be,be+2*h*T0)-b2*sq(sin(f[l1])); lim0+=om[k]*sq(k1)/(16*cos(a[k+1])*cos(f[l1])*B);
            // |sigma|>=1 for T<=T0: T kmax*1.2/(2 sqrt cos a) <= beta-b+4hT
            if(!(T0*kmax*1.2/(2*sqrt(cos(a[k+1])))<=be-b2+4*min(h,0.0)*T0))lim0+=om[k]*sq(kmax*1.2)/(16*cos(a[k+1])*(be-b2+4*min(h,0.0)*T0));}
        }
        auto last=[&](double T){double B=min(be-b2+2*min(h,0.0)*T,be-b2+4*min(h,0.0)*T); if(!(B>0)){printf("FAIL last\n");exit(1);}
          return sq(kmax*PI/2)/(16*B)*(3+1/sq(sin(aK)))*pow(PI/2-aK,3)/3*UPR;}; // times T^2
        // right side, lower bound; c6=cos 6psi=cos 2Psi, s6=sin 2Psi
        double c6=cos(2*Pc)-2*rP2-1e-14,s6=sin(2*Pc)+2*rP2+1e-14;
        auto rhs=[&](double T){double d=atan(T)*(1-1e-15);double z1=sq(sin(d/2)/(d/2)),z2=4*sin(3.5*d)*sin(2.5*d)/(d*d),z3=d<.05?72*d:2*(6*sin(d)-sin(6*d))/(d*d)+1e-11;
          double q=319./320*z1+3./320*((c6>=0||z2<0? (z2>=0?c6*z2:(c6+4*rP2+2e-14)*z2):c6*z2)-max(s6,0.0)*z3); return b1/cos(d)*d*d/2*q*DNR;};
        double d0_=atan(T0),qq=319./320*(1-d0_*d0_/12)+3./320*(c6>=0?c6*(35-108*d0_*d0_):c6*(35+d0_*d0_/12))-3./320*max(s6,0.0)*72*d0_;
        double R0=b1/2*qq*sq(1-T0*T0/3)*DNR;
        double rr=(lim0+small+last(T0))*UPR/R0,rrT=0; if(!(R0>0)){printf("FAIL R0\n");return 1;}
        for(double T=T0;T<Tm;){double Tn=min(Tm,T*qT);
          double bT=be+2*h*Tn; for(int l=0;l<L;l++)Nl[l]=min(bT*s2[l]-b2*s4[l],bT*s2[l+1]-b2*s4[l+1])*(1-1e-13)-1e-300;
          double B0=bT-b2*s2[1]*1.0001; if(!(B0>0)){printf("FAIL B0\n");return 1;} double S=0; for(int k=0;k<K;k++){const double*d0=&Dm[(size_t)k*2*L],*d1=d0+L;double A0=Tn*U0[k]/(2*sqrt(cos(a[k+1])*cos(f[1])))*UPR,m=(A0>2*B0*sf[1]?A0*sf[1]-B0*sq(sf[1])*DNR:sq(A0)/(4*B0));
            #pragma omp simd reduction(max:m)
            for(int l=1;l<L;l++){double x=Tn*d0[l]-Nl[l],y=Tn*d1[l]-Nl[l];double z=x>y?x:y;m=m>z?m:z;}
            double e=max(D1[2*k],D1[2*k+1])*Tn-(be-b2)-4*h*Tn; m=max(m,e); S+=om[k]*m;}
          S=(S+(small+last(Tn))*Tn*Tn)*UPR; double rh=rhs(T); if(!(rh>0)){printf("FAIL rhs\n");return 1;} double q=S/rh; if(q>rr){rr=q;rrT=Tn;} T=Tn;}
        if(rr>rworst){rworst=rr;rP=Pc;rT=rrT;}
        if(getenv("VERB"))printf("  Psi %.5f T0 %.5f ratio %.4f at T %.4f  (T->0: %.4f) Tm %.4f small %.4f last %.4f\n",Pc,T0,rr,rrT,(lim0+small+last(T0))/R0,Tm,small/R0,last(T0)/R0);
      }
      Pd=Pe;}
    printf("distance to the wall [%.5f,%.5f]: %ld Psi-boxes, %d a-cells, %d phi-cells: largest quotient %.4f at Psi=%.4f T=%.4f\n",Lr,Le,nb,K,L,rworst,rP,rT);fflush(stdout);
    if(rworst>glob){glob=rworst;gP=rP;gT=rT;} nbox+=nb*K;
  }
  printf("RESULT: distance to the walls %.5f..%.5f, both sides: largest quotient %.4f at Psi=%.4f, T=%.4f; %ld boxes (Psi,a)\n",L0,L1,glob,gP,gT,nbox);
}
