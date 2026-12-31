// Curated by Paata Ivanisvili
// (1) F from the definition (3.1) in quadruple precision against the point enclosures (S^- <= S <= S^-+small); (2) random points of random boxes against the certified bound and the Hessian enclosure.
#include "eval2.h"
#include <quadmath.h>
typedef __float128 Q;
static Q kq(const Data&D,Q z,Q b,Q Qe){Q h=0; for(auto&c:D.k) h+=(Q)c[0]*powq((z-(Q)c[1])*(z-(Q)c[1])+b+(Q)c[2],-Qe); return h;}
static Q Fdef(const Data&D,int K,int reg,Q u,Q t,Q s){ Q p=(s+1)/2,q=(3-s)/2,n0=s-1,e=(3*s-4)/2,Qe=2-s,dl=1-s; Q r=expq(u),rho=r*sinq(t),x1=reg==0?r*cosq(t):r*cosq(t)-1,y1=reg==0?1+r*cosq(t):r*cosq(t); Q X=reg==0?r*r:x1*x1+rho*rho,Y2=reg==0?y1*y1+rho*rho:r*r;
  Q ky=kq(D,y1,rho*rho,Qe),fy=powq(X,-p),Xq=powq(X,-q),S=0,Yd=powq(Y2,dl/2);
  auto add=[&](Q z,Q zx,Q b,Q w){Q T=zx*zx+b,f=powq(T,-p),D2=(reg==0?(x1-zx)*(x1-zx):(y1-z)*(y1-z))+rho*rho+b,P=powq(D2,-q); Q dT=(reg==0?(x1-zx)*(x1+zx):(y1-z)*(y1+z-2))+rho*rho-b;
    Q A=(fy-f)*dT*P/D2/4+p/(4*q)*(fy+f)*P-n0/(4*q)*(fy*powq(T,-q)+f*Xq)+(ky+kq(D,z,b,Qe))/2*Yd*powq(z*z+b,dl/2)*powq(D2,-Qe); S+=2*w*A;};
  for(auto&a:D.P){Q dx=a[1],b=a[2],w=a[3]; if(a[0]==1) add(1+dx,dx,b,w); else {Q R2=dx*dx+b; w*=powq(R2,R2<1?-(s-(Q)D.sm)/4:-(s-(Q)D.sm)/2); add(dx,dx-1,b,w);}}
  for(int j=0;j<K;j++){Q h=(Q)D.h0*powq((Q)D.r,j); if(D.wa!=0) add(0,-1,h*h,(Q)D.wa*powq(h,2-s/2));}
  Q T0=D.T0,v=X/T0,B2=v*powq(1+v,-q)-powq(v,q-1)*powq(1+v,-q)-powq(v,1-q)+powq(v,q-1); S+=-2*(Q)D.wT*B2/(2*q*X);
  // second part of (S3): Gauss-Legendre in tau (5 points on 40 pieces, substitution tau=T0 x^4)
  static const double gx[5]={0,0.5384693101056831,-0.5384693101056831,0.9061798459386640,-0.9061798459386640},gw[5]={0.5688888888888889,0.4786286704993665,0.4786286704993665,0.2369268850561891,0.2369268850561891};
  Q J=0; for(int m=0;m<40;m++) for(int g=0;g<5;g++){Q x=(m+(1+(Q)gx[g])/2)/40,tau=T0*x*x*x*x; J+=(Q)gw[g]/80*4*x*x*x*T0*(ky+kq(D,1,tau,Qe))/2*Yd*powq(1+tau,dl/2)*powq(X+tau,-Qe);} S+=2*(Q)D.wT*J;
  Q Pk=0; for(auto&c:D.k) Pk+=(Q)c[0]*powq(1-2*(Q)c[1]*y1+((Q)c[1]*(Q)c[1]+(Q)c[2])*Y2,-Qe);
  S-=(Q)D.g1*n0*(powq(Y2,e/2)-1)*fy+(Q)D.g2*powq(Y2,-s/4)*Pk+(Q)D.k1*Xq/(2*q)+(Q)D.k2*Yd*powq(X,-Qe);
  return S*(reg==0?powq(X,q):reg==1?powq(Y2,s/4):reg==2?powq(Y2,q):powq(Y2,(s-1)/2));}
int main(int ac,char**av){ Data D=readData(av[1]); srand48(atoi(av[2])); int zr=D.wa==0?3:1; int rg[3]={0,zr,2}; double L_[4]={-30,-20,-0.7,-20},H_[4]={-0.7,-0.7,15,-0.7}; int bad=0,n1=0,bad2=0,n2=0; double mr=0,md=0;
  for(int i=0;i<150;i++){int reg=rg[i%3]; double u=L_[reg]+drand48()*(H_[reg]-L_[reg]),t=drand48()*3.14,s=D.sm+(2*drand48()-1)*D.hw; Model M; M.build(D,s,0,99); double si,co; sincos_pt(t,si,co); J<double> F=evalF<2>(M,reg,pt(u),B1{co,1e-14},B1{si,1e-14}); Q f=Fdef(D,99,reg,u,t,s); double d=(double)(f-(Q)F.v.c),sl=1e-7*(1+std::fabs(F.v.c)); n1++; if(!(d>=-F.v.r&&d<=F.v.r+sl)) bad++; md=std::max(md,d-F.v.r); if(d<0) mr=std::max(mr,-d/F.v.r);}
  printf("(1) %d points: outside %d, max(S-S^-) = %.2e, max negative deviation/radius = %.3f | ",n1,bad,md,mr);
  for(int i=0;i<90;i++){int reg=rg[i%3]; double u=L_[reg]+drand48()*(H_[reg]-L_[reg]),t=0.02+drand48()*3.1,h=0.02*std::pow(0.1,drand48()),hs=0.00125*drand48(),sc=D.sm+(2*drand48()-1)*D.hw*0.8; Model Mc,Mb; Mc.build(D,sc,0,99); Mb.build(D,sc,hs,99); int dir; double L=lowerBound(Mc,Mb,hs,reg,Box{u,h,t,h},dir); if(!(L>-1e300)) continue; double si,co; sincos_pt(t,si,co); B1 cb={co,h*(std::fabs(si)+0.5*h)+1e-14},sb={si,h*(std::fabs(co)+0.5*h)+1e-14}; J<double> E=evalF<2>(Mb,reg,B1{u,h},cb,sb);
    for(int k=0;k<12;k++){double a=2*drand48()-1,b=2*drand48()-1,c=2*drand48()-1; if(k<8){a=(k&1)?1:-1;b=(k&2)?1:-1;c=(k&4)?1:-1;} Model M; M.build(D,sc+c*hs,0,99); double s1,c1; sincos_pt(t+b*h,s1,c1); J<double> F=evalF<2>(M,reg,pt(u+a*h),B1{c1,1e-14},B1{s1,1e-14}); n2++; bool ok=F.v.c+F.v.r>=L; for(int m=0;m<6;m++) ok=ok&&std::fabs(F.h[m].c-E.h[m].c)<=E.h[m].r+F.h[m].r; for(int m=0;m<3;m++) ok=ok&&std::fabs(F.g[m].c-E.g[m].c)<=E.g[m].r+F.g[m].r; if(!ok) bad2++;}}
  printf("(2) %d points in boxes, violations %d\n",n2,bad2);}
