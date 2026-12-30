// Curated by Paata Ivanisvili
// Own rigorous verification of M(p;s) > 0, H(p;s) > 0 for all p and ALL s of an interval (extension of indep_verify.cpp of the R10 audit by the variable s).
// Written from (4.3) of NR1 and (2.1) of NR2. Every entry of w^{s-7/5}M (scaled) is a polynomial in (x,y,sigma), |x|,|y|,|sigma|<=1, of degree Q in (x,y) and KS in sigma,
// plus a remainder number r. s = s0+hs*sigma. Rounding to nearest; all rounding errors are added to r; no directed rounding.
// Regions: 0: rho<=exp(-7/8); 1: |p|<=exp(-7/8); 2: |p|>=exp(3/4); 3: cells of [-2.25,2.25]x[0,2.25]. In 0,1,2: z=rho,|p|,1/|p|, u=log z, polar angle.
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
struct TM{double c[NC],r;}; struct S3{double c[KS+1][NC],r,s;int n;}; struct SP{double a[KS+1],e;};   // SP: polynomial in sigma, e = bound for the sum of the errors of its coefficients
static void init(){int k=0;for(int d=0;d<=Q;d++)for(int j=0;j<=d;j++,k++){dx[k]=d-j;dy[k]=j;dg[k]=d;ix[d-j][j]=k;} for(int a=0;a<NC;a++)for(int b=0;b<NC;b++)if(dg[a]+dg[b]<=Q)MT.push_back({a,b,ix[dx[a]+dx[b]][dy[a]+dy[b]]});}
static double n1v(const double*c){double s=0;for(int i=0;i<NC;i++)s+=fabs(c[i]);return s;} static double n1(const TM&a){return n1v(a.c);} static double n1(const S3&a){double s=0;for(int k=0;k<=KS;k++)s+=n1v(a.c[k]);return s;}
static double n1(const SP&p){double s=0;for(int k=0;k<=KS;k++)s+=fabs(p.a[k]);return s;}
static inline void core(double*o,const double*a,const double*b){for(const T3&t:MT)o[t.c]+=a[t.a]*b[t.b];}
static double over(const double*a,const double*b){double A[Q+1]={0},B[Q+1]={0},ov=0;for(int i=0;i<NC;i++){A[dg[i]]+=fabs(a[i]);B[dg[i]]+=fabs(b[i]);}for(int d=0;d<=Q;d++)for(int e=Q-d+1;e<=Q;e++)ov+=A[d]*B[e];return ov;}
static TM cst(double v,double err=0){TM r;memset(&r,0,sizeof r);r.c[0]=v;r.r=err;return r;}
static TM operator+(const TM&a,const TM&b){TM r;for(int i=0;i<NC;i++)r.c[i]=a.c[i]+b.c[i];r.r=(a.r+b.r+U*n1(r))*G1;return r;}
static TM operator-(const TM&a,const TM&b){TM r;for(int i=0;i<NC;i++)r.c[i]=a.c[i]-b.c[i];r.r=(a.r+b.r+U*n1(r))*G1;return r;}
static TM operator*(double s,const TM&a){TM r;for(int i=0;i<NC;i++)r.c[i]=s*a.c[i];r.r=(fabs(s)*a.r+12*U*fabs(s)*n1(a))*G1;return r;}
static TM operator+(const TM&a,double s){TM r=a;r.c[0]+=s;r.r=(a.r+U*(fabs(r.c[0])+fabs(s)))*G1;return r;}
static TM operator*(const TM&a,const TM&b){TM r;memset(&r,0,sizeof r);core(r.c,a.c,b.c);double na=n1(a),nb=n1(b);r.r=(over(a.c,b.c)+a.r*nb+b.r*na+a.r*b.r+60*U*na*nb)*G1+1e-300;return r;}
static TM series(const TM&h,const double*b,const double*er,double rem){TM S=cst(b[Q],er?er[Q]:60*U*fabs(b[Q]));for(int k=Q-1;k>=0;k--){S=S*h;S.c[0]+=b[k];S.r+=(er?er[k]:0)+60*U*(fabs(b[k])+fabs(S.c[0]));} S.r=(S.r+rem)*G1;return S;}
static bool split0(const TM&A,TM&h,double&c0,double&H){c0=A.c[0];if(!(c0>0)){wide=true;return false;}H=A.r;for(int i=1;i<NC;i++)H+=fabs(A.c[i]);H=H/c0*G1;if(!(H<0.6)){wide=true;return false;}h=A;h.c[0]=0;h=(1/c0)*h;return true;}
static TM pw(const TM&A,double a){TM h;double c0,H;if(!split0(A,h,c0,H))return cst(1);double b[Q+2];b[0]=1;for(int k=1;k<=Q+1;k++)b[k]=b[k-1]*(a-(k-1))/k;double th=max(1.0,(fabs(a)+Q+1)/(Q+2));if(!(th*H<0.95)){wide=true;return cst(1);}
  TM S=series(h,b,0,fabs(b[Q+1])*pow(H,Q+1)/(1-th*H)*(1+1e-9));double C=pow(c0,a);TM r=C*S;r.r+=fabs(C)*(n1(S)+S.r)*(4e-15+4e-16*fabs(a*log(c0)));return r;}
static TM lg(const TM&A){TM h;double c0,H;if(!split0(A,h,c0,H))return cst(1);double b[Q+1];b[0]=log(c0);for(int k=1;k<=Q;k++)b[k]=(k%2?1.:-1.)/k;return series(h,b,0,pow(H,Q+1)/((Q+1)*(1-H))*(1+1e-9)+4*U*fabs(b[0])+1e-300);}
static TM pser(const TM&t,const vector<double>&bb){ // sum_n bb[n]t^n for |t|<=0.45, bb[n] with relative error <= 4nU, |bb[n+1]/bb[n]|<=1.1 for large n
  double t0=t.c[0],h1=t.r;for(int i=1;i<NC;i++)h1+=fabs(t.c[i]);h1*=G1;double T=fabs(t0)+h1;if(!(T<=0.45)){wide=true;return cst(1);} const int NN=bb.size()-1;double b[Q+1],er[Q+1],D=0;
  for(int k=0;k<=Q+1;k++){double s=0,sa=0,bin=1,p=1,last=0,x=(k<=Q)?t0:T;for(int n=k;n<=NN;n++){if(n>k){bin=bin*n/(n-k);p*=x;}double w=bin*bb[n]*p;s+=w;sa+=fabs(w);last=fabs(w);}if(k<=Q){b[k]=s;er[k]=2e-13*sa+3*last;}else D=(sa+3*last)*(1+1e-9);}
  TM h=t;h.c[0]=0;return series(h,b,er,D*pow(h1,Q+1)*(1+1e-9));}
static TM phi(const TM&t,double a){vector<double> bb(261);double q=1;for(int k=1;k<=261;k++){q*=(a-(k-1))/k;bb[k-1]=q;}return pser(t,bb);}      // ((1+t)^a-1)/t
static TM ell(const TM&t){vector<double> bb(261);for(int k=0;k<261;k++)bb[k]=(k%2?-1.:1.)/(k+1);return pser(t,bb);}                              // log(1+t)/t
// ---- polynomials in sigma and three-variable models
static SP sp(double a,double b=0,double sc=-1){SP p={{a,b,0,0},0};p.e=6*U*(sc<0?fabs(a)+fabs(b)+4:sc);return p;} static SP num(double a){SP p={{a,0,0,0},8*U*fabs(a)};return p;}
static SP operator*(const SP&a,const SP&b){SP r;memset(&r,0,sizeof r);for(int i=0;i<=KS;i++)for(int j=0;i+j<=KS;j++)r.a[i+j]+=a.a[i]*b.a[j];for(int i=0;i<=KS;i++)for(int j=0;j<=KS;j++)if(i+j>KS&&a.a[i]!=0&&b.a[j]!=0){printf("degree in sigma\n");exit(4);}double A=n1(a),B=n1(b);r.e=(A*b.e+B*a.e+a.e*b.e+8*U*A*B)*G1;return r;}
static SP operator*(double s,const SP&a){SP r=a;for(int i=0;i<=KS;i++)r.a[i]*=s;r.e=(fabs(s)*a.e+4*U*fabs(s)*n1(a))*G1;return r;}
static S3 zero3(){S3 r;memset(&r,0,sizeof r);return r;}
static void acc(S3&M,const SP&c,const TM&T){double nt=n1(T),nc=0;for(int k=0;k<=KS;k++)if(c.a[k]!=0){nc+=fabs(c.a[k]);for(int i=0;i<NC;i++)M.c[k][i]+=c.a[k]*T.c[i];}M.r+=nc*T.r+c.e*(nt+T.r)+2*U*nc*nt;M.s+=nc*nt;M.n++;}
static void acc(S3&M,const S3&T){for(int k=0;k<=KS;k++)for(int i=0;i<NC;i++)M.c[k][i]+=T.c[k][i];M.r+=T.r;M.s+=n1(T);M.n++;}
static void fin(S3&M){M.r=(M.r+(M.n+2)*U*M.s)*G1;M.s=n1(M);M.n=1;}
static S3 lift(const TM&T){S3 r=zero3();memcpy(r.c[0],T.c,sizeof T.c);r.r=T.r;r.s=n1(T);r.n=1;return r;}
static S3 operator+(const S3&a,const S3&b){S3 r=a;acc(r,b);r.r+=U*n1(a);fin(r);return r;}
static S3 operator*(const S3&A,const TM&T){S3 r=zero3();double ov=0,na=0;for(int k=0;k<=KS;k++){double x=n1v(A.c[k]);if(x==0)continue;na+=x;core(r.c[k],A.c[k],T.c);ov+=over(A.c[k],T.c);}double nt=n1(T);r.r=(ov+A.r*(nt+T.r)+na*T.r+60*U*na*nt)*G1+1e-300;return r;}
static S3 operator*(const S3&A,const SP&p){S3 r=zero3();double ov=0,na=0,np=n1(p);for(int k=0;k<=KS;k++){double x=n1v(A.c[k]);if(x==0)continue;na+=x;for(int j=0;j<=KS;j++){if(p.a[j]==0)continue;if(k+j<=KS)for(int i=0;i<NC;i++)r.c[k+j][i]+=p.a[j]*A.c[k][i];else ov+=x*fabs(p.a[j]);}}r.r=(ov+A.r*(np+p.e)+na*p.e+8*U*na*np)*G1;return r;}
static S3 operator*(double s,const S3&A){return A*num(s);}
static S3 operator*(const S3&A,const S3&B){S3 r=zero3();double ov=0,na=0,nb=0,x[KS+1],y[KS+1];for(int k=0;k<=KS;k++){x[k]=n1v(A.c[k]);y[k]=n1v(B.c[k]);na+=x[k];nb+=y[k];}for(int k=0;k<=KS;k++)for(int j=0;j<=KS;j++){if(x[k]==0||y[j]==0)continue;if(k+j<=KS){core(r.c[k+j],A.c[k],B.c[j]);ov+=over(A.c[k],B.c[j]);}else ov+=x[k]*y[j];}r.r=(ov+A.r*nb+B.r*na+A.r*B.r+240*U*na*nb)*G1+1e-300;return r;}
static S3 addc(S3 a,double s){a.c[0][0]+=s;a.r=(a.r+U*(fabs(a.c[0][0])+fabs(s)))*G1;return a;}
static S3 expS(const S3&X,int shift){ // shift 0: exp(X); shift 1: (exp(X)-1)/X
  double x=(n1(X)+X.r)*G1;if(!(x<0.5)){wide=true;return zero3();}const int n0=9;S3 E=lift(cst(1));for(int n=n0;n>shift;n--)E=addc((X*E)*num(1./n),1);double f=1;for(int k=1;k<=n0+1-shift;k++)f*=x/k;E.r=(E.r+f*exp(x)*(1+1e-9))*G1;return E;}
// ---- data (exponents in 1/1000; all functions are w^{-(s-sref)} times s-independent functions)
struct Te{char ty;int c;long l,j,g;int k;double c0,c1;}; static vector<Te> F_; static long sr,sp_,e_,m_,i0,j0_,et,e1_,e2_; static double smid,hmid;
static bool load(const char*fn){FILE*f=fopen(fn,"r");if(!f)return false;char b[999];if(!fgets(b,999,f))return false;long v[8],w[8],SM,HM;int n;if(fscanf(f,"%ld",&sr)!=1)return false;for(int i=0;i<8;i++)if(fscanf(f,"%ld %ld",v+i,w+i)!=2)return false;if(fscanf(f,"%ld %ld %d",&SM,&HM,&n)!=3)return false;
  long sl[8]={0,0,0,1000,1000,0,0,0};for(int i=0;i<8;i++)if(w[i]!=sl[i]){printf("unexpected slope\n");return false;} sp_=v[0];e_=v[1];m_=v[2];i0=v[3];j0_=v[4];et=v[5];e1_=v[6];e2_=v[7];smid=SM/1e6;hmid=HM/1e6; __int128 L0=0,L1=0;
  for(int i=0;i<n;i++){Te t;long dl,dj,dgg;long long c0,c1;if(fscanf(f," %c %d %ld %ld %ld %ld %ld %ld %d %lld %lld",&t.ty,&t.c,&t.l,&dl,&t.j,&dj,&t.g,&dgg,&t.k,&c0,&c1)!=11)return false;if(dl!=-1000||dj!=-1000||dgg!=2000){printf("unexpected exponents\n");return false;}t.c0=c0/1e9;t.c1=c1/1e9;F_.push_back(t);if(t.ty=='B'&&t.c==0&&t.l==-sr-1000&&t.k==0){L0+=c0;L1+=c1;}} fclose(f);
  // sum of c(s) = n_0(s) e/2, n_0 = (2-s'+s)/2, s = (SM+tau HM)/1e6: two exact identities
  if(L0*4!=(__int128)(2000000-1000*sp_+SM)*e_||L1*4!=(__int128)HM*e_){printf("leading condition fails\n");return false;} return true;}
struct Cell{int R;double u,hu,v,hv;bool end;double s0,hs;}; static const int IJ[4][4]={{0,1,2,3},{1,4,5,6},{2,5,7,8},{3,6,8,9}}; struct Mat{S3 m[11];};
struct Part{long e;int f;S3 t;}; struct Fam{long E;int f;S3 S,SL,SJ,SG,Y;bool y;}; typedef vector<Part> VP;
static bool build(const Cell&C,Mat&O){ wide=false;const int R=C.R;const double s0=C.s0,hs=C.hs,sg0=s0-sr/1000.;bool neg=false;const double NN=(sp_+1000)/1000.,e=e_/1000.;
  const SP Sp=sp(s0+1,hs),n0=sp(1-(sp_/1000.-s0)/2,hs/2),SG_=sp(sg0,hs),Sn=Sp*n0,Snn=Sn*n0,n2=n0*n0;
  const long jd=sr+1000-e_-m_;long sg[4][4]={{-(sr+1000),-i0,-sr-3000+et,-sr-1000-e1_},{-j0_,-j0_,-j0_-2000,-2*jd-2000+j0_},{m_,m_,m_+2000,sp_+1000+e2_},{0,0,0,0}};
  const double sgmin=sg0-hs-1e-12;
  map<long,TM> zc;auto zpd=[&](double q)->TM{TM r=cst(0);if(C.end){double w=exp(q*C.u)*G1;r.c[0]=w/2;r.r=w/2*G1;}else{double w=exp(q*C.u),x=1,y=fabs(q)*C.hu;for(int k=0;k<=Q;k++){if(k)x*=q*C.hu/k;r.c[ix[k][0]]=w*x;}double f=1;for(int k=1;k<=Q+1;k++)f*=y/k;r.r=w*(f*exp(y)*(1+1e-9)+exp(y)*(3e-15+5e-16*fabs(q*C.u)));}return r;};
  auto zp=[&](long q)->const TM&{auto it=zc.find(q);if(it!=zc.end())return it->second;return zc.emplace(q,q==0?cst(1):zpd(q/2000.)).first->second;};
  typedef pair<long,int> Key;static map<Key,S3> A[11];for(auto&x:A)x.clear();
  auto put=[&](int i,int j,long ex,int f,const S3&T){long q=R==3?0:2*ex-sg[R][i]-sg[R][j];if(R==3)f=0;if(f==0?q<0:q/2000.+sgmin<=1e-9){neg=true;return;}auto&m=A[IJ[i][j]];auto it=m.find({q,f});if(it==m.end())it=m.emplace(Key(q,f),zero3()).first;acc(it->second,T);};
  auto add=[&](int i,int j,long ex,int f,const S3&T){if(i>j)swap(i,j);put(i,j,ex,f,T);if(R==0&&i==0){S3 X=T*n0;if(j==0){put(0,2,ex-1000,f,X);put(2,2,ex-2000,f,X*n0);}else if(j==2)put(2,2,ex-1000,f,2.*X);else put(2,j,ex-1000,f,X);}};
  TM one=cst(1),z=one,c=one,sn=one,a,b;
  if(R==3){a=cst(C.u);a.c[ix[1][0]]=C.hu;b=cst(C.v);b.c[ix[0][1]]=C.hv;}
  else{if(C.end){double w=exp(C.u)*G1;z=cst(w/2,1e-15*w);z.c[ix[1][0]]=w/2;}else z=zp(2000);double cv=cos(C.v),sv=sin(C.v),f=1,ex=exp(C.hv);c=cst(0);sn=cst(0);for(int k=0;k<=Q;k++){if(k)f*=C.hv/k;double cc[4]={cv,-sv,-cv,sv},ss[4]={sv,cv,-sv,-cv};c.c[ix[0][k]]=cc[k%4]*f;sn.c[ix[0][k]]=ss[k%4]*f;}f*=C.hv/(Q+1);c.r=sn.r=f*(1+1e-9)+2e-15*ex;}
  map<long,TM> tr,tR,tq,pj,pg;map<pair<long,long>,TM> tF;TM r2,R2,q,w,t,p1,p2,P1,P2;
  if(R==0){w=2*c+z;t=z*w;R2=t+1;q=0.5*t+1;p1=c+z;p2=-1*sn;r2=one;}
  else if(R==1){P1=z-c;P2=sn;r2=z*(z-2*c)+1;R2=one;q=0.5*(z*z)+0.5;}
  else if(R==2){P1=(-1*(z*c))+1;P2=sn;r2=z*(z-2*c)+1;R2=one;q=0.5*(z*z)+0.5;}
  else{P1=a+(-1);P2=b;p1=a;p2=b;TM bb=b*b;r2=P1*P1+bb;R2=a*a+bb;q=0.5*R2+0.5;}
  auto gt=[&](map<long,TM>&M,const TM&X,long k)->const TM&{auto it=M.find(k);if(it!=M.end())return it->second;return M.emplace(k,k==0?one:pw(X,k/2000.)).first->second;};
  auto rr=[&](long l)->const TM&{return gt(tr,r2,l);};auto RR=[&](long j)->const TM&{return gt(tR,R2,j);};auto qq=[&](long g)->const TM&{return gt(tq,q,g);};
  TM iR=RR(-2000),ir=rr(-2000),i1=0.5*qq(-2000),i1c=(-1*i1)+1;bool small=(R==0)&&(C.end||exp(C.u+C.hu)<0.16);
  auto Phi=[&](long j,long g)->const TM&{auto it=tF.find({j,g});if(it!=tF.end())return it->second;return tF.emplace(make_pair(j,g),(R==0||R==3)?RR(j)*qq(g):qq(g)).first->second;};
  auto Psi=[&](long j,long g)->TM{if(small){auto X=pj.find(j);if(X==pj.end())X=pj.emplace(j,phi(t,j/2000.)).first;auto Y=pg.find(g);if(Y==pg.end())Y=pg.emplace(g,phi(0.5*t,g/2000.)).first;return w*(X->second*qq(g)+0.5*Y->second);}return(Phi(j,g)+(-1))*zp(-2000);};
  // Om = (|p|/G)^{s-sref} without the power of z (regions 1, 2: flag 1 = additional factor z^{s-sref})
  TM La=(R==0||R==3)?0.5*lg(R2)-lg(q):-1*lg(q);S3 X=lift(La)*SG_,Om=expS(X,0),OmZ=zero3();if(wide)return false; // OmZ=(Om-1)/z in region 0
  if(R==0){TM L1=small?w*(0.5*(ell(t)-ell(0.5*t))):La*zp(-2000);OmZ=(expS(X,1)*L1)*SG_;}
  TM z2=z*z,y1,y3,chi;S3 k1=zero3();
  if(R==0){TM x=z2+1;TM rt=pw(x,.5);chi=pw(x,-.5);y3=pw(x,-1.5);y1=chi*pw(rt+1,-1);acc(k1,n0,y1);acc(k1,num(-1),y3);}
  else if(R==2){TM x=z2+r2;chi=pw(x,-.5);y3=pw(x,-1.5);acc(k1,n0,((-1*(z*chi))+1)*rr(-1000));acc(k1,num(-1),z*(rr(1000)*y3));}
  else{TM x=r2+1;TM rt=pw(x,.5);chi=pw(x,-.5);y3=pw(x,-1.5);acc(k1,n0,chi*pw(rt+1,-1));acc(k1,num(-1),y3);} fin(k1);
  TM Pp;if(R==3)Pp=P1*p1+P2*p2;
  // geometry: parts of the first, second component of the gradient, of grad f.P and grad f.p
  auto der=[&](const Fam&f,VP*d1,VP*d2,VP*dP,VP*dp){ const long E=f.E;const int g=f.f;auto pb=[&](VP*v,long ex,const S3&T){if(v)v->push_back({ex,g,T});};
    if(R==0){S3 K=f.SJ*iR+f.SG*i1,K1=K*p1;pb(d1,E-1000,f.SL);pb(d1,E,K1);if(d2)pb(d2,E,K*p2);pb(dP,E,f.SL);pb(dP,E+1000,K1);if(dp){pb(dp,E-1000,f.SL*p1);pb(dp,E,f.SJ+f.SG*i1c);}if(f.y){S3 y=f.Y*p1;pb(d1,E-1000,y);if(d2)pb(d2,E-1000,f.Y*p2);pb(dP,E,y);if(dp)pb(dp,E-1000,f.Y*R2);}}
    else if(R==1){S3 B=f.SL*ir,B1=B*P1,y=f.SG*i1;if(f.y)y=y+f.Y;pb(d1,E-1000,f.SJ);pb(d1,E,B1);pb(d1,E+1000,y);if(d2)pb(d2,E,B*P2);if(dP){pb(dP,E-1000,f.SJ*P1);pb(dP,E,f.SL);pb(dP,E+1000,y*P1);}pb(dp,E,f.SJ);pb(dp,E+1000,B1);pb(dp,E+2000,y);}
    else if(R==2){S3 B=f.SL*ir,y=f.SJ+f.SG*i1;if(f.y)y=y+f.Y;S3 br=B*P1+y;pb(d1,E+1000,br);if(d2)pb(d2,E+2000,B*P2);if(dP)pb(dP,E,f.SL+y*P1);pb(dp,E,br);}
    else{S3 B=f.SL*ir,y=f.SJ*iR+f.SG*i1;if(f.y)y=y+f.Y;if(d1)pb(d1,0,B*P1+y*p1);if(d2)pb(d2,0,B*P2+y*p2);if(dP)pb(dP,0,f.SL+y*Pp);if(dp)pb(dp,0,B*Pp+y*R2);}};
  auto lin=[&](const Fam&f,const SP&co){VP d1,d2,dP;der(f,&d1,&d2,&dP,0);SP h=(-0.5)*co;for(auto&x:d1)add(0,3,x.e,x.f,x.t*h);for(auto&x:d2)add(1,3,x.e,x.f,x.t*h);for(auto&x:dP)add(3,3,x.e+(R==2?3000:0),x.f,(x.t*y3)*co);};
  const long B0=-sr-1000;S3 lead=zero3();
  if(R==0){S3 g=Om*k1;put(0,0,B0,0,Om*Sp);put(0,3,B0+1000,0,g*Sp);put(3,3,B0+2000,0,(g*k1)*Sp);S3 y=zero3();acc(y,-1.*Sp,Psi(e_,0));acc(y,num(e),RR(e_-2000)*p1);fin(y);S3 G=(Om*y)*n0;add(0,3,B0,0,-0.5*G);add(3,3,B0+1000,0,G*y3);
    lead=(OmZ*RR(e_-2000)+lift(Psi(e_-2000,0)))*((-0.5*e)*n0);}
  else{ // value of w^{s-sref} rho^{-s-1}
    S3 Bv=Om*rr(B0),fi=Bv*ir;const int f=R==3?0:1;const long E=R==2?-B0:0,o=R==2?1000:0;S3 g=(R==2?Bv*rr(-1000):Bv)*k1;
    put(0,0,E,f,(fi*(P1*P1))*Sp);put(0,1,E+o,f,(fi*(P1*P2))*Sp);put(1,1,E+2*o,f,(fi*(P2*P2))*Sp);put(0,2,E+o,f,-1.*((fi*P1)*Sn));put(1,2,E+2*o,f,-1.*((fi*P2)*Sn));put(2,2,E+2*o,f,fi*Snn);put(0,3,E+o,f,(g*P1)*Sp);put(1,3,E+2*o,f,(g*P2)*Sp);put(2,3,E+2*o,f,-1.*(g*Sn));put(3,3,E+2*o,f,(R==2?(Bv*k1)*k1:(g*k1)*r2)*Sp);
    Fam b1={E,f,Bv,Bv*(-1.*Sp),zero3(),zero3(),zero3(),false};lin(b1,-1.*n0);S3 B2=R==3?Bv*RR(e_):Bv;Fam b2={R==1?E+e_:R==2?E-e_:0,f,B2,B2*(-1.*Sp),B2*num(e),zero3(),zero3(),false};lin(b2,n0);}
  // sums over the terms of the certificate, grouped by type, centre, order in z
  TM wk[3]={one,one,one};{TM y=R==0?w:R==1?z2+(-1):R==2?(-1*z2)+1:R2+(-1);wk[1]=y;wk[2]=y*y;}
  auto ord=[&](long l,long j,long g,int k)->long{return R==0?l+1000*k:R==1?j:R==2?-(l+j+g+2000*k):0;};map<pair<int,long>,Fam> fam;S3 DP=zero3();
  auto newf=[&](long E){Fam f;f.E=E;f.f=0;f.S=f.SL=f.SJ=f.SG=f.Y=zero3();f.y=false;return f;};
  for(const Te&T:F_){ const double x=(s0-smid)/hmid;SP co=sp(T.c0+T.c1*x,T.c1*hs/hmid,fabs(T.c0)+3*fabs(T.c1)),L=sp(T.l/1000.-sg0,-hs),J=sp(T.j/1000.-sg0,-hs),G=sp(T.g/1000.+2*sg0,2*hs);
    int id=T.ty=='H'?6:(T.ty=='A'?0:T.ty=='B'?2:4)+(T.c==1?0:1);if(R==0&&id==3&&T.l==B0&&T.k==0)id=7;long E=ord(T.l,T.j,T.g,T.k);TM h=(R==0)?Phi(T.j,T.g):rr(T.l)*Phi(T.j,T.g),F=T.k?wk[T.k]*h:h;
    auto it=fam.find({id,E});if(it==fam.end())it=fam.emplace(make_pair(id,E),newf(E)).first;Fam&f=it->second;acc(f.S,co,F);acc(f.SL,co*L,F);acc(f.SJ,co*J,F);acc(f.SG,co*G,F);if(T.k){f.y=true;acc(f.Y,(2.*T.k)*co,T.k==1?h:wk[1]*h);}
    if(id==7)acc(lead,co,Psi(T.j,T.g));
    if(T.ty=='H'){long jj=e_-sr-1000-T.l-T.j-T.g;SP J0=sp(e-s0-1-(T.l+T.j+T.g)/1000.,-hs);long E0=ord(T.l,jj,T.g,0);TM F0=R==0?Phi(jj,T.g):rr(T.l)*Phi(jj,T.g);auto i2=fam.find({8,E0});if(i2==fam.end())i2=fam.emplace(make_pair(8,E0),newf(E0)).first;Fam&g=i2->second;acc(g.S,co,F0);acc(g.SL,co*L,F0);acc(g.SJ,co*J0,F0);acc(g.SG,co*G,F0);
      if(R==0){S3 d=zero3();acc(d,co*L,Psi(T.j,T.g)-Psi(jj,T.g));fin(d);A[10][Key(-1,(int)(-E))]=d;/* used below: one H-term per order */} }}
  for(auto&kv:fam){Fam&f=kv.second;fin(f.S);fin(f.SL);fin(f.SJ);fin(f.SG);fin(f.Y);}
  if(R==0){fin(lead);add(1,3,B0+1000,0,lead*p2);} map<long,S3> dps;if(R==0){for(auto&kv:A[10])dps[-(long)kv.first.second]=kv.second;A[10].clear();}
  for(auto&kv:fam){ const int id=kv.first.first;const Fam&f=kv.second;const long E=f.E;
    if(id==8){if(R!=0)lin(f,num(1));continue;}
    if(id==6){ add(0,0,E,0,f.S);add(1,1,E,0,f.S);{long q=R==3?0:2*E-2*sg[R][1];if(q<0)neg=true;else{auto it=A[10].find({q,0});if(it==A[10].end())it=A[10].emplace(Key(q,0),zero3()).first;acc(it->second,f.S);}} VP d1,d2,dP;der(f,&d1,&d2,&dP,0);for(auto&x:d1)add(0,2,x.e,0,0.5*x.t);for(auto&x:d2)add(1,2,x.e,0,0.5*x.t);
      if(R==0){ if(!dps.count(E)){printf("H orders\n");exit(5);}const Fam&g=fam.at({8,E});S3 K=f.SJ*iR+f.SG*i1,K0=g.SJ*iR+g.SG*i1,r1=f.SL+(K*p1)*z,X=dps[E]+(K+(-1.*K0))*p1+(-1.*((r1*y1)*z));S3 Sy=f.S*y3;
        add(0,3,E+1000,0,-1.*Sy);add(0,3,E,0,0.5*X);add(1,3,E,0,0.5*((K*chi+(-1.*K0))*p2));add(2,3,E,0,-0.5*(r1*y3));add(3,3,E+2000,0,Sy*y3);add(3,3,E+1000,0,-1.*(X*y3)); }
      else{ long sh=R==2?1000:0;S3 Sy=f.S*y3;add(0,3,E+2*sh,0,-1.*(Sy*P1));add(1,3,E+3*sh,0,-1.*(Sy*P2));for(auto&x:d1)add(0,3,x.e+sh,0,0.5*(x.t*chi));for(auto&x:d2)add(1,3,x.e+sh,0,0.5*(x.t*chi));for(auto&x:dP){S3 y=x.t*y3;add(2,3,x.e+3*sh,0,-0.5*y);add(3,3,x.e+4*sh,0,-1.*(y*chi));}add(3,3,E+4*sh,0,(Sy*y3)*r2); }
      continue; }
    const bool cP=(id==0||id==2||id==4);const int row=id<2?2:(id==4||id==5)?-1:3;VP D;der(f,0,0,cP?&D:0,cP?0:&D);if(row<0){add(3,3,E,0,f.S*num(NN));for(auto&x:D)add(3,3,x.e,0,x.t);continue;}
    add(2,row,E,0,f.S*num(NN));for(auto&x:D)add(2,row,x.e,0,x.t);
    if(cP){if(R==0)add(0,row,E+1000,0,f.S);else if(R==2){add(0,row,E-1000,0,f.S*P1);add(1,row,E,0,f.S*P2);}else{add(0,row,E,0,f.S*P1);add(1,row,E,0,f.S*P2);}}
    else{if(R==1)add(0,row,E+1000,0,f.S);else if(R==2)add(0,row,E-1000,0,f.S);else{add(0,row,E,0,f.S*p1);if(id!=7)add(1,row,E,0,f.S*p2);}} }
  if(neg){printf("negative exponent\n");exit(3);} if(wide)return false;
  // powers of z
  for(int k=0;k<11;k++){O.m[k]=zero3();for(auto&kv:A[k]){S3&T=kv.second;fin(T);long q=kv.first.first;if(kv.first.second==0){if(q==0)acc(O.m[k],T);else acc(O.m[k],T*zp(q));}
      else if(C.end)O.m[k].r+=exp((q/2000.+sgmin)*C.u)*G1*(n1(T)+T.r);
      else{TM Z=zpd(q/2000.+sg0),lu=cst(hs*C.u,4*U*fabs(hs*C.u));lu.c[ix[1][0]]=hs*C.hu;double um=hs*(fabs(C.u)+C.hu)*G1;S3 ZZ=zero3();TM y=Z;double sup=n1(Z)+Z.r;for(int i=0;i<=KS;i++){if(i)y=(1./i)*(y*lu);memcpy(ZZ.c[i],y.c,sizeof y.c);ZZ.r+=y.r;}double f=1;for(int i=1;i<=KS+1;i++)f*=um/i;ZZ.r=(ZZ.r+sup*f*exp(um)*(1+1e-9))*G1;acc(O.m[k],T*ZZ);}}fin(O.m[k]);}
  return !wide; }
// ---- positivity on [-1,1]^3
static bool chol(double a[4][4]){double l[4][4];for(int j=0;j<4;j++){double d=a[j][j];for(int k=0;k<j;k++)d-=l[j][k]*l[j][k];if(!(d>0))return false;l[j][j]=sqrt(d);for(int i=j+1;i<4;i++){double t=a[i][j];for(int k=0;k<j;k++)t-=l[i][k]*l[j][k];l[i][j]=t/l[j][j];}}return true;}
struct HT{int o,i;double w;};static vector<HT> HL[2][2];static long nrect=0;struct Box{double c[11][KS+1][NC],r[11];};static double EXTRA=0;static long start_=0,CAP=2000;
static void inith(){double bin[Q+1][Q+1];for(int n=0;n<=Q;n++){bin[n][0]=bin[n][n]=1;for(int k=1;k<n;k++)bin[n][k]=bin[n-1][k]+bin[n-1][k-1];}for(int v=0;v<2;v++)for(int s=0;s<2;s++)for(int i=0;i<NC;i++){int n=v?dy[i]:dx[i],o=v?dx[i]:dy[i];for(int k=0;k<=n;k++)HL[v][s].push_back({v?ix[o][k]:ix[k][o],i,ldexp(bin[n][k],-n)*(((n-k)%2&&!s)?-1:1)});}}
static void halve(const Box&A,Box&B,int v,int s){ if(v<2){memset(B.c,0,sizeof B.c);for(int e=0;e<11;e++)for(int k=0;k<=KS;k++){double*o=B.c[e][k];const double*a=A.c[e][k];for(const HT&h:HL[v][s])o[h.o]+=h.w*a[h.i];}}
  else{const double g=s?1:-1;for(int e=0;e<11;e++)for(int i=0;i<NC;i++){double a=A.c[e][0][i],b=A.c[e][1][i]/2,c=A.c[e][2][i]/4,d=A.c[e][3][i]/8;B.c[e][0][i]=a+g*b+c+g*d;B.c[e][1][i]=b+2*g*c+3*d;B.c[e][2][i]=c+3*g*d;B.c[e][3][i]=d;}}
  for(int e=0;e<11;e++){double n=0;for(int k=0;k<=KS;k++)n+=n1v(A.c[e][k]);B.r[e]=(A.r[e]+4e-15*n)*G1;}}
static int pos(const Box&M,int dep){ nrect++;double B[11],b2[3]={0,0,0};for(int e=0;e<11;e++){double s=M.r[e];const double*c=M.c[e][0];for(int i=3;i<NC;i++)s+=fabs(c[i]);c=M.c[e][1];for(int i=1;i<NC;i++)s+=fabs(c[i]);for(int k=2;k<=KS;k++)s+=n1v(M.c[e][k]);B[e]=s*G1+1e-15*(fabs(M.c[e][0][0])+fabs(M.c[e][0][1])+fabs(M.c[e][0][2])+fabs(M.c[e][1][0]));}
  double be=0,br=0;for(int i=0;i<4;i++){double s=0,r=0;for(int j=0;j<4;j++){s+=B[IJ[i][j]];r+=M.r[IJ[i][j]];}be=max(be,s);br=max(br,r);} const double*h=M.c[10][0];bool ok=h[0]-fabs(h[1])-fabs(h[2])-fabs(M.c[10][1][0])-B[10]*G1>EXTRA;
  for(int q=0;q<8&&ok;q++){double a[4][4],tr=0,x=q&1?1:-1,y=q&2?1:-1,w=q&4?1:-1;for(int i=0;i<4;i++)for(int j=0;j<4;j++){int e=IJ[i][j];a[i][j]=M.c[e][0][0]+x*M.c[e][0][1]+y*M.c[e][0][2]+w*M.c[e][1][0];}for(int i=0;i<4;i++)tr+=fabs(a[i][i]);for(int i=0;i<4;i++)a[i][i]-=be*G1+1e-14*tr+EXTRA;ok=chol(a);}
  if(ok)return 1;if(dep>=40||br>0.4*be||nrect-start_>CAP)return 0;for(int e=0;e<10;e++){double w=(e==0||e==4||e==7||e==9)?1:2,xy=fabs(M.c[e][0][4]),xs=fabs(M.c[e][1][1]),ys=fabs(M.c[e][1][2]);b2[0]+=w*(fabs(M.c[e][0][3])+.5*(xy+xs));b2[1]+=w*(fabs(M.c[e][0][5])+.5*(xy+ys));b2[2]+=w*(fabs(M.c[e][2][0])+.5*(xs+ys));}
  int v=b2[0]>=b2[1]&&b2[0]>=b2[2]?0:b2[1]>=b2[2]?1:2;Box*N=new Box;int res=1;for(int s=0;s<2&&res;s++){halve(M,*N,v,s);res=pos(*N,dep+1);}delete N;return res;}
static long ncell=0;static double THR=2e-5;
static double rows(const Mat&M){double d[4],nr=0;for(int i=0;i<4;i++){double x=M.m[IJ[i][i]].c[0][0];if(!(x>0))return 1e9;d[i]=1/sqrt(x);}for(int i=0;i<4;i++){double s=0;for(int j=0;j<4;j++)s+=d[i]*d[j]*M.m[IJ[i][j]].r;nr=max(nr,s);}return nr;}
static bool verify(const Cell&C,int lev){ ncell++;static Mat M0;bool good=build(C,M0);double nr=1e9;static Box B0;if(good){double d[4];good=true;for(int i=0;i<4;i++){double x=M0.m[IJ[i][i]].c[0][0];if(!(x>0)){good=false;break;}d[i]=ldexp(1.,-(int)lround(0.5*log2(x)));}
    if(good){nr=0;for(int i=0;i<4;i++)for(int j=i;j<4;j++){int e=IJ[i][j];double w=d[i]*d[j];for(int k=0;k<=KS;k++)for(int q=0;q<NC;q++)B0.c[e][k][q]=w*M0.m[e].c[k][q];B0.r[e]=w*M0.m[e].r;}memcpy(B0.c[10],M0.m[10].c,sizeof B0.c[10]);B0.r[10]=M0.m[10].r;for(int i=0;i<4;i++){double s=0;for(int j=0;j<4;j++)s+=B0.r[IJ[i][j]];nr=max(nr,s);}}}
  if(good&&(nr<THR||lev>=12)){Box*B=new Box(B0);start_=nrect;int r=pos(*B,0);delete B;if(r)return true;} if(lev>=12)return false;
  if(C.hs>1e-4){Cell P=C;P.hu=P.hv=0;if(C.end||(build(P,M0)&&rows(M0)>0.25*THR)){if(!C.end||(good&&nr>=THR&&lev%2==0)){for(int q=0;q<2;q++){Cell D=C;D.hs=C.hs/2+1e-15;D.s0=C.s0+(q?C.hs:-C.hs)/2;if(!verify(D,lev+1))return false;}return true;}}}
  if(C.end){for(int q=0;q<2;q++){Cell D=C;D.hv/=2;D.v+=q?D.hv:-D.hv;if(!verify(D,lev+1))return false;}return true;} for(int q=0;q<4;q++){Cell D=C;D.hu/=2;D.hv/=2;D.u+=q&1?D.hu:-D.hu;D.v+=q&2?D.hv:-D.hv;if(!verify(D,lev+1))return false;}return true;}
int main(int argc,char**argv){init();inith();if(argc<3||!load(argv[1])){printf("input?\n");return 2;}string mode=argv[2];
  if(mode=="evali"){int r;double u,v,s;static Mat M;while(scanf("%d %lf %lf %lf",&r,&u,&v,&s)==4){Cell C={r,u,0,v,0,false,s,0};if(!build(C,M)){printf("wide\n");continue;}for(int e=0;e<11;e++)printf("%.17g %.17g ",M.m[e].c[0][0]-M.m[e].r,M.m[e].c[0][0]+M.m[e].r);printf("\n");}return 0;}
  if(mode=="cells"){int n=atoi(argv[3]);srand(atoi(argv[4]));static Mat M;auto rnd=[&](int k){return (int)(rand()/(RAND_MAX+1.0)*k);};for(int r=0;r<4;r++)for(int i=0;i<n;i++){Cell C;do{double f=ldexp(1.,-rnd(3));double hs=0.0335*ldexp(1.,-rnd(3)),s0=1.3665+(rnd(1000)/500.-1)*(0.0335-hs);if(r<3){double du=.25*f,dv=.125*f,top=r==2?-.75:-.875;int iu=i%3==0?rnd(6):i%3==1?rnd(40):rnd(int(79/(2*du)));C={r,top-du*(2*iu+1),du,dv*(2*rnd(int(3.14/(2*dv)))+1),dv,false,s0,hs};if(i%5==4)C={r,-79.,0,C.v,dv,true,s0,hs};}else{double h=.0625*f;C={3,(2*rnd(int(4.5/(2*h)))+1)*h-2.25,h,(2*rnd(int(2.25/(2*h)))+1)*h,h,false,s0,hs};if(hypot(C.u-1,C.v)<.4||hypot(C.u,C.v)<.4)continue;}if(build(C,M))break;}while(1);
      printf("CELL %d %d %.17g %.17g %.17g %.17g %.17g %.17g\n",r,(int)C.end,C.u,C.hu,C.v,C.hv,C.s0,C.hs);for(int e=0;e<11;e++){printf("%.17g",M.m[e].r);for(int k=0;k<=KS;k++)for(int q=0;q<NC;q++)printf(" %.17g",M.m[e].c[k][q]);printf("\n");}}return 0;}
  double sa=argc>4?atof(argv[3]):1.333,sb=argc>4?atof(argv[4]):1.4;int nl=argc>5?atoi(argv[5]):1;if(argc>6)EXTRA=atof(argv[6]);if(getenv("THR"))THR=atof(getenv("THR"));if(getenv("CAP"))CAP=atol(getenv("CAP"));long fail=0,tot=0;const double TX=80;
  for(int L=0;L<nl;L++){double hs=(sb-sa)/(2*nl)+1e-12,s0=sa+(2*L+1)*(sb-sa)/(2*nl);
   for(int r=0;r<4;r++){if(mode!="all"&&atoi(mode.c_str())!=r)continue;long c0=ncell,n0_=nrect,t0=tot,f0=fail;
    if(r<3){double top=r==2?-0.75:-0.875;const double du=0.25,dv=0.125;for(double u=top-du;;u-=2*du){bool end=u-du<-TX;for(double v=dv;v-dv<3.1416;v+=2*dv){Cell C={r,end?u+du:u,end?0:du,v,dv,end,s0,hs};tot++;if(!verify(C,0)){fail++;if(fail<20)printf("FAIL region %d u %.4f v %.4f end %d\n",r,u,v,(int)end);}}if(end)break;}}
    else{const double h=0.0625;for(int i=-18;i<18;i++)for(int j=0;j<18;j++){double a=(2*i+1)*h,b=(2*j+1)*h;double am=max(0.,fabs(a)-h),aM=fabs(a)+h,bm=b-h,bM=b+h,x=fabs(a-1)+h;if(aM*aM+bM*bM<0.41*0.41||x*x+bM*bM<0.41*0.41||am*am+bm*bm>2.12*2.12)continue;Cell C={3,a,h,b,h,false,s0,hs};tot++;if(!verify(C,0)){fail++;if(fail<20)printf("FAIL region 3 a %.4f b %.4f\n",a,b);}}}
    printf("s in [%.9f,%.9f] region %d: cells %ld, with splits %ld, boxes %ld, failures %ld\n",s0-hs,s0+hs,r,tot-t0,ncell-c0,nrect-n0_,fail-f0);fflush(stdout);}}
  printf("%s for all s in [%.9f,%.9f]: failures %ld\n",fail?"NOT VERIFIED":"VERIFIED",sa,sb,fail);return fail?1:0;}
