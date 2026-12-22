// Pointwise inequalities (C0), (CQ), (Cdet) of the report, verified by interval arithmetic on {(rho,x): H0<=rho<=M0, 0<=x<=xmax(rho)}.
// usage: verify_point certificate.txt delta_table.txt nodes.txt [first bin] [last bin]
#include "iv.h"
#include <vector>
#include <string>
#include <map>
#include <cstring>
using namespace std;
const int N=64, NH=N/2, NF=2*NH;              // nodes psi_j = j pi/N on [0,pi);  phi-nodes i pi/(2N), i=0..NF, on [0,pi/2]
I COS[2*N+1],SIN[2*N+1],CF[4*N],SF[4*N];      // cos, sin of k*pi/N, k=0..2N, and of k*pi/(2N), k<4N
// ---------- jets in (rho,x,psi) modulo rho^2, x^2, rho*x, psi^2
struct J{ I v,r,x,p,pr,px; J(){} J(const I&a):v(a){} J(double a):v(a){} };
inline J operator+(const J&a,const J&b){ J c; c.v=a.v+b.v;c.r=a.r+b.r;c.x=a.x+b.x;c.p=a.p+b.p;c.pr=a.pr+b.pr;c.px=a.px+b.px; return c; }
inline J operator-(const J&a,const J&b){ J c; c.v=a.v-b.v;c.r=a.r-b.r;c.x=a.x-b.x;c.p=a.p-b.p;c.pr=a.pr-b.pr;c.px=a.px-b.px; return c; }
inline J operator-(const J&a){ return J(0.0)-a; }
inline J operator*(const J&a,const J&b){ J c; c.v=a.v*b.v; c.r=a.v*b.r+a.r*b.v; c.x=a.v*b.x+a.x*b.v; c.p=a.v*b.p+a.p*b.v; c.pr=a.v*b.pr+a.pr*b.v+a.p*b.r+a.r*b.p; c.px=a.v*b.px+a.px*b.v+a.p*b.x+a.x*b.p; return c; }
inline J comp1(const J&a,const I&f,const I&f1,const I&f2){ J c; c.v=f; c.r=f1*a.r; c.x=f1*a.x; c.p=f1*a.p; c.pr=f1*a.pr+f2*(a.p*a.r); c.px=f1*a.px+f2*(a.p*a.x); return c; }
inline J inv(const J&a){ I i=inv(a.v); I i2=i*i; return comp1(a,i,-i2,2.0*(i2*i)); }
inline J sqrtj(const J&a){ I s=sqrti(a.v); I i=inv(s); return comp1(a,s,0.5*i,(-0.25)*(i*i*i)); }
inline I sqrtj(const I&a){ return sqrti(a); }
inline J sq(const J&a){ J c=a*a; c.v=sqr(a.v); return c; }
inline I sq(const I&a){ return sqr(a); }
inline J operator*(double c,const J&a){ J b; b.v=c*a.v;b.r=c*a.r;b.x=c*a.x;b.p=c*a.p;b.pr=c*a.pr;b.px=c*a.px; return b; }
// ---------- certificate
const int MS1[2]={1,3}, MS2[3]={0,1,3};
double c2; vector<double> h1[2],h2[3][2],Fp,Dd,Dq,Pj[3],Tj[3]; double t0C=0;
vector<I> U_,W_;                              // u(T), w(T) as polynomials with interval coefficients
vector<double> der(const vector<double>&a){ vector<double> b; for(size_t k=1;k<a.size();k++) b.push_back(k*a[k]); if(b.empty()) b.push_back(0); return b; }   // exact: coefficients are multiples of 2^-22 below 2^8
vector<I> derI(const vector<I>&a){ vector<I> b; for(size_t k=1;k<a.size();k++) b.push_back((double)k*a[k]); return b; }
template<class S,class A> S poly(const vector<A>&a,const S&T){ S s=S(I(a.back())); for(int k=(int)a.size()-2;k>=0;k--) s=s*T+S(I(a[k])); return s; }
void make_uw(){ size_t d=max(Fp.size()+1,max(Dd.size(),Dq.size())+2); d=max(d,(size_t)3); W_.assign(d,I(0.0)); U_.assign(d,I(0.0));
  W_[1]+=I(.5); W_[2]+=I(.5); for(size_t k=0;k<Fp.size();k++) W_[k+1]-=I(Fp[k]); for(size_t k=0;k<Dd.size();k++) W_[k+2]-=I(.5*Dd[k]);
  for(size_t k=0;k<d;k++) U_[k]=W_[k]; for(size_t k=0;k<Fp.size();k++) U_[k+1]+=I(2*Fp[k]); for(size_t k=0;k<Dq.size();k++) U_[k+2]-=I(.5*Dq[k]); }
void readcert(const char*fn){ FILE*f=fopen(fn,"r"); char nm[64]; double v; if(!f) exit(1);
  auto put=[&](vector<double>&a,int k){ if((int)a.size()<=k) a.resize(k+1,0.0); a[k]=v; };
  auto rd=[&](){ fesetround(FE_TONEAREST); int q=fscanf(f,"%63s %lf",nm,&v); fesetround(FE_UPWARD); return q==2; };
  while(rd()){ int a,b,k; if(fabs(v)*4194304.0!=floor(fabs(v)*4194304.0)){fprintf(stderr,"coefficient not dyadic %s\n",nm);exit(1);}
    if(!strcmp(nm,"c2")) c2=v; else if(!strcmp(nm,"t0")) t0C=v;
    else if(sscanf(nm,"h1_%d",&k)==1&&nm[2]=='_') put(h1[0],k); else if(sscanf(nm,"h3_%d",&k)==1&&nm[2]=='_') put(h1[1],k);
    else if(nm[0]=='h'&&sscanf(nm,"h%1d%1d_%d",&a,&b,&k)==3) put(h2[a==0?0:a==1?1:2][b-1],k);
    else if(sscanf(nm,"F_%d",&k)==1) put(Fp,k); else if(sscanf(nm,"dd_%d",&k)==1) put(Dd,k); else if(sscanf(nm,"dq_%d",&k)==1) put(Dq,k);
    else if(sscanf(nm,"P%d_%d",&a,&k)==2) put(Pj[a-1],k); else if(sscanf(nm,"T%d_%d",&a,&k)==2) put(Tj[a-1],k); else {fprintf(stderr,"unknown %s\n",nm);exit(1);} }
  fclose(f); make_uw(); }
// ---------- the kernels  g_0, g_11, g_12, g_22, g_d  (divided by X)
template<class S> void kernels(const S&rho,const S&x,const S&C,const S&Sn,S g[5]){
  S T=rho-S(1.0), X=sq(x), C2=sq(C), S2=sq(Sn), SC=Sn*C, a2=X*C2, one(1.0), s2=one+a2, s=sqrtj(s2), i=inv(s), i2=inv(s2), i3=i*i2, i1s=inv(one+s);
  S k1=C2*i*i1s, k3=C2*(one+s+s2)*i3*i1s;
  S g0=-(rho*(S2*(S(2.0)+3.0*a2)*i+2.0*C2)), al=rho*(k3-S2*i3), be=(-2.0)*(rho*SC*(i+i3)), ga(0.0), gd=-(rho*k3);
  g0=g0+c2*(rho*C2*i1s);
  for(int q=0;q<2;q++){ if(h1[q].empty()) continue; int m=MS1[q]; S h=poly<S>(h1[q],T), hy=rho*poly<S>(der(h1[q]),T); const S&km= m==1?k1:k3; const S&im= m==1?i:i3;
    g0=g0-hy*(a2*km)-h*(s2*km+(double)m*(C2*im)); al=al+h*(km+(double)m*(C2*im*i2)); }
  for(int q=0;q<3;q++) for(int j=1;j<=2;j++){ if(h2[q][j-1].empty()) continue; int m=MS2[q]; S h=poly<S>(h2[q][j-1],T), hy=rho*poly<S>(der(h2[q][j-1]),T);
    S B= j==1? S2 : X*sq(S2), E= j==1? one : X*S2;            // b^{2j}/X ,  X^{j-1} S^{2j-2}
    S im= m==0? one : m==1? i : i3, s2m= m==0? s2 : m==1? s : i;    // s^-m , s^{2-m}
    g0=g0+B*(hy*(a2*im)+h*(s2m+(double)(2*j-m)*(a2*im))); 
    S dd= m==0? one : im*(one-(double)m*(a2*i2)); al=al-h*(B*dd); be=be+(2.0*j)*(h*(SC*(E*im))); }
  { S F1=rho*poly<S>(der(Fp),T), F2=rho*(poly<S>(der(Fp),T)+rho*poly<S>(der(der(Fp)),T)); g0=g0+(F2+3.0*F1)*(X*(S2*C2))-F1*C2; be=be+4.0*(F1*SC); ga=ga+F1*C2; }
  g[0]=g0; g[1]=al*C2-be*SC+ga*S2; g[3]=al*S2+be*SC+ga*C2; g[2]=al*SC+0.5*(be*(C2-S2))-ga*SC; g[4]=gd; }
// ---------- local terms (without T<g>):  l_0, l_11, l_22, l_d
template<class S> void locals(const S&rho,const S&x,S l[4]){
  S T=rho-S(1.0), X=sq(x), one(1.0), oX=one+X, r=sqrtj(oX), io=inv(oX), ir=inv(r); S F=poly<S>(Fp,T);
  S P[3]={X*io,sq(X*io),X*ir*inv(one+r)}, PX[3]={sq(io),2.0*(X*(io*sq(io))),0.5*(ir*io)}, Po[3]={io,X*sq(io),ir*inv(one+r)};
  S u=poly<S>(U_,T), uy=rho*poly<S>(derI(U_),T), w=poly<S>(W_,T), wy=rho*poly<S>(derI(W_),T);
  S a=uy+u, b(0.0), cX(0.0), th=2.0*w+wy, tb(0.0), tX(0.0);   // a: Phi_y+Phi ; b=(Phi-u)/X ; cX=Phi_X ; th=2Theta+Theta_y ; tb=(Theta-w)/X ; tX=Theta_X
  for(int j=0;j<3;j++){ if(!Pj[j].empty()){ S h=poly<S>(Pj[j],T), hy=rho*poly<S>(der(Pj[j]),T); a=a+(h+hy)*P[j]; b=b+h*Po[j]; cX=cX+h*PX[j]; }
    if(!Tj[j].empty()){ S h=poly<S>(Tj[j],T), hy=rho*poly<S>(der(Tj[j]),T); th=th+(2.0*h+hy)*P[j]; tb=tb+h*Po[j]; tX=tX+h*PX[j]; } }
  l[0]=a+2.0*(oX*cX)+2.0*b-F*(2.0*rho-one); l[1]=-(2.0*cX)-b+tb; l[2]=(2.0*T+rho)*F+th+2.0*(oX*tX)-b+tb; l[3]=(-2.0)*(tb+tX); }
// ---------- table for delta(rho,a) = A^+ - A^-
struct Bin{ double r0,r1,c,ell,s,mu,xm; vector<double> LD; }; vector<Bin> bins; double da;
void readtab(const char*fn){ fesetround(FE_TONEAREST); FILE*f=fopen(fn,"r"); int nb,nk; if(!f||fscanf(f,"%d %d %lf",&nb,&nk,&da)!=3) exit(1); bins.resize(nb);
  for(auto&b:bins){ if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf",&b.r0,&b.r1,&b.c,&b.ell,&b.s,&b.mu,&b.xm)!=7) exit(1); b.LD.resize(nk); for(auto&v:b.LD) if(fscanf(f,"%lf",&v)!=1) exit(1); } fclose(f); fesetround(FE_UPWARD); }
double deltaU(const Bin&b,double r0,double r1,double amin){   // upper bound of mu pi - 2 rho log D(mu,a) - ell - s (rho-c) for rho in [r0,r1], a>=amin
  int k=(int)floor(amin/da*(1-1e-12)); if(k<0) k=0; if(k>=(int)b.LD.size()) k=b.LD.size()-1; I r(r0,r1); double best=-INFINITY;
  for(double q:{r0,r1}){ I v=b.mu*PI-2.0*(I(q)*I(b.LD[k]))-I(b.ell)-I(b.s)*(I(q)-I(b.c)); best=max(best,v.hi()); } return max(best,0.0); }
// ---------- crude majorant for the Fourier coefficients (complex strip), see the report
double errN=0;                                 // bound for || d/dpsi (g - p_N) ||_2 on (0,pi), and for the mean
// ---------- verification of one cell
long ncell=0; double minC0=1e9,minQ=1e9,minD=1e9; const int NW=33; I CW2[NW],SW2[NW],S2W[NW];
struct Res{ double c0,q,d; };
Res cell(const Bin&b,double r0,double r1,double x0,double x1){
  double rc=.5*(r0+r1),xc=.5*(x0+x1); double hr=max(r1-rc,rc-r0),hx=max(x1-xc,xc-x0); I Rc(rc),Xc(xc),HR=pmi(hr),HX=pmi(hx);
  // centre: kernels at the nodes; symmetry psi -> pi-psi : g0,g11,g22,gd even, g12 odd
  static I g[5][N]; I gg[5]; for(int j=0;j<=NH;j++){ kernels<I>(Rc,Xc,COS[j],SIN[j],gg); for(int k=0;k<5;k++){ g[k][j]=gg[k]; if(j>0&&j<NH) g[k][N-j]= k==2? -gg[k]:gg[k]; } }
  // discrete Fourier coefficients and |D| p_N at the nodes 0..NH ; bound for the second derivative
  static I P[5][NF+1]; double P2[5]; I mean[5];
  for(int k=0;k<5;k++){ I co[NH]; I s0(0.0); for(int j=0;j<N;j++) s0+=g[k][j]; mean[k]=(1.0/N)*s0; I m2(0.0);
    for(int m=1;m<NH;m++){ I s(0.0); if(k!=2){ s=g[k][0]+ ( (m%2)? -g[k][NH]:g[k][NH]); for(int j=1;j<NH;j++) s+=2.0*(g[k][j]*COS[(2*m*j)%(2*N)]); } else for(int j=1;j<NH;j++) s+=2.0*(g[k][j]*SIN[(2*m*j)%(2*N)]);
      co[m]=(4.0*m/N)*s; m2+=(4.0*m*m)*I(0.0,mag(co[m])); }     // co = 2m * (2/N) sum
    P2[k]=m2.hi(); for(int i=0;i<=NF;i++){ I s(0.0); for(int m=1;m<NH;m++) s+=co[m]*(k!=2? CF[(2*m*i)%(4*N)]:SF[(2*m*i)%(4*N)]); P[k][i]=s; } }
  // cell: derivative bounds
  J R; R.v=I(r0,r1); R.r=I(1.0); J XX; XX.v=I(x0,x1); XX.x=I(1.0); I T=R.v-I(1.0);
  I dm_r[5],dm_x[5]; I E2[5]; for(int k=0;k<5;k++){ dm_r[k]=I(0.0); dm_x[k]=I(0.0); E2[k]=I(0.0); }
  for(int j=0;j<NH;j++){ J C,S; C.v=hull(COS[j],COS[j+1]); S.v=hull(SIN[j],SIN[j+1]); C.p=-S.v; S.p=C.v; J G[5]; kernels<J>(R,XX,C,S,G);
    for(int k=0;k<5;k++){ if(k!=2){ dm_r[k]+=G[k].r; dm_x[k]+=G[k].x; } I e=I(hr)*I(mag(G[k].pr))+I(hx)*I(mag(G[k].px)); E2[k]+=sqr(e); } }
  I w=(1.0/N)*PI; I E[5]; for(int k=0;k<5;k++){ dm_r[k]=(1.0/NH)*dm_r[k]; dm_x[k]=(1.0/NH)*dm_x[k]; E[k]=sqrti(2.0*(w*E2[k]))+I(0.0,errN); }
  // delta on the phi-cells [phi_i,phi_{i+1}], i=0..NF-1 (symmetric about pi/2)
  I wf=0.5*w; double dl[NF]; I n2(0.0); for(int i=0;i<NF;i++){ I am=I(x0)*I(max(CF[i+1].lo(),0.0)); dl[i]=deltaU(b,r0,r1,max(am.lo(),0.0)); n2+=sqr(I(dl[i])); } I nd=sqrti(2.0*(wf*n2));
  I i2pi=inv(2.0*PI), w12=inv(I(12.0))*sqr(wf);
  auto NL=[&](const I*Pv,const I*Pm,double p2,const I&Ek)->double{   // Pv: values at nodes 0..NF, Pm: values at the mirrored nodes
    I s(0.0); for(int i=0;i<NF;i++){ double a=max(0.0,Pv[i].n)+max(0.0,Pv[i+1].n)+max(0.0,Pm[i].n)+max(0.0,Pm[i+1].n); s+=I(dl[i])*(0.5*I(a)+2.0*(w12*I(p2))); }
    return (i2pi*(wf*s+Ek*nd)).hi(); };
  // local parts, centred form
  I lc[4]; locals<I>(Rc,Xc,lc); J L[4]; locals<J>(R,XX,L); I Tc=Rc-I(1.0); const int kk[4]={0,1,3,4}; I ml[4]; I mean_err=I(-errN,errN);
  for(int q=0;q<4;q++){ int k=kk[q]; I mc=mean[k]+mean_err; I dr=L[q].r+mc+dm_r[k]*HR+dm_x[k]*HX+T*dm_r[k], dx=L[q].x+T*dm_x[k]; ml[q]=lc[q]+Tc*mc+dr*HR+dx*HX; }
  I X1=sqr(I(x1)); double T2min= (T.lo()<=0&&T.hi()>=0)? 0.0 : sqr(T).lo(); I iX= X1.hi()>0? I(T2min)/X1 : I(0.0);
  I d_d=poly<I>(Dd,T), d_q=poly<I>(Dq,T), d_0=I(c2)-d_d-d_q; Res r; auto pos=[&](const I&d)->double{ return d.lo()>=0? (I(d.lo())*iX).lo() : (d.lo()*(sqr(I(mag(T)))/sqr(I(x0>0?x0:1e-300)))).lo(); };
  r.c0=(I(pos(d_0))+ml[0]-I(NL(P[0],P[0],P2[0],E[0]))).lo(); r.d=(I(pos(d_d))+ml[3]-I(NL(P[4],P[4],P2[4],E[4]))).lo();
  // quadratic form: directions omega_i = i*pi/(2(NW-1)); between them the form alpha+beta cos(2w-w0) loses at most |beta|(1-cos(domega))
  double qmin=INFINITY, vmax=-INFINITY; I Pv[NF+1],Pm[NF+1]; double base=pos(d_q);
  for(int o=0;o<NW;o++){ for(int i=0;i<=NF;i++){ I e=CW2[o]*P[1][i]+SW2[o]*P[3][i], d=S2W[o]*P[2][i]; Pv[i]=e+d; Pm[i]=e-d; }
    double p2=(CW2[o]*I(P2[1])+SW2[o]*I(P2[3])+S2W[o]*I(P2[2])).hi(); I Ek=CW2[o]*E[1]+SW2[o]*E[3]+S2W[o]*E[2];
    double v=(CW2[o]*ml[1]+SW2[o]*ml[2]-I(NL(Pv,Pm,p2,Ek))).lo(); qmin=min(qmin,v); }
  // |beta| <= half of |form(e)-form(e_perp)| maximum <= |l11-l22|/2 + (1/2pi) int (|K11-K22|/2+|K12|) delta
  { I s(0.0); for(int i=0;i<NF;i++){ double a=0; for(int e=0;e<2;e++) a=max(a,mag(0.5*(P[1][i+e]-P[3][i+e]))+mag(P[2][i+e])); s+=I(dl[i])*I(a+ (w12*I(1.5*(P2[1]+P2[3]+2*P2[2]))).hi()); } I bt=0.5*I(mag(ml[1]-ml[2]))+i2pi*(2.0*(wf*s)+(E[1]+E[2]+E[3])*nd);
    static double om1=-1; if(om1<0){ I c=COS[0]; double dw=1.5707963267948968/(NW-1); om1=upw(1-dnw(nearest(d_cos,dw*1.0000001))); } qmin=(I(qmin)-I(bt.hi())*I(om1)).lo(); vmax=bt.hi(); }
  r.q=(I(qmin)+0.5*I(base)).lo(); return r; }
double tC0; int maxdepth=0; double Hmin=1e9; long nfail=0;
bool rec(const Bin&b,double r0,double r1,double x0,double x1,int dep){
  Res r=cell(b,r0,r1,x0,x1); ncell++; maxdepth=max(maxdepth,dep);
  if(r.c0>tC0&&r.q>0&&r.d>0){ minC0=min(minC0,r.c0); minQ=min(minQ,r.q); minD=min(minD,r.d); return true; }
  if(dep>=9){ nfail++; if(nfail<20) printf("FAIL rho [%.6f,%.6f] x [%.6f,%.6f] c0 %.5f q %.5f d %.5f\n",r0,r1,x0,x1,r.c0,r.q,r.d); return false; }
  bool ok; double rm=.5*(r0+r1),xm=.5*(x0+x1);
  if((r1-r0)*1.6>(x1-x0)) { ok=rec(b,r0,rm,x0,x1,dep+1); ok=rec(b,rm,r1,x0,x1,dep+1)&&ok; } else { ok=rec(b,r0,r1,x0,xm,dep+1); ok=rec(b,r0,r1,xm,x1,dep+1)&&ok; }
  return ok; }
int main(int ac,char**av){ fesetround(FE_UPWARD); readcert(av[1]); readtab(av[2]); { FILE*f=fopen(av[3],"r"); double a,b,c,d; auto r4=[&](){ fesetround(FE_TONEAREST); int q=fscanf(f,"%lf %lf %lf %lf",&a,&b,&c,&d); fesetround(FE_UPWARD); return q; }; for(int k=0;k<=2*N;k++){ if(!f||r4()!=4) return 1; COS[k]=I(a,b); SIN[k]=I(c,d); } for(int k=0;k<4*N;k++){ if(r4()!=4) return 1; CF[k]=I(a,b); SF[k]=I(c,d); } fesetround(FE_TONEAREST); if(fscanf(f,"%lf",&errN)!=1) return 1; fesetround(FE_UPWARD);
    for(int o=0;o<NW;o++){ I co=COS[o],si=SIN[o]; if(o==NW-1) co=I(0.0); CW2[o]=sqr(co); SW2[o]=sqr(si); S2W[o]=2.0*(si*co); } fclose(f); }
  tC0=t0C; if(ac>4&&!strcmp(av[4],"test")){ fesetround(FE_TONEAREST); double r=atof(av[5]),x=atof(av[6]); fesetround(FE_UPWARD); for(auto&b:bins) if(b.r0<=r&&r<=b.r1){ Res q=cell(b,r,r,x,x); printf("%.6f %.6f %.6f\n",q.c0,q.q,q.d); break; } return 0; }
  int i0= ac>4? atoi(av[4]):0, i1= ac>5? atoi(av[5]):(int)bins.size()-1; double hx0=.04; bool all=true;
  for(int i=i0;i<=i1;i++){ const Bin&b=bins[i]; int nx=max(1,(int)ceil(b.xm/hx0)); bool ok=true; long c0=ncell; for(int k=0;k<nx;k++){ double a=b.xm*k/nx, e= k==nx-1? b.xm : b.xm*(k+1)/nx; ok=rec(b,b.r0,b.r1,a,e,0)&&ok; } all=all&&ok; if(!ok||i%10==0||i==i1) printf("bin %d rho [%.5f,%.5f] xmax %.4f %s cells %ld (total %ld)\n",i,b.r0,b.r1,b.xm,ok?"ok":"NOT VERIFIED",ncell-c0,ncell),fflush(stdout); }
  printf("%s: bins %d..%d, cells %ld, max depth %d, failures %ld; minima on the accepted cells: C0 %.5f  Q %.5f  det %.5f\n",all?"VERIFIED":"NOT VERIFIED",i0,i1,ncell,maxdepth,nfail,minC0,minQ,minD); return all?0:1; }
