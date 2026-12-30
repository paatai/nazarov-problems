// Curated by Paata Ivanisvili
// Second rigorous verification of M(p) > 0, H > 0, written from (4.3) of constructor_R_NR1.md only (not from verify_M.cpp).
// Taylor models: polynomial of degree Q in (x,y) in [-1,1]^2 plus a remainder bound r. Rounding to nearest; every rounding error is added to r. No directed rounding.
// Regions (own partition): 0: rho<=exp(-7/8); 1: |p|<=exp(-7/8); 2: |p|>=exp(3/4); 3: cells of [-2.25,2.25]x[0,2.25]. In 0,1,2: z=rho,|p|,1/|p|, u=log z, polar angle theta.
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <string>
#include <algorithm>
using namespace std;
const int Q=8,NC=45; const double U=1.2e-16; int dx[NC],dy[NC],dg[NC],ix[Q+1][Q+1]; struct T3{int a,b,c;}; vector<T3> MT; static bool wide=false;
struct TM{double c[NC],r;};
static void init(){int k=0;for(int d=0;d<=Q;d++)for(int j=0;j<=d;j++,k++){dx[k]=d-j;dy[k]=j;dg[k]=d;ix[d-j][j]=k;} for(int a=0;a<NC;a++)for(int b=0;b<NC;b++)if(dg[a]+dg[b]<=Q)MT.push_back({a,b,ix[dx[a]+dx[b]][dy[a]+dy[b]]});}
static double n1(const TM&a){double s=0;for(int i=0;i<NC;i++)s+=fabs(a.c[i]);return s;}
static TM cst(double v,double err=0){TM r;memset(&r,0,sizeof r);r.c[0]=v;r.r=err;return r;}
static TM operator+(const TM&a,const TM&b){TM r;for(int i=0;i<NC;i++)r.c[i]=a.c[i]+b.c[i];r.r=(a.r+b.r+U*n1(r))*(1+1e-12);return r;}
static TM operator-(const TM&a,const TM&b){TM r;for(int i=0;i<NC;i++)r.c[i]=a.c[i]-b.c[i];r.r=(a.r+b.r+U*n1(r))*(1+1e-12);return r;}
static TM operator*(double s,const TM&a){TM r;for(int i=0;i<NC;i++)r.c[i]=s*a.c[i];r.r=(fabs(s)*a.r+12*U*fabs(s)*n1(a))*(1+1e-12);return r;}   // s may carry a relative error of 10 U
static TM operator+(const TM&a,double s){TM r=a;r.c[0]+=s;r.r=(a.r+U*(fabs(r.c[0])+fabs(s)))*(1+1e-12);return r;}                                 // s may carry a relative error of U
static TM operator*(const TM&a,const TM&b){TM r;memset(&r,0,sizeof r);for(const T3&t:MT)r.c[t.c]+=a.c[t.a]*b.c[t.b]; double A[Q+1]={0},B[Q+1]={0},na=0,nb=0,ov=0;for(int i=0;i<NC;i++){A[dg[i]]+=fabs(a.c[i]);B[dg[i]]+=fabs(b.c[i]);}
  for(int d=0;d<=Q;d++){na+=A[d];nb+=B[d];} for(int d=0;d<=Q;d++)for(int e=Q-d+1;e<=Q;e++)ov+=A[d]*B[e]; r.r=(ov+a.r*nb+b.r*na+a.r*b.r+60*U*na*nb)*(1+1e-12)+1e-300;return r;}
static TM series(const TM&h,const double*b,double rem){TM S=cst(b[Q],60*U*fabs(b[Q]));for(int k=Q-1;k>=0;k--){S=S*h;S.c[0]+=b[k];S.r+=60*U*(fabs(b[k])+fabs(S.c[0]));} S.r=(S.r+rem)*(1+1e-12);return S;}
static TM pw(const TM&A,double a){ // A^a
  double c0=A.c[0]; if(!(c0>0)){wide=true;return cst(1);} double H=A.r;for(int i=1;i<NC;i++)H+=fabs(A.c[i]);H=H/c0*(1+1e-12); if(!(H<0.6)){wide=true;return cst(1);} TM h=A;h.c[0]=0;h=(1/c0)*h;
  double b[Q+2];b[0]=1;for(int k=1;k<=Q+1;k++)b[k]=b[k-1]*(a-(k-1))/k; double th=max(1.0,(fabs(a)+Q+1)/(Q+2)); if(!(th*H<0.95)){wide=true;return cst(1);} TM S=series(h,b,fabs(b[Q+1])*pow(H,Q+1)/(1-th*H)*(1+1e-9));
  double C=pow(c0,a);TM r=C*S;r.r+=fabs(C)*(n1(S)+S.r)*(4e-15+4e-16*fabs(a*log(c0)));return r;}
static TM phi(const TM&t,double a){ // ((1+t)^a-1)/t, |t|<=0.45
  double t0=t.c[0],h1=t.r;for(int i=1;i<NC;i++)h1+=fabs(t.c[i]);h1*=1+1e-12;double T=fabs(t0)+h1; if(!(T<=0.45)){wide=true;return cst(1);} const int NN=260; static double B[NN+2];double bb[NN+3];bb[0]=1;for(int k=1;k<=NN+2;k++)bb[k]=bb[k-1]*(a-(k-1))/k; (void)B;
  double b[Q+1],er[Q+1],D=0; for(int k=0;k<=Q+1;k++){ double s=0,sa=0,bin=1,p=1,last=0; double x=(k<=Q)?t0:T; for(int n=k;n<=NN;n++){ if(n>k){bin=bin*n/(n-k);p*=x;} double w=bin*bb[n+1]*p; s+=w; sa+=fabs(w); last=fabs(w);} if(k<=Q){b[k]=s;er[k]=2e-13*sa+3*last;} else D=(sa+3*last)*(1+1e-9);}
  TM h=t;h.c[0]=0;TM S=cst(b[Q],er[Q]);for(int k=Q-1;k>=0;k--){S=S*h;S.c[0]+=b[k];S.r+=er[k]+4*U*(fabs(b[k])+fabs(S.c[0]));} S.r=(S.r+D*pow(h1,Q+1))*(1+1e-9);return S;}
// ---- data (exponents in 1/1000)
struct Te{char ty;int c;long l,j,g;int k;double co;}; static vector<Te> F_; static long s_,sp,e_,m_,i0,j0_,et,e1_,e2_; static double lead; static long long leadI;
static bool load(const char*fn){FILE*f=fopen(fn,"r");if(!f)return false;char b[999];if(!fgets(b,999,f))return false;int n;if(fscanf(f,"%ld %ld %ld %ld %ld %ld %ld %ld %ld %d",&s_,&sp,&e_,&m_,&i0,&j0_,&et,&e1_,&e2_,&n)!=10)return false;leadI=0;
  for(int i=0;i<n;i++){Te t;long long co;if(fscanf(f," %c %d %ld %ld %ld %d %lld",&t.ty,&t.c,&t.l,&t.j,&t.g,&t.k,&co)!=7)return false;t.co=co/1e9;F_.push_back(t);if(t.ty=='B'&&t.c==0&&t.l==-s_-1000&&t.k==0)leadI+=co;} fclose(f);
  // sum of the leading coefficients of F_b at x = n_0 e/2, exactly: leadI/1e9 = (2000-(sp-s)) e/(4e6)
  if((__int128)leadI*4000000!=(__int128)(2000-(sp-s_))*e_*1000000000LL){printf("leading condition fails\n");return false;} return true;}
struct Cell{int R;double u,hu,v,hv;bool end;}; struct Mat{TM m[4][4],h;};
static bool build(const Cell&C,Mat&O){ wide=false; const int R=C.R; const double s=s_/1000.,N=(sp+1000)/1000.,n0=(2000-(sp-s_))/2000.,S=(s_+1000)/1000.,e=e_/1000.; for(int i=0;i<4;i++)for(int j=0;j<4;j++)O.m[i][j]=cst(0);O.h=cst(0); bool neg=false;
  const long jd=s_+1000-e_-m_; long sg[4][4]={{-(s_+1000),-i0,-s_-3000+et,-s_-1000-e1_},{-j0_,-j0_,-j0_-2000,-2*jd-2000+j0_},{m_,m_,m_+2000,sp+1000+e2_},{0,0,0,0}};
  map<long,TM> zc; auto zp=[&](long q2)->const TM&{ // z^{q2/2000}
    auto it=zc.find(q2);if(it!=zc.end())return it->second; double q=q2/2000.;TM r=cst(0); if(q2==0)r=cst(1); else if(C.end){double w=exp(q*C.u)*(1+1e-12);r.c[0]=w/2;r.r=w/2*(1+1e-12);} else {double w=exp(q*C.u),x=1,y=fabs(q)*C.hu;for(int k=0;k<=Q;k++){if(k)x*=q*C.hu/k;r.c[ix[k][0]]=w*x;} double f=1;for(int k=1;k<=Q+1;k++)f*=y/k; r.r=w*(f*exp(y)*(1+1e-9)+exp(y)*(3e-15+5e-16*fabs(q*C.u)));} return zc.emplace(q2,r).first->second;};
  auto put=[&](int i,int j,long ex,const TM&T,double c){ if(i>j)swap(i,j); long q=R==3?0:2*ex-sg[R][i]-sg[R][j]; if(q<0){neg=true;return;} O.m[i][j]=O.m[i][j]+(q==0?c*T:c*(T*zp(q))); };
  auto add=[&](int i,int j,long ex,const TM&T,double c){ if(i>j)swap(i,j); put(i,j,ex,T,c); if(R==0&&i==0){ if(j==0){put(0,2,ex-1000,T,c*n0);put(2,2,ex-2000,T,c*n0*n0);} else if(j==2)put(2,2,ex-1000,T,2*c*n0); else put(j,2,ex-1000,T,c*n0);} };
  auto addh=[&](long ex,const TM&T,double c){long q=R==3?0:2*ex-2*sg[R][1];if(q<0){neg=true;return;}O.h=O.h+c*(T*zp(q));};
  TM one=cst(1),z=one,c=one,sn=one,a,b; 
  if(R==3){a=cst(C.u);a.c[ix[1][0]]=C.hu;b=cst(C.v);b.c[ix[0][1]]=C.hv;}
  else { if(C.end){double w=exp(C.u)*(1+1e-12);z=cst(w/2,1e-15*w);z.c[ix[1][0]]=w/2;} else z=zp(2000); double cv=cos(C.v),sv=sin(C.v),f=1,ex=exp(C.hv);c=cst(0);sn=cst(0);for(int k=0;k<=Q;k++){if(k)f*=C.hv/k;double cc[4]={cv,-sv,-cv,sv},ss[4]={sv,cv,-sv,-cv};c.c[ix[0][k]]=cc[k%4]*f;sn.c[ix[0][k]]=ss[k%4]*f;} f*=C.hv/(Q+1);c.r=sn.r=f*(1+1e-9)+2e-15*ex; }
  // tables of powers
  map<long,TM> tr,tR,tq,pj,pg; TM r2,R2,q; TM w,t,p1,p2,P1,P2;
  if(R==0){w=2*c+z;t=z*w;R2=t+1;q=0.5*t+1;p1=c+z;p2=-1*sn;r2=one;}
  else if(R==1){P1=z-c;P2=sn;r2=z*(z-2*c)+1;R2=one;q=0.5*(z*z)+0.5;}
  else if(R==2){P1=(-1*(z*c))+1;P2=sn;r2=z*(z-2*c)+1;R2=one;q=0.5*(z*z)+0.5;}      // P=(P1,z P2)/z
  else {P1=a+(-1);P2=b;p1=a;p2=b;TM bb=b*b;r2=P1*P1+bb;R2=a*a+bb;q=0.5*R2+0.5;}
  auto gt=[&](map<long,TM>&M,const TM&X,long k)->const TM&{auto it=M.find(k);if(it!=M.end())return it->second;return M.emplace(k,k==0?one:pw(X,k/2000.)).first->second;};
  auto rr=[&](long l)->const TM&{return gt(tr,r2,l);}; auto RR=[&](long j)->const TM&{return gt(tR,R2,j);}; auto qq=[&](long g)->const TM&{return gt(tq,q,g);};
  TM iR=RR(-2000),ir=rr(-2000),i1=0.5*qq(-2000); // 1/|p|^2, 1/rho^2, 1/(1+|p|^2) (up to the powers of z)
  bool small=(R==0)&&(C.end||exp(C.u+C.hu)<0.16);
  auto Phi=[&](long j,long g)->TM{return RR(j)*qq(g);};
  auto Psi=[&](long j,long g)->TM{ // region 0: (Phi-1)/z
    if(small){ auto A=pj.find(j);if(A==pj.end())A=pj.emplace(j,phi(t,j/2000.)).first; auto B=pg.find(g);if(B==pg.end())B=pg.emplace(g,phi(0.5*t,g/2000.)).first; return w*(A->second*qq(g)+0.5*B->second);} 
    return (Phi(j,g)+(-1))*zp(-2000); };
  // chi, k_chi
  TM z2=z*z; TM y1,y3,chi,k1; // R=0: chi=chi, chi_rho=-z y3, 1-chi=z^2 y1, k_chi=z k1 ; R=1,3: grad chi=-y3 P, k_chi=rho k1 ; R=2: chi=z*chi, grad chi=-z^2 y3 (P1,z P2), k_chi=z k1
  if(R==0){TM x=z2+1;TM rt=pw(x,.5);chi=pw(x,-.5);y3=pw(x,-1.5);y1=chi*pw(rt+1,-1);k1=n0*y1-y3;}
  else if(R==2){TM x=z2+r2;chi=pw(x,-.5);y3=pw(x,-1.5);k1=n0*(((-1*(z*chi))+1)*rr(-1000))-z*(rr(1000)*y3);}
  else {TM x=r2+1;TM rt=pw(x,.5);chi=pw(x,-.5);y3=pw(x,-1.5);k1=n0*(chi*pw(rt+1,-1))-y3;}
  // base square
  const long B0=-s_-1000;
  if(R==0){ put(0,0,B0,one,S);put(0,3,B0+1000,k1,S);put(3,3,B0+2000,k1*k1,S); }
  else { TM f=rr(B0),fi=f*ir; if(R==2){long E=s_+1000;TM g=f*rr(-1000)*k1; put(0,0,E,fi*(P1*P1),S);put(0,1,E+1000,fi*(P1*P2),S);put(1,1,E+2000,fi*(P2*P2),S);put(0,2,E+1000,fi*P1,-S*n0);put(1,2,E+2000,fi*P2,-S*n0);put(2,2,E+2000,fi,S*n0*n0);put(0,3,E+1000,g*P1,S);put(1,3,E+2000,g*P2,S);put(2,3,E+2000,g,-S*n0);put(3,3,E+2000,f*(k1*k1),S);}
    else {TM g=f*k1;put(0,0,0,fi*(P1*P1),S);put(0,1,0,fi*(P1*P2),S);put(1,1,0,fi*(P2*P2),S);put(0,2,0,fi*P1,-S*n0);put(1,2,0,fi*P2,-S*n0);put(2,2,0,fi,S*n0*n0);put(0,3,0,g*P1,S);put(1,3,0,g*P2,S);put(2,3,0,g,-S*n0);put(3,3,0,(g*k1)*r2,S);} }
  // functions f = rho^l |p|^j q^{g/2} (|p|^2-1)^k : list of parts (exponent, TM) of f_1, f_2 and of grad f.P
  TM wk[3]={one,one,one}; {TM y=R==0?w:R==1?z2+(-1):R==2?(-1*z2)+1:R2+(-1);wk[1]=y;wk[2]=y*y;}
  struct Pa{long e;TM t;}; struct Fn{long E;TM F;vector<Pa> d1,d2,dP,dp;}; TM Pp; if(R==3)Pp=P1*p1+P2*p2;
  auto fn=[&](long l,long j,long g,int k)->Fn{ Fn f; double L=l/1000.,Jj=j/1000.,G=g/1000.; TM h=R==0?Phi(j,g):R==3?rr(l)*Phi(j,g):rr(l)*qq(g); f.F=k?wk[k]*h:h;
    if(R==0){ f.E=l+1000*k; TM K=(Jj*iR+G*i1)*f.F; f.d1.push_back({f.E-1000,L*f.F});f.d1.push_back({f.E,K*p1});f.d2.push_back({f.E,K*p2}); TM rp=L*f.F+z*(K*p1); TM pp=L*(f.F*p1)+z*(K*R2); if(k){TM y=(2.*k)*(wk[k-1]*h);f.d1.push_back({f.E-1000,y*p1});f.d2.push_back({f.E-1000,y*p2});rp=rp+y*p1;pp=pp+y*R2;} f.dP.push_back({f.E,rp});f.dp.push_back({f.E-1000,pp}); }
    else if(R==1){ f.E=j; TM A=L*(f.F*ir),y=G*(f.F*i1); if(k)y=y+(2.*k)*(wk[k-1]*h); f.d1.push_back({j-1000,Jj*f.F});f.d1.push_back({j,A*P1+z*y});f.d2.push_back({j,A*P2}); f.dP.push_back({j-1000,(Jj*f.F)*P1+z*(L*f.F)+z2*(P1*y)});f.dp.push_back({j,Jj*f.F+z*(A*P1)+z2*y}); }
    else if(R==2){ f.E=-(l+j+g+2000*k); TM A=L*(f.F*ir),y=Jj*f.F+G*(f.F*i1); if(k)y=y+(2.*k)*(wk[k-1]*h); TM br=A*P1+y; f.d1.push_back({f.E+1000,br});f.d2.push_back({f.E+2000,A*P2}); f.dP.push_back({f.E,L*f.F+P1*y});f.dp.push_back({f.E,br}); }
    else { f.E=0; TM A=L*(f.F*ir),y=(Jj*iR+G*i1)*f.F; if(k)y=y+(2.*k)*(wk[k-1]*h); f.d1.push_back({0,A*P1+y*p1});f.d2.push_back({0,A*P2+y*p2});f.dP.push_back({0,L*f.F+y*Pp});f.dp.push_back({0,A*Pp+y*R2}); } return f; };
  auto lin=[&](const Fn&f,double co){ // -co*c*grad f.(grad W+c grad chi), R=1,2,3
    for(const Pa&x:f.d1)add(0,3,x.e,x.t,-co/2);for(const Pa&x:f.d2)add(1,3,x.e,x.t,-co/2);for(const Pa&x:f.dP)add(3,3,x.e+(R==2?3000:0),x.t*y3,co); };
  if(R==0){ TM g=(-S)*Psi(e_,0)+e*(RR(e_-2000)*p1); add(0,3,B0,g,-n0/2); add(3,3,B0+1000,g*y3,n0); add(1,3,B0+1000,Psi(e_-2000,0)*p2,-n0*e/2); }
  else {lin(fn(B0,e_,0,0),n0);lin(fn(B0,0,0,0),-n0);}
  for(const Te&t_:F_){ Fn f=fn(t_.l,t_.j,t_.g,t_.k); double co=t_.co;
    if(t_.ty=='H'){ long E=f.E; add(0,0,E,f.F,co);add(1,1,E,f.F,co);addh(E,f.F,co); for(const Pa&x:f.d1)add(0,2,x.e,x.t,co/2);for(const Pa&x:f.d2)add(1,2,x.e,x.t,co/2); long jj=e_-s_-1000-t_.l-t_.j-t_.g; double L=t_.l/1000.;
      if(R==0){ TM F0=Phi(jj,t_.g),K=((t_.j/1000.)*iR+(t_.g/1000.)*i1)*f.F,K0=((jj/1000.)*iR+(t_.g/1000.)*i1)*F0; TM r1=f.dP[0].t; /* z H_rho z^-l */ TM df=L*(Psi(t_.j,t_.g)-Psi(jj,t_.g))+(K-K0)*p1; TM X=df-z*(y1*r1);
        add(0,3,E+1000,f.F*y3,-co);add(0,3,E,X,co/2);add(1,3,E,(chi*K-K0)*p2,co/2);add(2,3,E,y3*r1,-co/2);add(3,3,E+2000,f.F*(y3*y3),co);add(3,3,E+1000,X*y3,-co); }
      else { long sh=R==2?1000:0; add(0,3,E+2*sh,(f.F*y3)*P1,-co);add(1,3,E+3*sh,(f.F*y3)*P2,-co); for(const Pa&x:f.d1)add(0,3,x.e+sh,x.t*chi,co/2);for(const Pa&x:f.d2)add(1,3,x.e+sh,x.t*chi,co/2);
        for(const Pa&x:f.dP){TM y=x.t*y3;add(2,3,x.e+3*sh,y,-co/2);add(3,3,x.e+4*sh,y*chi,-co);} add(3,3,E+4*sh,(f.F*(y3*y3))*r2,co); lin(fn(t_.l,jj,t_.g,0),co); } }
    else { int row=t_.ty=='A'?2:3; const vector<Pa>&D=t_.c==1?f.dP:f.dp; if(t_.ty=='C'){add(3,3,f.E,f.F,N*co);for(const Pa&x:D)add(3,3,x.e,x.t,co);continue;}
      add(2,row,f.E,f.F,N*co);for(const Pa&x:D)add(2,row,x.e,x.t,co);
      if(t_.c==1){ if(R==0)add(0,row,f.E+1000,f.F,co); else if(R==2){add(0,row,f.E-1000,f.F*P1,co);add(1,row,f.E,f.F*P2,co);} else {add(0,row,f.E,f.F*P1,co);add(1,row,f.E,f.F*P2,co);} }
      else { if(R==1)add(0,row,f.E+1000,f.F,co); else if(R==2)add(0,row,f.E-1000,f.F,co); else {add(0,row,f.E,f.F*p1,co); if(R==0&&t_.ty=='B'&&t_.l==B0&&t_.k==0)add(1,3,B0+1000,Psi(t_.j,t_.g)*p2,co); else add(1,row,f.E,f.F*p2,co);} } } }
  if(neg){printf("negative exponent\n");exit(3);} return !wide; }
// ---- positivity of a matrix of Taylor models on [-1,1]^2
static bool chol(double a[4][4]){double l[4][4];for(int j=0;j<4;j++){double d=a[j][j];for(int k=0;k<j;k++)d-=l[j][k]*l[j][k];if(!(d>0))return false;l[j][j]=sqrt(d);for(int i=j+1;i<4;i++){double t=a[i][j];for(int k=0;k<j;k++)t-=l[i][k]*l[j][k];l[i][j]=t/l[j][j];}}return true;}
static double bin[Q+1][Q+1]; static long nrect=0;
static void halve(TM&a,int var,double sg){TM r;memset(&r,0,sizeof r);for(int i=0;i<NC;i++){int n=var?dy[i]:dx[i],o=var?dx[i]:dy[i];double x=ldexp(a.c[i],-n);double p=1;for(int k=n;k>=0;k--){r.c[var?ix[o][k]:ix[k][o]]+=x*bin[n][k]*p;p*=sg;}} r.r=(a.r+3e-15*n1(a))*(1+1e-12);a=r;}
static double EXTRA=0;
static bool pos(const Mat&M,int dep){ nrect++; double A[3][4][4],B[4][4];double h0=M.h.c[0],hr=M.h.r;for(int i=1;i<NC;i++)hr+=fabs(M.h.c[i]);bool ok=h0-hr*(1+1e-12)-1e-15*fabs(h0)>EXTRA; double b2[2]={0,0};
  for(int i=0;i<4;i++)for(int j=i;j<4;j++){const TM&t=M.m[i][j];for(int k=0;k<3;k++)A[k][i][j]=A[k][j][i]=t.c[k==0?0:k==1?ix[1][0]:ix[0][1]];double s=t.r;for(int k=3;k<NC;k++)s+=fabs(t.c[k]);B[i][j]=B[j][i]=s*(1+1e-12)+1e-15*(fabs(t.c[0])+fabs(t.c[1])+fabs(t.c[2]));b2[0]+=fabs(t.c[ix[2][0]]);b2[1]+=fabs(t.c[ix[0][2]]);}
  double be=0;for(int i=0;i<4;i++){double s=0;for(int j=0;j<4;j++)s+=B[i][j];be=max(be,s);} for(int c=0;c<4&&ok;c++){double a[4][4],tr=0;for(int i=0;i<4;i++)for(int j=0;j<4;j++)a[i][j]=A[0][i][j]+(c&1?1:-1)*A[1][i][j]+(c&2?1:-1)*A[2][i][j];for(int i=0;i<4;i++)tr+=fabs(a[i][i]);for(int i=0;i<4;i++)a[i][i]-=be*(1+1e-12)+1e-14*tr+EXTRA;ok=chol(a);}
  if(ok)return true;if(dep>=26)return false;int var=b2[1]>b2[0]?1:0;for(int q=0;q<2;q++){Mat X=M;double sg=q?1:-1;for(int i=0;i<4;i++)for(int j=i;j<4;j++)halve(X.m[i][j],var,sg);halve(X.h,var,sg);if(!pos(X,dep+1))return false;}return true;}
static long ncell=0; static double THR=1.5e-6;
static bool verify(const Cell&C,int lev){ ncell++; static Mat M0; bool good=build(C,M0); double nr=0; if(good)for(int i=0;i<4;i++){double s=0;for(int j=0;j<4;j++)s+=M0.m[min(i,j)][max(i,j)].r;nr=max(nr,s);} if(good&&(nr<THR||lev>=8)){Mat M=M0;if(pos(M,0))return true;if(nr<1e-3*THR)return false;} if(lev>=8)return false;
  if(C.end){for(int q=0;q<2;q++){Cell D=C;D.hv/=2;D.v+=q?D.hv:-D.hv;if(!verify(D,lev+1))return false;}return true;} for(int q=0;q<4;q++){Cell D=C;D.hu/=2;D.hv/=2;D.u+=q&1?D.hu:-D.hu;D.v+=q&2?D.hv:-D.hv;if(!verify(D,lev+1))return false;}return true;}
int main(int argc,char**argv){init();for(int n=0;n<=Q;n++){bin[n][0]=bin[n][n]=1;for(int k=1;k<n;k++)bin[n][k]=bin[n-1][k]+bin[n-1][k-1];} if(argc<3||!load(argv[1])){printf("input?\n");return 2;} string mode=argv[2];
  if(mode=="eval"){int r;double u,v;Mat M;while(scanf("%d %lf %lf",&r,&u,&v)==3){Cell C={r,u,0,v,0,false};if(!build(C,M)){printf("wide\n");continue;}for(int i=0;i<4;i++)for(int j=i;j<4;j++)printf("%.12g ",M.m[i][j].c[0]);printf("%.12g %.3g\n",M.h.c[0],M.m[0][0].r+M.m[1][3].r+M.m[2][2].r+M.m[3][3].r);}return 0;}
  if(mode=="cells"){int n=atoi(argv[3]);srand(atoi(argv[4]));auto rnd=[&](int k){return (int)(rand()/(RAND_MAX+1.0)*k);};for(int r=0;r<4;r++)for(int i=0;i<n;i++){Cell C;Mat M;do{double f=ldexp(1.,-rnd(3));if(r<3){double du=.25*f,dv=.125*f,top=r==2?-.75:-.875;int iu=i%3==0?rnd(6):i%3==1?rnd(40):rnd(int(79/(2*du)));C={r,top-du*(2*iu+1),du,dv*(2*rnd(int(3.14/(2*dv)))+1),dv,false};if(i%5==4)C={r,-79.,0,C.v,dv,true};}else{double h=.0625*f;C={3,(2*rnd(int(4.5/(2*h)))+1)*h-2.25,h,(2*rnd(int(2.25/(2*h)))+1)*h,h,false};if(hypot(C.u-1,C.v)<.4||hypot(C.u,C.v)<.4)continue;}if(build(C,M))break;}while(1);
      printf("CELL %d %d %.17g %.17g %.17g %.17g 0\n",r,(int)C.end,C.u,C.hu,C.v,C.hv);for(int a=0;a<4;a++)for(int b=a;b<4;b++){printf("%.17g",M.m[a][b].r);for(int k=0;k<NC;k++)printf(" %.17g",M.m[a][b].c[k]);printf("\n");}printf("%.17g",M.h.r);for(int k=0;k<NC;k++)printf(" %.17g",M.h.c[k]);printf("\n");}return 0;}
  if(argc>3)EXTRA=atof(argv[3]); long fail=0,tot=0; const double TX=80;
  for(int r=0;r<4;r++){ if(mode!="all"&&atoi(mode.c_str())!=r)continue;long c0=ncell,n0_=nrect,t0=tot,f0=fail;
    if(r<3){double top=r==2?-0.75:-0.875;const double du=0.25,dv=0.125;for(double u=top-du;;u-=2*du){bool end=u-du<-TX;for(double v=dv;v-dv<3.1416;v+=2*dv){Cell C={r,end?u+du:u,end?0:du,v,dv,end};tot++;if(!verify(C,0)){fail++;if(fail<20)printf("FAIL region %d u %.4f v %.4f end %d\n",r,u,v,(int)end);}}if(end)break;}}
    else {const double h=0.0625;for(int i=-18;i<18;i++)for(int j=0;j<18;j++){double a=(2*i+1)*h,b=(2*j+1)*h;double am=max(0.,fabs(a)-h),aM=fabs(a)+h,bm=b-h,bM=b+h,x=fabs(a-1)+h;if(aM*aM+bM*bM<0.41*0.41||x*x+bM*bM<0.41*0.41||am*am+bm*bm>2.12*2.12)continue;Cell C={3,a,h,b,h,false};tot++;if(!verify(C,0)){fail++;if(fail<20)printf("FAIL region 3 a %.4f b %.4f\n",a,b);}}}
    printf("region %d: cells %ld, with splits %ld, rectangles %ld, failures %ld\n",r,tot-t0,ncell-c0,nrect-n0_,fail-f0);fflush(stdout);}
  printf("%s: M' > %.1e I and scaled H > %.1e everywhere: failures %ld\n",fail?"NOT VERIFIED":"VERIFIED",EXTRA,EXTRA,fail);return fail?1:0;}
