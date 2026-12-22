// Curated by Paata Ivanisvili
// Independent computation for Section 11 (version 2), written from the statements of the paper only.
// Unknown: the pi-periodic odd function w = w0 + z. In every step of the Newton iteration z gets new poles at the points that the
// two families of curves pass at the complex times (start of the arc i) + j/Q - i H_i, and H_i decreases by DH from step to step.
// The amplitudes on the two arcs (2K real unknowns) solve the linearized equations of both separatrices at the current curves;
// residuals and matrix are measured on the lines Im x = -h_i, h_i = H_i - DH/2, that is, in complex time (Lemmas 11.4 and 11.5).
// Then the map T, the body K and its chords on tangent lines of the unit circle are computed from w alone.
#include <mpfr.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <complex>
using namespace std;
static const int PREC=290;
struct R{ mpfr_t v;
  R(){mpfr_init2(v,PREC);mpfr_set_ui(v,0,MPFR_RNDN);} R(double d){mpfr_init2(v,PREC);mpfr_set_d(v,d,MPFR_RNDN);}
  R(int d){mpfr_init2(v,PREC);mpfr_set_si(v,d,MPFR_RNDN);} R(const char*s){mpfr_init2(v,PREC);mpfr_set_str(v,s,10,MPFR_RNDN);}
  R(const R&o){mpfr_init2(v,PREC);mpfr_set(v,o.v,MPFR_RNDN);} R(R&&o){mpfr_init2(v,2);mpfr_swap(v,o.v);}
  R&operator=(const R&o){mpfr_set(v,o.v,MPFR_RNDN);return *this;} R&operator=(R&&o){mpfr_swap(v,o.v);return *this;} ~R(){mpfr_clear(v);}
  double d()const{return mpfr_get_d(v,MPFR_RNDN);} };
#define OP(o,f) R operator o(const R&a,const R&b){R r;f(r.v,a.v,b.v,MPFR_RNDN);return r;}
OP(+,mpfr_add) OP(-,mpfr_sub) OP(*,mpfr_mul) OP(/,mpfr_div)
R operator-(const R&a){R r;mpfr_neg(r.v,a.v,MPFR_RNDN);return r;}
R&operator+=(R&a,const R&b){mpfr_add(a.v,a.v,b.v,MPFR_RNDN);return a;}
bool operator<(const R&a,const R&b){return mpfr_less_p(a.v,b.v);} bool operator>(const R&a,const R&b){return mpfr_greater_p(a.v,b.v);}
#define FN(n,f) R n(const R&a){R r;f(r.v,a.v,MPFR_RNDN);return r;}
FN(Sin,mpfr_sin) FN(Cos,mpfr_cos) FN(Tan,mpfr_tan) FN(Exp,mpfr_exp) FN(Log,mpfr_log) FN(Atan,mpfr_atan) FN(Cosh,mpfr_cosh) FN(Sinh,mpfr_sinh) FN(Abs,mpfr_abs) FN(Sqrt,mpfr_sqrt)
R Floor(const R&a){R r;mpfr_floor(r.v,a.v);return r;}
R Pi(){R r;mpfr_const_pi(r.v,MPFR_RNDN);return r;}
R P10(int n){string s="1e"+to_string(n);return R(s.c_str());}
string str(const R&a,int n){char b[200];mpfr_snprintf(b,200,"%.*Rg",n,a.v);return b;}
static R PI=Pi();
struct C{R x,y;C(){}C(const R&a,const R&b):x(a),y(b){}};
C operator*(const C&a,const C&b){return C(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x);} C operator*(const R&a,const C&b){return C(a*b.x,a*b.y);}
C operator/(const C&a,const C&b){R d=b.x*b.x+b.y*b.y;return C((a.x*b.x+a.y*b.y)/d,(a.y*b.x-a.x*b.y)/d);}
C operator+(const C&a,const C&b){return C(a.x+b.x,a.y+b.y);} C operator-(const C&a,const C&b){return C(a.x-b.x,a.y-b.y);}
R Atan2(const R&y,const R&x){R r;mpfr_atan2(r.v,y.v,x.v,MPFR_RNDN);return r;}
C Clog(const C&a){return C(Log(a.x*a.x+a.y*a.y)/R(2),Atan2(a.y,a.x));} C Cexp(const C&a){R m=Exp(a.x);return C(m*Cos(a.y),m*Sin(a.y));}
C Csin(const C&a){return C(Sin(a.x)*Cosh(a.y),Cos(a.x)*Sinh(a.y));} C Ccos(const C&a){return C(Cos(a.x)*Cosh(a.y),-(Sin(a.x)*Sinh(a.y)));}
C Catan(const C&z){C r=Clog(C(R(1)-z.y,z.x)/C(R(1)+z.y,-z.x));return C(r.y/R(2),-r.x/R(2));}
double mag(const C&a){return hypot(a.x.d(),a.y.d());}
typedef complex<double> Z;
// double precision copy of the map (only for the places of the new poles and for the matrix of a Newton step)
struct Dbl{ double N,nc,tb,cb,beta,c0,lam,kappa,c2; vector<double> A,B,s2,t;
  Z e(Z t,int f)const{ double g=f?-1:1; Z r=g*t/N; return g*nc*sin(r)/(cb*cos(beta+r)); }
  Z ei(Z y,int f)const{ double g=f?-1:1; Z r=g*y/nc; return g*N*atan(r/(1+tb*tb+tb*r)); }
  Z w(Z th)const{ Z S=sin(th),X=S*S,X2=X*X,r=0; for(size_t j=0;j<A.size();j++)r+=(A[j]*X-B[j])/(X2-s2[j]*X+t[j]); return c0*sin(2.*th)+S*cos(th)*X*r; }
  vector<Z> orb(Z x,int f,int n0)const{ Z y=2.*exp(kappa*(x-double(n0))),b=y+(f?-c2:c2)*y*y,p=e(b-(y/lam+(f?-c2:c2)*y*y/(lam*lam)),f); vector<Z> o; for(int n=0;n<n0;n++){p+=w(b);b+=ei(p,f);o.push_back(b);} return o; }   // S(x-n0+1),...,S(x)
  int len(double x)const{return int(17*2.302585/kappa)+max(0,int(floor(x)))+1;} };
struct Problem{ int N,K,Q; double DH; R beta,kappa,nc,tb,cb,lam,c0,c2,xc[2]; vector<R> tay[2]; vector<R> A,B,s2,t; double H[2],re0[2],vk1,minim; vector<vector<double>> lastJ; vector<Z> lastS[2]; bool dry=false; 
  Problem(int N_,int p,const char*kap,double eta0,double xi1,int K_,double dh):N(N_),K(K_),Q(2*K_+2),DH(dh){
    beta=PI*R(p)/R(N); kappa=R(kap); cb=Cos(beta); tb=Tan(beta); nc=R(N)*cb*cb; lam=Exp(kappa); R sh=Sinh(kappa/R(2)); c0=R(2)*sh*sh; vk1=4./3*tb.d()/N; minim=1e9;
    R il=R(1)/lam,k=tb/R(N),a=lam-R(1),b=R(1)-il; c2=-(k*(a*a-b*b)/(lam*lam-lam+il*il-il));             // S(x) = y + c2 y^2 + ..., y = 2 exp(kappa x)
    double se=sin(eta0),A0=atanh(se),A1=atanh(se/cosh(xi1)),ka=kappa.d(); H[0]=eta0/ka+vk1*A1/2; H[1]=eta0/ka-vk1*A0/2; re0[0]=xi1/ka+vk1/2*real(2.*atan(exp(Z(xi1,-eta0)))-M_PI/2); re0[1]=-1;
    prepare(); }
  void prepare(){ taylor(); xc[0]=center(0);xc[1]=center(1); }
  R w(const R&th){ R S=Sin(th),r; if(A.size()&&!(fabs(S.d())<1e-26)){ R X=S*S,X2=X*X,n,d; for(size_t j=0;j<A.size();j++){ mpfr_fms(n.v,A[j].v,X.v,B[j].v,MPFR_RNDN); mpfr_fms(d.v,s2[j].v,X.v,X2.v,MPFR_RNDN); mpfr_sub(d.v,t[j].v,d.v,MPFR_RNDN); mpfr_div(n.v,n.v,d.v,MPFR_RNDN); mpfr_add(r.v,r.v,n.v,MPFR_RNDN);} r=r*S*Cos(th)*X; } return c0*Sin(R(2)*th)+r; }
  C w(const C&th){ C S=Csin(th),r,W=c0*Csin(R(2)*th); if(!A.size()||mag(S)<1e-26)return W; C X=S*S,X2=X*X; R n1,n2,d1,d2,u,p,q;
    for(size_t j=0;j<A.size();j++){ mpfr_fms(n1.v,A[j].v,X.x.v,B[j].v,MPFR_RNDN); mpfr_mul(n2.v,A[j].v,X.y.v,MPFR_RNDN); mpfr_fms(d1.v,s2[j].v,X.x.v,X2.x.v,MPFR_RNDN); mpfr_sub(d1.v,t[j].v,d1.v,MPFR_RNDN); mpfr_fms(d2.v,s2[j].v,X.y.v,X2.y.v,MPFR_RNDN); mpfr_neg(d2.v,d2.v,MPFR_RNDN);
      mpfr_fmma(u.v,d1.v,d1.v,d2.v,d2.v,MPFR_RNDN); mpfr_fmma(p.v,n1.v,d1.v,n2.v,d2.v,MPFR_RNDN); mpfr_fmms(q.v,n2.v,d1.v,n1.v,d2.v,MPFR_RNDN); mpfr_ui_div(u.v,1,u.v,MPFR_RNDN); mpfr_fma(r.x.v,p.v,u.v,r.x.v,MPFR_RNDN); mpfr_fma(r.y.v,q.v,u.v,r.y.v,MPFR_RNDN); }
    return W+S*Ccos(th)*X*r; }
  R e(const R&t,int f){ if(f)return -e(-t,0); R r=t/R(N);return nc*Sin(r)/(cb*Cos(beta+r));}                       // N cos^2(beta)(tan(beta+t/N)-tan(beta))
  R ei(const R&y,int f){ if(f)return -ei(-y,0); R r=y/nc;return R(N)*Atan(r/(R(1)+tb*tb+tb*r));}
  C e(const C&t,int f){ C r=(R(f?-1:1)/R(N))*t; C v=nc*(Csin(r)/(cb*Ccos(C(beta,R(0))+r))); return f?R(-1)*v:v;}
  C ei(const C&y,int f){ C r=(R(f?-1:1)/nc)*y; C v=R(N)*Catan(r/(C(R(1)+tb*tb,R(0))+tb*r)); return f?R(-1)*v:v;}
  // unstable curve S(x) = g(y) = y + c2 y^2 + ..., y = 2 exp(kappa x); coefficients of g from values on the circle |y| = RAD
  static const int NT=64; static constexpr double RAD=0.02;
  void taylor(){ for(int f=0;f<2;f++){ vector<C> v(NT); R cc=f?-c2:c2; int n0=int((35-1.7)*2.302585/kappa.d())+1; R q=Exp(-(kappa*R(n0)))*R(RAD);
      for(int j=0;j<=NT/2;j++){ R a=R(2)*PI*R(j)/R(NT); C y(q*Cos(a),q*Sin(a)),yl=(R(1)/lam)*y,b=y+cc*(y*y),p=e(b-(yl+cc*(yl*yl)),f); for(int n=0;n<n0;n++){p=p+w(b);b=b+ei(p,f);} v[j]=b; if(j>0&&j<NT/2)v[NT-j]=C(b.x,-b.y); }
      tay[f].assign(NT,R(0)); for(int k=0;k<NT;k++)for(int j=0;j<NT;j++){R a=R(2)*PI*R((j*k)%NT)/R(NT);tay[f][k]+=(v[j].x*Cos(a)+v[j].y*Sin(a))/R(NT);} } }
  R ex(const R&x){return Exp(x);} C ex(const C&x){return Cexp(x);} static double re(const R&x){return x.d();} static double re(const C&x){return x.x.d();} static R mk(const R&a,R*){return a;} static C mk(const R&a,C*){return C(a,R(0));}
  template<class V> V g(const V&y,int f){ V t=(R(1)/R(RAD))*y,r; for(int k=NT-1;k>=0;k--)r=r*t+mk(tay[f][k],(V*)0); return r; }
  template<class V> vector<V> orbit(const V&x,int f,int more){ // S(x-1),S(x),...,S(x+more)
    int n0=max(1,int(ceil(re(x)+log(2/RAD)/kappa.d()))+1); V y=R(2)*ex(kappa*(x-mk(R(n0),(V*)0))),a=g((R(1)/lam)*y,f),b=g(y,f),pm=e(b-a,f); vector<V> o;
    for(int n=0;n<n0+more;n++){pm=pm+w(b);a=b;b=b+ei(pm,f); if(n==n0-1){o.push_back(a);o.push_back(b);} else if(n>=n0)o.push_back(b);} return o;}
  template<class V> V S(const V&x,int f){return orbit(x,f,0)[1];}
  template<class V> V dS(const V&x,int f){R h=P10(-22);V H=mk(h,(V*)0);return (R(1)/(R(2)*h))*(S(x+H,f)-S(x-H,f));}
  static double ab(const R&a){return fabs(a.d());} static double ab(const C&a){return mag(a);}
  template<class V> V solve(const V&val,V x,int f){V d;for(int it=0;it<14;it++){V g=S(x,f)-val; if(ab(g)<1e-66)break; if(it<4)d=dS(x,f); x=x-g/d;}return x;}
  R center(int f){return solve(PI/R(2),R(0),f);}
  // mismatch of the unstable and the stable curve, M(x) = (p_u - p_s) S'(x)
  template<class V> V mism(const V&x,int f){ vector<V> o=orbit(x,f,1); V Y=solve(mk(PI,(V*)0)-o[1],mk(R(2)*xc[f],(V*)0)-x,f); vector<V> q=orbit(Y,f,0); return (e(o[2]-o[1],f)-e(q[1]-q[0],f))*dS(x,f); }
  double realmism(int f,int m){double mx=0;for(int j=0;j<m;j++)mx=max(mx,fabs(mism(xc[f]+R(j)/R(m),f).d()));return mx;}
  // scaled residual: coefficients of exp(2 pi i q (x-xc)) on the line Im x = -h, times exp(2 pi q (H-h))
  vector<double> residual(int f,int m,double&sup,double&sym){ double h=H[f]-DH/2; vector<C> M; sup=0;sym=0; for(int j=0;j<m;j++){M.push_back(mism(C(xc[f]+R(j)/R(m),-R(h)),f));sup=max(sup,mag(M.back()));} vector<double> F;
    double sc=1;mpfr_t s;mpfr_init2(s,53);mpfr_clear(s);(void)sc; for(int q=1;q<=K;q++){C r;for(int j=0;j<m;j++){R a=R(2)*PI*R((q*j)%m)/R(m);r=r+C(Cos(a),-Sin(a))*M[j];} double g=exp(2*M_PI*q*(H[f]-h))/m; F.push_back(r.y.d()*g); sym=max(sym,fabs(r.x.d()*g));} return F;}
  Dbl dbl(){ Dbl D; D.N=N;D.nc=nc.d();D.tb=tb.d();D.cb=cb.d();D.beta=beta.d();D.c0=c0.d();D.lam=lam.d();D.kappa=kappa.d();D.c2=c2.d(); for(size_t j=0;j<A.size();j++){D.A.push_back(A[j].d());D.B.push_back(B[j].d());D.s2.push_back(s2[j].d());D.t.push_back(t[j].d());} return D; }
  // one Newton step: new poles c_ij = S_i(xc_i + re0_i + j/Q - i H_i), kernel (sin^2 th/sin^2 c) (odd part of cot(th-c)), amplitudes (i/2 pi)(i b_k) exp(2 pi i k t)/Q
  void step(const vector<double> F[2],bool say,double&bmax,double&nrm){ Dbl D=dbl(); vector<Z> s[2]; const double tp=2*M_PI; int n=2*K;
    for(int i=0;i<2;i++)for(int j=0;j<Q;j++){ Z x(xc[i].d()+re0[i]+(j+.5)/Q,-H[i]); vector<Z> o=D.orb(x,i,D.len(x.real())); Z c=o.back(),S=sin(c); s[i].push_back(S*S); minim=min(minim,fabs(c.imag())); }
    auto amp=[&](int i,int k,int j){return -exp(Z(0,tp*k*(re0[i]+(j+.5)/Q)))/(tp*Q*s[i][j]);};
    vector<vector<double>> J(n,vector<double>(n,0.)); int m=192;
    for(int f=0;f<2;f++){ double h=H[f]-DH/2; for(int r=0;r<m;r++){ double fr=double(r)/m; Z x(xc[f].d()+fr,-h),Y(xc[f].d()-fr,h),dx(1e-5,0),S0,D0; vector<Z> P(n,Z(0));
        // the right half of the orbit is pi - S(Y-n), n>=1, where S(Y) = pi - S(x). For complex x the time Y is not 2 xc - x: S is normalized at the
        // fixed point 0, and this parametrization differs from the symmetric one by a function of period 1 that is negligible only on the real line
        for(int side=0;side<2;side++){ if(side){int L=D.len(Y.real()+.3); for(int it=0;it<12;it++){Z g=D.orb(Y,f,L).back()-(M_PI-S0),st=g/((D.orb(Y+dx,f,L).back()-D.orb(Y-dx,f,L).back())/2e-5);Y-=st;if(abs(st)<1e-13)break;}}
          Z y=side?Y:x; int L=D.len(y.real()); vector<Z> o=D.orb(y,f,L),u=D.orb(y+dx,f,L),v=D.orb(y-dx,f,L); Z fac=1; if(!side){S0=o.back();D0=(u.back()-v.back())/2e-5;} else fac=-D0/((u.back()-v.back())/2e-5);
          for(int q=0;q<L-side;q++){ Z th=o[q],d=(u[q]-v[q])/2e-5,S=sin(th),X=S*S,pre=S*cos(th)*X*d*fac;
            for(int i=0;i<2;i++)for(int j=0;j<Q;j++){ Z g1=pre/(X-s[i][j]),g2=pre/(X-conj(s[i][j])); for(int k=0;k<K;k++){Z a=amp(i,k+1,j);P[i*K+k]+=a*g1+conj(a)*g2;} } } }
        for(int c=0;c<n;c++)for(int q=0;q<K;q++)J[f*K+q][c]+=(P[c]*exp(Z(0,-tp*(q+1)*fr))).imag()*exp(tp*(q+1)*(H[f]-h))/m; } }
    double dg=0,sm=0,ot=0;nrm=0; for(int r=0;r<n;r++){double z=0;for(int c=0;c<n;c++){double v=fabs(J[r][c]-(r==c));z+=v;if(r==c)dg=max(dg,v);else if(r/K==c/K)sm=max(sm,v);else ot=max(ot,v);}nrm=max(nrm,z);}
    if(say){printf("   matrix of the linearized problem minus identity: diagonal %.2e, same family %.2e, coupling of the two families %.3e, maximal row sum %.3f\n",dg,sm,ot,nrm);}
    lastJ=J;lastS[0]=s[0];lastS[1]=s[1]; if(dry)return;
    vector<double> y;for(int f=0;f<2;f++)for(double v:F[f])y.push_back(-v); // Gauss elimination
    for(int c=0;c<n;c++){int p=c;for(int r=c+1;r<n;r++)if(fabs(J[r][c])>fabs(J[p][c]))p=r;swap(J[c],J[p]);swap(y[c],y[p]);for(int r=c+1;r<n;r++){double g=J[r][c]/J[c][c];for(int k=c;k<n;k++)J[r][k]-=g*J[c][k];y[r]-=g*y[c];}} for(int r=n-1;r>=0;r--){for(int k=r+1;k<n;k++)y[r]-=J[r][k]*y[k];y[r]/=J[r][r];}
    bmax=0;for(double v:y)bmax=max(bmax,fabs(v));
    for(int i=0;i<2;i++)for(int j=0;j<Q;j++){ Z a=0;for(int k=0;k<K;k++)a+=y[i*K+k]*amp(i,k+1,j); R sr(s[i][j].real()),si(s[i][j].imag()),ar(a.real()),ai(a.imag()); A.push_back(R(2)*ar);B.push_back(R(2)*(ar*sr+ai*si));s2.push_back(R(2)*sr);t.push_back(sr*sr+si*si); }
    H[0]-=DH;H[1]-=DH; prepare(); }
  // adds delta times the basis function (i,k) with the poles of the last matrix
  void addbasis(int i,int k,double delta){ for(int j=0;j<Q;j++){ Z s=lastS[i][j],a=-delta*exp(Z(0,2*M_PI*k*(re0[i]+(j+.5)/Q)))/(2*M_PI*Q*s); R sr(s.real()),si(s.imag()),ar(a.real()),ai(a.imag()); A.push_back(R(2)*ar);B.push_back(R(2)*(ar*sr+ai*si));s2.push_back(R(2)*sr);t.push_back(sr*sr+si*si);} prepare(); }
  void newton(int its,int m){ for(int it=0;it<=its;it++){ vector<double> F[2]; double su[2],sy[2],r[2]; for(int f=0;f<2;f++){F[f]=residual(f,m,su[f],sy[f]);r[f]=realmism(f,2*K);} double nF=0;for(int f=0;f<2;f++)for(double v:F[f])nF=max(nF,fabs(v));
      printf("step %d: error in complex time, sup on Im x=-h_i (h=%.3f, %.3f): %.3e %.3e; largest scaled coefficient %.3e (cosine part %.1e); error on the real line %.3e %.3e\n",it,H[0]-DH/2,H[1]-DH/2,su[0],su[1],nF,max(sy[0],sy[1]),r[0],r[1]); fflush(stdout);
      if(it==its||max(r[0],r[1])<1e-62||!(nF<10))break; double bm,nr; step(F,true,bm,nr); printf("   new amplitudes: at most %.3e\n",bm); fflush(stdout); } }
};
struct Body{ Problem&P; Body(Problem&p):P(p){}
  R T(const R&th){ R k=Floor((th+PI)/(R(2)*PI)),t0=th-R(2)*PI*k; int f=t0<R(0); R a=f?-t0:t0; if(fabs(a.d())<1e-60||fabs((a-PI).d())<1e-60)return th;
    R g=Log(Tan(a/R(2)))/P.kappa+P.xc[f],nx; if(a<PI/R(2)||!(a>PI/R(2))){R x=P.solve(a,g,f);nx=P.orbit(x,f,1)[2];} else {R x=P.solve(PI-a,R(2)*P.xc[f]-g,f);nx=PI-P.orbit(x,f,0)[0];}
    return R(2)*PI*k+(f?-nx:nx);}
  R Rf(const R&u){R th=R(P.N)*u/R(2);return Tan(P.beta+(T(th)-th)/R(P.N));}
  C pt(const R&u){R r=Rf(u);return C(Cos(u)-r*Sin(u),Sin(u)+r*Cos(u));}
  // length of K on the line <x,e^{i phi}>=1, by geometry only: all boundary parameters u with <pt(u),e^{i phi}>=1
  R chord(const R&phi){ R c=Cos(phi),s=Sin(phi); auto F=[&](const R&u){C p=pt(u);return p.x*c+p.y*s-R(1);}; int n=16; vector<R> us,vs,rt;
    for(int j=0;j<=n;j++){us.push_back(phi+R(1)/R(7)+R(2)*PI*R(j)/R(n));vs.push_back(F(us.back()));}
    for(int j=0;j<n;j++)if((vs[j]*vs[j+1])<R(0)){R a=us[j],b=us[j+1],fa=vs[j],fb=vs[j+1];for(int i=0;i<5;i++){R m=(a+b)/R(2),fm=F(m);if((fa*fm)<R(0)){b=m;fb=fm;}else{a=m;fa=fm;}}
      for(int i=0;i<14;i++){if(fabs((fb-fa).d())==0)break;R x=b-fb*(b-a)/(fb-fa);a=b;fa=fb;b=x;fb=F(x);if(fabs(fb.d())<1e-62)break;}rt.push_back(b);}
    if(rt.size()!=2){printf("number of intersection points %zu\n",rt.size());return R(-1);} C p=pt(rt[0]),q=pt(rt[1]);R dx=p.x-q.x,dy=p.y-q.y;return Sqrt(dx*dx+dy*dy);}
};
