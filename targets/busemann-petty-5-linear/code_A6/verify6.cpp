// Curated by Paata Ivanisvili
// Rigorous verification of the conditions (S), (P), (P'') of constructor_A3.md with the extra terms of constructor_A6.md, one certificate per input block (interval arithmetic, directed rounding).
// This is code_A4/verify4.cpp with the additional numbers m3 m5 k0 (Phi is replaced by Phi - m3 rho^n - m5 rho^(n+2) + k0) and terms (i,t,q): Phi + q (1-r^(n-1)) (rho^(a_i)-r^(a_i)), M_l - q P_l(t) (e e_i^T + e_i e^T)/2.
// input block: n k near nom nt nF / c1 c2 r R / a_i / T0 / T1 / sigma / tau / eta Z mu1(1) mu2(1) mu1' mu2' / (alpha_j kappa_j omega_j) / (t_j k_j) / (a k weight): F = weight rho^a D^k / m3 m5 k0 / nT / (i t q)
// compile: g++ -O2 -frounding-math -ffp-contract=off -o verify6 verify6.cpp ; usage: ./verify6 < certs_n13.txt > verify_n13.txt
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;
// interval [-m,h]; the rounding mode is upward during the whole program
struct I{ double m,h; I():m(0),h(0){} I(double x):m(-x),h(x){} I(double lo,double hi):m(-lo),h(hi){} double lo()const{return -m;} double hi()const{return h;} };
static inline I operator+(const I&a,const I&b){ I r; r.m=a.m+b.m; r.h=a.h+b.h; return r; }
static inline I operator-(const I&a){ I r; r.m=a.h; r.h=a.m; return r; }
static inline I operator-(const I&a,const I&b){ I r; r.m=a.m+b.h; r.h=a.h+b.m; return r; }
static inline I operator*(const I&a,const I&b){ double al=-a.m,bl=-b.m; I r;
  r.h=max(max(a.h*b.h,al*bl),max(a.h*bl,al*b.h));
  r.m=max(max((-a.h)*b.h,a.m*bl),max((-a.h)*bl,a.m*b.h)); return r; }
static inline I inv(const I&a){ if(!(a.lo()>0||a.hi()<0)){ return I(-INFINITY,INFINITY);} I r; r.h=1.0/a.lo(); r.m=(-1.0)/a.hi(); return r; }
static inline I operator/(const I&a,const I&b){ return a*inv(b); }
static inline I sqrtI(const I&a){ double l=max(a.lo(),0.0),u=max(a.hi(),0.0); I r; r.h=sqrt(u); double s=sqrt(l); /*rounded up*/ s=nextafter(nextafter(s,-1.0),-1.0); if(s<0)s=0; r.m=-s; return r; }
static inline I hull0(const I&a){ I r=a; if(r.lo()<0) r.m=0; if(r.h<0) r.h=0; return r; } // [a]_+
// first order jets in 3 variables
struct J{ I v,d[3]; J(){} J(double x):v(x){} J(const I&x):v(x){} };
static inline J operator+(const J&a,const J&b){ J r; r.v=a.v+b.v; for(int i=0;i<3;i++) r.d[i]=a.d[i]+b.d[i]; return r; }
static inline J operator-(const J&a,const J&b){ J r; r.v=a.v-b.v; for(int i=0;i<3;i++) r.d[i]=a.d[i]-b.d[i]; return r; }
static inline J operator*(const J&a,const J&b){ J r; r.v=a.v*b.v; for(int i=0;i<3;i++) r.d[i]=a.d[i]*b.v+a.v*b.d[i]; return r; }
static inline J inv(const J&a){ J r; r.v=inv(a.v); I q=-(r.v*r.v); for(int i=0;i<3;i++) r.d[i]=q*a.d[i]; return r; }
static inline J operator/(const J&a,const J&b){ return a*inv(b); }
// second order jets in 2 variables
struct H2{ I v,d[2],e[3]; H2(){} H2(double x):v(x){} H2(const I&x):v(x){} };
static inline H2 operator+(const H2&a,const H2&b){ H2 r; r.v=a.v+b.v; for(int i=0;i<2;i++) r.d[i]=a.d[i]+b.d[i]; for(int i=0;i<3;i++) r.e[i]=a.e[i]+b.e[i]; return r; }
static inline H2 operator-(const H2&a,const H2&b){ H2 r; r.v=a.v-b.v; for(int i=0;i<2;i++) r.d[i]=a.d[i]-b.d[i]; for(int i=0;i<3;i++) r.e[i]=a.e[i]-b.e[i]; return r; }
static inline H2 operator*(const H2&a,const H2&b){ H2 r; r.v=a.v*b.v; for(int i=0;i<2;i++) r.d[i]=a.d[i]*b.v+a.v*b.d[i];
  r.e[0]=a.e[0]*b.v+I(2.0)*a.d[0]*b.d[0]+a.v*b.e[0]; r.e[1]=a.e[1]*b.v+a.d[0]*b.d[1]+a.d[1]*b.d[0]+a.v*b.e[1]; r.e[2]=a.e[2]*b.v+I(2.0)*a.d[1]*b.d[1]+a.v*b.e[2]; return r; }
static inline H2 inv(const H2&a){ H2 r; I q=inv(a.v),q2=q*q,q3=q2*q; r.v=q; for(int i=0;i<2;i++) r.d[i]=-(q2*a.d[i]);
  r.e[0]=I(2.0)*q3*a.d[0]*a.d[0]-q2*a.e[0]; r.e[1]=I(2.0)*q3*a.d[0]*a.d[1]-q2*a.e[1]; r.e[2]=I(2.0)*q3*a.d[1]*a.d[1]-q2*a.e[2]; return r; }
static inline H2 operator/(const H2&a,const H2&b){ return a*inv(b); }
template<class T> T ipow(const T&x,int a){ if(a<0) return inv(ipow(x,-a)); T r(1.0),b=x; bool first=true; while(a){ if(a&1){ if(first){r=b;first=false;} else r=r*b; } a>>=1; if(a) b=b*b; } return r; }
struct Cert{ int n,k,near,nom,nt,nF; double c1,c2,r,R; vector<int> a; vector<double> T0,T1,s2,s3; double eta,Z,m1,m2,m1b,m2b,m3,m5,k0; vector<double> oa,ok,ow,t,ka; vector<int> fa,fk; vector<double> fw; vector<int> ti; vector<double> tc,tq; };
static Cert C;
static double T0(int i,int j){return C.T0[i*C.k+j];} static double T1(int i,int j){return C.T1[i*C.k+j];}
// Phi (P0), K_y, K_s, b, A^2 at (rho,D,c); seg = index of the first node t_j that is not to the left of the box
template<class T> void parts(const T&x,const T&D,const T&c,int seg,T&P0,T&Ky,T&Ks,T&b,T&A2){
  int n=C.n,k=C.k; T one(1.0); b=c*(one-D)/x; vector<T> g(k),dg(k);
  for(int i=0;i<k;i++){ T w=ipow(x,C.a[i]); g[i]=w-one; dg[i]=T((double)C.a[i])*w; }
  T b1=b-one; P0=T(0.0); Ky=T(0.0); Ks=T(0.0);
  for(int i=0;i<k;i++){ T s(0.0),s1(0.0); for(int j=0;j<k;j++){ s=s+T(T0(i,j))*g[j]; s1=s1+T(T1(i,j))*dg[j]; }
    P0=P0+g[i]*(s+T(2.0)*T(C.s2[i])*b1); Ky=Ky+dg[i]*s1; Ks=Ks-T(2.0)*T(C.s3[i])*b*dg[i]; }
  P0=P0+T(C.eta)*b1*b1;
  for(int j=0;j<C.nom;j++){ T q=g[0]-T(C.oa[j])*g[1]+T(C.ok[j]); P0=P0+T(C.ow[j])*q*q; }
  T f=c-one; P0=P0-(T(C.m1)+T(C.m1b)*f)*g[0]-(T(C.m2)+T(C.m2b)*f)*b1;
  if(C.m3!=0||C.m5!=0||C.k0!=0) P0=P0-T(C.m3)*ipow(x,n)-T(C.m5)*ipow(x,n+2)+T(C.k0);
  if(!C.ti.empty()){ I pm=I(1.0)-ipow(I(C.r),n-1); for(size_t j=0;j<C.ti.size();j++){ int i=C.ti[j]; P0=P0+T(I(C.tq[j])*pm)*(g[i]+T(I(1.0)-ipow(I(C.r),C.a[i]))); } }
  T F(0.0); I G(0.0); for(int j=seg;j<C.nt;j++){ F=F+T(C.ka[j])*(T(C.t[j])-x); G=G+I(C.ka[j]); }
  P0=P0+T((double)(n-1))*F/x; Ky=Ky-T(G);
  for(int j=0;j<C.nF;j++){ int kk=C.fk[j]; T u=T(C.fw[j])*ipow(x,C.fa[j]-1); T d1(1.0); for(int q=1;q<kk;q++) d1=d1*D; T dk=d1*D; T e=T((double)kk)*u*d1*(one-D);
    P0=P0+T((double)(n-1))*u*dk; Ky=Ky+T((double)C.fa[j])*u*dk-e; Ks=Ks+e; }
  T q=x/T(C.r); A2=q*q-one; }
// the two functions of (P) for fixed theta=th, theta2=t2
template<class T> void V12(const T&x,const T&D,const T&c,int seg,double th,double t2,T&V1,T&V2){
  T P0,Ky,Ks,b,A2; parts(x,D,c,seg,P0,Ky,Ks,b,A2); T e=Ks+T(th); T E=Ky+e*e/(T(4.0)*(T(C.Z)*b*b+T(t2))); V2=P0-T(th)*D; if(t2>0){ T q=T(C.R)*(T(1.0)-D)/x; V2=V2+T(t2)*(q*q-T(1.0)); } V1=V2+A2*E; }
// heuristic choice of theta, theta2 (no influence on the rigour)
static double thopt(double x,double D,double c,int seg,double&t2){ t2=0; I P0,Ky,Ks,b,A2; parts(I(x),I(D),I(c),seg,P0,Ky,Ks,b,A2); double ky=Ky.h,ks=Ks.h,kz=C.Z*b.h*b.h,a2=max(A2.h,1e-12),best=1e300,bt=0;
  double cand[4]={2*kz*D/a2-ks,(ky<0?2*sqrt(-ky*kz):0)-ks,-ks,0};
  for(int i=0;i<4;i++){ double t=max(cand[i],0.0); double u=a2*max(ky+(ks+t)*(ks+t)/(4*kz),0.0)-t*D; if(u<best){best=u;bt=t;} }
  double B2=C.R*(1-D)/x; B2=B2*B2-1; if(ky<0&&B2>1e-9){ double w=-ky*D*D/(B2*B2)-kz; if(w>0){ double t=max(2*sqrt(-ky*(kz+w))-ks,0.0); double u=a2*max(ky+(ks+t)*(ks+t)/(4*(kz+w)),0.0)-t*D+w*B2; if(u<best){best=u;bt=t;t2=w;} } }
  // K_s>0: use z<=B^2 with s=sqrt(yz) : theta=0, theta2=K_s A/(2B)-Z b^2 (B^2 replaced by a small positive number near h=R)
  if(ks>0) for(double lo:{1e-9,1e-4,1e-3,1e-2}){ double Bc=max(B2,lo),Bp=max(B2,0.0); for(double f:{1.0,0.5,0.25,0.1}){ double w=ks*sqrt(a2*f/Bc)/2-kz; if(w>0){ double u=a2*max(ky+ks*ks/(4*(kz+w)),0.0)+w*Bp+1e-7*w; if(u<best){best=u;bt=0;t2=w;} } } if(ky<0){ double w=ks*ks/(-4*ky)-kz; if(w>0){ double u=w*Bp+1e-7*w; if(u<best){best=u;bt=0;t2=w*(1+1e-9);} } } }
  return isfinite(bt)?bt:0; }
struct Box{ double l[3],u[3]; int dep; };
// upper bound of 1-rho/H(rho) for rho in [xl,xu]
static double Dmax(double xl,double xu){ I x(xl,xu); I r(C.r),R(C.R); I q=r/x; I H=r*q+sqrtI((I(1.0)-q*q)*(R*R-r*r)); double hh=min(H.hi(),C.R); I d=I(1.0)-I(xl)/I(hh); return d.hi(); }
static long ncell=0; static double worst=-1e300;
static bool inN(const Box&b,double de){ return C.near && b.l[0]>=1-de && b.u[0]<=1+de && b.u[1]<=de && b.u[2]<=1+de; }
static bool verifyBox(Box b0,int seg,double de,long maxc){ vector<Box> st; st.push_back(b0);
  while(!st.empty()){ Box b=st.back(); st.pop_back();
    if(b.l[1]>Dmax(b.l[0],b.u[0])) continue;          // outside of the domain h<=H(rho)
    if(inN(b,de)) continue;
    if(++ncell>maxc){ printf("  too many boxes near rho=%.6f D=%.6f c=%.6f\n",b.l[0],b.l[1],b.l[2]); return false; }
    double mid[3]; for(int i=0;i<3;i++) mid[i]=min(max(0.5*(b.l[i]+b.u[i]),b.l[i]),b.u[i]);
    double t2; double th=thopt(mid[0],mid[1],mid[2],seg,t2); J X[3]; for(int i=0;i<3;i++){ X[i].v=I(b.l[i],b.u[i]); X[i].d[i]=I(1.0);} J V1,V2; V12(X[0],X[1],X[2],seg,th,t2,V1,V2);
    I M1,M2; V12(I(mid[0]),I(mid[1]),I(mid[2]),seg,th,t2,M1,M2); double sp[3]; I w1=M1,w2=M2;
    for(int i=0;i<3;i++){ I dx=I(b.l[i],b.u[i])-I(mid[i]); I q1=V1.d[i]*dx,q2=V2.d[i]*dx; w1=w1+q1; w2=w2+q2; sp[i]=max(q1.hi(),q2.hi()); }
    double v=max(min(w1.hi(),V1.v.hi()),min(w2.hi(),V2.v.hi()));
    bool fin=isfinite(V1.v.h)&&isfinite(V1.v.m)&&isfinite(V2.v.h)&&isfinite(V2.v.m)&&isfinite(w1.h)&&isfinite(w2.h);
    if(fin&&v<0){ if(v>worst) worst=v; continue; }
    if(b.dep>60||(M1.lo()>0&&M1.lo()<1e300&&b.dep>45)){ printf("  FAIL at rho=%.8f D=%.8f c=%.8f value %.3e\n",mid[0],mid[1],mid[2],M1.hi()); return false; }
    int s=0; for(int i=1;i<3;i++) if(sp[i]>sp[s]) s=i; if(!(b.u[s]>b.l[s])||mid[s]<=b.l[s]||mid[s]>=b.u[s]){ s=0; for(int i=1;i<3;i++) if(b.u[i]-b.l[i]>b.u[s]-b.l[s]) s=i; }
    Box p=b,q=b; p.u[s]=mid[s]; q.l[s]=mid[s]; p.dep++; q.dep++; st.push_back(p); st.push_back(q); }
  return true; }
// condition (P'') in N={|rho-1|<=de, 0<=D<=de, 0<=c-1<=de}
static bool nearCheck(double de,bool say){ for(double t:C.t) if(t>1-de){ if(say) printf("  node inside N\n"); return false; }
  int seg=C.nt; J X[3]; double lo=nextafter(1-de,0.0),up=nextafter(1+de,2.0); X[0].v=I(lo,up); X[1].v=I(0,de); X[2].v=I(1,up); for(int i=0;i<3;i++) X[i].d[i]=I(1.0);
  J P0,Ky,Ks,b,A2; parts(X[0],X[1],X[2],seg,P0,Ky,Ks,b,A2);
  double a=P0.d[1].hi(), kyh=Ky.v.hi(), bl=b.v.lo(); if(!(kyh<0)){ if(say) printf("  K_y not negative near the ball: %.3e\n",kyh); return false; }
  double e=2*sqrt(-kyh*C.Z)*bl-Ks.v.hi(); double km=0.5*(Ks.v.lo()+Ks.v.hi()); double th=0.5*(max(a,0.0)+e); if(-km>max(a,0.0)) th=min(-km,th);   // any number th>=0 is allowed
  if(-km>max(a,0.0)&&th<-km) th=-km;
  if(!(th>=0)||!isfinite(th)) { if(say) printf("  no theta: %.3e %.3e\n",a,e); return false; }
  J q=Ks+J(th); J E=Ky+q*q/(J(4.0)*J(C.Z)*b*b); J V=P0-J(th)*X[1]; I ks=Ks.v+I(th);
  if(!(E.v.hi()<0)||!(V.d[1].hi()<0)){ if(say) printf("  first order condition fails: %.3e %.3e (theta %.3e, K_s+theta %.3e)\n",E.v.hi(),V.d[1].hi(),th,ks.hi()); return false; }
  H2 x,c; x.v=I(lo,up); x.d[0]=I(1.0); c.v=I(1,up); c.d[1]=I(1.0); H2 p0,ky,kks,bb,a2; parts(x,H2(0.0),c,seg,p0,ky,kks,bb,a2);
  I det=p0.e[0]*p0.e[2]-p0.e[1]*p0.e[1]; if(!(p0.e[0].hi()<0&&p0.e[2].hi()<0&&det.lo()>0)){ if(say) printf("  Hessian not negative: %.3e %.3e det %.3e\n",p0.e[0].hi(),p0.e[2].hi(),det.lo()); return false; }
  return true; }
// condition (S)
static bool posdef(vector<vector<I>> M){ int k=M.size(); for(int i=0;i<k;i++){ if(!(M[i][i].lo()>0)) return false; for(int j=i+1;j<k;j++){ I f=M[j][i]/M[i][i]; for(int q=i+1;q<k;q++) M[j][q]=M[j][q]-f*M[i][q]; } } return true; }
// P_l(t), t=cos(theta): normalized Gegenbauer polynomial of S^(n-1) as a mean of cos(m theta) with positive weights a_i a_(l-i), a_i=(la)_i/i!, la=(n-2)/2
struct Leg{ I c1,s1; vector<I> c,s,a; double la; double t0; int n0; bool init(double t,int n,int L){ t0=t; n0=n; c1=I(t); s1=sqrtI(I(1.0)-I(t)*I(t)); la=0.5*(n-2); c.assign(L+1,I(1.0)); s.assign(L+1,I(0.0)); if(L>=1){c[1]=c1;s[1]=s1;} for(int m=2;m<=L;m++){ int p=m/2,q=m-p; c[m]=c[p]*c[q]-s[p]*s[q]; s[m]=s[p]*c[q]+c[p]*s[q]; } a.assign(L+1,I(1.0)); for(int i=1;i<=L;i++) a[i]=a[i-1]*(I(la)+I((double)(i-1)))/I((double)i); return true; }
  // B(l)>=|P_j(t)| for all even j>=l: |P_j(t)| <= mean of (t^2+(1-t^2)x^2)^(j/2), x with density const (1-x^2)^((n-4)/2) (Laplace integral); decreasing in j; = sum_k C(m,k) t^(2m-2k) (1-t^2)^k (1/2)_k/((n-1)/2)_k, m=l/2
  double B(int l)const{ int m=l/2; I x=I(t0)*I(t0),y=I(1.0)-x; vector<I> px(m+1,I(1.0)),py(m+1,I(1.0)); for(int k=1;k<=m;k++){ px[k]=px[k-1]*x; py[k]=py[k-1]*y; } I s(0.0),f(1.0); for(int k=0;k<=m;k++){ if(k) f=f*I((double)(m-k+1))/I((double)k)*I(k-0.5)/I(0.5*(n0-1)+(k-1)); s=s+f*px[m-k]*py[k]; } return min(1.0,s.hi()); }
  I P(int l)const{ I u(0.0),w(0.0); for(int i=0;i<=l;i++){ I q=a[i]*a[l-i]; w=w+q; u=u+q*c[abs(l-2*i)]; } I r=u/w; if(r.lo()<-1) r.m=1; if(r.hi()>1) r.h=1; return r; } };
static bool spectral(int L){ const int LM=1024; int curl=0; vector<Leg> leg(C.ti.size()); for(size_t j=0;j<leg.size();j++) leg[j].init(C.tc[j],C.n,LM);
  auto addT=[&](vector<vector<I>>&M,int l,bool all){ for(size_t j=0;j<leg.size();j++){ double bj= all? leg[j].B(l):0; I P= all? I(-bj,bj): leg[j].P(l); I q=-(I(C.tq[j])*P); int i=C.ti[j]; if(i==0) M[0][0]=M[0][0]+q; else { I h=q*I(0.5); M[0][i]=M[0][i]+h; M[i][0]=M[i][0]+h; } } };
  if(!C.ti.empty()&&L>LM) L=LM; int n=C.n,k=C.k; I nu(1.0),lam; I s(0.0); for(double w:C.ow) s=s+I(w);
  auto mk=[&](const I&nu,const I&la,const I&add){ vector<vector<I>> M(k,vector<I>(k)); for(int i=0;i<k;i++)for(int j=0;j<k;j++){ I q=I(T0(i,j))+la*I(T1(i,j)); if(i==0) q=q+nu*I(C.s2[j])+la*nu*I(C.s3[j]); if(j==0) q=q+nu*I(C.s2[i])+la*nu*I(C.s3[i]); if(i==0&&j==0) q=q+I(C.eta)*nu*nu-I(C.Z)*la*nu*nu+add; M[i][j]=q; } return M; };
  auto drop=[&](const vector<vector<I>>&M,int d){ vector<vector<I>> Q; for(int i=0;i<k;i++) if(i!=d){ vector<I> w; for(int j=0;j<k;j++) if(j!=d) w.push_back(M[i][j]); Q.push_back(w); } return Q; };
  // all degrees j>l at once: M_j=A_j+lambda_j*B_j, A_j=T0+nu(e s^T+s e^T)+eta nu^2 ee^T, B_j=T1+nu(e t^T+t e^T)-Z nu^2 ee^T. |nu_j|<=|nu_l|, lambda_j>=lambda_l.
  // If B_j>0 for all nu in the interval, then M_j>=A_j+lambda_l*B_j, and it is enough that this is >0 for all nu in the interval (nu, nu^2 replaced by intervals).
  auto tail=[&](){ double an=max(fabs(nu.lo()),fabs(nu.hi())); I N(-an,an),N2(0.0,(I(an)*I(an)).hi()),lm(lam.lo());
    vector<vector<I>> B(k,vector<I>(k)),M(k,vector<I>(k)); for(int i=0;i<k;i++)for(int j=0;j<k;j++){ I t=I(0.0),s1=I(0.0); if(i==0){ t=t+I(C.s3[j]); s1=s1+I(C.s2[j]); } if(j==0){ t=t+I(C.s3[i]); s1=s1+I(C.s2[i]); }
      B[i][j]=I(T1(i,j))+N*t; M[i][j]=I(T0(i,j))+lm*I(T1(i,j))+N*(s1+lm*t); if(i==0&&j==0){ B[i][j]=B[i][j]-N2*I(C.Z); M[i][j]=M[i][j]+N2*(I(C.eta)-lm*I(C.Z)); } }
    addT(M,curl,true); return posdef(B)&&posdef(M); };
  { vector<vector<I>> M(k,vector<I>(k)); for(int i=0;i<k;i++)for(int j=0;j<k;j++) M[i][j]=I(T0(i,j)); if(!posdef(drop(M,0))){ printf("  l=0 fails\n"); return false; } }
  int next=64; for(int l=2;l<=L;l+=2){ curl=l; int j=l/2; nu=-(nu*I((double)(2*j-1))/I((double)(n-3+2*j))); lam=I((double)l)*I((double)(l+n-2));
    if(l==2){ auto M=mk(nu,lam,s); addT(M,l,false); if(!posdef(drop(M,1))){ printf("  l=2 fails\n"); return false; } }
    else { auto M=mk(nu,lam,I(0.0)); addT(M,l,false); if(!posdef(M)){ printf("  l=%d fails\n",l); return false; } }
    if(l==next){ if(tail()) return true; next*=2; } }
  printf("  tail fails\n"); return false; }
static bool readCert(){ int ch; while((ch=getchar())!=EOF){ if(ch=='#'){ while((ch=getchar())!=EOF&&ch!='\n'); } else if(ch>' '){ ungetc(ch,stdin); break; } }
  if(scanf("%d %d %d %d %d %d",&C.n,&C.k,&C.near,&C.nom,&C.nt,&C.nF)!=6) return false; int k=C.k; auto rd=[&](double&x){ if(scanf("%lf",&x)!=1) exit(3); }; auto ri=[&](int&x){ if(scanf("%d",&x)!=1) exit(3); };
  rd(C.c1);rd(C.c2);rd(C.r);rd(C.R); C.a.resize(k); for(auto&x:C.a) ri(x); C.T0.resize(k*k);C.T1.resize(k*k);C.s2.resize(k);C.s3.resize(k); for(auto&x:C.T0)rd(x); for(auto&x:C.T1)rd(x); for(auto&x:C.s2)rd(x); for(auto&x:C.s3)rd(x);
  rd(C.eta);rd(C.Z);rd(C.m1);rd(C.m2);rd(C.m1b);rd(C.m2b); C.oa.resize(C.nom);C.ok.resize(C.nom);C.ow.resize(C.nom);C.t.resize(C.nt);C.ka.resize(C.nt);C.fa.resize(C.nF);C.fk.resize(C.nF);C.fw.resize(C.nF);
  for(int j=0;j<C.nom;j++){rd(C.oa[j]);rd(C.ok[j]);rd(C.ow[j]);} for(int j=0;j<C.nt;j++){rd(C.t[j]);rd(C.ka[j]);} for(int j=0;j<C.nF;j++){ri(C.fa[j]);ri(C.fk[j]);rd(C.fw[j]);} rd(C.m3);rd(C.m5);rd(C.k0); int nT; ri(nT); C.ti.resize(nT);C.tc.resize(nT);C.tq.resize(nT); for(int j=0;j<nT;j++){ri(C.ti[j]);rd(C.tc[j]);rd(C.tq[j]);} return true; }
static bool structure(){ if(C.n<3||C.k<2||C.a[0]!=C.n-1||C.a[1]!=C.n+2||!(C.Z>0)||!(C.r>0&&C.r<C.R)||!(C.c1<=C.c2)) return false; for(int i=0;i<C.k;i++)for(int j=0;j<C.k;j++) if(T0(i,j)!=T0(j,i)||T1(i,j)!=T1(j,i)) return false;
  for(double w:C.ow) if(!(w>=0)) return false; for(double w:C.ka) if(!(w>=0)) return false; for(double w:C.fw) if(!(w>=0)) return false; for(size_t j=0;j<C.ti.size();j++) if(!(C.tq[j]>=0)||C.ti[j]<0||C.ti[j]>=C.k||!(C.a[C.ti[j]]>0)||!(C.tc[j]>-1&&C.tc[j]<1)) return false; for(int q:C.fk) if(q<1) return false; for(int j=1;j<C.nt;j++) if(C.t[j]<=C.t[j-1]) return false;
  if(C.near){ for(double x:C.ok) if(x!=0) return false; if(C.c1!=1||C.m1!=0||C.m2!=0||C.m3!=0||C.m5!=0||C.k0!=0||!C.ti.empty()) return false; } return true; }
int main(int argc,char**argv){ long maxc=argc>1?atol(argv[1]):5000000; int id=0,good=0; bool all=true;
  fesetround(FE_UPWARD); volatile double one=1.0,three=3.0; I t=I(one)/I(three); if(!(t.lo()<t.hi()&&t.lo()*3<=1&&t.hi()*3>=1)){ printf("directed rounding does not work\n"); return 4; }
  fesetround(FE_TONEAREST); printf("# Curated by Paata Ivanisvili\n");
  while(readCert()){ fesetround(FE_UPWARD); ncell=0; worst=-1e300; double de=0; bool ok=structure(); if(!ok) printf("  structure fails\n"); if(ok) ok=spectral(70000);
    if(ok&&C.near){ ok=false; de=0.016; for(int i=0;i<12&&!ok;i++){ de=de/2; ok=nearCheck(de,i==11); } if(ok) printf("  neighbourhood of the ball: size %.4g\n",de); }
    if(ok){ vector<double> nd; nd.push_back(C.r); for(double t:C.t) if(t>C.r&&t<C.R) nd.push_back(t); if(C.near) for(double q:{1-de,1.0,1+de}) if(q>C.r&&q<C.R) nd.push_back(q); nd.push_back(C.R); sort(nd.begin(),nd.end());
      for(size_t i=0;i+1<nd.size()&&ok;i++){ if(!(nd[i]<nd[i+1])) continue; int seg=0; while(seg<C.nt&&C.t[seg]<=nd[i]) seg++; Box b; b.l[0]=nd[i];b.u[0]=nd[i+1];b.l[1]=0;b.u[1]=min(1.0,max(Dmax(nd[i],nd[i+1]),0.0)); b.l[2]=C.c1;b.u[2]=C.c2; b.dep=0; ok=verifyBox(b,seg,de,maxc); } }
    printf("%d n=%d near=%d c=[%.17g,%.17g] r=%.17g R=%.17g m3=%.17g m5=%.17g k0=%.17g : %s boxes=%ld largest=%.3e\n",id,C.n,C.near,C.c1,C.c2,C.r,C.R,C.m3,C.m5,C.k0,ok?"VERIFIED":"NOT_VERIFIED",ncell,worst); fflush(stdout); id++; good+=ok; all=all&&ok; fesetround(FE_TONEAREST); }
  printf("certificates: %d, verified: %d\n",id,good); return all?0:1; }
