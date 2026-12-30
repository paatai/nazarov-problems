// Curated by Paata Ivanisvili
// N121, audit of constructor_A.md, Theorem 2 (d=4): independent interval proof of the final inequality (2.3) for all 0<rho<=2 and all concave sigma:[0,1]->[0,1] with max sigma=1 (T>rho/2 may be assumed for rho>=.08).
// Written from the text (estimates (a)-(d), Lemma 2.1), not from the programs.  Own arithmetic: rounding mode "upward", negative lower ends stored.  Closed forms for d=4: c_*=2-4/pi, C_*=5-4/pi-3pi/4,
// k'E|G|=(3pi-9)/2, k'sqrt(pi/2)=pi-3.  Own table of nu (NC cells), own table for the inverse of T, own nodes:  region S: rho<=.1, sigma(rho*e), e=0,.2,.6,1.2,2.4;  region L: rho>=.08, T>=.04, sigma(xT), x=0,.07,.22,.5.
// Upper envelopes: in every cell NS sub-cells, in each of them one of the admissible lines.  g++ -O2 -frounding-math -ffp-contract=off theorem2_own.cpp -o own2 ; ./own2 S ; ./own2 L
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
using namespace std; typedef double D;
struct I{D n,h;I(D x=0):n(-x),h(x){}I(D l,D u,int):n(-l),h(u){}D lo()const{return -n;}};
static inline I operator+(I a,I b){I r;r.n=a.n+b.n;r.h=a.h+b.h;return r;} static inline I operator-(I a){I r;r.n=a.h;r.h=a.n;return r;} static inline I operator-(I a,I b){return a+(-b);}
static inline I operator*(I a,I b){I r;D al=-a.n,bl=-b.n;r.h=max(max(al*bl,al*b.h),max(a.h*bl,a.h*b.h));r.n=max(max(a.n*bl,a.n*b.h),max((-a.h)*bl,(-a.h)*b.h));return r;}
static inline I operator/(I a,I b){I r;if(!(b.lo()>0)){printf("division\n");fflush(stdout);_Exit(3);}r.h=1/b.lo();r.n=(-1.)/b.h;return a*r;}
static D nearest(D(*f)(D),D x){fesetround(FE_TONEAREST);D r=f(x);fesetround(FE_UPWARD);return r;} static I ball(D v,D e){return I(-((-v)+e),v+e,0);}
static const I PI(3.141592653589793,3.1415926535897936,0); static I CS,C3,KE,KM; static const int NC=36,NS=3; static D mlo[NC],chi[NC]; static vector<D> At,Tt;
static D cbrt_lo(D x){if(!(x>0))return 0;D c=nearest(cbrt,x);while(c*c*c>x)c*=(1-1e-15);return c;}                       // c*c*c is rounded upward, so c^3<=x
static void init(){CS=I(2)-I(4)/PI;C3=(I(5)-I(4)/PI-I(.75)*PI)/I(3);KE=I(1.5)*PI-I(4.5);KM=PI-I(3);
  auto sc=[&](int j,I&s,I&c,I&s4){D x=M_PI*j/(2.*NC);s=ball(nearest(sin,x),2e-15);c=ball(nearest(cos,x),2e-15);s4=ball(nearest(sin,4*x),6e-15);if(j==0){s=I(0);c=I(1);s4=I(0);}if(j==NC){s=I(1);c=I(0);s4=I(0);}};
  for(int j=0;j<NC;j++){I s0,c0,q0,s1,c1,q1;sc(j,s0,c0,q0);sc(j+1,s1,c1,q1);I f=I(2)/PI,t(1./3-1e-16,1./3+1e-16,0);auto F=[&](I s,I c){return KE*(s-s*s*s*t)-c*c*c*c;};auto G=[&](I c,I q){return -(q*I(.125))-KE*c*c*c*t;};
    mlo[j]=(f*(F(s1,c1)-F(s0,c0))).lo();chi[j]=(f*(PI*I(.25)/I(NC)+G(c1,q1)-G(c0,q0))).h;}                                    // int of phi/2: (pi/2/NC)/2
  for(D a=1e-6;a<60;a*=1.0015){D A=1+a;I X=I(A)*I(A)-I(1);D s=sqrt(X.h),l=nextafter(sqrt(max(X.lo(),0.)),0);l=nextafter(l,0);I al(l,s,0);I at(ball(nearest(atan,al.lo()),4e-16).lo(),ball(nearest(atan,al.h),4e-16).h,0);D v=((al-at+KM*(I(A)-I(1)))/(I(2)*PI)).lo();
    if(!Tt.empty()&&v<Tt.back())v=Tt.back();At.push_back(A);Tt.push_back(v);}}                                                 // Tt[k] <= T(At[k]), nondecreasing
static D Aup(D v){if(v<=0)return 1;size_t k=lower_bound(Tt.begin(),Tt.end(),v)-Tt.begin();if(k==Tt.size()){printf("A table\n");_Exit(3);}return At[k];}   // T(A)<=v implies A<=At[k]
// ---- envelopes: nodes e[0..J], bounds l,u ; L lower chord, V upper line on every sub-cell (exact doubles at the ends)
struct Env{int J;D U2[8],U3[8],L2[8];struct Sub{I w;D l0,l1,v0,v1;}s[8][NS];};
static const D TF[NS+1]={0,1./3,2./3,1};
static void envelopes(int J,const D*e,const D*l,const D*u,bool mono,Env&E){E.J=J;for(int i=0;i<J;i++){I d=I(e[i+1])-I(e[i]),ra,rb;bool a=i>0,b=i+2<=J;if(a)ra=d/(I(e[i])-I(e[i-1]));if(b)rb=d/(I(e[i+2])-I(e[i+1]));D U2=0,U3=0,cst=mono?min(1.,u[i+1]):1.;
    for(int k=0;k<NS;k++){D b0=cst,b1=cst,t0=TF[k],t1=TF[k+1];auto tr=[&](D x,D y){x=max(0.,x);y=max(0.,y);if(x+y<b0+b1){b0=x;b1=y;}};
      if(a){I q=(I(u[i])-I(l[i-1]))*ra;tr((I(u[i])+q*I(t0)).h,(I(u[i])+q*I(t1)).h);} if(b){I q=(I(u[i+1])-I(l[i+2]))*rb;tr((I(u[i+1])+q*(I(1)-I(t0))).h,(I(u[i+1])+q*(I(1)-I(t1))).h);}
      Env::Sub&S=E.s[i][k];S.w=(I(t1)-I(t0))*d;S.v0=b0;S.v1=b1;S.l0=max(0.,(I(l[i])+(I(l[i+1])-I(l[i]))*I(t0)).lo());S.l1=max(0.,(I(l[i])+(I(l[i+1])-I(l[i]))*I(t1)).lo());
      if(b0>1&&b1>1)S.v0=S.v1=b0=b1=1; U2+=S.w.h*((b0*b0+b0*b1+b1*b1)/3);U3+=S.w.h*((b0+b1)*(b0*b0+b1*b1)/4);}
    E.U2[i]=U2;E.U3[i]=U3;E.L2[i]=(d*(I(l[i])*I(l[i])+I(l[i])*I(l[i+1])+I(l[i+1])*I(l[i+1]))/I(3)).lo();}}
static D poly3(const D*X,const D*F,int n){int st[12],m=0;for(int i=0;i<n;i++){while(m>1&&(F[st[m-1]]-F[st[m-2]])*(X[i]-X[st[m-2]])<=(F[i]-F[st[m-2]])*(X[st[m-1]]-X[st[m-2]]))m--;st[m++]=i;}
  I g(0);for(int i=0;i+1<m;i++){I a(F[st[i]]),b(F[st[i+1]]);g=g+(I(X[st[i+1]])-I(X[st[i]]))*(a+b)*(a*a+b*b)*I(.25);}return g.lo();}                  // int L^3 for a polygon through some of the points
static bool conc(int J,const D*e,D*l,D*u,bool mono){const D z=1e-12;for(int it=0;it<2;it++)for(int i=0;i<=J;i++){u[i]=min(u[i],1.);if(mono){if(i<J)u[i]=min(u[i],u[i+1]);if(i)l[i]=max(l[i],l[i-1]);}
    for(int a=0;a<i;a++)for(int c=i+1;c<=J;c++){D t=(e[i]-e[a])/(e[c]-e[a]);l[i]=max(l[i],l[a]+(l[c]-l[a])*t-z);}
    for(int c=i+1;c<J;c++)for(int a=c+1;a<=J;a++)u[i]=min(u[i],u[c]+(u[c]-l[a])*(e[c]-e[i])/(e[a]-e[c])+z);for(int c=1;c<i;c++)for(int a=0;a<c;a++)u[i]=min(u[i],u[c]+(u[c]-l[a])*(e[i]-e[c])/(e[c]-e[a])+z);
    if(l[i]>u[i])return false;}return true;}
static long nb=0,nok=0,nfail=0;static D worst=9; 
#ifndef MARGIN
#define MARGIN 1e-7
#endif
static const D MARG=MARGIN;
// ---- region S
static const int JS=4;static const D eS[JS+1]={0,.2,.6,1.2,2.4}; struct BS{D r0,r1,P0,P1,l[JS+1],u[JS+1];};
static D evalS(const BS&b){D M=0;{I s(0);for(int j=0;j<NC;j++){D m=0;for(int i=0;i<=JS;i++)m=max(m,(I(mlo[j])*I(b.l[i])-I(chi[j])*I(eS[i])).lo());s=s+I(m);}M=s.lo();}
  Env E;envelopes(JS,eS,b.l,b.u,false,E);D su=0;for(int i=0;i<JS;i++)su+=E.U2[i];D N2=((I(1)-I(b.r0)*I(eS[JS]))*I(b.P1)).h+b.r1*su;D r=min(1.,(I(1.125)-I(.125)/I(N2)).h);I R=C3*I(r);D best=(I(M)-R).lo();if(best>MARG)return best;
  D Pi[JS+1];Pi[JS]=((I(1)-I(b.r1)*I(eS[JS]))*I(b.P0)).lo();for(int i=JS-1;i>=0;i--)Pi[i]=(I(Pi[i+1])+I(b.r0)*I(E.L2[i])).lo();D g=0,A=1e300;
  for(int it=0;it<10;it++){D B=(R-CS*I(g)).h,An=B<=0?1:Aup(b.r1*B);if(An>=A)break;A=An;D y=0,f[JS+1],q[JS+1];f[0]=1;q[0]=0;for(int k=1;k<=JS;k++){y+=A*E.U2[k-1]+((I(2)*I(b.r1)*I(E.U3[k-1]))/(I(1)-I(b.r1)*I(eS[k]))).h;f[k]=cbrt_lo((I(Pi[k])/(I(Pi[k])+I(b.r1)*I(y))).lo());q[k]=(I(y)/(I(Pi[k])+I(b.r0)*I(y))).h;}
    for(int K=1;K<=JS;K++)g=max(g,(I(poly3(eS,f,K+1))-I(.25)*(I(q[K])+I(eS[K]))).lo());best=max(best,(I(M)+CS*I(g)-R).lo());if(best>MARG)return best;}return best;}
static void recS(BS b,int dep){nb++;if(!conc(JS,eS,b.l,b.u,false))return;D H=b.r1*eS[JS];if(b.u[JS]<1-H-1e-9)b.P0=max(b.P0,.33333333);b.P0=max(b.P0,(1-H)*(1-H)/3-1e-9);if(b.P0>b.P1)return;D m=evalS(b);if(m>MARG){nok++;worst=min(worst,m);return;}
  if(dep>70){if(nfail++<5)printf("FAIL S rho [%g,%g] P [%g,%g] margin %g\n",b.r0,b.r1,b.P0,b.P1,m);return;}D w=2*(b.r1-b.r0);int k=0;D v=.45*(b.P1-b.P0);if(v>w)w=v,k=1;for(int i=0;i<=JS;i++){D c=(i?eS[i]-eS[i-1]:0)+(i<JS?eS[i+1]-eS[i]:0);v=(.2+.3*min(c,1.))*(b.u[i]-b.l[i]);if(v>w)w=v,k=2+i;}
  BS x=b,y=b;D*p=k==0?&x.r1:k==1?&x.P1:&x.u[k-2],*q=k==0?&y.r0:k==1?&y.P0:&y.l[k-2];D c=(*p+*q)/2;*p=c;*q=c;recS(x,dep+1);recS(y,dep+1);}
// ---- region L
static const int JL=4;static const D xL[JL+1]={0,.07,.22,.5,1}; struct BL{D r0,r1,T0,T1,P0,P1,l[JL+1],u[JL+1];};
static D evalL(const BL&b){I q=I(b.T1)/I(b.r0);D M;{I s(0);for(int j=0;j<NC;j++){D m=0;for(int i=0;i<=JL;i++)m=max(m,(I(mlo[j])*I(b.l[i])-I(chi[j])*I(xL[i])*q).lo());s=s+I(m);}M=s.lo();}
  Env E;envelopes(JL,xL,b.l,b.u,true,E);
  auto good=[&](D r){D t=0;for(int i=0;i<JL;i++)for(int k=0;k<NS;k++){const Env::Sub&S=E.s[i][k];I a(S.l0),c(S.l1);D f=((a+c)*(a*a+c*c)*I(.25)-I(r)*(a*a+a*c+c*c)/I(3)).h,um=max(S.v0,S.v1),lm=max(S.l0,S.l1),e=um*um+um*lm+lm*lm+(-r)*(-((-min(S.v0,S.v1))-min(S.l0,S.l1)));
      D g=f;if(e>0)g+=(max(0.,S.v0-S.l0)+max(0.,S.v1-S.l1))/2*e;t+=g>=0?S.w.h*g:-S.w.lo()*(-g);}
    for(D T:{b.T0,b.T1})for(D P:{b.P0,b.P1})if((I(T)*I(t)+(I(1)-I(T))*((I(1.125)-I(r))*I(P)-I(.125))).h>0)return false;return true;};                            // all rounded upward: int sigma^3 <= r int sigma^2 on the whole box
  D r=1;if(good(1)){D lo=.5;for(int it=0;it<14;it++){D m=(lo+r)/2;if(good(m))r=m;else lo=m;}}I R=C3*I(r);D best=(I(M)-R).lo();if(best>MARG)return best;
  D Pi[JL+1];Pi[JL]=((I(1)-I(b.T1))*I(b.P0)).lo();for(int i=JL-1;i>=0;i--)Pi[i]=(I(Pi[i+1])+I(b.T0)*I(E.L2[i])).lo();D g=0,A=1e300;
  for(int it=0;it<10;it++){D An=Aup((I(b.r1)*R-CS*I(g)).h);if(An>=A)break;A=An;D X[JL+3],F[JL+3];int n=1;X[0]=0;F[0]=1;D Y=0;for(int k=1;k<=JL;k++){D one=(I(1)-I(b.T1)*I(xL[k])).lo();if(one<1e-6||!(Pi[k]>0))break;Y+=b.T1*(A*E.U2[k-1]+2*b.r1*E.U3[k-1]/one);X[n]=(I(b.T0)*I(xL[k])).lo();F[n]=cbrt_lo((I(Pi[k])/(I(Pi[k])+I(Y))).lo());n++;}
    X[n]=1;F[n]=0;n++;g=max(g,(I(poly3(X,F,n))-I(.25)).lo());best=max(best,(I(M)+CS*I(g)/I(b.r1)-R).lo());if(best>MARG)return best;}return best;}
static void recL(BL b,int dep){nb++;for(int i=0;i<JL;i++)b.l[i]=max(b.l[i],xL[i]-1e-12);if(!conc(JL,xL,b.l,b.u,true))return;if(b.T1<=b.r0/2)return;D m=evalL(b);if(m>MARG){nok++;worst=min(worst,m);return;}
  if(dep>70){if(nfail++<5)printf("FAIL L rho [%g,%g] T [%g,%g] P [%g,%g] margin %g\n",b.r0,b.r1,b.T0,b.T1,b.P0,b.P1,m);return;}D w=.35*log(b.r1/b.r0);int k=0;D v=.35*log(b.T1/b.T0);if(v>w)w=v,k=1;v=(.45*(1-(b.T0+b.T1)/2)+.02)*(b.P1-b.P0);if(v>w)w=v,k=2;for(int i=0;i<JL;i++){D c=(i?xL[i]-xL[i-1]:0)+xL[i+1]-xL[i];v=(.22+.45*c)*(b.u[i]-b.l[i]);if(v>w)w=v,k=3+i;}
  BL x=b,y=b;D*p=k==0?&x.r1:k==1?&x.T1:k==2?&x.P1:&x.u[k-3],*q=k==0?&y.r0:k==1?&y.T0:k==2?&y.P0:&y.l[k-3];D c=(*p+*q)/2;*p=c;*q=c;recL(x,dep+1);recL(y,dep+1);}
int main(int c,char**v){fesetround(FE_UPWARD);init();D m0=0,c0=0;for(int j=0;j<NC;j++)m0+=mlo[j],c0+=chi[j];if(v[1][0]=='S'){printf("nu mass %.9f, first moment %.9f, C_*/3 %.9f\n",m0,c0,C3.h);const int n=5;for(int i=0;i<n;i++){BS b;b.r0=.1*i/n;b.r1=i==n-1?.1:.1*(i+1)/n;if(i){fesetround(FE_UPWARD);b.r0=nextafter(b.r0,0);}b.P0=.18;b.P1=1;for(int k=0;k<=JS;k++)b.l[k]=0,b.u[k]=1;recS(b,0);}
    printf("region S, 0<rho<=.1: %s, %ld boxes, %ld accepted, %ld failures, smallest accepted margin %.2g\n",nfail?"NOT PROVED":"PROVED",nb,nok,nfail,worst);}
  else{I a(0);for(int j=0;j<NC;j++)a=a+I(max(0.,(I(mlo[j])-I(chi[j])/I(2)).lo()));printf("T<=rho/2: int M dnu/rho >= %.6f > C_*/3 = %.6f: %s\n",a.lo(),C3.h,a.lo()>C3.h?"yes":"NO");if(!(a.lo()>C3.h))nfail++;
    const int n=12;for(int i=0;i<n;i++){BL b;b.r0=i==0?.08:.08*pow(25.,i/(D)n)*(1-1e-12);b.r1=i==n-1?2.:.08*pow(25.,(i+1)/(D)n)*(1+1e-12);b.T0=.04;b.T1=1;b.P0=.33333333;b.P1=1;for(int k=0;k<JL;k++)b.l[k]=0,b.u[k]=1;b.l[JL]=b.u[JL]=1;recL(b,0);fprintf(stderr,"rho up to %.3f: %ld boxes, %ld failures\n",b.r1,nb,nfail);}
    printf("region L, .08<=rho<=2, T>=.04: %s, %ld boxes, %ld accepted, %ld failures, smallest accepted margin %.2g\n",nfail?"NOT PROVED":"PROVED",nb,nok,nfail,worst);}
  return nfail!=0;}
