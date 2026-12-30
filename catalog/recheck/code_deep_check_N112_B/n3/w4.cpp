// Curated by Paata Ivanisvili
// Second verifier for the n=3 certificates of the kinds joint, sect, empty (with or without axial certificates).  Written from notes_n3.md, no common code with v4.cpp:
// intervals are computed in rounding to nearest and widened, coordinates are (x,d,R,S) with d=x-y, the Cauchy ratio is explicit (Q/P at the centre of a pair of pieces),
// spectral matrices are formed by a substitution matrix.   usage: w4 certs.txt [v]      compile: g++ -O3 -march=native -std=c++17 -ffp-contract=off -o w4 w4.cpp
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <string>
#include <vector>
#include <fstream>
#include <sstream>
#include <algorithm>
#include <memory>
#include <ctime>
using namespace std;
struct V{double l,u;V(double a=0):l(a),u(a){} V(double a,double b):l(a),u(b){} double c()const{return .5*(l+u);}};
static inline double dn(double x){return x-(fabs(x)*0x1p-52+1e-150);} static inline double up(double x){return x+(fabs(x)*0x1p-52+1e-150);}
static inline V operator+(V a,V b){return V(dn(a.l+b.l),up(a.u+b.u));} static inline V operator-(V a,V b){return V(dn(a.l-b.u),up(a.u-b.l));} static inline V operator-(V a){return V(-a.u,-a.l);}
static inline V operator*(V a,V b){double p=a.l*b.l,q=a.l*b.u,r=a.u*b.l,s=a.u*b.u;double m1=p<q?p:q,m2=r<s?r:s,M1=p<q?q:p,M2=r<s?s:r;return V(dn(m1<m2?m1:m2),up(M1<M2?M2:M1));}
[[noreturn]] static void die(const char*s){fprintf(stderr,"%s\n",s);exit(3);}
static inline V rec(V a){if(a.l<=0&&a.u>=0)die("0 in a denominator");return V(dn(1/a.u),up(1/a.l));} static inline V operator/(V a,V b){return a*rec(b);}
static inline double mg(V a){return max(fabs(a.l),fabs(a.u));} static inline V sq(V a){double m=mg(a),n=(a.l<=0&&a.u>=0)?0:min(fabs(a.l),fabs(a.u));return V(n>0?dn(n*n):0,up(m*m));}
static inline V rt(V a){return V(a.l>0?dn(sqrt(a.l)):0,up(sqrt(max(a.u,0.0))));}
static V num(const string&s){size_t p=s.find('/');if(p!=string::npos)return num(s.substr(0,p))/num(s.substr(p+1));double v=strtod(s.c_str(),0);bool in=s.find_first_not_of("-0123456789")==string::npos||v==0;return in&&fabs(v)<1e15?V(v):V(dn(v),up(v));}
// first order jets in N variables
template<int N>struct J{V v;V g[N];J(double a=0):v(a){} J(V a):v(a){} static J var(V a,int k){J r(a);r.g[k]=V(1);return r;}};
#define FORN for(int i=0;i<N;i++)
template<int N>static inline J<N> operator+(const J<N>&a,const J<N>&b){J<N>r;r.v=a.v+b.v;FORN r.g[i]=a.g[i]+b.g[i];return r;}
template<int N>static inline J<N> operator-(const J<N>&a,const J<N>&b){J<N>r;r.v=a.v-b.v;FORN r.g[i]=a.g[i]-b.g[i];return r;}
template<int N>static inline J<N> operator*(const J<N>&a,const J<N>&b){J<N>r;r.v=a.v*b.v;FORN r.g[i]=a.g[i]*b.v+b.g[i]*a.v;return r;}
template<int N>static inline J<N> rec(const J<N>&a){J<N>r;r.v=rec(a.v);V m=-sq(r.v);FORN r.g[i]=m*a.g[i];return r;}
template<int N>static inline J<N> sq(const J<N>&a){J<N>r;r.v=sq(a.v);V t=V(2)*a.v;FORN r.g[i]=t*a.g[i];return r;}
template<class T>static inline T P(T x,int n){if(n==0)return T(1.0);if(n==1)return x;T h=P(x,n/2);h=sq(h);return n%2?h*x:h;}

struct Mon{int part,i,j,k;V c;};struct Axc{bool F;V r,al,be;vector<V>e,b;};
struct Cert{string id,kind;V k0,k1,u,v,a,b,m0,gb,e0,e1,th;bool inf;int dc,nx,ny,nm=0;vector<V>T0,T1,mu,nu,cv;V mX0,mX1,mZ0,mZ1,m3,m5,kk,nG,n1,n2,a1,a2;vector<Mon>G[2];vector<Axc>ax;
  int nf()const{return nx+ny+nm;} // functions 0..nx-1 of x, then ny of y, then nm products (x-1)^i(y-1/m0)^j, then Z, then G
  V t0(int p,int q)const{if(p>q)swap(p,q);int n=nf()+2;return T0[p*n-p*(p-1)/2+q-p];} V t1(int p,int q)const{if(p>q)swap(p,q);int n=nf()+1;return T1[p*n-p*(p-1)/2+q-p];}};
struct Par{V L,H,c0,c1,Vm,Vp,Am,Ap;V g1,g2;V D;};        // g1,g2: values of c and c^2 at a Bernstein point
static string msg;static bool no(const string&s){msg=s;return false;}

template<class T>static void fx(const Cert&C,const T&x,vector<T>&f,vector<T>&d){T r=rec(x),r2=sq(r),r3=r2*r,e=x-T(1.0);f={r2-T(1.0),e+T(V(.5))*(r2-T(1.0))};d={T(-2.0)*r3,T(1.0)-r3};if(C.nx>2){f.push_back(T(100.0)*P(e,3));d.push_back(T(300.0)*sq(e));}if(C.nx>3){f.push_back(T(1000.0)*sq(sq(e)));d.push_back(T(4000.0)*P(e,3));}}
template<class T>static void fy(const Cert&C,const T&y,vector<T>&f,vector<T>&d){T h=rec(y),m2(sq(C.m0));f={h-T(V(2)*C.m0)+m2*y};d={m2-sq(h)};if(C.ny>1){T e=y-T(rec(C.m0));f.push_back(T(100.0)*P(e,3));d.push_back(T(300.0)*sq(e));}}
template<class T>static void bern(const Cert&C,const Par&K,int w,const T&x,const T&y,T&G,T&Gx,T&Gy){V iD=rec(K.D);T l[3]={T(iD)*(T(C.b)-x),T(iD)*(x-y),T(iD)*(y-T(C.a))};vector<T>pw[3];for(int q=0;q<3;q++){pw[q].push_back(T(1.0));for(int n=1;n<9;n++)pw[q].push_back(pw[q].back()*l[q]);}
  T s[3],s1[3],s2[3],s3[3];bool ball=C.kind=="ball";for(auto&m:C.G[w]){if(m.c.u==0)continue;double f=1;for(int t=2;t<=m.i+m.j+m.k;t++)f*=t;for(int n:{m.i,m.j,m.k})for(int t=2;t<=n;t++)f/=t;T c(m.c*V(f));T A=pw[0][m.i],B=pw[1][m.j],E=pw[2][m.k];s[m.part]=s[m.part]+c*A*B*E;
    if(m.i)s1[m.part]=s1[m.part]+c*T(double(m.i))*pw[0][m.i-1]*B*E;if(m.j)s2[m.part]=s2[m.part]+c*T(double(m.j))*A*pw[1][m.j-1]*E;if(m.k)s3[m.part]=s3[m.part]+c*T(double(m.k))*A*B*pw[2][m.k-1];}
  T t(iD);if(!ball){G=s[0];Gx=t*(s2[0]-s1[0]);Gy=t*(s3[0]-s2[0]);return;}
  T ex=t*(x-T(1.0)),ey=t*(y-T(1.0));G=l[1]*s[0]+sq(ex)*s[1]+sq(ey)*s[2];Gx=l[1]*t*(s2[0]-s1[0])+t*s[0]+sq(ex)*t*(s2[1]-s1[1])+T(2.0)*t*ex*s[1]+sq(ey)*t*(s2[2]-s1[2]);Gy=l[1]*t*(s3[0]-s2[0])-t*s[0]+sq(ex)*t*(s3[1]-s2[1])+sq(ey)*t*(s3[2]-s2[2])+T(2.0)*t*ey*s[2];}
template<class T>struct Core{T P0,B,Cp,Cq;};
static const int PI_[4][3]={{1,1,100},{2,1,1000},{1,2,1000},{2,2,10000}};
template<class T>static Core<T> core(const Cert&C,const Par&K,const T&x,const T&y){vector<T>f,d,fy_,dy_,e;fx(C,x,f,d);fy(C,y,fy_,dy_);int nx=C.nx,Z=C.nf(),g=Z+1;e.assign(nx,T(0.0));for(auto&t:fy_){f.push_back(t);d.push_back(T(0.0));}for(auto&t:dy_)e.push_back(t); // d,e: partial derivatives in x and y
  for(int m=0;m<C.nm;m++){int i=PI_[m][0],j=PI_[m][1];T k(double(PI_[m][2])),u=x-T(1.0),v=y-T(rec(C.m0));f.push_back(k*P(u,i)*P(v,j));d.push_back(k*T(double(i))*P(u,i-1)*P(v,j));e.push_back(k*T(double(j))*P(u,i)*P(v,j-1));}
 T r=rec(x),r3=P(r,3),r5=r3*sq(r),h=rec(y),one(1.0),two(2.0);
  f.push_back(T(K.g1)*y-one);d.push_back(T(0.0));e.push_back(T(K.g1));f.push_back(r5-T(C.gb));Core<T>R;T s(0.0);
  for(int p=0;p<=g;p++)for(int q=p;q<=g;q++){T v=(p==Z&&q==Z)?T(K.g2)*sq(y)-T(V(2)*K.g1)*y+one:(p==q?sq(f[p]):two*f[p]*f[q]);s=s+T(C.t0(p,q))*v;}
  R.B=R.Cp=R.Cq=T(0.0);auto hx=[&](int p){return p<nx||(p>=nx+C.ny&&p<Z);};auto hy=[&](int p){return p>=nx;};
  for(int p=0;p<=Z;p++)for(int q=p;q<=Z;q++){T w=T(p==q?C.t1(p,q):V(2)*C.t1(p,q));if(hx(p)&&hx(q))R.Cp=R.Cp+w*d[p]*d[q];if(hy(p)&&hy(q))R.Cq=R.Cq+w*((p==Z&&q==Z)?T(K.g2):e[p]*e[q]);if(hx(p)&&hy(q))R.B=R.B+w*d[p]*e[q];if(hy(p)&&hx(q))R.B=R.B+w*e[p]*d[q];}
  V dc=K.g1-K.c0;s=s+T(C.mX0+C.mX1*dc)*f[0]+T(C.mZ0)*f[Z]+T(C.mZ1)*(T(K.g2-K.c0*K.g1)*y-T(dc))+T(C.m3)*(r3-one)+T(C.m5)*(r5-one)+T(C.kk);for(int p=1;p<Z;p++)s=s+T(C.mu[p-1])*f[p];
  if(C.kind!="joint"){T X2=sq(f[0]);s=s+T(C.n1)*(one-y-T(C.e0)*X2);if(!C.inf)s=s+T(C.n2)*(T(C.e1)*X2-(one-y));if(C.kind=="ball")s=s+T(C.th)*(C.inf?one-y:X2);}
  s=s+T(C.a1)*sq(x)+T(C.a2)*sq(h);R.Cp=R.Cp-T(V(.5)*C.a1);R.Cq=R.Cq-T(V(.5)*C.a2)*sq(sq(h));T G,Gx,Gy;bern(C,K,0,x,y,G,Gx,Gy);s=s+two*x*G;R.Cp=R.Cp-Gx;R.B=R.B-Gy;bern(C,K,1,x,y,G,Gx,Gy);s=s+two*y*G;R.B=R.B+Gx;R.Cq=R.Cq+Gy+two*h*G;R.P0=s;return R;}
// phi=sum c_ij (6(F-1))^i(6(R-1))^j with derivatives, families 0..3 = phi1,phi2,psi1,psi2
template<class T>static void fam(const Cert&C,int m,const T&F,const T&R,T&v,T&v1,T&v2){T f=T(6.0)*(F-T(1.0)),r=T(6.0)*(R-T(1.0));int nb=(C.dc+1)*(C.dc+2)/2,n=m*nb;v=v1=v2=T(0.0);for(int i=0;i<=C.dc;i++)for(int j=0;j<=C.dc-i;j++,n++){T c(C.cv[n]);v=v+c*P(f,i)*P(r,j);if(i)v1=v1+T(V(6.0*i))*c*P(f,i-1)*P(r,j);if(j)v2=v2+T(V(6.0*j))*c*P(f,i)*P(r,j-1);}}
template<class T>static T self(const Cert&C,int m,const T&F,const T&R){T w=sq(R)-sq(F),v,v1,v2,u,u1,u2;fam(C,m,F,R,v,v1,v2);fam(C,m+1,F,R,u,u1,u2);return (T(2.0)*sq(F)-w)*v-F*w*v1+T(4.0)*F*w*u-sq(w)*u1;}
template<class T>static T swp(const Cert&C,int m,const T&F,const T&R){T v,v1,v2;fam(C,m,F,R,v,v1,v2);return T(2.0)*v+(sq(R)-sq(F))*v2*rec(R);} // integrand against dS of the other body
template<class T>static T NX(const Cert&C,const T&x,const T&R){T ix=rec(x),q=R*P(ix,3);return self(C,0,x,R)-q*swp(C,2,rec(R),ix)-T(C.a2)*q;}
template<class T>static T NY(const Cert&C,const T&y,const T&S){T iS=rec(S),q=P(y,3)*iS;return self(C,2,rec(y),iS)-q*swp(C,0,S,y)-T(C.a1)*q;}

static bool pdm(vector<vector<V>>M){int n=M.size();for(int k=0;k<n;k++){if(!(M[k][k].l>0))return false;for(int i=k+1;i<n;i++){V t=M[i][k]/M[k][k];for(int j=k+1;j<n;j++)M[i][j]=M[i][j]-t*M[k][j];}}return true;}
// ---- pointwise part ----
struct Pc{double lo,hi;V R,W;double m,h;V f,fx,fR,q,qx,qR;double qm;unique_ptr<Pc>c1,c2;};   // piece: f=N, q=squared gradient length; f,q... : values at the centre and derivative ranges on the piece
struct Cell{double x0,x1,d0,d1,xm,dm,hx,hd;V X,Dd,Y,ym;Core<J<2>>C;Core<V>c;};
static long nc,npc,npr;
static void piece(const Cert&C,const Cell&Q,bool isR,double lo,double hi,Pc&p){npc++;p.lo=lo;p.hi=hi;p.m=.5*(lo+hi);p.h=up(max(hi-p.m,p.m-lo));V r(lo,hi),m(p.m);J<2>s=J<2>::var(r,1);
  if(isR){J<2>x=J<2>::var(Q.X,0);J<2>n=NX(C,x,s);p.f=NX(C,V(Q.xm),m);p.fx=n.g[0];p.fR=n.g[1];p.q=sq(m)-sq(V(Q.xm));p.qx=V(-2)*Q.X;p.qR=V(2)*r;V w=sq(r)-sq(Q.X);p.W=w;p.R=V(max(w.l,0.0),max(w.u,0.0));}
  else{J<2>y=J<2>::var(Q.Y,0);J<2>n=NY(C,y,s);p.f=NY(C,Q.ym,m);p.fx=n.g[0];p.fR=n.g[1];J<2>q=sq(sq(y)*rec(s))-sq(y);p.q=sq(sq(Q.ym)/m)-sq(Q.ym);p.qx=q.g[0];p.qR=q.g[1];V w=sq(Q.Y)*(sq(Q.Y/r)-V(1));p.W=w;p.R=V(max(w.l,0.0),max(w.u,0.0));}
  p.qm=sqrt(.5*(p.R.l+p.R.u));}  // typical size of the gradient on the piece, used for the Cauchy ratio
static void kids(const Cert&C,const Cell&Q,bool isR,Pc&p){if(p.c1)return;p.c1.reset(new Pc);p.c2.reset(new Pc);double t=p.m;if(isR&&p.lo<=Q.x0)t=Q.x1<p.hi&&Q.x1>p.lo?max(Q.x1,p.lo+.25*(p.hi-p.lo)):p.lo+.25*(p.hi-p.lo);if(!isR&&p.hi>=Q.Y.u)t=Q.Y.l>p.lo&&Q.Y.l<p.hi?min(Q.Y.l,p.hi-.25*(p.hi-p.lo)):p.hi-.25*(p.hi-p.lo);piece(C,Q,isR,p.lo,t,*p.c1);piece(C,Q,isR,t,p.hi,*p.c2);}
static double wst;static char dbg[200]="";static bool prog=getenv("PROG")!=nullptr;
// 1: proved on the cell, 0: split in x, -1: split in d
static int trycell(const Cert&C,const Par&K,Cell&Q){Pc r0,s0;piece(C,Q,true,Q.x0,C.b.u,r0);piece(C,Q,false,C.a.l,Q.Y.u,s0);vector<pair<Pc*,Pc*>>st={{&r0,&s0}};int cnt=0;V yd2=sq(Q.Y*Q.Dd);
  J<2>x=J<2>::var(Q.X,0),d=J<2>::var(Q.Dd,1);J<2>yd=(x-d)*d;V ydc=Q.ym*V(Q.dm);
  while(!st.empty()){auto[p,s]=st.back();st.pop_back();npr++;if(Q.Dd.l>0&&(p->R*s->R).u<yd2.l)continue;if(p->hi<Q.x0||s->lo>Q.Y.u)continue; // empty pair
    double Bc=Q.c.B.c(),th=Bc<0?-Bc:0,et=(s->qm+1e-5)/(p->qm+1e-5);V Bt=Q.C.B.v+V(th);double be=up(mg(Bt));V W1=V(et)*V(be)*V(.5),W2=V(be)/(V(2)*V(et));
    V cp=Q.C.Cp.v+W1,cq=Q.C.Cq.v+W2;V val=Q.c.P0-V(th)*ydc+p->f+(Q.c.Cp+W1)*p->q+s->f+(Q.c.Cq+W2)*s->q;V gy=s->fx+cq*s->qx;
    double ex=up(mg(Q.C.P0.g[0]-V(th)*yd.g[0]+p->fx+cp*p->qx+Q.C.Cp.g[0]*p->W+Q.C.Cq.g[0]*s->W+gy)*Q.hx),ed=up(mg(Q.C.P0.g[1]-V(th)*yd.g[1]+Q.C.Cp.g[1]*p->W+Q.C.Cq.g[1]*s->W-gy)*Q.hd);
    double eR=up(mg(p->fR+cp*p->qR)*p->h),eS=up(mg(s->fR+cq*s->qR)*s->h);double tot=(V(val.u)+V(ex)+V(ed)+V(eR)+V(eS)).u;if(tot<0){wst=max(wst,tot);continue;}
    if(++cnt>4000){snprintf(dbg,200,"cnt x %.5f d %.5f R %.5f S %.5f val %.3g ex %.2g ed %.2g eR %.2g eS %.2g",Q.xm,Q.dm,p->m,s->m,val.u,ex,ed,eR,eS);return ex>=ed?0:-1;}
    // width of the derivatives in x,d caused by long pieces is charged to the pieces
    double gR=eR+(p->fx.u-p->fx.l+(p->R.u-p->R.l)*mg(Q.C.Cp.g[0]))*.5*Q.hx,gS=eS+(s->fx.u-s->fx.l)*.5*(Q.hx+Q.hd);
    if(max(gR,gS)>=max(ex,ed)*.7&&max(p->h,s->h)>1e-7){if(gR>=gS){kids(C,Q,true,*p);st.push_back({p->c1.get(),s});st.push_back({p->c2.get(),s});}else{kids(C,Q,false,*s);st.push_back({p,s->c1.get()});st.push_back({p,s->c2.get()});}continue;}
    snprintf(dbg,200,"x %.6f d %.6f R %.5f S %.5f val %.3g ex %.2g ed %.2g eR %.2g eS %.2g",Q.xm,Q.dm,p->m,s->m,val.u,ex,ed,eR,eS);return ex>=ed?0:-1;}
  return 1;}
static bool rec4(const Cert&C,const Par&K,double x0,double x1,double d0,double d1,int dep){if(d0>up(x1-C.a.l))return true;nc++;if(prog&&(nc<40||nc%200==0))fprintf(stderr,"%.2f s %ld %ld %ld dep %d x %.5f %.5f d %.5f %.5f | %s\n",clock()/1e6,nc,npc,npr,dep,x0,x1,d0,d1,dbg);if(dep>60||nc>4000000)return no(string("pointwise ")+dbg);Cell Q;Q.x0=x0;Q.x1=x1;Q.d0=d0;Q.d1=d1;Q.xm=.5*(x0+x1);Q.dm=.5*(d0+d1);Q.hx=up(max(x1-Q.xm,Q.xm-x0));Q.hd=up(max(d1-Q.dm,Q.dm-d0));
  Q.X=V(x0,x1);Q.Dd=V(d0,d1);Q.Y=Q.X-Q.Dd;Q.Y.l=max(Q.Y.l,C.a.l*.98);Q.ym=V(Q.xm)-V(Q.dm);if(Q.ym.l<C.a.l*.98){double t=.5*(d0+d1);return rec4(C,K,x0,x1,d0,t,dep+1)&&rec4(C,K,x0,x1,t,d1,dep+1);}
  J<2>x=J<2>::var(Q.X,0),d=J<2>::var(Q.Dd,1);J<2>y=x-d;y.v=Q.Y;Q.C=core(C,K,x,y);Q.c=core(C,K,V(Q.xm),Q.ym);int r=trycell(C,K,Q);if(r==1)return true;
  if(r==0)return rec4(C,K,x0,Q.xm,d0,d1,dep+1)&&rec4(C,K,Q.xm,x1,d0,d1,dep+1);return rec4(C,K,x0,x1,d0,Q.dm,dep+1)&&rec4(C,K,x0,x1,Q.dm,d1,dep+1);}
static bool meas(const Cert&C,double x0,double x1,double R0,double R1,int dep){if(R1<x0)return true;if(dep>40)return false;V X(x0,x1),Rr(R0,R1);double xm=.5*(x0+x1),Rm=.5*(R0+R1),hx=up(max(x1-xm,xm-x0)),hR=up(max(R1-Rm,Rm-R0));
  auto cc=[&](auto x,auto R,auto&cP,auto&cD){typedef decltype(x) T;T v,v1,v2,u,u1,u2,ix=rec(x),iR=rec(R);fam(C,0,x,R,v,v1,v2);fam(C,1,x,R,u,u1,u2);cP=v1+u;cD=x*iR*v2+T(3.0)*u+(sq(R)-sq(x))*iR*u2;fam(C,2,iR,ix,v,v1,v2);fam(C,3,iR,ix,u,u1,u2);cP=cP+sq(sq(ix)*iR)*(iR*x*v2+T(3.0)*u+(sq(ix)-sq(iR))*x*u2);cD=cD+sq(ix*sq(iR))*(v1+u);};
  J<2>p,q;cc(J<2>::var(X,0),J<2>::var(Rr,1),p,q);V pc,qc;cc(V(xm),V(Rm),pc,qc);auto low=[&](V c,const J<2>&w){return max(w.v.l,(c-V(mg(w.g[0]))*V(hx)-V(mg(w.g[1]))*V(hR)).l);};if(low(pc,p)>=0&&low(qc,q)>=0)return true;
  if(hx>=hR)return meas(C,x0,xm,R0,R1,dep+1)&&meas(C,xm,x1,R0,R1,dep+1);return meas(C,x0,x1,R0,Rm,dep+1)&&meas(C,x0,x1,Rm,R1,dep+1);}

// Lemma R of notes_n3.md.  F: min rho in [L,r] is impossible;  T: max h in [r,H] is impossible.
static bool lemmaR(const Axc&A,double L,double H,V v,double c0,double c1){V r=A.r,one(1);if(!(r.l>L&&r.u<H))return false;int m=A.e.size();const int M=300;V tot(0);
  // sum b_i Z_i with Z_i a lower sum of int_0^e g(w)dw, g increasing; w=e*j/M, sin^2=e^2-w^2, t^2=1-sin^2
  V rad=A.F?rt(sq(V(H))-sq(r)):V(0);for(int i=0;i<m;i++){V e=A.e[i];if(A.b[i].l<0||e.l<=0||e.u>=1)return false;if(A.F&&(sq(V(H))*(one-sq(e))).l<sq(r).u)return false;double lo=0;
    for(int j=0;j<M;j++){V sn2=sq(e)*(one-sq(V(j)/V(M)));V t=rt(one-sn2);V g=A.F?V(c0)/(r*t+rad*rt(sn2))-one:one-V(c1)/(r*t);lo=dn(lo+g.l);}tot=tot-A.b[i]*V(lo)*e/V(M);}
  // the integral over t: cells of width 1/N, cut at the e_i; maximum over rho by a Taylor bound of order two on 12 intervals
  vector<double>g;for(int i=0;i<=3000;i++)g.push_back(i/3000.0);for(auto&e:A.e){g.push_back(e.l);g.push_back(e.u);}sort(g.begin(),g.end());V hull=A.F?V(0):rt(rec(sq(V(L)))-rec(sq(r)));V v2=sq(v);
  for(size_t i=0;i+1<g.size();i++){double p=g[i],q=g[i+1];if(p==q)continue;V t(p,q),K2=A.al,K5=A.be*(V(3)*sq(t)-one)*V(.5)-one;for(int j=0;j<m;j++){V w=q<=A.e[j].l?A.b[j]:(p<A.e[j].u?V(0,A.b[j].u):V(0));K2=A.F?K2+w:K2-w;}
    double lo=L,hi=H;if(A.F){if(p>0)hi=min(H,(r/V(p)).u);}else if((V(p)*r).l>=L){V x=V(p)/r+hull*rt(one-sq(V(p)));lo=max(L,rec(x).l);}if(hi<lo)continue;
    double best=-1e300;for(int j=0;j<12;j++){double a=lo+(hi-lo)*j/12,b=j==11?hi:lo+(hi-lo)*(j+1)/12;double c=.5*(a+b),h=up(max(b-c,c-a));V x(c),X(a,b);V x2=sq(x),X2=sq(X);V f=v2*x2*x+K5*x2*x2*x+K2*(x2-one),f1=V(3)*v2*x2+V(5)*K5*x2*x2+V(2)*K2*x,f2=V(6)*v2*X+V(20)*K5*X2*X+V(2)*K2;best=max(best,(f+V(mg(f1))*V(h)+V(max(f2.u,0.0))*V(.5)*sq(V(h))).u);}
    tot=tot+V(best)*(V(q)-V(p));}
  return tot.u<0;}

static V I0(V k){return V(1)-k+sq(k)/V(3);} static V lK(V k){return rt(I0(k)/(V(5)*(V(1)/V(3)-k*V(.5)+sq(k)/V(5))));} static V HK(V k){V b=(V(3)*I0(k)-V(1))*V(.5);return rt(V(2)*(V(1)+V(2)*b)/(V(1)+V(2)*b+V(3)*sq(b)+V(4)*sq(b)*b));}
static V g1(V t){return t+rec(V(1)+t);} static V j1(V t){return (t+V(.5))/sq(V(1)+t);}
static bool run(const Cert&C,bool verb){Par K;V kl=C.k0,kr=C.k1;double c0=1,c1=1,Lx=0,Hx=9;V L,H;
  for(size_t na=0;;na++){for(int it=0;it<5;it++){if(kl.l>=kr.u)return true;if(HK(kr).u<=1)return true;L=V(max((C.u*lK(kl)).l,Lx));H=V(min((C.v*HK(kr)).u,Hx));if(L.l>=1||H.u<=1)return true;V p=sq(C.u)-V(1),q=sq(C.v)-V(1),dp=g1(H)-p*j1(H),dq=g1(L)-q*j1(L);if(!(dp.l>0&&dq.l>0))return no("denominator of V");
    K.Vm=V(max(0.0,(p/dp).l));K.Vp=V((q/dq).u);K.Am=V((V(1)+j1(H)*K.Vm).l);K.Ap=V((V(1)+j1(L)*K.Vp).u);V C0=V(2)/(V(3)*I0(kl)),C1=V(2)/(V(3)*I0(kr));c0=max(1.0,(C0*K.Am).l);c1=(C1*K.Ap).u;
    if(C.kind=="sect"){V t=V(1)-C.e0*K.Vm;if(t.l>.5)c0=max(c0,rec(t).l);if(!C.inf){t=V(1)-C.e1*K.Vp;if(t.l>.5)c1=min(c1,rec(t).u);}}if(c1<c0)return true;if(it==4)break;
    // I_0(k)=2A/(3c): k below the root of I_0(k)=2A_+/(3c_0) or above the root of I_0(k)=2A_-/(3c_1) is impossible
    auto root=[](double v){return 1.5*(1-sqrt(max(0.0,1-4*(1-v)/3)));};double a=root(2*K.Ap.c()/(3*c0))-2e-7,b=root(2*K.Am.c()/(3*c1))+2e-7;if(a>kl.l&&I0(V(a)).l>(V(2)*K.Ap/(V(3)*V(c0))).u)kl=V(a);if(b<kr.u&&I0(V(b)).u<(V(2)*K.Am/(V(3)*V(c1))).l)kr=V(b);}
    if(na>=C.ax.size())break;const Axc&A=C.ax[na];if(!lemmaR(A,L.l,H.u,C.v,c0,c1))return no("axial certificate "+to_string(na+1));if(A.F)Lx=max(Lx,A.r.l);else Hx=min(Hx,A.r.u);}
  if(C.kind=="empty")return no("not empty");if(C.kind=="ball")return no("kind ball is not treated by this program");K.c0=V(c0);K.c1=V(c1);K.D=C.b-C.a;
  // radii: K has rho>=1/b, h<=1/a
  if(!((C.b*L).l>=1)){V r=rec(C.b);V F=V(1)-V(8)/V(3)*r+V(2)*sq(r)-sq(sq(r))/V(3);if(!(r.u<1&&F.l>=K.Vp.u))return no("b");L=V(r.l);}
  if(!((C.a*H).u<=1)){V t=K.c1*C.a;if(!(t.u<1&&t.l>.5))return no("a");/* ln t by the series of artanh */V w=(t-V(1))/(t+V(1)),w2=sq(w),s(0),pw=w;for(int n=0;n<9;n++){s=s+pw/V(2.0*n+1);pw=pw*w2;}V ln=V(2)*(s+V(-mg(pw),mg(pw)));V F=V(1)-sq(t)+V(2)*t*ln;V V2=V(5)*sq(V(.75)*H*K.Vp);if(!(F.l>=((V(9)*K.Vp+V(7)*V2)/V(64)).u))return no("a (h bound)");H=V(rec(C.a).u);}
  int nx=C.nx,ny=C.ny,Z=C.nf(),g=Z+1,m=Z+1;if(nx<2||nx>4||ny<1||ny>2||C.nm<0||C.nm>4)return no("function list");for(auto*q:{&C.G[0],&C.G[1]})for(auto&t:*q)if(t.c.l<0&&t.c.u!=0)return no("sign of G");if(C.n1.l<0&&C.n1.u!=0)return no("n1");if(C.n2.l<0&&C.n2.u!=0)return no("n2");for(auto&t:C.nu)if(t.l<0&&t.u!=0)return no("nu");
  if((int)C.T0.size()!=(g+1)*(g+2)/2||(int)C.T1.size()!=(Z+1)*(Z+2)/2||(int)C.cv.size()!=2*(C.dc+1)*(C.dc+2))return no("sizes");
  // spectral part: E maps the reduced coordinates (X..,T..,G) to all functions, Z=xi X.  M=E^T(w T0+l T1)E; entries are affine in (xi,xi^2)
  auto M_=[&](V xi,V xi2,V w,V l){vector<vector<V>>M(m,vector<V>(m,V(0)));auto T=[&](int p,int q){V t=w*C.t0(p,q);return (p<=Z&&q<=Z)?t+l*C.t1(p,q):t;};auto id=[&](int i){return i<Z?i:g;};for(int i=0;i<m;i++)for(int j=0;j<m;j++){V t=T(id(i),id(j));if(i==0&&j==0)t=t+V(2)*xi*T(0,Z)+xi2*T(Z,Z);else if(i==0)t=t+xi*T(Z,id(j));else if(j==0)t=t+xi*T(Z,id(i));M[i][j]=t;}return M;};
  V r(1);for(int j=2;j<=500;j+=2){r=-(r*V(j-1.0)/V(j));auto M=M_(r,sq(r),V(1),V(j*(j+1.0)));if(j==2){M.pop_back();for(auto&q:M)q.pop_back();}if(!pdm(M))return no("spectral matrix "+to_string(j));}
  {double xb=mg(r);V x2=sq(V(xb));V gg=C.t0(g,g);if(!(gg.l>0))return no("T0_GG");V tau=rec(V(502.0*503.0));for(int e=0;e<2;e++)for(int q=0;q<3;q++){V xi=q==0?V(-xb):q==1?V(0):V(xb),xx=q==1?-x2:x2;auto M=M_(xi,xx,e?tau:V(0),V(1));vector<vector<V>>B(m-1,vector<V>(m-1));
     for(int i=0;i<m-1;i++)for(int j=0;j<m-1;j++){V a=C.t0(i,g),b=C.t0(j,g),t=a*b,zg=C.t0(Z,g);if(i==0&&j==0)t=sq(a)+V(2)*xi*a*zg+xx*sq(zg);else if(i==0)t=(a+xi*zg)*b;else if(j==0)t=a*(b+xi*zg);B[i][j]=M[i][j]-(e?tau:V(0))*t/gg;}if(!pdm(B))return no("spectral tail");}}
  if(prog)fprintf(stderr,"spectral done %.2f s\n",clock()/1e6);
  // degree zero
  {V lo=rec(K.c1),hi=rec(K.c0),im=rec(C.m0);double dz=max(mg(lo-im),mg(hi-im));V Y=K.Vp*V(.25)*sq(hi)+sq(V(dz));vector<V>a_,b_;V A=C.a,B=C.b;if(nx>2&&!(A.l>.7584))return no("x range");
   for(int p=1;p<Z;p++){V l(0),h(0);if(p==1){V t=rec(B);h=(t+V(2))/(V(2)*t*sq(V(1)+t))*K.Vp;}else if(p==2&&nx>2){auto f=[&](V x){return V(100)*(x-V(1))*sq(sq(x))/sq(V(1)+x)*K.Vp;};l=f(A);h=f(B);}else if(p==3&&nx>3){auto f=[&](V x){return V(1000)*sq((x-V(1))*sq(x)/(V(1)+x))*K.Vp;};h=V(max(f(A).u,f(B).u));}else if(p==nx)h=sq(C.m0)/A*Y;else if(p>=nx+ny){const int*q=PI_[p-nx-ny];double mx=max(mg(A-V(1)),mg(B-V(1))),my=max(mg(A-im),mg(B-im));h=V(double(q[2]))*P(V(mx),q[0]-1)*P(V(my),q[1]-1)*rt(K.Vp*Y)*sq(B)/(V(1)+B);l=-h;}else{l=V(100)*(A-im)*Y;h=V(100)*(B-im)*Y;}a_.push_back(V(min(l.l,0.0)));b_.push_back(V(max(h.u,0.0)));}
   for(V A1:{K.Am,K.Ap})for(V s2:{sq(C.u),sq(C.v)}){V G5=s2*A1;vector<vector<V>>M(Z,vector<V>(Z));M[0][0]=C.m3*(A1-V(1))+C.m5*(G5-V(1))+C.kk;for(int p=1;p<Z;p++){V n=C.nu[p-1],l=a_[p-1],h=b_[p-1];M[0][0]=M[0][0]+n*l*h;M[0][p]=M[p][0]=V(.5)*(C.mu[p-1]-n*(l+h))+C.t0(p,g)*(G5-C.gb);for(int q=1;q<Z;q++)M[p][q]=C.t0(p,q);M[p][p]=M[p][p]+n;}if(!pdm(M))return no("degree zero");}}
  if(!meas(C,C.a.l,C.b.u,C.a.l,C.b.u,0))return no("curvature measures");
  if(prog)fprintf(stderr,"measures done %.2f s\n",clock()/1e6);
  nc=npc=npr=0;wst=-1e300;int np=c1>c0?3:1;for(int i=0;i<np;i++){K.g1=i==0?K.c0:i==1?V(.5)*(K.c0+K.c1):K.c1;K.g2=i==0?sq(K.c0):i==1?K.c0*K.c1:sq(K.c1);const int N=12;double A=C.a.l,B=C.b.u;for(int p=0;p<N;p++){double x0=A+(B-A)*p/N,x1=p==N-1?B:A+(B-A)*(p+1)/N;for(int q=0;q<6;q++){double w=x1-A,d0=q?w*ldexp(1.0,q-6):0,d1=w*ldexp(1.0,q-5);if(q==5)d1=up(w);if(!rec4(C,K,x0,x1,d0,d1,0)){msg+=" c-point "+to_string(i);return false;}}}}
  if(verb)printf("   cells %ld pieces %ld pairs %ld worst %.2e\n",nc,npc,npr,wst);return true;}

int main(int ac,char**av){ifstream in(av[1]);string l;vector<string>L;while(getline(in,l))if(!l.empty()&&l[0]!='#')L.push_back(l);int n=0,ok=0;size_t p=0;
  while(p<L.size()){istringstream a(L[p++]);string w;a>>w;if(w!="CERT")die("format");Cert C;string q;a>>C.id>>C.kind;a>>q;C.k0=num(q);a>>q;C.k1=num(q);a>>q;C.u=num(q);a>>q;C.v=num(q);C.inf=true;
    if(C.kind!="empty"){auto vec=[&](){istringstream b(L[p++]);vector<string>r;string t;while(b>>t)r.push_back(t);return r;};auto nv=[&](){vector<V>r;for(auto&t:vec())r.push_back(num(t));return r;};auto h=vec();C.a=num(h[0]);C.b=num(h[1]);C.m0=num(h[2]);C.gb=num(h[4]);C.dc=stoi(h[5]);C.e0=num(h[8]);C.inf=h[9]=="none";if(!C.inf)C.e1=num(h[9]);C.th=num(h[10]);auto s=vec();C.nx=stoi(s[0]);C.ny=stoi(s[1]);C.nm=s.size()>2?stoi(s[2]):0;C.T0=nv();C.T1=nv();C.mu=nv();C.nu=nv();auto z=nv();
      V*t[12]={&C.mX0,&C.mX1,&C.mZ0,&C.mZ1,&C.m3,&C.m5,&C.kk,&C.nG,&C.n1,&C.n2,&C.a1,&C.a2};for(int i=0;i<12;i++)*t[i]=z[i];for(int g=0;g<2;g++){auto r=vec();int m=stoi(r[0]);for(int i=0;i<m;i++)C.G[g].push_back({stoi(r[1+5*i]),stoi(r[2+5*i]),stoi(r[3+5*i]),stoi(r[4+5*i]),num(r[5+5*i])});}auto c=nv();C.cv.assign(c.begin()+1,c.end());
      if(p<L.size()&&L[p].compare(0,3,"AX ")==0){int na=stoi(L[p++].substr(3));for(int i=0;i<na;i++){auto r=vec();Axc A;A.F=r[0]=="F";A.r=num(r[1]);A.al=num(r[2]);A.be=num(r[3]);int m=stoi(r[4]);for(int j=0;j<m;j++){A.e.push_back(num(r[5+2*j]));A.b.push_back(num(r[6+2*j]));}C.ax.push_back(A);}}}
    msg="";n++;bool r=run(C,ac>2);ok+=r;printf("cert %s %s %s %s\n",C.id.c_str(),C.kind.c_str(),r?"ok":"FAILED",msg.c_str());fflush(stdout);}
  printf("verified %d of %d\n",ok,n);return ok==n?0:1;}
