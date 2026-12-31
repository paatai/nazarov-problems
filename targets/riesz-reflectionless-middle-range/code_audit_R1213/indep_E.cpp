// Curated by Paata Ivanisvili
// Own rigorous verification of the integrated certificates of NR3 (Theorem 5) and NR4 (Theorem 7) for ALL s of an interval: H>0, G>0 on the closed half-plane minus {0,x}, E(s)>0.
// Not used: verify_E.cpp, its charts or its formulas. Charts: X+iY=log(p/(1-p)) (strip 0<=Y<=pi). V=pi-Y is the angle between P=p-x and p.
//  ch 0,2: X>=0 (x-side), z=e^{-X}: rho=z S^{-1/2}, |p|=S^{-1/2}, S=1+2z cosY+z^2 ; ch 1,3: X<=0, z=e^X, rho and |p| exchanged ; ch 0,1: Y in [0,pi/2], ch 2,3: V in [0,pi/2], without {|X|<=X2, V<=X2}, X2=3pi/8
//  ch 4,5,6: |X|<=X2, V<=X2: k=max(|X|,V) in (0,X2], X=k (4), -k (5), V=k tau, or V=k, X=k tau (6): rho=e^{-X/2}/(k Sig^{1/2}), |p|=e^{X/2}/(k Sig^{1/2}).
// Taylor models: polynomials of degree 8 in the plane variables and 3 in sigma=(s-s0)/hs, plus one remainder number; rounding to nearest, all rounding errors are added to the remainder.
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <string>
#include <algorithm>
using namespace std;
const int Q=8,NC=45,KS=3; const double U=1.2e-16,G1=1+1e-12; int dx[NC],dy[NC],dg[NC],ix[Q+1][Q+1]; struct T3{int a,b,c;}; vector<T3> MT; static bool wide=false;
struct TM{double c[NC],r;}; struct S3{double c[KS+1][NC],r,s;int n;}; struct SP{double a[KS+1],e;};
static void init(){int k=0;for(int d=0;d<=Q;d++)for(int j=0;j<=d;j++,k++){dx[k]=d-j;dy[k]=j;dg[k]=d;ix[d-j][j]=k;} for(int a=0;a<NC;a++)for(int b=0;b<NC;b++)if(dg[a]+dg[b]<=Q)MT.push_back({a,b,ix[dx[a]+dx[b]][dy[a]+dy[b]]});}
static double n1v(const double*c){double s=0;for(int i=0;i<NC;i++)s+=fabs(c[i]);return s;} static double n1(const TM&a){return n1v(a.c);} static double n1(const S3&a){double s=0;for(int k=0;k<=KS;k++)s+=n1v(a.c[k]);return s;}
static double n1(const SP&p){double s=0;for(int k=0;k<=KS;k++)s+=fabs(p.a[k]);return s;}
static inline void core(double*o,const double*a,const double*b){for(const T3&t:MT)o[t.c]+=a[t.a]*b[t.b];}
static double over(const double*a,const double*b){double A[Q+1]={0},B[Q+1]={0},ov=0;for(int i=0;i<NC;i++){A[dg[i]]+=fabs(a[i]);B[dg[i]]+=fabs(b[i]);}for(int d=0;d<=Q;d++)for(int e=Q-d+1;e<=Q;e++)ov+=A[d]*B[e];return ov;}
static TM cst(double v,double err=0){TM r;memset(&r,0,sizeof r);r.c[0]=v;r.r=err;return r;}
static TM operator+(const TM&a,const TM&b){TM r;for(int i=0;i<NC;i++)r.c[i]=a.c[i]+b.c[i];r.r=(a.r+b.r+U*n1(r))*G1;return r;}
static TM operator-(const TM&a,const TM&b){TM r;for(int i=0;i<NC;i++)r.c[i]=a.c[i]-b.c[i];r.r=(a.r+b.r+U*n1(r))*G1;return r;}
static TM operator*(double s,const TM&a){TM r;for(int i=0;i<NC;i++)r.c[i]=s*a.c[i];r.r=(fabs(s)*a.r+12*U*fabs(s)*n1(a))*G1;return r;}      // s may carry a relative error of 10 U
static TM operator+(const TM&a,double s){TM r=a;r.c[0]+=s;r.r=(a.r+U*(fabs(r.c[0])+fabs(s)))*G1;return r;}
static TM operator*(const TM&a,const TM&b){TM r;memset(&r,0,sizeof r);core(r.c,a.c,b.c);double na=n1(a),nb=n1(b);r.r=(over(a.c,b.c)+a.r*nb+b.r*na+a.r*b.r+60*U*na*nb)*G1+1e-300;return r;}
static TM series(const TM&h,const double*b,const double*er,double rem,int K=Q){TM S=cst(b[K],er?er[K]:60*U*fabs(b[K]));for(int k=K-1;k>=0;k--){S=S*h;S.c[0]+=b[k];S.r+=(er?er[k]:0)+60*U*(fabs(b[k])+fabs(S.c[0]));} S.r=(S.r+rem)*G1;return S;}
static double osc(const TM&A){double H=A.r;for(int i=1;i<NC;i++)H+=fabs(A.c[i]);return H*G1;}
static bool split0(const TM&A,TM&h,double&c0,double&H){c0=A.c[0];if(!(c0>0)){wide=true;return false;}H=osc(A)/c0*G1;if(!(H<0.6)){wide=true;return false;}h=A;h.c[0]=0;h=(1/c0)*h;return true;}
static TM pw(const TM&A,double a){TM h;double c0,H;if(!split0(A,h,c0,H))return cst(1);double b[Q+2];b[0]=1;for(int k=1;k<=Q+1;k++)b[k]=b[k-1]*(a-(k-1))/k;double th=max(1.0,(fabs(a)+Q+1)/(Q+2));if(!(th*H<0.95)){wide=true;return cst(1);}
  TM S=series(h,b,0,fabs(b[Q+1])*pow(H,Q+1)/(1-th*H)*(1+1e-9));double C=pow(c0,a);TM r=C*S;r.r+=fabs(C)*(n1(S)+S.r)*(4e-15+4e-16*fabs(a*log(c0)));return r;}
static TM lg(const TM&A){TM h;double c0,H;if(!split0(A,h,c0,H))return cst(1);double b[Q+1];b[0]=log(c0);for(int k=1;k<=Q;k++)b[k]=(k%2?1.:-1.)/k;return series(h,b,0,pow(H,Q+1)/((Q+1)*(1-H))*(1+1e-9)+4*U*fabs(b[0])+1e-300);}
static TM texp(const TM&A){double c0=A.c[0],H=osc(A);if(!(H<3)){wide=true;return cst(1);}double b[Q+1],f=1;b[0]=1;for(int k=1;k<=Q;k++)b[k]=b[k-1]/k;for(int k=1;k<=Q+1;k++)f*=H/k;TM h=A;h.c[0]=0;TM S=series(h,b,0,f*exp(H)*(1+1e-9));double C=exp(c0);TM r=C*S;r.r+=C*(n1(S)+S.r)*(4e-15+4e-16*fabs(c0));return r;}
static TM snc(const TM&t,int sg){double b[14];b[0]=1;for(int k=1;k<14;k++)b[k]=sg*b[k-1]/((2.*k)*(2*k+1));if(!(fabs(t.c[0])+osc(t)<1.8)){wide=true;return cst(1);}return series(t*t,b,0,1e-20,13);}   // sin t/t (sg=-1), sinh t/t (sg=1)
static TM phi(const TM&t,double a){ // ((1+t)^a-1)/t for |t|<=0.45
  double t0=t.c[0],h1=osc(t),T=fabs(t0)+h1;const int NN=260;double bb[NN+2];{double q=1;for(int k=1;k<=NN+1;k++){q*=(a-(k-1))/k;bb[k-1]=q;}}double b[Q+1],er[Q+1],D=0;
  for(int k=0;k<=Q+1;k++){double s=0,sa=0,bin=1,p=1,last=0,x=(k<=Q)?t0:T;for(int n=k;n<=NN;n++){if(n>k){bin=bin*n/(n-k);p*=x;}double w=bin*bb[n]*p;s+=w;sa+=fabs(w);last=fabs(w);}if(k<=Q){b[k]=s;er[k]=2e-13*sa+3*last;}else D=(sa+3*last)*(1+1e-9);}
  TM h=t;h.c[0]=0;return series(h,b,er,D*pow(h1,Q+1)*(1+1e-9));}
// ---- polynomials in sigma, three-variable models
static SP sp(double a,double b=0,double sc=-1){SP p={{a,b,0,0},0};p.e=6*U*(sc<0?fabs(a)+fabs(b)+4:sc);return p;} static SP num(double a){SP p={{a,0,0,0},8*U*fabs(a)};return p;}
static SP operator*(const SP&a,const SP&b){SP r;memset(&r,0,sizeof r);for(int i=0;i<=KS;i++)for(int j=0;i+j<=KS;j++)r.a[i+j]+=a.a[i]*b.a[j];for(int i=0;i<=KS;i++)for(int j=0;j<=KS;j++)if(i+j>KS&&a.a[i]!=0&&b.a[j]!=0){printf("degree in sigma\n");exit(4);}double A=n1(a),B=n1(b);r.e=(A*b.e+B*a.e+a.e*b.e+8*U*A*B)*G1;return r;}
static S3 zero3(){S3 r;memset(&r,0,sizeof r);return r;}
static void acc(S3&M,const SP&c,const TM&T){double nt=n1(T),nc=0;for(int k=0;k<=KS;k++)if(c.a[k]!=0){nc+=fabs(c.a[k]);for(int i=0;i<NC;i++)M.c[k][i]+=c.a[k]*T.c[i];}M.r+=nc*T.r+c.e*(nt+T.r)+2*U*nc*nt;M.s+=nc*nt;M.n++;}
static void fin(S3&M){M.r=(M.r+(M.n+2)*U*M.s)*G1;M.s=n1(M);M.n=1;}
static S3 lift(const TM&T){S3 r=zero3();memcpy(r.c[0],T.c,sizeof T.c);r.r=T.r;r.s=n1(T);r.n=1;return r;}
static S3 operator+(const S3&a,const S3&b){S3 r;for(int k=0;k<=KS;k++)for(int i=0;i<NC;i++)r.c[k][i]=a.c[k][i]+b.c[k][i];r.s=n1(r);r.n=1;r.r=(a.r+b.r+U*r.s)*G1;return r;}
static S3 operator*(const S3&A,const TM&T){S3 r=zero3();double ov=0,na=0;for(int k=0;k<=KS;k++){double x=n1v(A.c[k]);if(x==0)continue;na+=x;core(r.c[k],A.c[k],T.c);ov+=over(A.c[k],T.c);}double nt=n1(T);r.r=(ov+A.r*(nt+T.r)+na*T.r+60*U*na*nt)*G1+1e-300;return r;}
static S3 operator*(const S3&A,const SP&p){S3 r=zero3();double ov=0,na=0,np=n1(p);for(int k=0;k<=KS;k++){double x=n1v(A.c[k]);if(x==0)continue;na+=x;for(int j=0;j<=KS;j++){if(p.a[j]==0)continue;if(k+j<=KS)for(int i=0;i<NC;i++)r.c[k+j][i]+=p.a[j]*A.c[k][i];else ov+=x*fabs(p.a[j]);}}r.r=(ov+A.r*(np+p.e)+na*p.e+8*U*na*np)*G1;return r;}
static S3 operator*(const S3&A,const S3&B){S3 r=zero3();double ov=0,na=0,nb=0,x[KS+1],y[KS+1];for(int k=0;k<=KS;k++){x[k]=n1v(A.c[k]);y[k]=n1v(B.c[k]);na+=x[k];nb+=y[k];}for(int k=0;k<=KS;k++)for(int j=0;j<=KS;j++){if(x[k]==0||y[j]==0)continue;if(k+j<=KS){core(r.c[k+j],A.c[k],B.c[j]);ov+=over(A.c[k],B.c[j]);}else ov+=x[k]*y[j];}r.r=(ov+A.r*nb+B.r*na+A.r*B.r+240*U*na*nb)*G1+1e-300;return r;}
static S3 expS(const S3&X){double x=(n1(X)+X.r)*G1;if(!(x<0.5)){wide=true;return zero3();}const int n0=9;S3 E=lift(cst(1));for(int n=n0;n>0;n--){E=(X*E)*num(1./n);E.c[0][0]+=1;E.r+=U*(1+fabs(E.c[0][0]));}double f=1;for(int k=1;k<=n0+1;k++)f*=x/k;E.r=(E.r+f*exp(x)*(1+1e-9))*G1;return E;}
// inverse of a function that is seen to be positive on the whole cell and for all s: A Y=1-e, |e|<=d<0.9, A>0 at the centre; so A has no zero, and |1/A-Y(1+e)|<=|Y|d^2/(1-d)
static bool inv3(const S3&A,S3&Y){double a0=A.c[0][0];if(!(a0>1.001*A.r)||!(a0>0))return false;Y=lift(cst(1/a0));S3 E;double d=0;for(int it=0;it<8;it++){Y.r=0;E=A*Y;for(int k=0;k<=KS;k++)for(int i=0;i<NC;i++)E.c[k][i]=-E.c[k][i];E.c[0][0]+=1;E.r+=2*U;d=(n1(E)+E.r)*G1;if(!(d<0.97))return false;if(d<1e-9||(it>=4&&d<2*E.r)||it==7)break;Y=Y+Y*E;}
  if(!(d<0.9))return false;double ny=n1(Y);Y=Y+Y*E;Y.r=(Y.r+ny*d*d/(1-d)*(1+1e-9))*G1;return true;}
// ---- certificate (exponents in 1e-5)
struct Te{char ty;int c;long l,j,g;int k;double c0,c1;}; static vector<Te> F_; static long sr,s1_,e_; static double smid,hmid; static bool MODE=false;
static bool load(const char*fn){FILE*f=fopen(fn,"r");if(!f)return false;char b[2000];if(!fgets(b,2000,f))return false;long SM,HM;int n;if(fscanf(f,"%ld %ld %ld %ld %ld %d",&sr,&s1_,&e_,&SM,&HM,&n)!=6)return false;long m=sr>100000?1:10;sr*=m;s1_*=m;e_*=m;smid=SM/1e6;hmid=HM/1e6;
  for(int i=0;i<n;i++){Te t;long long a,c;if(fscanf(f," %c %d %ld %ld %ld %d %lld %lld",&t.ty,&t.c,&t.l,&t.j,&t.g,&t.k,&a,&c)!=8)return false;if(llabs(a)>4000000000000000LL||llabs(c)>4000000000000000LL)return false;t.l*=m;t.j*=m;t.g*=m;t.c0=a/1e9;t.c1=c/1e9;if(t.ty=='F'||t.ty=='G')MODE=true;if((t.ty=='H'||t.ty=='G')&&t.k)return false;F_.push_back(t);}fclose(f);return true;}
// ---- cells, powers of z, graded models z^{q/1e5+f(s-sref)} x (model)
struct Cell{int ch;double u,hu,v,hv;bool end,axis;double s0,hs;}; static const Cell*CC; static double sg0,gmin,gmax; static map<long,TM> ZP; static map<pair<long,int>,S3> ZF;
static TM zpd(double q){const Cell&C=*CC;TM r=cst(0);if(C.end){if(!(q>0)){printf("power at the end\n");exit(5);}double w=exp(q*C.u)*G1;r.c[0]=w/2;r.r=w/2*G1;}else{double w=exp(q*C.u),x=1,y=fabs(q)*C.hu;for(int k=0;k<=Q;k++){if(k)x*=q*C.hu/k;r.c[ix[k][0]]=w*x;}double f=1;for(int k=1;k<=Q+1;k++)f*=y/k;r.r=w*(f*exp(y)*(1+1e-9)+exp(y)*(4e-15+1.5e-15*fabs(q)*(fabs(C.u)+C.hu)));}return r;}
static const TM& zp(long q){auto it=ZP.find(q);if(it!=ZP.end())return it->second;return ZP.emplace(q,q==0?cst(1):zpd(q/1e5)).first->second;}
static const S3& zf(long q,int f){auto it=ZF.find({q,f});if(it!=ZF.end())return it->second;const Cell&C=*CC;S3 r=zero3();if(f==0)r=lift(zp(q));else if(C.end){double e=q/1e5+min(f*gmin,f*gmax);if(!(e>0)){printf("power at the end\n");exit(5);}r.r=exp(e*C.u)*G1;}
  else{TM Z=zpd(q/1e5+f*sg0),lu=cst(f*C.hs*C.u,1e-15*C.hs*(fabs(C.u)+C.hu));lu.c[ix[1][0]]=f*C.hs*C.hu;double um=C.hs*(fabs(C.u)+C.hu)*G1,sup=n1(Z)+Z.r;TM y=Z;for(int i=0;i<=KS;i++){if(i)y=(1./i)*(y*lu);memcpy(r.c[i],y.c,sizeof y.c);r.r+=y.r;}double g=1;for(int i=1;i<=KS+1;i++)g*=um/i;r.r=(r.r+sup*g*exp(um)*(1+1e-9))*G1;}return ZF.emplace(make_pair(q,f),r).first->second;}
struct ZT{long q;TM t;}; struct ZS{long q;int f;S3 t;}; static bool isz(const ZS&a){return a.t.r==0&&n1(a.t)==0;}
static ZS Z0(){return {0,0,zero3()};} static ZT operator*(const ZT&a,const ZT&b){return {a.q+b.q,a.t*b.t};} static ZT operator*(double s,const ZT&b){return {b.q,s*b.t};}
static ZS operator*(const ZS&a,const ZS&b){return {a.q+b.q,a.f+b.f,a.t*b.t};} static ZS operator*(const ZT&a,const ZS&b){return {a.q+b.q,b.f,b.t*a.t};} static ZS operator*(const SP&p,const ZS&b){return {b.q,b.f,b.t*p};} static ZS operator*(double s,const ZS&b){return {b.q,b.f,b.t*num(s)};}
static ZS operator+(const ZS&a,const ZS&b){if(isz(b))return a;if(isz(a))return b;if(a.q==b.q&&a.f==b.f)return {a.q,a.f,a.t+b.t};double d=(b.q-a.q)/1e5;int f=b.f-a.f;double lo=d+min(f*gmin,f*gmax),hi=d+max(f*gmin,f*gmax);if(lo>1e-9)return {a.q,a.f,a.t+(f?b.t*zf(b.q-a.q,f):b.t*zp(b.q-a.q))};if(hi<-1e-9)return {b.q,b.f,b.t+(f?a.t*zf(a.q-b.q,-f):a.t*zp(a.q-b.q))};printf("exponents cross\n");exit(6);}
static ZS operator-(const ZS&a,const ZS&b){return a+(-1.)*b;} static ZS lft(const ZT&a){return {a.q,0,lift(a.t)};}
struct FS{ZS S,L,J,G,Y,LL,JJ,GG,LJ,LG,JG;};
static const double X2=1.1780972450961724; // 3 pi/8
static bool ZSIMPLE; 
static bool build(const Cell&C,ZS&H,ZS&G,ZS&I){ wide=false;CC=&C;ZP.clear();ZF.clear();ZSIMPLE=false;const double s0=C.s0,hs=C.hs,sref=sr/1e5,s1=s1_/1e5,e=e_/1e5,N=s1+1;sg0=s0-sref;gmin=sg0-hs-1e-12;gmax=sg0+hs+1e-12;const long O=100000;
  const SP Nu=sp(s0+1,hs),n0=sp(1-(s1-s0)/2,hs/2),SG=sp(sg0,hs),MSG=sp(-sg0,-hs);const bool inf=C.ch>=4,X=(C.ch==0||C.ch==2);
  TM one=cst(1),z=zp(O),S,A,La,Lw,ms;map<long,TM> tS,tA,tX;ZT cV,sV,rho2,ir2,rR,R2,t,ti,q1,iq,om,chi,oma,b1,Re,Rm;TM XX,ch1;
  auto gt=[&](map<long,TM>&M,const TM&B,long k)->const TM&{auto it=M.find(k);if(it!=M.end())return it->second;return M.emplace(k,k==0?one:pw(B,k/2e5)).first->second;};
  auto pS=[&](long k)->const TM&{return gt(tS,S,k);};auto pA=[&](long k)->const TM&{return gt(tA,A,k);};auto eX=[&](long k)->const TM&{auto it=tX.find(k);if(it!=tX.end())return it->second;return tX.emplace(k,k==0?one:texp((k/2e5)*XX)).first->second;}; // S^{k/2}, A^{k/2}, e^{kX/2}, k in 1e-5
  if(!inf){TM c=cst(0),sn=cst(0);double cv=cos(C.v),sv=sin(C.v),f=1,ex=exp(C.hv);for(int k=0;k<=Q;k++){if(k)f*=C.hv/k;double cc[4]={cv,-sv,-cv,sv},ss[4]={sv,cv,-sv,-cv};c.c[ix[0][k]]=cc[k%4]*f;sn.c[ix[0][k]]=ss[k%4]*f;}f*=C.hv/(Q+1);c.r=sn.r=f*(1+1e-9)+4e-15*ex;
    TM cY=C.ch<2?c:-1.*c,w=2.*cY+z,h=z*w;S=h+1;A=X?0.5*h+1:0.5*(h+z*z)+0.5;if(wide)return false;const TM&iS=pS(-2*O);cV={0,-1.*cY};sV={0,sn};rho2={X?2*O:0,iS};R2={X?0:2*O,iS};ir2={X?-2*O:0,S};rR={O,iS};t={X?O:-O,one};ti={X?-O:O,one};const TM&iA=pA(-2*O);
    q1={X?0:2*O,0.5*iA};iq={0,0.5*(S*iA)};om=X?ZT{O,-1.*(w*iS)}:ZT{0,-1.*((2.*(z*cY)+1)*iS)};TM K=X?h+z*z+1:h+2;ch1=pw(K,-.5)*pS(O);chi={0,ch1};oma=X?ZT{O,(cY+z)*iS}:ZT{0,(z*cY+1)*iS};
    Re={X?0:e_,pS(-e_)};if(X){if(C.end||fabs(h.c[0])+osc(h)<0.45)Rm={O,w*phi(h,-e/2)};else Rm={O,(pS(-e_)+(-1))*zp(-O)};}else Rm={0,zp(e_)*pS(-e_)+(-1)};
    TM lA=lg(A);La=0.5*lg(S)-lA;Lw=-1.*lA;TM an=cst(C.v,1e-15*(fabs(C.v)+C.hv));an.c[ix[0][1]]=C.hv;ms=pS(-2*(s1_+O))*pw(C.axis?snc(an,-1):sn,s1-1);}
  else{TM ta=cst(C.v);ta.c[ix[0][1]]=C.hv;TM xp=C.ch==4?one:C.ch==5?cst(-1):ta,vp=C.ch<6?ta:one,V=z*vp;XX=z*xp;TM sh=snc(0.5*XX,1),sc=snc(0.5*V,-1);S=(xp*xp)*(sh*sh)+(vp*vp)*(sc*sc);TM k2=z*z;A=0.5*(k2*(eX(-2*O)*S))+0.5;if(wide)return false;const TM&iS=pS(-2*O);const TM&iA=pA(-2*O);TM sV1=vp*snc(V,-1);
    cV={0,(-0.5)*((V*V)*(sc*sc))+1};sV={O,sV1};rho2={-2*O,eX(-2*O)*iS};R2={-2*O,eX(2*O)*iS};ir2={2*O,eX(2*O)*S};rR={-2*O,iS};t={0,eX(-2*O)};ti={0,eX(2*O)};q1={0,0.5*iA};iq={2*O,0.5*((eX(-2*O)*S)*iA)};om={-2*O,R2.t-k2};
    TM K=k2*(eX(2*O)*S)+1;TM cc=(eX(O)*pS(O))*pw(K,-.5);chi={O,cc};ch1=z*cc;oma={-O,(-1.)*((xp*snc(XX,1))*iS)+0.5*z};Re={-e_,eX(e_)*pS(-e_)};Rm={-e_,Re.t-zp(e_)};TM lA=lg(A);La=(-0.5)*XX+0.5*lg(S)-lA;Lw=(-1.)*XX-lA;TM b=C.ch==6||C.axis?snc(V,-1):sV1;ms=pS(-2*(s1_+O))*pw(b,s1-1);}
  if(wide)return false; ZT bb=rR*sV,b2=bb*bb,ch2=chi*chi,k1r=rho2*ch2;k1r.t=k1r.t*pw(ch1+1,-1);ZT c3r=(rho2*ch2)*chi;
  // E'=rho^{-nu}w^{s-sref}
  S3 Om=expS(lift(La)*SG);ZS Ep={X?-(sr+O):inf?sr+O:0,X?0:1,Om*(inf?eX(sr+O)*pS(sr+O):pS(sr+O))},E=Nu*Ep;ZS kr=n0*lft(k1r)-lft(c3r);if(wide)return false;
  // sums over the terms, grouped by family and order in z
  auto ord=[&](long l,long j,long g)->long{return inf?-(l+j+g):X?l:j;};const long oW=om.q;struct Sum{S3 a[11];bool y,q;};static map<pair<int,long>,Sum> M;M.clear();TM ok[3]={one,om.t,om.t*om.t};
  auto get=[&](int id,long q)->Sum&{auto it=M.find({id,q});if(it!=M.end())return it->second;Sum s;memset(&s,0,sizeof s);return M.emplace(make_pair(id,q),s).first->second;};
  auto base=[&](long l,long j,long g)->TM{TM h=pS(-(l+j+g))*pA(g);return inf?h*eX(j-l+g):h;};const double xs=(s0-smid)/hmid;
  for(const Te&T:F_){SP co=sp(T.c0+T.c1*xs,T.c1*hs/hmid,fabs(T.c0)+3*fabs(T.c1)),L=sp(T.l/1e5-sg0,-hs),J=sp(T.j/1e5-sg0,-hs),Gg=sp(T.g/1e5+2*sg0,2*hs);int id=T.ty=='H'?0:T.ty=='A'?2+T.c:T.ty=='B'?4+T.c:T.ty=='F'?6+T.c:8;TM h=base(T.l,T.j,T.g),f=T.k?h*ok[T.k]:h;long q=ord(T.l,T.j,T.g);
    Sum&s=get(id,q+T.k*oW);acc(s.a[0],co,f);acc(s.a[1],co*L,f);acc(s.a[2],co*J,f);acc(s.a[3],co*Gg,f);if(T.k){Sum&y=get(id+20,q+(T.k-1)*oW);SP c2=co;for(double&v:c2.a)v*=2*T.k;c2.e*=2*T.k;acc(y.a[4],c2,h*ok[T.k-1]);}
    if(id==8){acc(s.a[5],co*L*L,f);acc(s.a[6],co*J*J,f);acc(s.a[7],co*Gg*Gg,f);acc(s.a[8],co*L*J,f);acc(s.a[9],co*L*Gg,f);acc(s.a[10],co*J*Gg,f);}
    if(id==0){long sl=T.l+T.j+T.g,jj=e_-sr-O-sl;SP J0=sp(e-s0-1-sl/1e5,-hs);TM f0=base(T.l,jj,T.g);Sum&w=get(1,ord(T.l,jj,T.g));acc(w.a[0],co,f0);acc(w.a[1],co*L,f0);acc(w.a[2],co*J0,f0);acc(w.a[3],co*Gg,f0);}}
  if(wide)return false; FS f[9];for(int i=0;i<9;i++){ZS*p=(ZS*)&f[i];for(int k=0;k<11;k++)p[k]=Z0();}
  for(auto&kv:M){int id=kv.first.first%20;ZS*p=(ZS*)&f[id];for(int k=0;k<(id==8?11:5);k++){S3&a=kv.second.a[k];if(a.n==0)continue;fin(a);p[k]=p[k]+ZS{kv.first.second,0,a};}}
  const ZT ct=cV*t,st=sV*t,cti=cV*ti,rc=rR*cV,rs=rR*sV;auto Jt=[&](const FS&a)->ZS{ZS r=a.J+q1*a.G;return isz(a.Y)?r:r+R2*a.Y;};
  auto vec=[&](const FS&p,const FS&P,ZS&v1,ZS&v2,ZS&dv){v1=rho2*P.S+rc*p.S;v2=rs*p.S;ZS j0=Jt(p),j1=Jt(P);dv=rho2*(N*(P.S+p.S)+P.L+ct*j1+j0+cti*p.L);};  // rho F_1, rho F_2, rho^2 div_a F ; F=P S_P+p S_p
  H=f[0].S;ZS hJ=Jt(f[0]),H1=f[0].L+ct*hJ,H2=st*hJ,h0J=Jt(f[1]),q_1=f[1].L+ct*h0J,q_2=st*h0J; {ZS a=n0*Ep;ZS x=Nu*(Rm*a);q_1=q_1-x+e*((ct*Re)*a);q_2=q_2+e*((st*Re)*a);}
  ZS A1,A2,dA,B1,B2,dB;vec(f[2],f[3],A1,A2,dA);vec(f[4],f[5],B1,B2,dB);
  ZS M13=n0*H+0.5*H1+A1,M23=0.5*H2+A2,M33=n0*(n0*H+H1+2.*A1)+dA,cq=chi*H1-q_1,g1=Z0(),g2=Z0(),D1=Z0(); const double j1=(s1-2)/2;
  if(MODE){const FS&g=f[8];ZS u=Jt(g);g1=b2*(g.L+ct*u+2.*g.S);g2=st*(b2*u)+2.*((bb*oma)*g.S);D1=g.LL+(N+2)*g.L+(t*t)*(g.JJ+2.*(q1*g.JG)+(q1*q1)*g.GG+(N+2)*u+2.*((q1*iq)*g.G))+2.*(ct*(g.LJ+q1*g.LG));} // D1=rho^2[Delta_a ghat+4(ghat_rho/rho+ghat_R/R)]
  ZS b=B1+0.5*cq-c3r*H,M24=0.5*(chi*H2-q_2)+B2;if(MODE){b=b+(0.5*j1)*g1;M24=M24+(0.5*j1)*g2;}ZS M34=n0*b+dB-0.5*(c3r*H1);
  ZS iH,iM,iG,EH=E+H;iH.q=-H.q;iH.f=-H.f;if(!inv3(H.t,iH.t))return false;iM.q=-EH.q;iM.f=-EH.f;if(!inv3(EH.t,iM.t))return false;
  G=M33-(M23*M23)*iH-(M13*M13)*iM;iG.q=-G.q;iG.f=-G.f;if(!inv3(G.t,iG.t))return false;
  ZS Ek=E*kr,T=M34-(M23*M24)*iH-(M13*(Ek+b))*iM,l=iM*(H*(Ek*kr)-b*(2.*Ek+b))+(c3r*c3r)*H-c3r*cq-(M24*M24)*iH-(T*T)*iG;if(MODE)l=l-j1*(c3r*g1);
  if(MODE){ZS F1,F2,dF;vec(f[6],f[7],F1,F2,dF);ZS t1=n0*F1+dF-0.5*(b2*D1)-(M23*F2)*iH-(M13*F1)*iM,D=b2*G+(2*s1)*(rho2*H),iD;iD.q=-D.q;iD.f=-D.f;ZS last;if(inv3(D.t,iD.t))last=(b2*(t1*t1))*iD;else{if(inf||!(C.end||C.u<-4))return false;last=(t1*t1)*iG;ZSIMPLE=true;}l=l-((s1-2)/(s1+2))*((F2*F2)*iH+(F1*F1)*iM+last);}
  I=ir2*l;I.t=(I.t*expS(lift(Lw)*MSG))*ms;I.q+=inf?-(s1_+O):s1_+O;if(!inf)I.f-=1;return !wide;}
static S3 full(const ZS&a){return a.q==0&&a.f==0?a.t:a.t*zf(a.q,a.f);}
// ---- integration
static double Es[KS+1],Er=0,TOL=2e-8,mom[2][Q+1];static long ncell=0,nint=0,nfail=0,nsimple=0;static double part[7];
static void moments(double be){for(int j=0;j<=Q;j++){mom[0][j]=j%2?0:2./(j+1);double s=0,b=1;for(int i=0;i<=j;i++){double p=be+i+1,t=b*pow(2,p)/p;s+=(j-i)%2?-t:t;b=b*(j-i)/(i+1);}mom[1][j]=s;}}
static bool run(const Cell&C,int lev=0){ncell++;static ZS H,G,I;bool ok=build(C,H,G,I);const double be=s1_/1e5-1;double wy=C.axis?pow(C.hv,be+1):C.hv,ay=C.axis?pow(2,be+1)/(be+1):2;double err=1e9;S3 D=zero3();
  if(ok&&C.end){double g=I.q/1e5+min(I.f*gmin,I.f*gmax);if(!(g>0)){printf("tail diverges\n");exit(7);}Er+=(n1(I.t)+I.t.r)*exp(g*C.u)/g*wy*ay*(1+1e-9);nint++;if(ZSIMPLE)nsimple++;return true;}
  if(ok){D=full(I);err=(D.r+1e-13*n1(D))*2*C.hu*wy*ay*(1+1e-9);}
  if(ok&&err<=TOL){nint++;if(ZSIMPLE)nsimple++;Er+=err;double s=0;for(int k=0;k<=KS;k++){double q=0;for(int i=0;i<NC;i++)q+=D.c[k][i]*mom[0][dx[i]]*mom[C.axis?1:0][dy[i]];Es[k]+=q*C.hu*wy;if(!k)s=q*C.hu*wy;}part[C.ch]+=s;return true;}
  if(lev>=16){nfail++;if(nfail<20)printf("FAIL ch %d u %.5f %.5f v %.5f %.5f end %d ok %d err %.2e\n",C.ch,C.u,C.hu,C.v,C.hv,(int)C.end,(int)ok,err);return false;}
  int dir=2;if(C.end)dir=1;else if(ok){double a=0,b=0;for(int k=0;k<=KS;k++)for(int i=0;i<NC;i++)if(dg[i]>=4){a+=fabs(D.c[k][i])*(dx[i]>dy[i]);b+=fabs(D.c[k][i])*(dy[i]>dx[i]);}dir=a>8*b?0:b>8*a?1:2;}
  bool r=true;for(int q=0;q<4;q++){if(dir==0&&q>1)break;if(dir==1&&q>1)break;Cell B=C;int p=dir==1?0:(q&1),w=dir==1?q:dir==2?q>>1:0;if(dir!=1){B.hu/=2;B.u+=p?B.hu:-B.hu;}if(dir!=0){B.hv/=2;B.v+=w?B.hv:-B.hv;B.axis=C.axis&&!w;}r=run(B,lev+1)&&r;}return r;}
int main(int argc,char**argv){init();if(argc<3||!load(argv[1])){printf("input?\n");return 2;}moments(s1_/1e5-1);string mode=argv[2];const double PI=3.141592653589793;
  if(mode=="eval"){int ch;double u,v,s;while(scanf("%d %lf %lf %lf",&ch,&u,&v,&s)==4){Cell C={ch,u,0,v,0,false,false,s,0};ZS H,G,I;if(!build(C,H,G,I)){printf("no\n");continue;}S3 a=full(H),b=full(G),c=full(I);printf("%.17g %.3g %.17g %.3g %.17g %.3g\n",a.c[0][0],a.r,b.c[0][0],b.r,c.c[0][0],c.r);}return 0;}
  if(mode=="cells"){int n=atoi(argv[3]);srand(atoi(argv[4]));double hm=atof(argv[5]);auto rnd=[&](int k){return (int)(rand()/(RAND_MAX+1.0)*k);};for(int i=0;i<n;i++){Cell C;ZS H,G,I;do{int ch=i%7;double f=ldexp(1.,-rnd(4));C.ch=ch;C.end=false;C.hs=hm*ldexp(1.,-rnd(3));C.s0=smid+(rnd(1001)/500.-1)*(hmid-C.hs);C.hu=0.25*f;double p=i%3==0?rnd(4):i%3==1?rnd(20):rnd(100);p=(2*floor(p/(2*C.hu))+1)*C.hu;C.u=ch<2?-p:ch<4?-X2-p:log(X2)-p;if(ch<4){C.hv=PI/32*f;int m=(int)lround(8/f);C.v=(2*rnd(m)+1)*C.hv;}else{C.hv=f/8;int m=(int)lround(4/f);C.v=(2*rnd(m)+1)*C.hv;if(ch==6&&rnd(2))C.v=-C.v;}C.axis=ch<6&&C.v<1.5*C.hv;}while(!build(C,H,G,I));
      printf("CELL %d %.17g %.17g %.17g %.17g %d %.17g %.17g %d\n",C.ch,C.u,C.hu,C.v,C.hv,(int)C.axis,C.s0,C.hs,(int)ZSIMPLE);S3 a[3]={full(H),full(G),full(I)};for(S3&x:a){printf("%.17g",x.r);for(int k=0;k<=KS;k++)for(int q=0;q<NC;q++)printf(" %.17g",x.c[k][q]);printf("\n");}}return 0;}
  double sa=argc>4?atof(argv[3]):smid-hmid,sb=argc>4?atof(argv[4]):smid+hmid;int nl=argc>5?atoi(argv[5]):1;if(argc>6)TOL=atof(argv[6]);bool all=true;const double TS=72,TI=132;
  for(int L=0;L<nl;L++){double hs=(sb-sa)/(2*nl)+1e-9,s0=sa+(2*L+1)*(sb-sa)/(2*nl);memset(Es,0,sizeof Es);memset(part,0,sizeof part);Er=0;ncell=nint=nfail=nsimple=0;
    auto col=[&](int ch,double off,double T,double v,double hv,bool ax){double p=0;while(p<T){double len=p<8?0.5:p<16?1:p<32?2:4;run({ch,off-(p+len/2),len/2,v,hv,false,ax,s0,hs});p+=len;}run({ch,off-T,0,v,hv,true,ax,s0,hs});};
    for(int ch=0;ch<4;ch++)for(int i=0;i<8;i++)col(ch,ch<2?0:-X2,TS,(2*i+1)*PI/32,PI/32,i==0);
    for(int ch=2;ch<4;ch++)for(int i=0;i<4;i++)for(int j=0;j<2;j++)run({ch,-X2*(2*i+1)/8,X2/8,X2+(2*j+1)*PI/32,PI/32,false,false,s0,hs});
    for(int ch=4;ch<7;ch++)for(int i=ch<6?0:-4;i<4;i++)col(ch,log(X2),TI,(2*i+1)/8.,1/8.,ch<6&&i==0);
    Er+=1e-10;double lw=Es[0]-fabs(Es[1])-fabs(Es[2])-fabs(Es[3])-Er;bool ok=nfail==0&&lw>0;all=all&&ok;
    printf("s in [%.9f,%.9f]: E(s)=%.8f%+.3e y%+.3e y^2%+.3e y^3 +- %.2e, |y|<=1 ; evaluations %ld, cells %ld (simpler bound in %ld), failures %ld\n   parts:",s0-hs,s0+hs,Es[0],Es[1],Es[2],Es[3],Er,ncell,nint,nsimple,nfail);for(double x:part)printf(" %.5f",x);printf("\n   %s: H>0, G>0 everywhere and E(s) >= %.8f for all s of this interval\n",ok?"VERIFIED":"NOT VERIFIED",lw);fflush(stdout);}
  return all?0:1;}
