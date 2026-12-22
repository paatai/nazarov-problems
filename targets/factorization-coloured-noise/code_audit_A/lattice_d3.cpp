// Exact test (no sampling) of Theorem (C)/(D), Propositions 11 and 13, on a lattice analogue in d=3 with noise correlated in time.
// Lazy walk on Z^3 (stay p0, each neighbour (1-p0)/6). Noise U_{t,x} i.i.d.; weight of the time k: f(U_{k,w_k}) g(U_{k+1,w_k+e1}), f=e^{bU}, g=e^{k bU}.
// So the weights of the times k, k+1 are dependent if w_{k+1}=w_k+e1: range one in time, no reflection or time reversal symmetry, drift m != 0.
// c[i][j]=<f^i g^j>. Pair (w,w'), d=w'-w: the pair is a Markov chain with a defect near d=0; the centre is treated by Fourier transform in w.
#include <complex>
#include <vector>
#include <cstdio>
#include <cmath>
#include <array>
using namespace std; typedef complex<double> C; typedef array<int,3> V;
static double c[5][5]; static double p[7]; static V E[7]={{0,0,0},{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}}; static const V e1={1,0,0};
static V sub(V a,V b){return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};} static V add(V a,V b){return {a[0]+b[0],a[1]+b[1],a[2]+b[2]};}
static double wt(const V*s,const int*ty,int n){ // mean over one noise layer: sites s[i], type 0: f, 1: g
  double r=1; bool u[8]={0}; for(int i=0;i<n;i++) if(!u[i]){int a=0,b=0; for(int j=i;j<n;j++) if(!u[j]&&s[j]==s[i]){u[j]=1; ty[j]?b++:a++;} r*=c[a][b];} return r;}
static double single(int e){return E[e]==e1?c[1][1]:c[1][0]*c[0][1];}
struct Tilt{double th,L,s0,r,w[7],q[7];}; // tilt theta*e1: L=Lambda, w=normalized one-step weights of the annealed walk, q=p e^{theta e}
static Tilt mk(double th){Tilt t; t.th=th; t.L=t.s0=0; for(int e=0;e<7;e++){t.q[e]=p[e]*exp(th*E[e][0]); t.s0+=t.q[e]; t.L+=t.q[e]*single(e);} for(int e=0;e<7;e++) t.w[e]=t.q[e]*single(e)/t.L; t.r=c[1][0]*c[0][1]*t.s0/t.L; return t;}
static double vel(double th){Tilt t=mk(th); return t.w[1]-t.w[2];}
static double solve(double v){double a=-3,b=3; for(int i=0;i<200;i++){double m=(a+b)/2; (vel(m)<v?a:b)=m;} return (a+b)/2;}
struct Box{int B,S; vector<C> x; Box(int B_):B(B_),S(2*B_+1),x((size_t)S*S*S){} C&at(V d){return x[((size_t)(d[0]+B)*S+(d[1]+B))*S+(d[2]+B)];} bool in(V d){return abs(d[0])<=B&&abs(d[1])<=B&&abs(d[2])<=B;}};
struct Def{V d;int e,f;double w;};
static vector<Def> defects(const Tilt&t,const Tilt&u){vector<Def> r; for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++)for(int k=-2;k<=2;k++){V d={a,b,k}; for(int e=0;e<7;e++)for(int f=0;f<7;f++){
  V s[4]={E[e],e1,add(d,E[f]),add(d,e1)}; int ty[4]={0,1,0,1}; double x=wt(s,ty,4)-single(e)*single(f); if(fabs(x)>1e-15) r.push_back({d,e,f,x*t.q[e]*u.q[f]/(t.L*u.L)});}} return r;}
static void shiftadd(Box&y,Box&x,V s,C w){ // y(d)+=w x(d+s)
  int S=x.S,B=x.B; for(int i=max(0,-s[0]);i<min(S,S-s[0]);i++)for(int j=max(0,-s[1]);j<min(S,S-s[1]);j++){int k0=max(0,-s[2]),k1=min(S,S-s[2]); C*py=&y.x[((size_t)i*S+j)*S],*px=&x.x[((size_t)(i+s[0])*S+j+s[1])*S+s[2]]; for(int k=k0;k<k1;k++) py[k]+=w*px[k];}}
struct Ph{C z[7];}; static Ph phase(double P1,double P2,double P3){Ph r; for(int e=0;e<7;e++) r.z[e]=polar(1.0,P1*E[e][0]+P2*E[e][1]+P3*E[e][2]); return r;}
static Box fwd(Box&x,const Tilt&t,const Tilt&u,const vector<Def>&D,const Ph&ph){Box a(x.B),y(x.B); for(int e=0;e<7;e++) shiftadd(a,x,E[e],t.w[e]*ph.z[e]); for(int f=0;f<7;f++) shiftadd(y,a,sub({0,0,0},E[f]),u.w[f]);
  for(auto&q:D){V d2=sub(add(q.d,E[q.f]),E[q.e]); if(x.in(q.d)&&y.in(d2)) y.at(d2)+=q.w*ph.z[q.e]*x.at(q.d);} return y;}
static Box bwd(Box&x,const Tilt&t,const Tilt&u,const vector<Def>&D,const Ph&ph){Box a(x.B),y(x.B); for(int f=0;f<7;f++) shiftadd(a,x,E[f],u.w[f]); for(int e=0;e<7;e++) shiftadd(y,a,sub({0,0,0},E[e]),t.w[e]*ph.z[e]);
  for(auto&q:D){V d2=sub(add(q.d,E[q.f]),E[q.e]); if(x.in(q.d)&&y.in(d2)) y.at(q.d)+=q.w*ph.z[q.e]*x.at(d2);} return y;}
static Box start(int B,const Tilt&t,const Tilt&u,const Ph&ph){Box y(B); for(int e=0;e<7;e++)for(int f=0;f<7;f++) y.at(sub(E[f],E[e]))+=t.q[e]*u.q[f]/(t.L*u.L)*ph.z[e]*(e==f?c[2][0]:c[1][0]*c[1][0]); return y;}
// second moments of the point-to-line functions: <Z_M^(t) Z_M^(u)>, forwards and backwards, for M=1..Mmax; computed for h-1 with h -> 1 at infinity
static void p2l(int B,int Mmax,const Tilt&t,const Tilt&u,vector<double>&G,vector<double>&Gh){
  auto D=defects(t,u); Ph one=phase(0,0,0); G.assign(Mmax+1,0); Gh=G; double c01=c[0][1],c10=c[1][0];
  Box h(B); h.at({0,0,0})=c[0][2]/(c01*c01)-1; // future of the last layer
  auto src=[&](bool f){Box s(B); for(auto&q:D){V d2=sub(add(q.d,E[q.f]),E[q.e]); s.at(f?q.d:d2)+=q.w;} return s;};
  Box sf=src(true),sb=src(false);
  auto first=[&](Box&g){double s=0; for(int e=0;e<7;e++)for(int f=0;f<7;f++) s+=t.q[e]*u.q[f]*(e==f?c[2][0]/(c10*c10):1.0)*(1+g.at(sub(E[f],E[e])).real()); return s/(t.s0*u.s0);};
  G[1]=first(h); for(int M=2;M<=Mmax;M++){h=bwd(h,t,u,D,one); for(size_t i=0;i<h.x.size();i++) h.x[i]+=sf.x[i]; G[M]=first(h);}
  Box g(B); g.at({0,0,0})=c[2][0]/(c10*c10)-1; Gh[1]=c[0][2]/(c01*c01)*(1+g.at({0,0,0}).real());
  for(int M=2;M<=Mmax;M++){g=fwd(g,t,u,D,one); for(size_t i=0;i<g.x.size();i++) g.x[i]+=sb.x[i]; Gh[M]=c[0][2]/(c01*c01)*(1+g.at({0,0,0}).real());}}
int main(int argc,char**argv){
  double b=argc>3?atof(argv[3]):0.55,kap=0.6; double uv[3]={-1,0.2,1.6},up[3]={0.5,0.3,0.2}; // skewed three-valued noise
  for(int i=0;i<5;i++)for(int j=0;j<5;j++){c[i][j]=0; for(int k=0;k<3;k++) c[i][j]+=up[k]*exp(b*(i+kap*j)*uv[k]);}
  double p0=0.25; p[0]=p0; for(int e=1;e<7;e++) p[e]=(1-p0)/6;
  int Bl=argc>1?atoi(argv[1]):40, Ml=argc>2?atoi(argv[2]):160; printf("drift m = %.6f e1;  c11/(c10 c01)=%.4f\n",vel(0),c[1][1]/(c[1][0]*c[0][1]));
  if(argc>4){ // series mode: <X^2>_n for all n<=Nmax at the end point z=0 (velocity 0), for a sharp extrapolation
    int Nmax=atoi(argv[4]),Lp=16,B=16,L2=34; double th=solve(0.0); Tilt t=mk(th); auto D=defects(t,t); vector<double> X2(Nmax+1,0),K(Nmax+1,0),G,Gh; p2l(Bl,Ml,t,t,G,Gh);
    for(int M=8;M<=Ml;M+=M<40?4:20) printf("G %d %.10f %.10f\n",M,G[M],Gh[M]);
    auto grid=[&](int L,auto fn){double f=2*M_PI/L; for(int i=0;i<=L/2;i++)for(int j=0;j<=L/2;j++)for(int k=j;k<=L/2;k++) fn((i==0||2*i==L?1:2)*(j==0||2*j==L?1:2)*(k==0||2*k==L?1:2)*(j==k?1:2)*1.0,phase(f*i,f*j,f*k));};
    grid(L2,[&](double mult,Ph ph){C lam=0,s=0; for(int a=0;a<7;a++){lam+=t.w[a]*ph.z[a]; s+=t.q[a]*ph.z[a];} C q=c[1][0]*c[0][1]*s/t.L; for(int n=1;n<=Nmax;n++){K[n]+=mult*q.real(); q*=lam;}});
    grid(Lp,[&](double mult,Ph ph){Box x=start(B,t,t,ph); X2[1]+=mult*(x.at({0,0,0})*c[0][2]).real(); for(int n=2;n<=Nmax;n++){x=fwd(x,t,t,D,ph); X2[n]+=mult*(x.at({0,0,0})*c[0][2]).real();}});
    for(int n=4;n<=Nmax;n++){double k=K[n]/pow(L2,3); printf("X %d %.10f\n",n,X2[n]/pow(Lp,3)/(k*k));} return 0; }
  int Ns[3]={32,64,96}; double vs[3]={0.0,0.25,-0.25};
  for(int iv=0;iv<3;iv++){ double v=vs[iv],th=solve(v); Tilt t=mk(th),z=mk(0); vector<double> G,Gh,G0,Gh0,X0,Xh0; p2l(Bl,Ml,t,t,G,Gh); p2l(Bl,Ml,z,z,G0,Gh0); p2l(Bl,Ml,t,z,X0,Xh0);
    auto lim=[&](vector<double>&g){ // error c M^{-1/2}+c' M^{-3/2}
      int M=Ml,m=Ml/4,k=Ml/2; double a1=1/sqrt(M),b1=pow(M,-1.5),a2=1/sqrt(k),b2=pow(k,-1.5),a3=1/sqrt(m),b3=pow(m,-1.5); double p1=g[M]-g[k],p2=g[M]-g[m],A1=a1-a2,B1=b1-b2,A2=a1-a3,B2=b1-b3,det=A1*B2-A2*B1,x=(p1*B2-p2*B1)/det,y=(A1*p2-A2*p1)/det; return g[M]-x*a1-y*b1;};
    double g=lim(G),gh=lim(Gh); printf("\nv=%.2f theta=%.6f  second moments: <Z_M^2>=%.6f (M=%d), limit %.6f; backwards %.6f, limit %.6f; product of the limits %.6f\n",v,th,G[Ml],Ml,g,Gh[Ml],gh,g*gh);
    double tiltdist=lim(G)-2*lim(X0)+lim(G0); printf("  squared L2 distance of the tilted and untilted forward limits: %.6f\n",tiltdist);
    double xs[3],ns[3];
    for(int in=0;in<3;in++){int N=Ns[in],M=N/8,Lp=N<=32?12:(N<=64?14:16),B=N<=32?10:(N<=64?13:16); auto D=defects(t,t),Dz=defects(t,z); double X2=0,XY=0,XY0=0,K=0; double zz=N*v;
      // two Fourier grids: the pinned pair has a narrow law (Lp points per coordinate), the single walk a wide one (L2 points)
      int L2=N<=32?20:(N<=64?28:34),Bw=12;
      auto cross=[&](const Tilt&u,const vector<Def>&DD,const Ph&ph,C lam){ // first replica tilt t, second replica tilt u on the two windows
        Box x=start(Bw,t,u,ph); for(int k=2;k<=M;k++) x=fwd(x,t,u,DD,ph); C Lh=0; C tot=0; for(auto&q:x.x) tot+=q;
        for(int e=0;e<7;e++){double fr=single(e)*c[0][1]; C s=tot*fr; auto corr=[&](V d){V si[3]={E[e],e1,add(d,e1)}; int ty[3]={0,1,1}; return wt(si,ty,3)-fr;}; V d0={0,0,0},d1=sub(E[e],e1); s+=x.at(d0)*corr(d0); if(!(d1==d0)) s+=x.at(d1)*corr(d1); Lh+=s*t.q[e]/t.L*ph.z[e];}
        Box y(Bw); y.at({0,0,0})=c[0][2]; for(int k=1;k<M;k++) y=bwd(y,t,u,DD,ph); C Rh=0; C toty=0; for(auto&q:y.x) toty+=q;
        for(int e=0;e<7;e++){double fr=single(e)*c[1][0]; C s=toty*fr; auto corr=[&](V d){V si[3]={E[e],e1,add(E[e],d)}; int ty[3]={0,1,0}; return wt(si,ty,3)-fr;}; V d0={0,0,0},d1=sub(e1,E[e]); s+=y.at(d0)*corr(d0); if(!(d1==d0)) s+=y.at(d1)*corr(d1); Rh+=s*t.q[e]/t.L*ph.z[e];}
        return Lh*pow(lam,N-2*M-1)*Rh*u.s0/u.L;};
      auto grid=[&](int L,auto fn){double f=2*M_PI/L; for(int i=0;i<=L/2;i++)for(int j=0;j<=L/2;j++)for(int k=j;k<=L/2;k++) fn((i==0||2*i==L?1:2)*(j==0||2*j==L?1:2)*(k==0||2*k==L?1:2)*(j==k?1:2)*1.0,phase(f*i,f*j,f*k),polar(1.0,-f*i*zz));};
      grid(L2,[&](double mult,Ph ph,C e){C lam=0,s=0; for(int a=0;a<7;a++){lam+=t.w[a]*ph.z[a]; s+=t.q[a]*ph.z[a];} K+=mult*(c[1][0]*c[0][1]*s/t.L*pow(lam,N-1)*e).real();
        if(pow(abs(lam),N-2*M-1)>1e-12){XY+=mult*(cross(t,D,ph,lam)*e).real(); XY0+=mult*(cross(z,Dz,ph,lam)*e).real();}});
      grid(Lp,[&](double mult,Ph ph,C e){Box x=start(B,t,t,ph); for(int n=2;n<=N;n++) x=fwd(x,t,t,D,ph); X2+=mult*(x.at({0,0,0})*c[0][2]*e).real();});
      double V3=pow(L2,3); K/=V3; X2/=pow(Lp,3)*K*K; XY/=V3*K*t.r*t.r; XY0/=V3*K*z.r*z.r;
      double Y2=G[M]*Gh[M],Y20=G0[M]*Gh0[M]; xs[in]=X2; ns[in]=N;
      printf("  N=%3d M=%2d: <X^2>=%.6f  <XY>=%.6f  <Y^2>=%.6f  <(X-Y)^2>=%.6f (times sqrt M: %.4f) | untilted windows: <(X-Y0)^2>=%.6f\n",N,M,X2,XY,Y2,X2-2*XY+Y2,(X2-2*XY+Y2)*sqrt(M),X2-2*XY0+Y20); fflush(stdout);}
    // fit <X^2>_N = A + B/sqrt N + C/N
    double a[3][4]; for(int i=0;i<3;i++){a[i][0]=1;a[i][1]=1/sqrt(ns[i]);a[i][2]=1/ns[i];a[i][3]=xs[i];} for(int i=0;i<3;i++){double q=a[i][i]; for(int j=0;j<4;j++)a[i][j]/=q; for(int k=0;k<3;k++)if(k!=i){double r=a[k][i]; for(int j=0;j<4;j++)a[k][j]-=r*a[i][j];}}
    printf("  extrapolation of <X^2> (fit A+B/sqrt N+C/N): %.5f, to be compared with the product of the limits %.5f\n",a[0][3],g*gh); fflush(stdout);
  } }
