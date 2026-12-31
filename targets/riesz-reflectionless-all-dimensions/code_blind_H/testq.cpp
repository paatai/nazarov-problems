// Curated by Paata Ivanisvili
// Tests: (1) values from the definition in quadruple precision lie in the point enclosures; (2) F at random points of random boxes is >= the certified lower bound and the Hessian lies in the box enclosure.
#include <array>
#include "eval.h"
#include <quadmath.h>
typedef __float128 Q;
static Q Fdef(const Data&D,int reg,Q u,Q t,Q s){ Q p=(s+1)/2,q=(3-s)/2,n0=s-1,e=(3*s-4)/2; Q r=expq(u),y1,rho=r*sinq(t); if(reg==0) y1=1+r*cosq(t); else y1=r*cosq(t);
  Q x1=(reg==0)?r*cosq(t):y1-1; Q X=x1*x1+rho*rho,Y2=y1*y1+rho*rho; if(reg==0) X=r*r; else Y2=r*r;
  auto H=[&](Q z,Q b){Q h=0; for(auto&c:D.H) h+=(Q)c[0]*powq((z-(Q)c[1])*(z-(Q)c[1])+b+(Q)c[2],-q); return h;}; Q Hy=H(y1,rho*rho),fy=powq(X,-p),Xq=powq(X,-q),S=0;
  auto add=[&](Q z,Q zx,Q b,Q w){Q T=zx*zx+b,f=powq(T,-p),D2=(x1-zx)*(x1-zx)+rho*rho+b,P=powq(D2,-q); if(reg!=0) {D2=(y1-z)*(y1-z)+rho*rho+b;P=powq(D2,-q);}
    Q A=(fy-f)*(X-T)*P/D2/4+p/(4*q)*(fy+f)*P-n0/(4*q)*(fy*powq(T,-q)+f*Xq)+(Hy+H(z,b))*P/(4*q); S+=2*w*A;};
  for(auto&a:D.P){Q dx=a[1],b=a[2],w=a[3]; if(a[0]==1) add(1+dx,dx,b,w); else {Q R2=dx*dx+b; w*=powq(R2,R2<1?-3*(s-(Q)D.sm)/4:-(s-(Q)D.sm)/2); add(dx,dx-1,b,w);}}
  for(int k=0;k<99;k++){Q h=(Q)D.h0*powq((Q)D.r,k); add(0,-1,h*h,(Q)D.wa*powq(h,3-3*s/2));}
  Q T0=D.T0,v=X/T0,B2=v*powq(1+v,-q)-powq(v,q-1)*powq(1+v,-q)-powq(v,1-q)+powq(v,q-1); S+=-2*(Q)D.wT*B2/(2*q*X); S+=2*(Q)D.wT*(Hy+H(1,T0))*(powq(X+T0,1-q)-powq(X,1-q))/(1-q)/(4*q);
  Q P=0; for(auto&c:D.H) P+=(Q)c[0]*powq(1-2*(Q)c[1]*y1+((Q)c[1]*(Q)c[1]+(Q)c[2])*Y2,-q); S-=n0*(powq(Y2,e/2)-1)*fy+powq(Y2,-s/4)*P; S-=(Q)D.kap*Xq/(2*q);
  return S*(reg==1?powq(Y2,s/4):powq(reg==0?X:Y2,q));}
int main(int ac,char**av){ srand48(atoi(av[2])); Data D=readData(av[1]); int bad=0,n1=0,bad2=0,n2=0; double mr=0; double lo_[3]={-25,-18,-0.7},hi_[3]={-0.7,-0.7,12};
  for(int i=0;i<300;i++){int reg=i%3; double u=lo_[reg]+drand48()*(hi_[reg]-lo_[reg]),t=drand48()*3.14,s=D.sm+(drand48()-0.5)*2*D.hw; if(s<4.0/3)s=1.334; Model M; M.build(D,s,0,99); double si,co; sincos_pt(t,si,co); J<double> F=evalF<2>(M,reg,pt(u),B1{co,1e-14},B1{si,1e-14}); Q f=Fdef(D,reg,u,t,s); double d=(double)fabsq(f-(Q)F.v.c); n1++; if(!(d<=F.v.r)) bad++; mr=std::max(mr,d/F.v.r);}
  printf("(1) %d points, outside of the enclosure: %d, max |error|/radius = %.3f\n",n1,bad,mr);
  for(int i=0;i<150;i++){int reg=i%3; double u=lo_[reg]+drand48()*(hi_[reg]-lo_[reg]),t=0.02+drand48()*3.1,h=0.02*std::pow(0.1,drand48()),hs=0.00125*drand48(),sc=D.sm+(drand48()-0.5)*D.hw; Model Mc,Mb; Mc.build(D,sc,0,99); Mb.build(D,sc,hs,99); int dir; Box B{u,h,t,h}; double L=lowerBound(Mc,Mb,hs,reg,B,dir); if(!(L>-1e300)) continue; double si,co; sincos_pt(t,si,co); B1 cb={co,h*(std::fabs(si)+0.5*h)+1e-14},sb={si,h*(std::fabs(co)+0.5*h)+1e-14}; J<double> E=evalF<2>(Mb,reg,B1{u,h},cb,sb);
    for(int k=0;k<12;k++){double a=2*drand48()-1,b=2*drand48()-1,c=2*drand48()-1; if(k<8){a=(k&1)?1:-1;b=(k&2)?1:-1;c=(k&4)?1:-1;} Model M; M.build(D,sc+c*hs,0,99); double s1,c1; sincos_pt(t+b*h,s1,c1); J<double> F=evalF<2>(M,reg,pt(u+a*h),B1{c1,1e-14},B1{s1,1e-14}); n2++; bool ok=F.v.c+F.v.r>=L; for(int m=0;m<6;m++) ok=ok&&std::fabs(F.h[m].c-E.h[m].c)<=E.h[m].r+F.h[m].r; for(int m=0;m<3;m++) ok=ok&&std::fabs(F.g[m].c-E.g[m].c)<=E.g[m].r+F.g[m].r; if(!ok) bad2++;}}
  printf("(2) %d points in boxes, violations: %d\n",n2,bad2);}
