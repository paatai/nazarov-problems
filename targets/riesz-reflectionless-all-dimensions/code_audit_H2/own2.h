// Curated by Paata Ivanisvili
// Hostile audit of Theorem H2: own evaluation (quadruple precision) of S_j, A[sigma_i,sigma_j] for GENERAL parameters (s,s',e,Q,dl); own unsymmetrized formula for the K0-part:
// 2A(y,z) = f_y (y-x).(y-z)D^(-2q-2) + n0 f_y D^(-2q)/(2q) - n0 f_y T^(-q)/(2q) + (y<->z) + (k(y)+k(z))|y|^dl|z|^dl D^(-2Q);  S = 2A sigma - g0 n0(|y|^e-1)f_y - g1 |y|^(e-al)k(y/|y|^2) - kp1 phi_x - kp2 |y|^dl|y-x|^(-2Q)
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
typedef __float128 Q_;
struct Pt{int c;Q_ u,a;};                       // point or ring: centre c, y1=c+u, a=r^2 or h^2
struct HT{Q_ C,a,t;}; struct RingF{int c;Q_ dx,b,w;};
struct Cert{Q_ sm,hw,g0,g1,kp1,kp2,T0,wT,h0,r,wa;vector<HT> H;vector<RingF> R;};
static Q_ rd(FILE*f){char b[100];if(fscanf(f,"%99s",b)!=1){printf("read error\n");exit(1);}return strtoflt128(b,0);}
static Cert loadc(const char*fn){Cert c;FILE*f=fopen(fn,"r");char l[1000];if(!f||!fgets(l,1000,f)){printf("no file %s\n",fn);exit(1);}c.sm=rd(f);c.hw=rd(f);c.g0=rd(f);c.g1=rd(f);c.kp1=rd(f);c.kp2=rd(f);c.T0=rd(f);c.wT=rd(f);c.h0=rd(f);c.r=rd(f);c.wa=rd(f);
  int n=(int)rd(f);for(int i=0;i<n;i++){HT h;h.C=rd(f);h.a=rd(f);h.t=rd(f);c.H.push_back(h);}n=(int)rd(f);for(int i=0;i<n;i++){RingF r;r.c=(int)rd(f);r.dx=rd(f);r.b=rd(f);r.w=rd(f);c.R.push_back(r);}fclose(f);return c;}
struct Pr{Q_ s,sp,e,Q,dl,p,q,n0,al,j0,a2;};
static Pr par(Q_ s,Q_ sp,Q_ e,Q_ Q,Q_ dl){Pr P;P.s=s;P.sp=sp;P.e=e;P.Q=Q;P.dl=dl;P.p=(s+1)/2;P.q=(sp-1)/2;P.n0=P.p-P.q;P.al=s+sp+2*dl-2*Q;P.j0=P.al-e-2*Q;P.a2=2*Q-2*dl-P.j0;return P;}
static Pr lim(Q_ s){return par(s,4-s,(3*s-4)/2,2-s,1-s);}
static Pr pert(Q_ s,Q_ eta){Q_ sp=4-s-eta,Q=2-s;return par(s,sp,(3*s-4)/2+eta,Q,2*Q-(sp-1));}
static Q_ pw(Q_ x,Q_ a){return expq(a*logq(x));}
static Q_ Xof(const Pt&y){Q_ d=(y.c-1)+y.u;return d*d+y.a;} static Q_ Wof(const Pt&y){Q_ d=y.c+y.u;return d*d+y.a;}
struct Node{Pt z;Q_ w,T,fz,Tq,wd,kz;};
struct Mod{Cert C;Pr P;vector<Node> N;};
static Q_ kf(const Mod&M,const Pt&y){Q_ h=0;for(const HT&t:M.C.H){Q_ d=(y.c-t.a)+y.u;h+=t.C*pw(d*d+y.a+t.t,-M.P.Q);}return h;}
static Node node(const Mod&M,const Pt&z,Q_ w){Node n;n.z=z;n.w=w;n.T=Xof(z);n.fz=pw(n.T,-M.P.p);n.Tq=pw(n.T,-M.P.q);n.wd=pw(Wof(z),M.P.dl/2);n.kz=kf(M,z);return n;}
static Mod setup(const Cert&C,const Pr&P,int NT=160){Mod M;M.C=C;M.P=P;Q_ ds=P.s-C.sm;for(const RingF&r:C.R){Pt z={r.c,r.dx,r.b};Q_ W=Wof(z),w=r.w;if(r.c==0)w*=W<1?pw(W,-0.25Q*ds):pw(W,-0.5Q*ds);M.N.push_back(node(M,z,w));}
  if(C.wa!=0){Q_ h=C.h0;for(int k=0;k<NT;k++){M.N.push_back(node(M,{0,0,h*h},C.wa*pw(h,P.a2)));h*=C.r;}}return M;}
static Q_ scal(const Pt&y,const Pt&z){return ((y.c-1)+y.u)*((y.c-z.c)+(y.u-z.u))+y.a;}
static Q_ D2(const Pt&y,const Pt&z){Q_ d=(y.c-z.c)+(y.u-z.u);return d*d+y.a+z.a;}
struct At{Q_ fy,Xq,Wd,ky,X,W;}; static At at(const Mod&M,const Pt&y){At a;a.X=Xof(y);a.W=Wof(y);a.fy=pw(a.X,-M.P.p);a.Xq=pw(a.X,-M.P.q);a.Wd=pw(a.W,M.P.dl/2);a.ky=kf(M,y);return a;}
static Q_ twoK0(const Pr&P,const Pt&y,const At&t,const Node&n){Q_ D=D2(y,n.z),Dq=pw(D,-P.q),D1=Dq/D,i=1/(2*P.q);return t.fy*scal(y,n.z)*D1+P.n0*t.fy*(Dq-n.Tq)*i+n.fz*scal(n.z,y)*D1+P.n0*n.fz*(Dq-t.Xq)*i;}
static Q_ two2(const Pr&P,const Pt&y,const At&t,const Node&n){return (t.ky+n.kz)*t.Wd*n.wd*pw(D2(y,n.z),-P.Q);}
static Q_ potR(const Mod&M,const Pt&y,const At&t){Q_ s=0;for(const Node&n:M.N)s+=n.w*(twoK0(M.P,y,t,n)+two2(M.P,y,t,n));return s;}
static vector<Q_> GX,GW;static void gl(int n){GX.resize(n);GW.resize(n);for(int i=0;i<n;i++){Q_ x=cosq(M_PIq*(i+0.75Q)/(n+0.5Q));for(int it=0;it<100;it++){Q_ p0=1,p1=x;for(int k=2;k<=n;k++){Q_ p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;}Q_ d=n*(x*p1-p0)/(x*x-1),dx=p1/d;x-=dx;if(fabsq(dx)<1e-32Q){GW[i]=2/((1-x*x)*d*d);break;}}GX[i]=x;}}
// potential (2A) of the UNIT tail at x with density (tau/T0)^(g-1), g=(p+q)/2, by quadrature in t=-log(tau/T0); the slowly decaying term is integrated exactly
static Q_ potTq(const Mod&M,const Pt&y,const At&at,Q_ U=140){const Pr&P=M.P;{Q_ u=logq(M.C.T0/at.X)+90;if(u>U)U=u;}/* the cut-off must lie far beyond tau ~ X */Q_ T0=M.C.T0,g=(P.p+P.q)/2,s=0,i2=1/(2*P.q);for(int k=0;k<(int)U;k++)for(size_t j=0;j<GX.size();j++){Q_ t=k+0.5Q+0.5Q*GX[j],ta=T0*expq(-t);Node n=node(M,{1,0,ta},1);s+=0.5Q*GW[j]*(twoK0(P,y,at,n)+P.n0*at.fy*n.Tq*i2+two2(P,y,at,n))*T0*expq(-g*t);}
  return s-P.n0*at.fy*i2*pw(T0,1-P.q)/(g-P.q);}
// closed form for p+q=2; second part as the lower version of the program (extreme values of k and |zeta|^dl on the tail) for the sign of w_T
static Q_ potTlow(const Mod&M,const Pt&y,const At&at){const Pr&P=M.P;Q_ T0=M.C.T0,X=at.X,q=P.q,l=log1pq(T0/X),d1=-at.Xq*expm1q(-q*l),d2=-pw(T0,-q)*expm1q(-q*log1pq(X/T0));Q_ r=(pw(T0,q-1)*d1-T0*at.fy*d2)/q;Pt e={1,0,M.C.wT>=0?T0:(Q_)0};Q_ J=pw(X,1-P.Q)*expm1q((1-P.Q)*l)/(1-P.Q);return r+at.Wd*(at.ky+kf(M,e))*pw(Wof(e),P.dl/2)*J;}
struct Val{Q_ S,Sx,S0,Si,Sn;};
static Val evalS(const Mod&M,const Pt&y,int mode){const Pr&P=M.P;const Cert&C=M.C;At t=at(M,y);Q_ ks=0,y1=y.u;for(const HT&h:C.H){Q_ f=(1-h.a*y.c)-h.a*y1;ks+=h.C*pw(f*f+h.a*h.a*y.a+h.t*t.W,-P.Q);}ks*=pw(t.W,(P.e-P.al)/2+P.Q);
  Q_ S=potR(M,y,t)+C.wT*(mode?potTq(M,y,t):potTlow(M,y,t))-C.g0*P.n0*expm1q(P.e/2*logq(t.W))*t.fy-C.g1*ks-C.kp1*t.Xq/(2*P.q)-C.kp2*t.Wd*pw(t.X,-P.Q);
  Q_ nu=C.g1>0?P.j0/2:-P.dl/2;Val v;v.S=S;v.Sx=S/t.Xq;v.S0=S*pw(t.W,nu);v.Si=S*pw(t.W,P.q);v.Sn=v.Sx*pw(t.W/(1+t.W),nu);return v;}
static double D(Q_ x){return (double)x;}
