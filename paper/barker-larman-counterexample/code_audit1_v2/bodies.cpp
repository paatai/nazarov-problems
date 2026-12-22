// Curated by Paata Ivanisvili
// Independent computation for Section 11 (version 2), written from the statements of the paper only.
// Unknown: the pi-periodic odd function w = w0 + z, z with poles at the complex times p_1(t), p_2(t).
// Both separatrices are closed by Newton steps for real coefficients b_{ik} (Lemma 11.4).
// Then the map T, the body K and its chords on tangent lines of the unit circle are computed.
#include <mpfr.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
static const int PREC=280;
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
FN(Sin,mpfr_sin) FN(Cos,mpfr_cos) FN(Tan,mpfr_tan) FN(Exp,mpfr_exp) FN(Log,mpfr_log) FN(Atan,mpfr_atan) FN(Cosh,mpfr_cosh) FN(Sinh,mpfr_sinh) FN(Atanh,mpfr_atanh) FN(Abs,mpfr_abs) FN(Sqrt,mpfr_sqrt)
R Floor(const R&a){R r;mpfr_floor(r.v,a.v);return r;}
R Pi(){R r;mpfr_const_pi(r.v,MPFR_RNDN);return r;}
R P10(int n){string s="1e"+to_string(n);return R(s.c_str());}
string str(const R&a,int n){char b[200];mpfr_snprintf(b,200,"%.*Rg",n,a.v);return b;}
static R PI=Pi();
struct C{R x,y;C(){}C(const R&a,const R&b):x(a),y(b){}};
C operator*(const C&a,const C&b){return C(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x);}
C operator/(const C&a,const C&b){R d=b.x*b.x+b.y*b.y;return C((a.x*b.x+a.y*b.y)/d,(a.y*b.x-a.x*b.y)/d);}
R Atan2(const R&y,const R&x){R r;mpfr_atan2(r.v,y.v,x.v,MPFR_RNDN);return r;}
C operator+(const C&a,const C&b){return C(a.x+b.x,a.y+b.y);} C operator-(const C&a,const C&b){return C(a.x-b.x,a.y-b.y);} C operator*(const R&a,const C&b){return C(a*b.x,a*b.y);}
C Clog(const C&a){return C(Log(a.x*a.x+a.y*a.y)/R(2),Atan2(a.y,a.x));} C Ccosh(const C&a){return C(Cosh(a.x)*Cos(a.y),Sinh(a.x)*Sin(a.y));}
C Cexp(const C&a){R m=Exp(a.x);return C(m*Cos(a.y),m*Sin(a.y));} C Csin(const C&a){return C(Sin(a.x)*Cosh(a.y),Cos(a.x)*Sinh(a.y));} C Ccos(const C&a){return C(Cos(a.x)*Cosh(a.y),-(Sin(a.x)*Sinh(a.y)));}
C Catan(const C&z){C r=Clog(C(R(1)-z.y,z.x)/C(R(1)+z.y,-z.x));return C(r.y/R(2),-r.x/R(2));}
C Cgd(const C&u){ R m=Exp(u.x); C E(m*Cos(u.y),m*Sin(u.y)); C r=Clog(C(R(1)-E.y,E.x)/C(R(1)+E.y,-E.x)); return C(r.y-PI/R(2),-r.x);}   // 2 arctan e^u - pi/2 = -i log((1+iE)/(1-iE)) - pi/2
void legendre(int n,vector<R>&x,vector<R>&w){ x.clear();w.clear();
  for(int i=1;i<=n;i++){R z=Cos(PI*R(i-0.25)/R(n+0.5)),dp; for(int it=0;it<9;it++){R p0=1,p1=z;for(int k=2;k<=n;k++){R p2=(R(2*k-1)*z*p1-R(k-1)*p0)/R(k);p0=p1;p1=p2;}
     dp=R(n)*(z*p1-p0)/(z*z-R(1)); z=z-p1/dp;} x.push_back((R(1)+z)/R(2)); w.push_back(R(1)/((R(1)-z*z)*dp*dp));}}
struct Problem{ int N,K,Q; R beta,kappa,nc,tb,cb,lam,c0,vk1,gap,H[2],xc[2]; vector<R> t,wt; vector<vector<R>> b; vector<C> sq[2]; vector<vector<C>> bas[2]; vector<C> nodA,nodS; bool zero; vector<C> pole[2]; R re0[2];
  Problem(int N_,int p,const char*kap,const char*eta0,const char*xi1,int K_,int Q_=30):N(N_),K(K_),Q(Q_){
    beta=PI*R(p)/R(N); kappa=R(kap); cb=Cos(beta); tb=Tan(beta); nc=R(N)*cb*cb; lam=Exp(kappa); R sh=Sinh(kappa/R(2)); c0=R(2)*sh*sh; vk1=R(4)/R(3)*tb/R(N);
    // time of family i: x = u/kappa + sg_i (vk1/2) gd(u), u = log tan(theta/2); arcs: u near xi1 - i eta0 (family 1) and - i eta0 (family 2)
    R se=Sin(R(eta0)),A0=Atanh(se),A1=Atanh(se/Cosh(R(xi1))); gap=vk1*(A0-A1)/R(2); H[0]=R(eta0)/kappa+vk1*A1/R(2); H[1]=R(eta0)/kappa-vk1*A0/R(2);
    legendre(Q,t,wt); b.assign(2,vector<R>(K));
    zero=true; xc[0]=center(0);xc[1]=center(1);
    // poles c = S_i(p), p = xc_i + re_i + t - i H_i, where S_i is the exact unstable curve of the family i for w0 (complex time)
    for(int i=0;i<2;i++){ bas[i].resize(K); re0[i]=i?R(-1):Ctime(C(R(xi1),-R(eta0)),0).x; for(int j=0;j<Q;j++){ R re=re0[i]+t[j]; C cc=Sc(C(xc[i]+re,-H[i]),i),sn=Csin(cc),s=sn*sn; pole[i].push_back(cc); sq[i].push_back(s);
        for(int k=0;k<K;k++){ R f=R(2)*PI*R(k+1)*re; C am(-(Cos(f)*wt[j]/(R(2)*PI)),-(Sin(f)*wt[j]/(R(2)*PI))); bas[i][k].push_back(am/s);} } }
    update(); }
  C Ce(const C&t,int f){ C r=(R(f?-1:1)/R(N))*t; C v=nc*(Csin(r)/(cb*Ccos(C(beta,R(0))+r))); return f?R(-1)*v:v;}
  C Cei(const C&y,int f){ C r=(R(f?-1:1)/nc)*y; C v=R(N)*Catan(r/(C(R(1)+tb*tb,R(0))+tb*r)); return f?R(-1)*v:v;}
  C Sc(const C&x,int f){ int n0=int(22*2.302585/kappa.d())+max(0,int(floor(x.x.d()))); C sig=R(2)*Cexp(kappa*(x-C(R(n0),R(0)))),b=sig,p=Ce(sig-(R(1)/lam)*sig,f); for(int n=0;n<n0;n++){p=p+c0*Csin(R(2)*b); b=b+Cei(p,f);} return b;}
  C tau(const C&c,int f){ C u=C(Clog(Csin(R(0.5)*c)/Ccos(R(0.5)*c))),x=Ctime(u,f)+C(xc[f],R(0)); R h=P10(-12); for(int it=0;it<7;it++){C g=Sc(x,f)-c,d=(R(1)/h)*(Sc(x+C(h,R(0)),f)-Sc(x,f)); x=x-g/d;} return x;}
  C Ctime(const C&u,int i){return (R(1)/kappa)*u+((i?-vk1:vk1)/R(2))*Cgd(u);}
  void update(){ nodA.clear();nodS.clear();zero=true; for(int i=0;i<2;i++)for(int j=0;j<Q;j++){C a;for(int k=0;k<K;k++){a.x+=bas[i][k][j].x*b[i][k];a.y+=bas[i][k][j].y*b[i][k];if(!mpfr_zero_p(b[i][k].v))zero=false;}nodA.push_back(a);nodS.push_back(sq[i][j]);}}
  static R polesum(const vector<C>&a,const vector<C>&s,const R&X){ R r,d,q,n; for(size_t j=0;j<a.size();j++){ mpfr_sub(d.v,X.v,s[j].x.v,MPFR_RNDN);           // Re( a/(X-s) )
      mpfr_mul(q.v,a[j].x.v,d.v,MPFR_RNDN); mpfr_fms(q.v,a[j].y.v,s[j].y.v,q.v,MPFR_RNDN); mpfr_neg(q.v,q.v,MPFR_RNDN);
      mpfr_sqr(n.v,d.v,MPFR_RNDN); mpfr_fma(n.v,s[j].y.v,s[j].y.v,n.v,MPFR_RNDN); mpfr_div(q.v,q.v,n.v,MPFR_RNDN); mpfr_add(r.v,r.v,q.v,MPFR_RNDN);} return r; }
  R zb(int i,int k,const R&th){R S=Sin(th),X=S*S;return S*Cos(th)*X*R(2)*polesum(bas[i][k],sq[i],X);}
  R z(const R&th){ if(zero)return R(0); R S=Sin(th); if(fabs(S.d())<1e-40)return R(0); R X=S*S; return S*Cos(th)*X*R(2)*polesum(nodA,nodS,X);}
  R w(const R&th){ return c0*Sin(R(2)*th)+z(th);}
  R e(const R&t,int f){ if(f)return -e(-t,0); R r=t/R(N);return nc*Sin(r)/(cb*Cos(beta+r));}                       // N cos^2(beta)(tan(beta+t/N)-tan(beta))
  R ei(const R&y,int f){ if(f)return -ei(-y,0); R r=y/nc;return R(N)*Atan(r/(R(1)+tb*tb+tb*r));}
  vector<R> orbit(const R&x,int f,int more){ // S(x-1),S(x),...,S(x+more) on the unstable curve of 0, S(x)=2exp(kappa x)(1+...)
    int n0=int(66*2.302585/kappa.d())+2+max(0,int(floor(x.d()))); R sig=R(2)*Exp(kappa*(x-R(n0))); R a=sig/lam,b=sig,pm=e(b-a,f); vector<R> o;
    for(int n=0;n<n0+more;n++){pm=pm+w(b);a=b;b=b+ei(pm,f); if(n==n0-1){o.push_back(a);o.push_back(b);} else if(n>=n0)o.push_back(b);} return o;}
  R S(const R&x,int f){return orbit(x,f,0)[1];}
  R dS(const R&x,int f){R h=P10(-22);return (S(x+h,f)-S(x-h,f))/(R(2)*h);}
  R solve(const R&val,R x,int f){R d;for(int it=0;it<14;it++){R g=S(x,f)-val; if(fabs(g.d())<1e-62)break; if(it<4)d=dS(x,f); x=x-g/d;}return x;}
  R center(int f){return solve(PI/R(2),R(0),f);}
  // mismatch M(x)=(p_u-p_s)S'(x) at x=xc+j/m
  double mismatch(int f,int m,vector<R>&sn,vector<R>&cs){ xc[f]=center(f); vector<R> M; double mx=0;
    for(int j=0;j<m;j++){R x=xc[f]+R(j)/R(m); vector<R> o=orbit(x,f,1); R Y=solve(PI-o[1],R(2)*xc[f]-x,f); vector<R> q=orbit(Y,f,0); M.push_back((e(o[2]-o[1],f)-e(q[1]-q[0],f))*dS(x,f)); mx=max(mx,fabs(M.back().d()));}
    sn.assign(K,R(0));cs.assign(K,R(0)); for(int k=0;k<K;k++)for(int j=0;j<m;j++){sn[k]+=M[j]*Sin(R(2)*PI*R((k+1)*j)/R(m))*R(2)/R(m);cs[k]+=M[j]*Cos(R(2)*PI*R(k*j)/R(m))*R(2)/R(m);} return mx;}
  // residue formula (Step 1 of the proof of Lemma 11.4): the q-th sine coefficient of P_l[zb_{ik}] is -2 Im sum_j wt_j i e^{2 pi i k re_j} e^{-2 pi i q (tau_l(c_ij)-xc_l)}
  void response(int f,vector<vector<R>>&rows){ rows.assign(K,vector<R>(2*K)); for(int i=0;i<2;i++)for(int j=0;j<Q;j++){ C ta=tau(pole[i][j],f)-C(xc[f],R(0)); if(i!=f&&(j==0||j==Q-1))printf("  pole of arc %d at time %.3f %+.3f i has time %.3f %+.3f i in the family %d\n",i+1,(re0[i]+t[j]).d(),-H[i].d(),ta.x.d(),ta.y.d(),f+1);
      for(int k=0;k<K;k++)for(int q=0;q<K;q++){ C v=C(R(0),wt[j])*Cexp(C(R(2)*PI*R(q+1)*ta.y,R(2)*PI*(R(k+1)*(re0[i]+t[j])-R(q+1)*ta.x))); rows[q][i*K+k]+=R(-2)*v.y; }}}
};
vector<R> linsolve(vector<vector<R>> A,vector<R> y){int n=y.size();for(int c=0;c<n;c++){int p=c;for(int r=c+1;r<n;r++)if(Abs(A[r][c])>Abs(A[p][c]))p=r;swap(A[c],A[p]);swap(y[c],y[p]);for(int r=c+1;r<n;r++){R g=A[r][c]/A[c][c];for(int k=c;k<n;k++)A[r][k]=A[r][k]-g*A[c][k];y[r]=y[r]-g*y[c];}}
  vector<R> x(n);for(int r=n-1;r>=0;r--){R s=y[r];for(int k=r+1;k<n;k++)s=s-A[r][k]*x[k];x[r]=s/A[r][r];}return x;}
// Quasi-Newton iteration: the matrix of Lemma 11.4 (computed once with the approximate curves), then Broyden updates
void newton(Problem&P,int its,int m){ int K=P.K,n=2*K; vector<vector<R>> J; vector<R> sc,Fo,dx; for(int f=0;f<2;f++)for(int q=0;q<K;q++)sc.push_back(-(Exp(R(2)*PI*R(q+1)*P.H[f])/R(2)));  // theory: response of (i,k) is -2 exp(-2 pi k H_i) sin 2 pi k(x-xc)
  for(int f=0;f<2;f++){vector<vector<R>> r;P.response(f,r);for(auto&v:r)J.push_back(v);} for(int r=0;r<n;r++)for(int c=0;c<n;c++)J[r][c]=J[r][c]*sc[r];
  printf("scaled matrix (Lemma 11.4: identity + small). Diagonal:");for(int r=0;r<n;r++)printf(" %.4f",J[r][r].d());double s=0,o=0,row=0;for(int r=0;r<n;r++){double z=0;for(int c=0;c<n;c++)if(r!=c){double v=fabs(J[r][c].d());z+=v;if(r/K==c/K)s=max(s,v);else o=max(o,v);}row=max(row,z+fabs(J[r][r].d()-1));}
  printf("\n  largest off-diagonal entry: same family %.3e, other family %.3e; norm of (matrix - identity) %.3e\n",s,o,row); fflush(stdout);
  for(int it=0;it<its;it++){ vector<R> sn[2],cs[2],F; double a=P.mismatch(0,m,sn[0],cs[0]),b=P.mismatch(1,m,sn[1],cs[1]); int used=0;
    for(int f=0;f<2;f++)for(int q=0;q<K;q++){double z=f?b:a; bool ok=fabs(sn[f][q].d())>1e3*z*z; used+=ok; F.push_back(ok?sn[f][q]*sc[f*K+q]:R(0));}   // M is 1-periodic only up to O(M^2): modes below that level wait
    double nF=0;for(auto&v:F)nF=max(nF,fabs(v.d())); printf("step %2d: max|M| family 1: %.3e, family 2: %.3e; scaled residual %.3e (%d modes above the quadratic level)\n",it,a,b,nF,used); fflush(stdout); if(max(a,b)<1e-56||!(nF<1e6))break;
    if(it){R dd;for(auto&v:dx)dd+=v*v;for(int r=0;r<n;r++){R g=F[r]-Fo[r];for(int c=0;c<n;c++)g=g-J[r][c]*dx[c];g=g/dd;for(int c=0;c<n;c++)J[r][c]+=g*dx[c];}}
    vector<R> y;for(auto&v:F)y.push_back(-v); dx=linsolve(J,y);Fo=F; for(int i=0;i<2;i++)for(int k=0;k<K;k++)P.b[i][k]+=dx[i*K+k]; P.update(); }
  for(int i=0;i<2;i++){printf("b_%d:",i+1);for(int k=0;k<K;k++)printf(" %.6e",P.b[i][k].d());printf("\n");} P.xc[0]=P.center(0);P.xc[1]=P.center(1);}
struct Body{ Problem&P; Body(Problem&p):P(p){}
  R T(const R&th){ R k=Floor((th+PI)/(R(2)*PI)),t0=th-R(2)*PI*k; int f=t0<R(0); R a=f?-t0:t0; if(fabs(a.d())<1e-60||fabs((a-PI).d())<1e-60)return th;
    R g=Log(Tan(a/R(2)))/P.kappa+P.xc[f],nx; if(a<PI/R(2)||!(a>PI/R(2))){R x=P.solve(a,g,f);nx=P.orbit(x,f,1)[2];} else {R x=P.solve(PI-a,R(2)*P.xc[f]-g,f);nx=PI-P.orbit(x,f,0)[0];}
    return R(2)*PI*k+(f?-nx:nx);}
  R Rf(const R&u){R th=R(P.N)*u/R(2);return Tan(P.beta+(T(th)-th)/R(P.N));}
  C pt(const R&u){R r=Rf(u);return C(Cos(u)-r*Sin(u),Sin(u)+r*Cos(u));}
  // length of K on the line <x,e^{i phi}>=1, by geometry only: all boundary parameters u with <pt(u),e^{i phi}>=1
  R chord(const R&phi,vector<R>&roots){ R c=Cos(phi),s=Sin(phi); auto F=[&](const R&u){C p=pt(u);return p.x*c+p.y*s-R(1);}; int n=16; vector<R> us,vs,rt; roots.clear();
    for(int j=0;j<=n;j++){us.push_back(phi+R(1)/R(7)+R(2)*PI*R(j)/R(n));vs.push_back(F(us.back()));}
    for(int j=0;j<n;j++)if((vs[j]*vs[j+1])<R(0)){R a=us[j],b=us[j+1],fa=vs[j],fb=vs[j+1];for(int i=0;i<5;i++){R m=(a+b)/R(2),fm=F(m);if((fa*fm)<R(0)){b=m;fb=fm;}else{a=m;fa=fm;}}
      for(int i=0;i<14;i++){if(fabs((fb-fa).d())==0)break;R x=b-fb*(b-a)/(fb-fa);a=b;fa=fb;b=x;fb=F(x);if(fabs(fb.d())<1e-55)break;}rt.push_back(b);}
    roots=rt; if(rt.size()!=2){printf("number of intersection points %zu\n",rt.size());return R(-1);} C p=pt(rt[0]),q=pt(rt[1]);R dx=p.x-q.x,dy=p.y-q.y;return Sqrt(dx*dx+dy*dy);}
};
