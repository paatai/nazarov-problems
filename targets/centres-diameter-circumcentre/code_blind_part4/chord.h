// Curated by Paata Ivanisvili
// Chord bound, Section 3.4: planar convex sets L containing the segment [q,q'] of the line l, density r^2, in the half planes through l.
// chordOK(q,q',nu,lam): proves that every such L in every half plane psi in [0,pi] has mean of <nu,x> at most lam.
#pragma once
#include "iv.h"
#include <vector>
using namespace std; typedef double D;
template<class I> struct SegT{ I sq,sp,e,un,nn,n3; }; typedef SegT<I> Seg; // s-coordinates of the end points (sq<sp), distance of l from 0, nu_u, nu_n, nu_3
static Seg mkseg(const D q[2],const D p[2],const D nu[3]){ I dx=I(p[0])-I(q[0]),dy=I(p[1])-I(q[1]),l=sqrtI(sqr(dx)+sqr(dy)),ux=dx/l,uy=dy/l,nx=-uy,ny=ux; I h=I(q[0])*nx+I(q[1])*ny; Seg g; if(h.a>0){nx=-nx;ny=-ny;h=-h;} // now <q,n>=h<=0 (or h contains 0: the sign is irrelevant up to rounding)
  g.sq=I(q[0])*ux+I(q[1])*uy; g.sp=I(p[0])*ux+I(p[1])*uy; g.e=-h; g.un=I(nu[0])*ux+I(nu[1])*uy; g.nn=I(nu[0])*nx+I(nu[1])*ny; g.n3=I(nu[2]); return g; }
// integral of (a s+b r-c) r^2 over the triangle (O,P,Q), O on r=0 : exact formula for polynomials of degree 3 via moments
template<class I> static inline I tri3(const I*A,const I*B,const I*C,I a,I b,I c){ I J=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]); I r[3]={A[1],B[1],C[1]},g[3]={a*A[0]+b*A[1]-c,a*B[0]+b*B[1]-c,a*C[0]+b*C[1]-c}; // int g r r = J * sum over i,j,k g_i r_j r_k * (mult factorials)/5!
  I S(0.); for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++){ int m[3]={0,0,0}; m[i]++;m[j]++;m[k]++; int f=1; for(int t=0;t<3;t++) for(int s=2;s<=m[t];s++) f*=s; S=S+I(f)*g[i]*r[j]*r[k]; } return J*S/I(120.); }
struct FI{ union{ D a; D b; }; FI():a(0){} FI(D x):a(x){} FI(D x,D y):a(.5*(x+y)){} }; // plain double with the interface of I: only used to guess values, never for a proof
static inline FI operator+(FI x,FI y){return FI(x.a+y.a);} static inline FI operator-(FI x,FI y){return FI(x.a-y.a);} static inline FI operator-(FI x){return FI(-x.a);} static inline FI operator*(FI x,FI y){return FI(x.a*y.a);} static inline FI operator/(FI x,FI y){return FI(x.a/y.a);} static inline FI sqr(FI x){return FI(x.a*x.a);} static inline FI sqrtI(FI x){return FI(sqrt(max(0.,x.a)));}
static SegT<FI> toF(const Seg&g){ auto m=[](I x){return FI(.5*(x.a+x.b));}; return SegT<FI>{m(g.sq),m(g.sp),m(g.e),m(g.un),m(g.nn),m(g.n3)}; }
template<class I> static bool cellOK(const SegT<I>&g,D pa,D pb,D lam,int M){ // psi in [pa,pb]
  I ca=I(cos(pa))+I(-1e-15,1e-15); I P(pa,pb); D cm=cos(.5*(pa+pb)),sm=sin(.5*(pa+pb)),hw=.5*(pb-pa)*(1+1e-12)+1e-15; I eta=g.nn*(I(cm)+I(-1e-15,1e-15))+g.n3*(I(sm)+I(-1e-15,1e-15)); // eta(psi)<=R cos(psi-phi): value at the middle + |derivative| hw + (second derivative>=-R) -> use first order with sup of |eta'|
  I d=g.nn*I(-1.)*(I(sm)+I(-1e-15,1e-15))+g.n3*(I(cm)+I(-1e-15,1e-15)); D R=sqrtI(sqr(g.nn)+sqr(g.n3)).b; D et=(eta+I(max(fabs(d.a),fabs(d.b)))*I(hw)+I(R)*sqr(I(hw))/I(2.)).b; 
  // r>=0, so the function increases with b: b=max(et,0) is allowed. Section: s^2+(r-k)^2<=rho^2, f=a s+b r-c0.
  I b(max(et,0.)),a=g.un,k=g.e*ca,rho2=I(1.)-sqr(g.e)+sqr(k),rho=sqrtI(rho2),c0=I(lam)+g.e*g.nn;
  // A ray from q to Y has the integral ~ (l(q)-c0)/4+(l(Y)-l(q))/5: it is <=0 iff l(Y)<=gq. If this holds on the whole section, every L has integral <=0.
  I lq=a*g.sq,lp=a*g.sp,gq=I(1.25)*c0-I(.25)*lq,gp=I(1.25)*c0-I(.25)*lp,mx=b*k+rho*sqrtI(sqr(a)+sqr(b)); if((mx-gq).b<=0||(mx-gp).b<=0) return true;
  // Otherwise sup = max(0, F(A1*,A2*), triangles (q,p,Y)), F(A1,A2)=G1(A1)+G2(A2). Triangles have the mean .2(lq+lp)+.6 l(Y); the ones that are not
  // covered by F have l(Y)<=gq or l(Y)<=gp : two conditions (automatic if q,p are below the level)
  if((I(.2)*lp+I(.05)*lq-I(.25)*c0).b>0||(I(.2)*lq+I(.05)*lp-I(.25)*c0).b>0) return false;
  D am=.5*(a.a+a.b),bm=b.a,km=.5*(k.a+k.b),rm=.5*(rho.a+rho.b),H=hypot(am,bm); if(H<1e-9) return lam>1e-6; D A0=atan2(am,bm),x1=(.5*(gp.a+gp.b)-bm*km)/(rm*H),x2=(.5*(gq.a+gq.b)-bm*km)/(rm*H);
  D A2=A0+acos(max(-1.,min(1.,x1))),A1=A0-acos(max(-1.,min(1.,x2))),lim=acos(max(-1.,min(1.,-km/rm))); A2=min(A2,lim); A1=max(A1,-lim); if(A2<=A1) return false;
  I q[2]={g.sq,I(0.)},p[2]={g.sp,I(0.)},S(0.); const I E(-1e-15,1e-15); auto pt=[&](D A,I rad,I*o){ o[0]=rad*(I(sin(A))+E); o[1]=k+rad*(I(cos(A))+E); }; I Y[2]; pt(A2,rho,Y); S=S+tri3(q,p,Y,a,b,c0); I last[2]={Y[0],Y[1]}; D lowl=min(gq.a,gp.a); int MM=lowl<c0.b?4*M:M; D dA=(A2-A1)/MM; I sec=rho/(I(cos(dA/2))+E);
  for(int i=0;i<MM;i++){ I T[2]; pt(A2-dA*(i+.5),sec,T); S=S+tri3(q,last,T,a,b,c0); last[0]=T[0];last[1]=T[1]; } pt(A1,rho,Y); S=S+tri3(q,last,Y,a,b,c0);
  // error: rounding of the exit angles (stationary points), and the part outside of the arc (area <= MM dA^3/20) where f may be negative (f>=lowl-c0-dA^2)
  D err=1e-10+(lowl<c0.b?MM*dA*dA*dA/20*(c0.b-lowl+dA*dA):0.);
  // the data may be intervals: the exit angles belong to their mid values. The derivative of G2 in the angle is r_Y^2 h_Y rho (l(Y)-gp)/5, at most |l(Y)-gp| (r_Y<=1.5, h_Y<=2, rho<=1);
  // with |l(Y(A2))-gp|<=dl for all data, the true exit angle differs by at most 2 dl/(rho H sin x), if dl<=.1 rho H sin^2 x (x=angle to the maximum), otherwise by at most pi
  auto er=[&](D A,I g0)->D{ I s=rho*(I(sin(A))+E),r=k+rho*(I(cos(A))+E),v=a*s+b*r-g0; D dl=max(fabs(v.a),fabs(v.b)),w=(k.b-k.a)+(rho.b-rho.a)+1e-15; if(fabs(A)>=lim*(1-1e-15)) return 3*w*w+(r.b>3*w?3.2*dl:0.); D sx=sin(fabs(A-A0)),RH=rm*H; return dl<=.1*RH*sx*sx?2*dl*dl/(RH*sx):3.2*dl; }; err+=er(A1,gq)+er(A2,gp); return (S+I(err)).b<=0; }
static bool chordOK(const D q[2],const D p[2],const D nu[3],D lam){ Seg g=mkseg(q,p,nu); if(g.sq.a>g.sp.b) swap(g.sq,g.sp); struct Cc{D a,b;}; vector<Cc> st; const D PI=3.14159265358979324; for(int i=0;i<12;i++) st.push_back({PI*i/12,PI*(i+1)/12}); int cnt=0; while(!st.empty()){ Cc c=st.back(); st.pop_back(); if(++cnt>3000) return false; if(cellOK(g,c.a,c.b,lam,24)) continue; if(c.b-c.a<2e-4) return false; D m=.5*(c.a+c.b); st.push_back({c.a,m}); st.push_back({m,c.b}); } return true; }
static D chordM(const D q[2],const D p[2],const D nu[3],D lo=.3,D hi=1.){ if(!chordOK(q,p,nu,hi)) return 9; while(hi-lo>4e-4){ D m=.5*(lo+hi); if(chordOK(q,p,nu,m)) hi=m; else lo=m; } return hi; }
