// Curated by Paata Ivanisvili
// Interval check of (E): (a Psi(-m)+m Psi(a))/(a+m) >= rho(m)=sqrt(2(1+g^2)-2(g^2-1)m), g=1.36, for all m,a in (0,1], and Psi(0)>=rho(0).
// Psi(t)=c0+b t+sum s_i (sqrt(1-2 t y_i+y_i^2)-|y_i|). Usage: g++ -O2 -o s6_psi_iv s6_psi_iv.cpp ; ./s6_psi_iv
#include <cstdio>
#include <vector>
#include "iv.h"
using namespace std; typedef double D; static I q(int p,int r=100){ return I(p)/I(r); }
static const int NK=8; static I Y[NK],s[NK],c0,b,g; 
static void init(){ // F: (0+,1),(.2,1.52),(.5,1.77),(1,2),(2.5,4.31), slope 1.51 ; |y|: (0-,.95),(.2,.83),(.82,1.64),(1.12,2.24), slope 2.48
  I P[5]={q(0),q(20),q(50),q(100),q(250)},FP[5]={q(100),q(152),q(177),q(200),q(431)},M[4]={q(0),q(20),q(82),q(112)},FM[4]={q(95),q(83),q(164),q(224)},sl[9];
  sl[0]=-q(248); for(int i=0;i<3;i++) sl[1+i]=-((FM[3-i]-FM[2-i])/(M[3-i]-M[2-i])); for(int i=0;i<4;i++) sl[4+i]=(FP[i+1]-FP[i])/(P[i+1]-P[i]); sl[8]=q(151);
  I K[8]={-M[3],-M[2],-M[1],I(0.),P[1],P[2],P[3],P[4]}; for(int i=0;i<8;i++){ Y[i]=K[i]; s[i]=(sl[i+1]-sl[i])/I(2.); } Y[6]=I(1.); c0=(FP[0]+FM[0])/I(2.); b=(FP[0]-FM[0])/I(2.)+(sl[0]+sl[8])/I(2.); g=q(136); }
static I root(I t,int i){ if(i==6) return sqrtI(maxI(I(0.),I(2.)-I(2.)*t)); return sqrtI(I(1.)-I(2.)*t*Y[i]+Y[i]*Y[i]); }
static I absI(I x){ return x.a>=0?x:(x.b<=0?-x:I(0,max(-x.a,x.b))); }
static I Psi0(I t){ I r=c0+b*t; for(int i=0;i<NK;i++) r=r+s[i]*(root(t,i)-absI(Y[i])); return r; }
static I dPsi(I t,int skip=-1){ I r=b; for(int i=0;i<NK;i++) if(i!=skip) r=r-s[i]*Y[i]/root(t,i); return r; }
static I Psi(D lo,D hi){ I t(lo,hi),v=Psi0(t); if(hi<0.9999){ I m(.5*(lo+hi)); I w=Psi0(m)+dPsi(t)*(t-m); v=I(max(v.a,w.a),min(v.b,w.b)); } return v; }
static I rho(I m){ return sqrtI(I(2.)*(I(1.)+g*g)-I(2.)*(g*g-I(1.))*m); }
int main(){ init(); D del=1./16; 
  if(!(Psi0(I(0.)).a>rho(I(0.)).b)) return 1; printf("Psi(0) in [%.8f,%.8f] > rho(0) in [%.8f,%.8f]\n",Psi0(I(0.)).a,Psi0(I(0.)).b,rho(I(0.)).a,rho(I(0.)).b);
  // corner m=1-x, a=1-y, 0<=x,y<=del: Psi(+-1)=2 exactly (F(1)=F(-1)=2)
  D k1=1e9; for(int i=0;i<64;i++) k1=min(k1,dPsi(I(-1+del*i/64,-1+del*(i+1)/64)).a); D d1=-1e9; for(int i=0;i<64;i++) d1=max(d1,dPsi(I(1-del*(i+1)/64,1-del*i/64),6).b);
  I need=(g*g-I(1.))/I(1-del); bool c1=k1>need.b, c2=(s[6]*sqrtI(I(2.)/I(del))).a>d1; printf("corner: Psi' on [-1,-1+1/16] >= %.5f > %.5f: %d ; s_1 sqrt(2/del) >= %.5f > %.5f: %d\n",k1,need.b,c1,(s[6]*sqrtI(I(2.)/I(del))).a,d1,c2); if(!c1||!c2) return 1;
  struct C{D m0,m1,a0,a1;}; vector<C> Q; for(int i=0;i<16;i++) for(int j=0;j<16;j++) Q.push_back({i/16.,(i+1)/16.,j/16.,(j+1)/16.}); long n=0; D mn=1e9,sm=1;
  while(!Q.empty()){ C c=Q.back(); Q.pop_back(); if(c.m0>=1-del&&c.a0>=1-del) continue; n++; I pm=Psi(-c.m1,-c.m0),pa=Psi(c.a0,c.a1); D U=rho(I(c.m0)).b; I u0=I(c.a0)/(I(c.a0)+I(c.m1)),u1=(c.a1+c.m0>0)?I(c.a1)/(I(c.a1)+I(c.m0)):I(1.); I L1(pm.a),L2(pa.a),o(1.); D v=min((u0*L1+(o-u0)*L2-I(U)).a,(u1*L1+(o-u1)*L2-I(U)).a);
    if(v>0){ mn=min(mn,v); continue; } D wm=c.m1-c.m0,wa=c.a1-c.a0; sm=min(sm,min(wm,wa)); if(max(wm,wa)<1e-6){ printf("FAIL m=%g a=%g v=%g\n",c.m0,c.a0,v); return 1; }
    if(wm>=wa){ D h=.5*(c.m0+c.m1); Q.push_back({c.m0,h,c.a0,c.a1}); Q.push_back({h,c.m1,c.a0,c.a1}); } else { D h=.5*(c.a0+c.a1); Q.push_back({c.m0,c.m1,c.a0,h}); Q.push_back({c.m0,c.m1,h,c.a1}); } }
  printf("(E) holds on (0,1]^2 minus the corner square: %ld cells, smallest cell side %.3g, no exception\n",n,sm); return 0; }
