// Curated by Paata Ivanisvili
// Three planar computations for almost degenerate triangles (Section 6 of the report), both with Lemma P.
// (F2) L in the unit half disc, [-1,kap]x0 in L, kap=.99499, density r^2: sup mean of a s+sqrt(1-a^2) r <= .68877 (< c_4 cos .05) for .15<=|a|<=1.
// (F3) Lambda(.0200027,a,sqrt(1-a^2)) <= .6896 (< c_4) for .43<=a<=1 (.0200027 > tan .02).
// (C3) x=tan xi, .02<=xi<=.05, 0<=phi<=63 deg, |a|<=.2: sup_psi Lambda(x cos psi,a,V cos(psi-phi)) - x V cos phi < .68964 (< c_4), V=sqrt(1-a^2).
#include "chord.h"
#include <cstdio>
// every convex L with (sq,0),(sp,0) in L in {r>=0, s^2+(r-k)^2<=rho^2} has the mean of a s+b r (density r^2) at most c0, b>=0. Same steps as cellOK in chord.h
static bool planarOK(D aa,I b,I k,I rho,D s1,D s2,I c0,int M){ I a(aa),lq=a*I(s1),lp=a*I(s2),gq=I(1.25)*c0-I(.25)*lq,gp=I(1.25)*c0-I(.25)*lp,mx=b*k+rho*sqrtI(sqr(a)+sqr(b)); if((mx-gq).b<=0||(mx-gp).b<=0) return true;
  if((I(.2)*lp+I(.05)*lq-I(.25)*c0).b>0||(I(.2)*lq+I(.05)*lp-I(.25)*c0).b>0) return false;
  D bm=b.a,km=.5*(k.a+k.b),rm=.5*(rho.a+rho.b),H=hypot(aa,bm); D A0=atan2(aa,bm),x1=(.5*(gp.a+gp.b)-bm*km)/(rm*H),x2=(.5*(gq.a+gq.b)-bm*km)/(rm*H);
  D A2=A0+acos(max(-1.,min(1.,x1))),A1=A0-acos(max(-1.,min(1.,x2))),lim=acos(max(-1.,min(1.,-km/rm))); A2=min(A2,lim); A1=max(A1,-lim); if(A2<=A1) return false;
  I q[2]={I(s1),I(0.)},p[2]={I(s2),I(0.)},S(0.); const I E(-1e-15,1e-15); auto pt=[&](D A,I rad,I*o){ o[0]=rad*(I(sin(A))+E); o[1]=k+rad*(I(cos(A))+E); }; I Y[2]; pt(A2,rho,Y); S=S+tri3(q,p,Y,a,b,c0); I last[2]={Y[0],Y[1]}; D lowl=min(gq.a,gp.a); int MM=lowl<c0.b?4*M:M; D dA=(A2-A1)/MM; I sec=rho/(I(cos(dA/2))+E);
  for(int i=0;i<MM;i++){ I T[2]; pt(A2-dA*(i+.5),sec,T); S=S+tri3(q,last,T,a,b,c0); last[0]=T[0];last[1]=T[1]; } pt(A1,rho,Y); S=S+tri3(q,last,Y,a,b,c0);
  D err=1e-10+(lowl<c0.b?MM*dA*dA*dA/20*(c0.b-lowl+dA*dA):0.); return (S+I(err)).b<=0; }
static long cnt=0;
static bool nodeC3(D x2,D x1,D t,D ph,D S,D t0){ // direction (t,cos ph,sin ph); target .68964 sqrt(1+t0^2)/S
  I c0=I(.68964)*sqrtI(I(1.)+sqr(I(t0)))/I(S)+I(x1)*(I(cos(ph))+I(-1e-15,1e-15)); struct Cc{D a,b;}; vector<Cc> st; const D PI=3.14159265358979324; for(int i=0;i<8;i++) st.push_back({PI*i/8,PI*(i+1)/8}); int n=0;
  while(!st.empty()){ Cc c=st.back(); st.pop_back(); if(++n>400) return false; cnt++; D eps=max(0.,x2*(cos(c.a)+1e-15)); D lo=c.a-ph,hi=c.b-ph; D et=(lo<=0&&hi>=0)?1.:max(cos(lo),cos(hi)); et=max(0.,et+1e-15); I k(eps),rho=sqrtI(I(1.)+sqr(k)); if(planarOK(t,I(et),k,rho,-1.,1.,c0,24)) continue; if(c.b-c.a<1e-3) return false; D m=.5*(c.a+c.b); st.push_back({c.a,m}); st.push_back({m,c.b}); } return true; }
static bool cellC3(D x1,D x2,D t0,D t1,D p0,D p1){ D S=1/cos(.5*(p1-p0))+1e-14; return nodeC3(x2,x1,t1,p0,S,t0)&&nodeC3(x2,x1,t1,p1,S,t0); }
int main(){ // F2
  for(int sg=1;sg>=-1;sg-=2){ D x=asin(.15)-1e-9,X=1.5707963267948966; long n=0; while(x<X){ D d=3e-2; for(;;){ D y=min(X,x+d),lam=.68877*cos(.5*(y-x)+1e-9)-1e-12; if(planarOK(sg*sin(x),I(max(0.,cos(x))),I(0.),I(1.),-1.,.99499,I(lam),200)&&planarOK(sg*sin(y),I(max(0.,cos(y))),I(0.),I(1.),-1.,.99499,I(lam),200)) break; d*=.5; if(d<1e-6){ printf("F2 FAIL at a=%.6f\n",sg*sin(x)); return 1; } } n++; x=min(X,x+d); } printf("(F2) proved for a of sign %+d: %ld intervals\n",sg,n); }
  { D x=asin(.43)-1e-9,X=1.5707963267948966; long n=0; I k(.0200027),rho=sqrtI(I(1.)+sqr(k)); while(x<X){ D d=3e-2; for(;;){ D y=min(X,x+d),lam=.6896*cos(.5*(y-x)+1e-9)-1e-12; if(planarOK(sin(x),I(max(0.,cos(x))),k,rho,-1.,1.,I(lam),200)&&planarOK(sin(y),I(max(0.,cos(y))),k,rho,-1.,1.,I(lam),200)) break; d*=.5; if(d<1e-6){ printf("F3 FAIL at a=%.6f\n",sin(x)); return 1; } } n++; x=min(X,x+d); } printf("(F3) proved: %ld intervals\n",n); }
  struct B{D v[6];int d;}; vector<B> st; D X1=tan(.02)-1e-12,X2=tan(.05)+1e-12,TT=.2042,PH=63*3.14159265358979324/180+1e-9; int nx=16,nt=10,np=10; for(int i=0;i<nx;i++)for(int j=0;j<nt;j++)for(int k=0;k<np;k++) st.push_back({{X1+(X2-X1)*i/nx,X1+(X2-X1)*(i+1)/nx,TT*j/nt,TT*(j+1)/nt,PH*k/np,PH*(k+1)/np},0}); long n=0; 
  while(!st.empty()){ B b=st.back(); st.pop_back(); n++; if(cellC3(b.v[0],b.v[1],b.v[2],b.v[3],b.v[4],b.v[5])) continue; if(b.d>=15){ printf("C3 FAIL x %.5f t %.4f phi %.4f\n",b.v[0],b.v[2],b.v[4]); return 1; } D w[3]={(b.v[1]-b.v[0])*.6,(b.v[3]-b.v[2])*(.05+b.v[3]),(b.v[5]-b.v[4])*(b.v[5]-b.v[4])*.15}; int m=0; for(int i=1;i<3;i++) if(w[i]>w[m]) m=i; D mid=.5*(b.v[2*m]+b.v[2*m+1]); B l=b,r=b; l.d=r.d=b.d+1; l.v[2*m+1]=mid; r.v[2*m]=mid; st.push_back(l); st.push_back(r); }
  printf("(C3) proved: %ld cells, %ld planar problems\n",n,cnt); }
