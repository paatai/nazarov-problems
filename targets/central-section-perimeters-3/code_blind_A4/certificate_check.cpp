// Rigorous verification of the final inequalities, blind_reconstruction_A4.md, Section 7 (Proposition 4).
// Input: certificate.txt (multipliers), planar_lower.txt (verified lower bounds), planar_upper.txt (verified upper bounds).
// Claim: for w=rho-1 in [r_in-1,R-1], 0<=X<=Xmax(rho) and every admissible A:  c0>=t X, C>=0 (2x2 form), c4>=0,  each coefficient = w^2 alpha(w)+X*G(w,X;A).
// Method: values at the nodes (w,X) with interval arithmetic for all kernels, ball arithmetic (midpoint+radius) for the linear algebra; between nodes bilinear interpolation with
// second-order error bounds in the Wiener norm |f|_W=sum (1+|j|)|f_j|; the functional A-> int K A is bounded by -int K_- osc, which is concave in K.
#include "iv.hpp"
#include <vector>
#include <string>
#include <cstring>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <iostream>
using std::vector; using std::string; using std::min; using std::max;
const I RIN=rat(5778,10000), Rr=isqrt(sqr(PI)*rat(1,4)-I(1)), HPI=PI*rat(1,2);
const int N=256, D=8; // phi-grid on [0,pi), max degree in w (exclusive)
struct T{string n;int i,k;double v;}; vector<T> C;
typedef vector<I> Poly; // polynomial in w
static bool z0(const I&a){return a.lo==0&&a.hi==0;} static I pa(const I&a,const I&b){return z0(a)?b:z0(b)?a:a+b;} static I pm(const I&a,const I&b){return z0(a)||z0(b)?I(0):a*b;} // exact zeros stay exact
static Poly mono(int i,double c=1){Poly p(D,I(0));p[i]=I(c);return p;} static Poly operator+(const Poly&a,const Poly&b){Poly r(D);for(int i=0;i<D;i++)r[i]=pa(a[i],b[i]);return r;}
static Poly operator*(const Poly&a,const I&c){Poly r(D);for(int i=0;i<D;i++)r[i]=pm(a[i],c);return r;}
static Poly mul(const Poly&a,const Poly&b){Poly r(D,I(0));for(int i=0;i<D;i++)for(int j=0;j<D;j++){if(z0(a[i])||z0(b[j]))continue; if(i+j>=D){fprintf(stderr,"degree\n");exit(1);} r[i+j]=pa(r[i+j],a[i]*b[j]);}return r;}
static Poly dw(const Poly&a){Poly r(D,I(0));for(int i=1;i<D;i++)r[i-1]=pm(a[i],I(i));return r;} static Poly rho(){return mono(0)+mono(1);} static Poly dy(const Poly&a){return mul(rho(),dw(a));} // d/dy=rho d/dw
static I ev(const Poly&p,const I&w){I r(0);for(int i=D-1;i>=0;i--)r=r*w+p[i];return r;}
static I ipow(I x,int k){I r(1);for(int i=0;i<k;i++)r=r*x;return r;}
// local parts: L[j] for j=0 (constant),1 (ee),2 (e'e'),3 (det) as polynomials in w with coefficients depending on X ; alpha polynomials
struct Loc{Poly L[4];}; static Poly al0(D),alc(D),al4(D);
// factors depending on X are polynomials in o=1/(1+X) with integer coefficients, exponents -1..8; (o^n)''=n(n+1)o^{n+2}
typedef vector<double> Q; static Q qo(int n,double c=1){Q q(10,0.);q[n+1]=c;return q;} static Q operator+(const Q&a,const Q&b){Q r(10);for(int i=0;i<10;i++)r[i]=a[i]+b[i];return r;} static Q qs(const Q&a,double c){Q r(a);for(auto&x:r)x*=c;return r;}
static Q qm(const Q&a,const Q&b){Q r(10,0.);for(int i=0;i<10;i++)for(int j=0;j<10;j++)if(a[i]!=0&&b[j]!=0){int n=i-1+j-1;if(n<-1||n>8){fprintf(stderr,"exponent\n");exit(1);}r[n+1]+=a[i]*b[j];}return r;}
static I qe(const Q&a,const I&o,bool second){I r(0);for(int i=0;i<10;i++)if(a[i]!=0){int n=i-1; if(second){double c=a[i]*n*(n+1.);if(c!=0)r=pa(r,I(c)*ipow(o,n+2));} else r=pa(r,I(a[i])*(n<0?I(1)/o:ipow(o,n)));}return r;}
static Loc local(const I&X,bool second){Loc R;for(int j=0;j<4;j++)R.L[j]=Poly(D,I(0)); I o=I(1)/(I(1)+X); auto add=[&](int j,const Poly&p,const Q&q){R.L[j]=R.L[j]+p*qe(q,o,second);}; const Q one=qo(0); auto P0=[&](const Poly&F){add(0,dy(F)+F,one);}; auto S0=[&](const Poly&F){add(0,F+dy(F),one);add(2,(F*I(2)+dy(F))*I(-1),one);}; // X-parts of Phi_0(w), Psi_0(w)
 {Poly F=mul(mono(1),rho());P0(F);S0(F*I(-.5));}
 for(auto&t:C){I v(t.v); Poly a=mono(t.i)*v,a1=dy(a); if(t.n=="fs"){add(0,mul(a,rho()+mono(1)),one);add(2,mul(a,rho())*I(-1),one);S0(mono(t.i+1)*(-v));} else if(t.n=="kd"){Poly F=mono(t.i+2)*v;P0(F*I(-1));S0(F*I(.5));} else if(t.n=="kc")P0(mono(t.i+2)*(-v));
  else if(t.n=="Phi"||t.n=="Psi"){int k=t.k; Q u=qo(0)+qo(1,-1),um=qo(0); for(int e=1;e<k;e++)um=qm(um,u); Q uk=qm(um,u),o1=qo(1),o2=qo(2);
   if(t.n=="Phi"){add(0,a1,uk);add(0,a,qs(qm(um,o1),2*k)+qm(um,qo(0)+qo(1)));add(1,a*I(-1),qs(qm(um,o2),2*k)+qm(um,o1));add(2,a*I(-1),qm(um,o1));}
   else {Q A=qs(qm(um,o1),2)+qs(qm(um,o2),2*k),A1=qs(um,2)+qs(qm(um,o1),2*k); add(0,a,A1+qs(uk,-1));add(0,a1,uk);add(1,a*I(-1),A);add(2,a*I(-1),A1);add(2,a1*I(-1),uk);add(3,a,A);}}}
 return R;}
// kernels k_j/X : terms  poly(w) * X-factor * c^p s^q z^-nu * direction ; accumulated in arrays KP[j][deg][phi], j=0:const,1:ee,2:ee',3:e'e',4:det ; also bounds for the Wiener norm of d^2/dX^2
struct Ker{vector<double> m[5][D]; double rad[5][D]; double w2[5][D];};
static I Zs(double nu,const I&X){return I(1)+isqrt(I(nu/2)*X);} // |z^-nu|_W <= 1+sqrt(nu X/2)
static vector<I> cph(N),sph(N);
static void kernels(const I&X,Ker&K){ vector<vector<I>> A(5*D,vector<I>(N,I(0))); vector<double> W(5*D,0.); I Xn=X; vector<I> z(N),sz(N); for(int m=0;m<N;m++){z[m]=I(1)+X*sqr(cph[m]);sz[m]=isqrt(z[m]);}
 // dir: 0 scalar(j=0), 4 det, 't' Q_tautau, 'u' Q_uu, 'x' Q_tauu
 auto put=[&](char dir,const Poly&p,const vector<I>&f,double nrm2){ // nrm2: bound for |d^2 f/dX^2|_W
   for(int d=0;d<D;d++){if(p[d].lo==0&&p[d].hi==0)continue; double ap=max(std::fabs(p[d].lo),std::fabs(p[d].hi));
     for(int m=0;m<N;m++){I v=p[d]*f[m]; const I&c=cph[m],&s=sph[m]; if(dir=='0')A[0*D+d][m]=A[0*D+d][m]+v; else if(dir=='4')A[4*D+d][m]=A[4*D+d][m]+v; else if(dir=='t'){A[1*D+d][m]=A[1*D+d][m]+v*sqr(c);A[2*D+d][m]=A[2*D+d][m]+v*I(2)*c*s;A[3*D+d][m]=A[3*D+d][m]+v*sqr(s);} else if(dir=='u'){A[1*D+d][m]=A[1*D+d][m]+v*sqr(s);A[2*D+d][m]=A[2*D+d][m]-v*I(2)*c*s;A[3*D+d][m]=A[3*D+d][m]+v*sqr(c);} else {A[1*D+d][m]=A[1*D+d][m]-v*c*s;A[2*D+d][m]=A[2*D+d][m]+v*(sqr(c)-sqr(s));A[3*D+d][m]=A[3*D+d][m]+v*c*s;}}
     double g=up(ap*nrm2)*1.0000001; if(dir=='0')W[0*D+d]+=g; else if(dir=='4')W[4*D+d]+=g; else for(int j=1;j<4;j++)W[j*D+d]+=g*(j==2?2.:1.5);}}; // |c^2|,|s^2|<=1.5, |2cs|<=2, |c^2-s^2|<=2, |cs|<=1
 auto F=[&](auto g){vector<I> f(N);for(int m=0;m<N;m++)f[m]=g(m);return f;}; double X1=X.hi+0.01; I XX(X1);
 auto zpw=[&](int m,int k2){ // z^{-k2/2}
   I r(1);for(int i=0;i<k2/2;i++)r=r*z[m]; if(k2%2)r=r*sz[m]; return I(1)/r;};
 // |d^2/dX^2 (c^2 sigma1)|<=0.42 Z_{5/2}; |d^2 (c^2 sigma2)|<=14.8 Z_{9/2}; |d^2(s^2 z^-5/2)|<=29.6 Z_{9/2}
 double Z52=Zs(2.5,XX).hi,Z92=Zs(4.5,XX).hi; vector<I> f1=F([&](int m){return sqr(cph[m])/(I(1)+sz[m]);}); vector<I> f2=F([&](int m){return -(sqr(cph[m])*(z[m]+sz[m]+I(1)))/(z[m]*sz[m]*(sz[m]+I(1)));}); vector<I> f3=F([&](int m){return sqr(sph[m])*zpw(m,5);});
 put('0',rho()*I(-1),f1,.43*Z52); put('4',rho(),f2,14.9*Z92); put('t',rho()*I(-3),f3,29.6*Z92);
 // generic term X^a c^{2p} s^{2q} z^{-n} (n integer>=0): value and bound for the second X-derivative:  (X^a z^-n)''= a(a-1)X^{a-2}z^-n -2 a n c^2 X^{a-1} z^{-n-1}+ n(n+1) c^4 X^a z^{-n-2}
 auto gen=[&](char dir,const Poly&p,int a,int cp,int sp,int n){ vector<I> f=F([&](int m){I r=ipow(X,a);for(int i=0;i<cp;i++)r=r*sqr(cph[m]);for(int i=0;i<sp;i++)r=r*sqr(sph[m]);for(int i=0;i<n;i++)r=r/z[m];return r;}); double nt=std::pow(1.5,cp+sp),b=0; if(cp==1&&sp==1)nt=.5; if(a>=2)b+=a*(a-1)*std::pow(X1,a-2)*Zs(n,XX).hi; if(a>=1&&n>=1)b+=2*a*n*1.5*std::pow(X1,a-1)*Zs(n+1,XX).hi; if(n>=1)b+=n*(n+1)*2.25*std::pow(X1,a)*Zs(n+2,XX).hi; put(dir,p,f,nt*b*1.000001);};
 auto genx=[&](const Poly&p,int a,int cp,int n){ // direction 'x' with factor cs: X^a c s c^{2cp} z^-n
   vector<I> f=F([&](int m){I r=ipow(X,a)*cph[m]*sph[m];for(int i=0;i<cp;i++)r=r*sqr(cph[m]);for(int i=0;i<n;i++)r=r/z[m];return r;}); double nt=std::pow(1.5,cp),b=0; if(a>=2)b+=a*(a-1)*std::pow(X1,a-2)*Zs(n,XX).hi; if(a>=1&&n>=1)b+=2*a*n*1.5*std::pow(X1,a-1)*Zs(n+1,XX).hi; if(n>=1)b+=n*(n+1)*2.25*std::pow(X1,a)*Zs(n+2,XX).hi; put('x',p,f,nt*b*1.000001);};
 for(auto&t:C){ I v(t.v); Poly a=mono(t.i)*v,a1=dy(a),a2=dy(a1);
  if(t.n=="lam1")put('0',rho()*v,f1,.43*Z52);
  else if(t.n=="fs"){gen('0',(a2+a1*I(4))*I(-1),1,1,1,0);gen('0',a1,0,1,0,0);gen('0',a1,1,1,1,0);gen('u',(a*I(2)+a1)*I(-1),0,1,0,0);gen('t',a*I(-2),0,0,1,0);genx((a+a1)*I(-4),0,0,0);}
  else if(t.n=="G"){int k=t.k; /* X^{k-1}c^{2k}z^-k [a1 X c^2+a(z+2k)] */ gen('0',a1,k,k+1,0,k);gen('0',a,k-1,k,0,k-1);gen('0',a*I(2*k),k-1,k,0,k);gen('t',a*I(-1),k-1,k,0,k);gen('t',a*I(-2*k),k-1,k,0,k+1);}
  else if(t.n=="H"){int m=t.k+1; gen('0',a1,1,1,1,m);gen('0',a,0,0,1,m-1);gen('0',a*I(-2*m),1,1,1,m);gen('0',a*I(2),1,1,1,m);gen('t',a*I(-1),0,0,1,m);gen('t',a*I(2*m),1,1,1,m+1);genx(a*I(2),0,0,m);}}
 for(int j=0;j<5;j++)for(int d=0;d<D;d++){K.m[j][d].assign(N,0.);double r=0;for(int m=0;m<N;m++){double c=mid(A[j*D+d][m]);K.m[j][d][m]=c;r=max(r,up(max(A[j*D+d][m].hi-c,c-A[j*D+d][m].lo)));}K.rad[j][d]=r;K.w2[j][d]=W[j*D+d];}
}
int main(int argc,char**argv){
 const char*fc=argc>1?argv[1]:"certificate.txt"; double hX=argc>2?atof(argv[2]):.0025; int sub=argc>3?atoi(argv[3]):2; double t=argc>4?atof(argv[4]):.002; const int NPSI=48; int c0=argc>5?atoi(argv[5]):0,c1=argc>6?atoi(argv[6]):999;
 {std::ifstream f(fc);string s;while(getline(f,s)){if(s.empty()||s[0]=='#')continue;std::istringstream q(s);T x;q>>x.n>>x.i>>x.k>>x.v;C.push_back(x);}}
 for(int i=0;i<D;i++)al0[i]=alc[i]=al4[i]=I(0); for(auto&x:C){if(x.n=="lam1")al0[0]=al0[0]+I(x.v);if(x.n=="kd"){al0[x.i]=al0[x.i]-I(x.v);al4[x.i]=al4[x.i]+I(x.v);}if(x.n=="kc"){al0[x.i]=al0[x.i]-I(2)*I(x.v);alc[x.i]=alc[x.i]+I(x.v);}}
 vector<double> B,LO,LO2; {std::ifstream f("planar_lower.txt");string s;while(getline(f,s)){if(s.find("verified")==string::npos)continue;std::istringstream q(s);double a,b,x,y;q>>a>>b>>x>>y; if(!B.empty()&&B.back()!=a){puts("gap in planar_lower.txt");return 1;} if(B.empty())B.push_back(a); B.push_back(b);LO.push_back(x);LO2.push_back(y);}} int nr=B.size()-1; if(B[0]>RIN.lo+1e-12&&B[0]>0.5778){puts("range");return 1;} if(B[nr]<Rr.hi){puts("range");return 1;}
 vector<vector<double>> H; {std::ifstream f("planar_upper.txt");string s;while(getline(f,s)){if(s[0]=='#')continue;std::istringstream q(s);double b;q>>b;if(b!=B[H.size()]){puts("grid mismatch");return 1;}vector<double> r;double x;while(q>>x)r.push_back(x);H.push_back(r);}} if((int)H.size()!=nr+1){puts("size");return 1;} const double dq=.16; int NQ=H[0].size()-1;
 for(int m=0;m<N;m++){I s,c;I ph=PI*rat(m,N);cph[m]=icos(ph);sph[m]=isin(ph);} cph[0]=I(1);sph[0]=I(0);cph[N/2]=I(0);sph[N/2]=I(1);
 // matrix of J (e^{2ij phi}->|j|/(2 pi) e^{2ij phi}) on trigonometric polynomials of degree<N/2, on the grid: g(d)=1/(2 pi N) sum_{|j|<N/2}|j| cos(2 pi j d/N)
 vector<double> G(N); double Grad=0,Gabs=0; for(int d=0;d<N;d++){I s(0);for(int j=1;j<N/2;j++)s=s+I(2*j)*icos(I(2)*PI*rat((j*d)%N,N));s=s/(I(2*N)*PI);G[d]=mid(s);Grad=max(Grad,up(wid(s)));Gabs+=std::fabs(G[d]);} Gabs*=1.0001;
 double slack0=1e9,slackC=1e9,slack4=1e9,wr[3]={0},wX[3]={0},er[3]={0}; long nb=0; bool allok=true; const double TINY=1e-7; // covers rounding in the ball arithmetic below, see the report
 double Xtop=0; vector<double> XM(nr); for(int i=0;i<nr;i++){double ra=B[i],rb=B[i+1],s=min(Rr.hi,isqrt(sqr(HPI)-sqr(I(ra))).hi),r2=RIN.lo; if(ra>=1.0){double a=RIN.lo,b=min(1.0,s);for(int k=0;k<60;k++){double m=.5*(a+b);I f=isqrt(sqr(I(s))-sqr(I(m)))+I(s)*iasin(I(m)/I(s))-HPI;(f.hi<0?a:b)=m;}r2=max(r2,a);} XM[i]=min((sqr(I(rb)/RIN)-I(1)).hi,sqr(I(rb)/I(r2)).hi); if(i>=c0&&i<c1)Xtop=max(Xtop,XM[i]);}
 const double h0=hX; vector<double> XS{0.}; while(XS.back()<Xtop)XS.push_back(XS.back()+h0/(1+XS.back())); int nX=XS.size()-1; const int LM=64; static vector<double> CT(N*LM),ST(N*LM); for(int l=0;l<LM;l++)for(int m=0;m<N;m++){CT[l*N+m]=std::cos(2*M_PI*((l*m)%N)/N)*2/N;ST[l*N+m]=std::sin(2*M_PI*((l*m)%N)/N)*2/N;} struct Node{double X; vector<double> K[5][D],FC[5][D],FS[5][D]; double S2[5][D]; double KR[5][D]; double w2[5][D]; double km[5][D]; Loc L;}; Node nd[2];
 auto build=[&](Node&q,double X){q.X=X;Ker k;kernels(I(X),k);q.L=local(I(X),false); for(int j=0;j<5;j++)for(int d=0;d<D;d++){double mx=0,sm=0;for(int m=0;m<N;m++){mx=max(mx,std::fabs(k.m[j][d][m]));sm+=k.m[j][d][m];} q.w2[j][d]=k.w2[j][d]; q.km[j][d]=sm/N; q.K[j][d].assign(N,0.); if(mx==0&&k.rad[j][d]==0){q.KR[j][d]=0;q.S2[j][d]=0;continue;} const double*g=G.data();const double*a=k.m[j][d].data(); for(int m=0;m<N;m++){double s=0;for(int n=0;n<N;n++)s+=g[(m-n+N)%N]*a[n];q.K[j][d][m]=s;} q.KR[j][d]=1.001*(Gabs*(k.rad[j][d]+mx*(N+8)*1.2e-16)+Grad*N*mx)+1e-12; q.FC[j][d].assign(LM,0.);q.FS[j][d].assign(LM,0.);double sf=0;for(int l=1;l<LM;l++){double c=0,z=0;const double*ct=&CT[l*N],*st=&ST[l*N];for(int m=0;m<N;m++){c+=ct[m]*a[m];z+=st[m]*a[m];}q.FC[j][d][l]=c;q.FS[j][d][l]=z;sf+=4.*l*l*l/(2*M_PI)*std::hypot(c,z);}q.S2[j][d]=sf+1e-6;}};
 if(argc>7){ // cross-check mode: read "w X" pairs from a file, print c_j for A=0 and int_0^{2pi} K_j A dphi for the test function A(phi)=cos(2phi-0.3)+0.4 cos(4phi+1)-0.2 sin(6phi)
   std::ifstream f(argv[7]);double w,X;while(f>>w>>X){Node q;build(q,X);printf("%.17g %.17g",w,X);double al[5]={ev(al0,I(w)).lo,ev(alc,I(w)).lo,0,ev(alc,I(w)).lo,ev(al4,I(w)).lo};int id[5]={0,1,-1,2,3};for(int j=0;j<5;j++){double me=0,in=0,pw=1;for(int d=0;d<D;d++){if(q.KR[j][d]>0){me+=pw*q.km[j][d];for(int m=0;m<N;m++){double p=m*M_PI/N;in+=pw*q.K[j][d][m]*(std::cos(2*p-.3)+.4*std::cos(4*p+1)-.2*std::sin(6*p))*2*M_PI/N;}}pw*=w;}double L=id[j]<0?0:mid(ev(q.L.L[id[j]],I(w)));printf(" %.12g %.12g",w*w*al[j]+X*(L+w*me),X*in);}printf("\n");}return 0;}
 vector<double> cs(NPSI+1),sn(NPSI+1); for(int p=0;p<=NPSI;p++){cs[p]=std::cos(p*M_PI/2/NPSI);sn[p]=std::sin(p*M_PI/2/NPSI);} double dpsi=M_PI/2/NPSI,Kerr=0;
 build(nd[1],0.);
 for(int ix=0;ix<nX;ix++){ std::swap(nd[0],nd[1]); build(nd[1],XS[ix+1]); double X0=nd[0].X,X1=nd[1].X; hX=up(X1-X0);
  Loc L2=local(I(X0,X1),true); // second X-derivatives of the local parts
  for(int i=c0;i<nr&&i<c1;i++){ if(X0>=XM[i])continue; for(int su=0;su<sub;su++){ double ra=B[i]+(B[i+1]-B[i])*su/sub,rb=su==sub-1?B[i+1]:B[i]+(B[i+1]-B[i])*(su+1)/sub; double wc[2]={ra-1,rb-1},hw=rb-ra,wm=max(std::fabs(wc[0]),std::fabs(wc[1])); nb++;
    double oscs[2][N],osum=0,dO=0; double ta=su/(double)sub,tb=(su+1)/(double)sub; const double*h0=H[i].data(),*h1=H[i+1].data(); auto hs=[&](double q0,double q1,int en){double b=-1e9; auto at=[&](double q){int k=min((int)(q/dq),NQ-1);double u=q/dq-k;double x0=(1-u)*h0[k]+u*h0[k+1],x1=(1-u)*h1[k]+u*h1[k+1];double e0=(1-ta)*(x0-LO[i])+ta*(x1-LO2[i]),e1=(1-tb)*(x0-LO[i])+tb*(x1-LO2[i]);b=max(b,en?e1:e0);}; at(q0);at(q1);for(int k=(int)(q0/dq)+1;k*dq<q1;k++)at(k*dq);return b;};
    double sx0=std::sqrt(X0),sx1=std::sqrt(min(X1,XM[i]))*(1+1e-12); for(int m=0;m<N;m++){double a=std::fabs(std::cos(m*M_PI/N)),b=std::fabs(std::cos((m+1)*M_PI/N));for(int en=0;en<2;en++){oscs[en][m]=hs(sx0*min(a,b)*(1-1e-12),sx1*max(a,b)*(1+1e-12),en)+1e-9; if(oscs[en][m]<0||oscs[en][m]>5){puts("osc");return 1;}} osum+=max(oscs[0][m],oscs[1][m]); dO=max(dO,std::fabs(oscs[0][m]-oscs[1][m]));} osum*=2*M_PI/N; // int_0^{2pi} osc
    // corner values
    double gm[3][2]={{1e18,1e18},{1e18,1e18},{1e18,1e18}}; // values at the two w-nodes, minimum over the two X-nodes (and psi)
    double e2w[5]={0},e2x[5]={0},amp=0,ksec=0,dK[5]={0}; static double KS[2][5][N];
    for(int a=0;a<2;a++)for(int b=0;b<2;b++){ Node&q=nd[b]; double w=wc[a]; I W(w); const double*osc=oscs[a]; double K[5][N],mean[5]={0},Rk=0; for(int j=0;j<5;j++){for(int m=0;m<N;m++)K[j][m]=0; double pw=1,kr=0; for(int d=0;d<D;d++){double f=pw; const double*z=q.K[j][d].data(); if(q.KR[j][d]>0){for(int m=0;m<N;m++)K[j][m]+=f*z[m];mean[j]+=f*q.km[j][d];kr+=std::fabs(f)*q.KR[j][d];} pw*=w;} Rk=max(Rk,kr);}
      for(int j=0;j<5;j++)for(int m=0;m<N;m++){KS[b][j][m]=a?std::fabs(KS[b][j][m]-K[j][m]):K[j][m];if(a)dK[j]=max(dK[j],KS[b][j][m]);}
      I Lv[4];for(int j=0;j<4;j++)Lv[j]=ev(q.L.L[j],W);
      double base[5]={Lv[0].lo+w*mean[0]-t,Lv[1].lo+w*mean[1],w*mean[2],Lv[2].lo+w*mean[3],Lv[3].lo+w*mean[4]};
      auto Jm=[&](double x0,double x1,double x2,int j0,int j1,int j2){double s=0;double p=max(0.,-(x0*K[j0][0]+x1*K[j1][0]+x2*K[j2][0])),f=p;for(int m=0;m<N;m++){double n=m+1<N?max(0.,-(x0*K[j0][m+1]+x1*K[j1][m+1]+x2*K[j2][m+1])):f;s+=.5*(p+n)*osc[m];p=n;}return s*2*M_PI/N;};
      gm[0][a]=min(gm[0][a],base[0]-Jm(1,0,0,0,0,0)-Rk*osum); gm[2][a]=min(gm[2][a],base[4]-Jm(1,0,0,4,4,4)-Rk*osum);
      for(int p=0;p<=NPSI;p++){double c2=cs[p]*cs[p],s2=sn[p]*sn[p],x=cs[p]*sn[p];gm[1][a]=min(gm[1][a],c2*base[1]+x*base[2]+s2*base[3]-Jm(c2,x,s2,1,2,3)-4*Rk*osum);}
      for(int m=0;m<N;m++)ksec=max(ksec,std::hypot(K[1][m]-K[3][m],K[2][m])*.5); amp=max(amp,.5*std::hypot(base[1]-base[3],base[2]));
      // second derivatives
      for(int j=0;j<5;j++){double pw=1,s=0,x=0;for(int d=0;d<D;d++){double kmx=0;if(d>=2){for(int m=0;m<N;m+=1)kmx=max(kmx,std::fabs(q.K[j][d][m]));s+=d*(d-1)*std::pow(wm,d-2)*(kmx+q.KR[j][d]+(M_PI/N)*(M_PI/N)/8*q.S2[j][d]);} x+=std::pow(wm,d)*q.w2[j][d];pw*=wm;} e2w[j]=max(e2w[j],s);e2x[j]=max(e2x[j],x);}
    }
    // errors: interpolation in w and X of K (sup norm), of the mean of k, of the local parts, of the trapezoidal rule in phi, of the psi-grid
    double lw2=0; for(int b=0;b<2;b++)for(int j=0;j<4;j++){double s=0;for(int d=2;d<D;d++)s+=d*(d-1)*std::pow(wm,d-2)*max(std::fabs(nd[b].L.L[j][d].lo),std::fabs(nd[b].L.L[j][d].hi));lw2=max(lw2,s);}
    double LB=0;{I WX(min(wc[0],wc[1]),max(wc[0],wc[1]));for(int j=0;j<4;j++){I v=ev(L2.L[j],WX);LB=max(LB,max(std::fabs(v.lo),std::fabs(v.hi)));}}
    auto err=[&](int j,double mult){double eK=hw*hw/8*e2w[j]+hX*hX/8*e2x[j]/(2*M_PI); double km2=0;for(int b=0;b<2;b++){double s=0;for(int d=1;d<D;d++)s+=(d*(d-1)*std::pow(wm,max(0,d-2))*wm+2*d*std::pow(wm,d-1))*std::fabs(nd[b].km[j][d]);km2=max(km2,s);} return mult*(eK*osum+hw*hw/8*(lw2+km2)+hX*hX/8*(LB+wm*e2x[j]));};
    // trapezoidal rule for the corner functions: K_- <= linear interpolation+(pi/N)^2/8*sup|K''|,  |K''|<=sum_l 4 l^2 (l/2pi)|k_l| (modes l>=64 are below 1e-12, see the report)
    const double qh=(M_PI/N)*(M_PI/N)/8; double Kpp[5]={0}; for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int j=0;j<5;j++){double s=0;for(int l=1;l<LM;l++){double c=0,z=0,pw=1;for(int d=0;d<D;d++){if(nd[b].KR[j][d]>0){c+=pw*nd[b].FC[j][d][l];z+=pw*nd[b].FS[j][d][l];}pw*=wc[a];}s+=4.*l*l*l/(2*M_PI)*std::hypot(c,z);}Kpp[j]=max(Kpp[j],s+1e-6);}
    double phE0=qh*Kpp[0]*osum,phE4=qh*Kpp[4]*osum,phEC=qh*(max(Kpp[1],Kpp[3])+.5*Kpp[2])*osum; for(int j=0;j<5;j++)dK[j]+=2*qh*Kpp[j]; ksec+=qh*(Kpp[1]+Kpp[2]+Kpp[3]); // suprema over phi instead of grid maxima

    double eC=max(err(1,1),err(3,1))+err(2,.5),pr=dO*2*M_PI/4,e0=err(0,1)+phE0+pr*(dK[0]+1e-9)+TINY,e4=err(4,1)+phE4+pr*(dK[4]+1e-9)+TINY,ec=eC+pr*(max(dK[1],dK[3])+.5*dK[2]+1e-9)+phEC+dpsi*dpsi/2*(amp+ksec*osum)+TINY; Kerr=max(Kerr,eC);
    I WW=I(min(wc[0],wc[1]),max(wc[0],wc[1])); auto d2=[&](const Poly&p){I v=ev(dw(dw(p)),WW);return hw*hw/8*max(std::fabs(v.lo),std::fabs(v.hi));}; double av[3][2],alo[3],c2[3]; const Poly*AP[3]={&al0,&alc,&al4}; // av: w^2 alpha at the ends; alo: lower bound of alpha; c2: interpolation error of w^2 alpha
    for(int e=0;e<3;e++){Poly wa=mul(mono(2),*AP[e]);for(int a=0;a<2;a++)av[e][a]=ev(wa,I(wc[a])).lo;alo[e]=min(ev(*AP[e],I(wc[0])).lo,ev(*AP[e],I(wc[1])).lo)-d2(*AP[e]);c2[e]=d2(wa);} double a0=alo[0],aC=alo[1],a4=alo[2];
    // minimum over the box of (alpha w^2+X*l(w))/X, l linear between gA-e and gB-e: X=X1 and X=X0 suffice (linear in X); alpha>=0 settles X=0
    auto chk=[&](int ty,double gA,double gB,double e,double&sl){ double al=alo[ty]; if(al<0)return false; gA-=e;gB-=e; double v=1e18,vv=1e18; for(double X:{X0,X1}){ if(X<=0)continue; vv=min(vv,min(av[ty][0]/X+gA,av[ty][1]/X+gB)-c2[ty]/X-1e-12); auto f=[&](double w){return al*w*w/X+((wc[1]-w)*gA+(w-wc[0])*gB)/(wc[1]-wc[0]);}; v=min(v,min(f(wc[0]),f(wc[1]))); double ws=-X*(gB-gA)/(wc[1]-wc[0])/(2*al+1e-300); if(ws>wc[0]&&ws<wc[1])v=min(v,f(ws)-1e-12);} if(X0>0)v=max(v,vv); sl=min(sl,v); return v>=0;}; /* vv is not used for X0=0: its error term is of order 1/X */ double b0=slack0,bC=slackC,b4=slack4;
    double g0=min(gm[0][0],gm[0][1])-e0,gC=min(gm[1][0],gm[1][1])-ec,g4=min(gm[2][0],gm[2][1])-e4; bool o0=chk(0,gm[0][0],gm[0][1],e0,slack0),oC=chk(1,gm[1][0],gm[1][1],ec,slackC),o4=chk(2,gm[2][0],gm[2][1],e4,slack4); if(slack0<b0){wr[0]=ra;wX[0]=X0;er[0]=e0;} if(slackC<bC){wr[1]=ra;wX[1]=X0;er[1]=ec;} if(slack4<b4){wr[2]=ra;wX[2]=X0;er[2]=e4;}
    if(!(o0&&oC&&o4)){allok=false; static int pr=0; if(pr++<0)printf("fail rho %.4f-%.4f X %.4f-%.4f: g0 %.5f gC %.5f g4 %.5f alpha %.4f %.4f %.4f errC %.5f phi %.5f psi %.5f\n",ra,rb,X0,X1,g0,gC,g4,a0,aC,a4,max(err(1,1),err(3,1))+err(2,.5),phEC,dpsi*dpsi/2*(amp+ksec*osum));}
  }}}
 for(int e=0;e<3;e++)printf("  %s: smallest value/X %.5f at rho=%.4f X=%.4f (error terms %.5f)\n",e==0?"c0-tX":e==1?"C":"c4",e==0?slack0:e==1?slackC:slack4,wr[e],wX[e],er[e]);
 printf("%s: boxes %ld, smallest slack: c0 %.5f, C %.5f, c4 %.5f (t=%.4f, h0=%.4f, sub=%d, cells %d-%d)\n",allok?"VERIFIED":"NOT VERIFIED",nb,slack0,slackC,slack4,t,h0,sub,c0,min(c1,nr));
}
