// Curated by Paata Ivanisvili
// Hostile audit of Theorem H: own evaluation (quadruple precision) of S and of A[sigma] from the certificate files, for GENERAL parameters (s,s',e), not only the limit values.
// Own formula (no symmetrization): 2A(y,z) = f_y (y-x).(y-z) D^(-2q-2) + (n0 f_y+H(y)) D^(-2q)/(2q) - n0 f_y T^(-q)/(2q)   +   the same with y and z exchanged.
// A ring (z1,h) is a point whose component orthogonal to the axis is orthogonal to all others: (y-x).(y-zeta) = (y1-1)(y1-z1)+r^2, (zeta-x).(zeta-y) = (z1-1)(z1-y1)+h^2, D^2 = (y1-z1)^2+r^2+h^2.
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
typedef __float128 Q;
struct Ring{int c;Q dx,b,w;};
struct HT{Q C,a,t;};
struct Cert{Q sm,hw,T0,kap,wT,h0,r,wa;vector<HT> H;vector<Ring> R;};
static Q rd(FILE*f){char b[100];if(fscanf(f,"%99s",b)!=1){printf("read error\n");exit(1);}return strtoflt128(b,0);}
static Cert loadc(const char*fn){Cert c;FILE*f=fopen(fn,"r");char l[1000];if(!f||!fgets(l,1000,f))exit(1);c.sm=rd(f);c.hw=rd(f);c.T0=rd(f);c.kap=rd(f);c.wT=rd(f);c.h0=rd(f);c.r=rd(f);c.wa=rd(f);int n=(int)rd(f);for(int i=0;i<n;i++){HT h;h.C=rd(f);h.a=rd(f);h.t=rd(f);c.H.push_back(h);}n=(int)rd(f);for(int i=0;i<n;i++){Ring r;r.c=(int)rd(f);r.dx=rd(f);r.b=rd(f);r.w=rd(f);c.R.push_back(r);}fclose(f);return c;}
struct Pr{Q s,sp,e,p,q,n0,j0;};
static Pr par(Q s,Q sp,Q e){Pr P;P.s=s;P.sp=sp;P.e=e;P.p=(s+1)/2;P.q=(sp-1)/2;P.n0=P.p-P.q;P.j0=s+1-e-2*P.q;return P;}
static Pr lim(Q s){return par(s,4-s,(3*s-4)/2);}
// a point (or ring) is given by the centre c (0 or 1), the offset u = y1-c, a = r^2 (or h^2)
struct Pt{int c;Q u,a;};
struct Mod{Cert C;Pr P;vector<Pt> z;vector<Q> w,T,fz,Tq,Hz;int NT;};
static Q pw(Q x,Q a){return expq(a*logq(x));}
static Q Hf(const Mod&M,const Pt&y){Q h=0;for(const HT&t:M.C.H){Q d=(y.c-t.a)+y.u;h+=t.C*pw(d*d+y.a+t.t,-M.P.q);}return h;}
static Q Xof(const Pt&y){Q d=(y.c-1)+y.u;return d*d+y.a;}
static Q Wof(const Pt&y){Q d=y.c+y.u;return d*d+y.a;}
static Mod setup(const Cert&C,const Pr&P,int NT=150){Mod M;M.C=C;M.P=P;M.NT=NT;Q ds=P.s-C.sm;for(const Ring&r:C.R){Pt z={r.c,r.dx,r.b};Q W=Wof(z),w=r.w;if(r.c==0)w*=(W<1)?pw(W,-0.75Q*ds):pw(W,-0.5Q*ds);M.z.push_back(z);M.w.push_back(w);}
  Q h=C.h0;for(int k=0;k<NT;k++){M.z.push_back({0,0,h*h});M.w.push_back(C.wa*pw(h,2*P.q-P.j0));h*=C.r;}
  for(const Pt&z:M.z){Q T=Xof(z);M.T.push_back(T);M.fz.push_back(pw(T,-P.p));M.Tq.push_back(pw(T,-P.q));M.Hz.push_back(Hf(M,z));}return M;}
static Q scal(const Pt&y,const Pt&z){// (y-x).(y-z)
  return ((y.c-1)+y.u)*((y.c-z.c)+(y.u-z.u))+y.a;}
static Q D2(const Pt&y,const Pt&z){Q d=(y.c-z.c)+(y.u-z.u);return d*d+y.a+z.a;}
static Q twoA(const Pr&P,const Pt&y,const Pt&z,Q fy,Q Xq,Q Hy,Q fz,Q Tq,Q Hz){Q D=D2(y,z),Dq=pw(D,-P.q),Dq1=Dq/D,i=1/(2*P.q);
  return fy*scal(y,z)*Dq1+(P.n0*fy+Hy)*Dq*i-P.n0*fy*Tq*i+fz*scal(z,y)*Dq1+(P.n0*fz+Hz)*Dq*i-P.n0*fz*Xq*i;}
// potential of the rings (S1),(S2)
static Q potR(const Mod&M,const Pt&y,Q fy,Q Xq,Q Hy){Q s=0;for(size_t i=0;i<M.z.size();i++)s+=M.w[i]*twoA(M.P,y,M.z[i],fy,Xq,Hy,M.fz[i],M.Tq[i],M.Hz[i]);return s;}
// Gauss-Legendre nodes
static vector<Q> GX,GW;static void gl(int n){GX.resize(n);GW.resize(n);for(int i=0;i<n;i++){Q x=cosq(M_PIq*(i+0.75Q)/(n+0.5Q));for(int it=0;it<100;it++){Q p0=1,p1=x;for(int k=2;k<=n;k++){Q p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;}Q d=n*(x*p1-p0)/(x*x-1),dx=p1/d;x-=dx;if(fabsq(dx)<1e-32Q){GW[i]=2/((1-x*x)*d*d);break;}}GX[i]=x;}}
// potential of the tail at x: 2 int_0^T0 A(y,(1,sqrt tau)) w_T (tau/T0)^((p+q)/2-1) dtau, by quadrature in t = -log(tau/T0) (0..U), the slowly decaying term -n0 X^-p tau^-q/(2q) is integrated exactly
static Q potT(const Mod&M,const Pt&y,Q fy,Q Xq,Q Hy,bool Hpart=true,Q U=140){const Pr&P=M.P;Q T0=M.C.T0,X=Xof(y),g=(P.p+P.q)/2,s=0;Q i2=1/(2*P.q);
  Q lx=logq(T0/X);vector<Q> br;for(Q u=0;u<U;u+=1)br.push_back(u);br.push_back(U);
  for(size_t k=0;k+1<br.size();k++)for(size_t j=0;j<GX.size();j++){Q t=(br[k]+br[k+1])/2+(br[k+1]-br[k])/2*GX[j],ta=T0*expq(-t);Pt z={1,0,ta};Q fz=pw(ta,-P.p),Tq=pw(ta,-P.q);
    Q v=twoA(P,y,z,fy,Xq,Hpart?Hy:(Q)0,fz,Tq,Hpart?Hf(M,z):(Q)0)+P.n0*fy*Tq*i2;s+=(br[k+1]-br[k])/2*GW[j]*v*T0*expq(-g*t);}
  // int_0^T0 tau^-q (tau/T0)^(g-1) dtau = T0^(1-q)/(g-q)
  s-=P.n0*fy*i2*pw(T0,1-P.q)/(g-P.q);(void)lx;return M.C.wT*s;}
// closed form of the text (Lemma 5), only for p+q=2; H-part: exact upper/lower H replaced by H(1,sqrt T0) (low) 
static Q potTclosed(const Mod&M,const Pt&y,Q Hy){const Pr&P=M.P;Q T0=M.C.T0,X=Xof(y),q=P.q;Q a=pw(X+T0,-q);Q r;
  Q Xq=pw(X,-q);Q l=log1pq(T0/X);Q d1=-Xq*expm1q(-q*l);/* X^-q-(X+T0)^-q */ Q l2=log1pq(X/T0);Q d2=-pw(T0,-q)*expm1q(-q*l2);(void)a;
  r=M.C.wT/q*(pw(T0,q-1)*d1-T0*pw(X,-P.p)*d2);Pt z={1,0,T0};Q J=pw(X,1-q)*expm1q((1-q)*l)/(1-q);return r+M.C.wT/(2*q)*(Hy+Hf(M,z))*J;}
static Q gfun(const Mod&M,const Pt&y,Q fy){const Pr&P=M.P;Q W=Wof(y),y1=y.c+y.u,s=0;for(const HT&t:M.C.H){Q f=(1-t.a*y.c)-t.a*y.u;(void)y1;s+=t.C*pw(f*f+t.a*t.a*y.a+t.t*W,-P.q);}return P.n0*expm1q(P.e/2*logq(W))*fy+pw(W,-P.j0/2)*s;}
struct Val{Q S,Sx,S0,Si,Sn;};
static Val evalS(const Mod&M,const Pt&y,int mode){// mode 0: closed form of the tail (p+q=2, lower version), 1: quadrature (general parameters, exact H)
  const Pr&P=M.P;Q X=Xof(y),W=Wof(y),fy=pw(X,-P.p),Xq=pw(X,-P.q),Hy=Hf(M,y);Q S=potR(M,y,fy,Xq,Hy)+(mode?potT(M,y,fy,Xq,Hy):potTclosed(M,y,Hy))-gfun(M,y,fy)-M.C.kap*Xq/(2*P.q);
  Val v;v.S=S;v.Sx=S/Xq;v.S0=S*pw(W,P.j0/2);v.Si=S*pw(W,P.q);v.Sn=S*pw(X,P.q)*pw(W/(1+W),P.j0/2);return v;}
static double D(Q x){return (double)x;}
