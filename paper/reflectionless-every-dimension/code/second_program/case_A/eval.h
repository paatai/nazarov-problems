// Curated by Paata Ivanisvili
#pragma once
#include <array>
#include "model.h"
// F on (u,theta,s) in balls; co, si = enclosures of cos, sin on the theta-ball. O=1: value and gradient, O=2: also Hessian.
template<int O> static J<double> evalF(const Model&M,int reg,B1 u,B1 co,B1 si){
  typedef YJ<double> Y; typedef J<double> JD; const SJ<double>&al=M.al[reg];
  B1 r=bexp(u),yc=r*co,rs=r*si,r2=r*r,rho2v=rs*rs,z0=pt(0);
  Y Yv={yc,{yc,-rs},{yc,-rs,-yc}}, R2={r2,{2.0*r2,z0},{4.0*r2,z0,z0}}, rho2={rho2v,{2.0*rho2v,2.0*(rs*yc)},{4.0*rho2v,4.0*(rs*yc),2.0*(yc*yc-rho2v)}}, Lu={2.0*u,{pt(2),z0},{z0,z0,z0}};
  auto addk=[](Y a,double k){a.v=addc(a.v,k); return a;};
  Y y1,y1x,X,Y2,lx,l2; double sh;
  if(reg==0){y1x=Yv; y1=addk(Yv,1); X=R2; Y t=yadd<O>(yscale<O>(Yv,2.0),R2); Y2=addk(t,1); lx=Lu; l2=ylog1p<O>(t); sh=0;}
  else {y1=Yv; y1x=addk(Yv,-1); Y t=yadd<O>(yscale<O>(Yv,-2.0),R2); X=addk(t,1); lx=ylog1p<O>(t); Y2=R2; l2=Lu; sh=-2;}
  JD lN={al.v*u,{al.v,z0,al.d*u},{z0,z0,al.d,z0,z0,z0}}, lNf,lNq;
  if(reg==0){SJ<double> k={2.0*(pt(1)-M.n0.v)-pt(2),pt(-2),z0}; k.v=-2.0*M.n0.v; lNf={k.v*u,{k.v,z0,k.d*u},{z0,z0,k.d,z0,z0,z0}}; lNq=jzero(1.0);}
  else {lNf=jadd<O>(lN,ys<O>(lx,M.mp)); lNq=jadd<O>(lN,ys<O>(lx,M.mq));}
  JD Nf=jexp<O>(lNf),Nq=jexp<O>(lNq); Y iX=yinv<O>(X);
  auto fH=[&](bool P){JD h=jzero(1.0); for(auto&c:M.H){Y a; if(!P){Y d=y1; d.v=d.v-c[1]; a=yadd<O>(ymul<O>(d,d),rho2); a.v=a.v+c[2];} else {a=addk(yadd<O>(yscale<O>(y1,-2.0*c[1]),yscale<O>(Y2,c[1]*c[1]+c[2])),1);}
      JD t=jexp<O>(ys<O>(ylog<O>(a),M.mq)); h=jadd<O>(h,jmulS<O>(t,sconst(c[0])));} return h;};
  JD Hy=fH(false);
  // ---- the pairs ----
  int n=M.n,i1=0; double Xlo=X.v.c-X.v.r,Xhi=X.v.c+X.v.r; while(i1<n&&M.Tmax[i1]<=0.25*Xlo) i1++; int i2=i1; while(i2<n&&M.Tmin[i2]<4*Xhi) i2++;
  YJ<vd> VX=bcY(X),ViX=bcY(iX),Vyx=bcY(y1x),VY=bcY(Yv),Vr=bcY(rho2); J<vd> VlN=bcJ(lN),VlNq=bcJ(lNq); SJ<vd> mq=bcS(M.mq),mp=bcS(M.mp),po=bcS(M.po4q),po2=bcS(2.0*M.po4q); B8 Vu=bc(u),Nv=bc(bexp(lN.v)),Nqv=bc(Nq.v); vd zv=set1(0);
  J<vd> A0=jzero(zv),A5=A0,A6=A0,AI=A0,AII=A0;
  auto psiP=[&](const J<vd>&ph,const J<vd>&mu,Ball<vd> P){J<vd> t=jadd<O>(ph,mu); return jexplike<O>(t,P,P);};
  for(int i=0;i<i1;i++){ // class II: T <= X/4
    YJ<vd> kp=yscale<O>(ViX,M.T[i]), om=ysub<O>(kp,yscale<O>(ymul<O>(Vyx,ViX),2.0*M.zx[i])); YJ<vd> o1=om; o1.v=addc(om.v,1.0); YJ<vd> iO=yinv<O>(o1);
    J<vd> ph=ys<O>(ylog1p<O>(om),mq),E0=jexpm1<O>(ph); YJ<vd> k1=yscale<O>(kp,-1.0); k1.v=addc(k1.v,1.0); YJ<vd> R=yscale<O>(ymul<O>(k1,iO),0.25);
    J<vd> Rm=addS<O>(ys<O>(yscale<O>(R,-1.0),SJ<vd>{{set1(1),zv},{zv,zv},{zv,zv}}),po); YJ<vd> q0=yadd<O>(ymul<O>(R,om),yscale<O>(kp,0.25)); J<vd> V=addY<O>(jmul<O>(E0,Rm),q0);
    J<vd> P=psiP(ph,VlNq,Nqv*addc(E0.v,1.0)); AII=jadd<O>(AII,jmulS<O>(V,M.C2[i]));
    J<vd> Rp=addS<O>(ys<O>(R,SJ<vd>{{set1(1),zv},{zv,zv},{zv,zv}}),po); A6=jadd<O>(A6,jmulS<O>(jmul<O>(P,Rp),M.W[i])); A0=jadd<O>(A0,jmulS<O>(P,M.C7[i])); A5=jadd<O>(A5,jmulS<O>(P,M.C5[i]));}
  for(int i=i1;i<i2;i++){ // class III
    YJ<vd> d1=VY,sp=VY; Ball<vd> za=(reg==0)?M.zx[i]:M.z[i]; d1.v=VY.v-za; sp.v=addc(VY.v+za,sh); YJ<vd> D2=yadd<O>(ymul<O>(d1,d1),Vr),De=yadd<O>(ymul<O>(d1,sp),Vr); D2.v=D2.v+M.b[i]; De.v=De.v-M.b[i];
    YJ<vd> iD=yinv<O>(D2),R=yscale<O>(ymul<O>(De,iD),0.25); YJ<vd> LD=ycomp<O>(D2,blog(D2.v),iD.v,-(iD.v*iD.v)); J<vd> P=jexp<O>(jadd<O>(VlN,ys<O>(LD,mq)));
    J<vd> F0=jexpm1<O>(ys<O>(ylog1p<O>(yscale<O>(De,M.iT[i])),mp)); J<vd> Rp=addS<O>(ys<O>(R,SJ<vd>{{set1(1),zv},{zv,zv},{zv,zv}}),po); J<vd> G=addS<O>(jmul<O>(F0,Rp),po2);
    A0=jadd<O>(A0,jmul<O>(P,addS<O>(jmulS<O>(G,M.C2[i]),M.C7[i]))); A5=jadd<O>(A5,jmulS<O>(P,M.C5[i]));}
  for(int i=i2;i<n;i++){ // class I: T >= 4X
    YJ<vd> kp=yscale<O>(VX,M.iT[i]), om=ysub<O>(kp,yscale<O>(Vyx,2.0*(M.zx[i]*M.iT[i]))); YJ<vd> o1=om; o1.v=addc(om.v,1.0); YJ<vd> iO=yinv<O>(o1);
    YJ<vd> L=ylog1p<O>(om); J<vd> ph=ys<O>(L,mq),E0=jexpm1<O>(ph); YJ<vd> k1=yscale<O>(kp,-1.0); k1.v=addc(k1.v,1.0); YJ<vd> R=yscale<O>(ymul<O>(k1,iO),0.25);
    J<vd> Rm=addS<O>(ys<O>(yscale<O>(R,-1.0),SJ<vd>{{set1(1),zv},{zv,zv},{zv,zv}}),po); // R = (1/4)(T-X)/D^2, V = E0(p/4q-R)+R om+kp/4
    YJ<vd> q0=yadd<O>(ymul<O>(R,om),yscale<O>(kp,0.25)); J<vd> V=addY<O>(jmul<O>(E0,Rm),q0);
    J<vd> mu=VlN; mu.v=mu.v+mq.v*M.lT[i]; mu.g[2]=mu.g[2]+mq.d*M.lT[i]; J<vd> P=psiP(ph,mu,Nv*M.Tq[i].v*addc(E0.v,1.0));
    AI=jadd<O>(AI,jmulS<O>(V,M.C1[i])); J<vd> t=addS<O>(ys<O>(R,M.C2[i]),M.C4[i]); A0=jadd<O>(A0,jmul<O>(P,t)); A5=jadd<O>(A5,jmulS<O>(P,M.C5[i]));}
  JD F=hsumJ(A0,O); F=jadd<O>(F,jmul<O>(hsumJ(A5,O),Hy)); if(i1>0) F=jadd<O>(F,jmul<O>(hsumJ(A6,O),jexp<O>(ys<O>(lx,M.mp))));
  F=jadd<O>(F,jmul<O>(hsumJ(AI,O),Nf)); if(i1>0) F=jadd<O>(F,jmul<O>(hsumJ(AII,O),Nq));
  SJ<double> n4=-1.0*(M.n0*M.i4q); auto sdiff=[&](const SJ<double>&a,const SJ<double>&b){return a+(-1.0)*b;};
  F=jadd<O>(F,jmulS<O>(Nq,n4*sdiff(M.s2[n],M.s2[i1]))); F=jadd<O>(F,jmulS<O>(Nf,n4*M.s1[i2]));
  // ---- (S3), closed form ----
  { Y v=yscale<O>(X,inv(M.T0)),iv=yscale<O>(iX,M.T0),lv=lx; lv.v=lx.v-M.lT0; Y L1=ylog1p<O>(iv),L2=ylog1p<O>(v); JD t1=jexpm1<O>(ys<O>(L1,M.mq)),t2=jexpm1<O>(ys<O>(L2,M.mq)); SJ<double> k={-M.n0.v,pt(-1),pt(0)};
    JD F3=jadd<O>(jscale<O>(t1,-1.0),jmul<O>(jexp<O>(ys<O>(lv,k)),t2)); F=jadd<O>(F,jmulS<O>(jmul<O>(F3,Nq),M.cS3*sconst(M.wT2)));
    SJ<double> q1={0.5*M.n0.v,pt(0.5),pt(0)}; JD t3=jexpm1<O>(ys<O>(L1,q1)); JD NJ=jmulS<O>(jmul<O>(jmul<O>(ys<O>(X,sconst(pt(1))),t3),Nq),sinv(q1)*M.i4q*sconst(M.wT2)); F=jadd<O>(F,jmul<O>(NJ,addS<O>(Hy,M.H1m))); }
  // ---- -N g - kap N phi ----
  { JD G1=jexpm1<O>(ys<O>(l2,0.5*M.e)); F=jadd<O>(F,jmulS<O>(jmul<O>(Nf,G1),-1.0*M.n0)); SJ<double> s4={-0.5*M.al[1].v,pt(-0.25),pt(0)}; JD N2; if(reg==1){N2=jzero(1.0); N2.v=pt(1);} else N2=jexp<O>(jadd<O>(lN,ys<O>(l2,s4)));
    F=jadd<O>(F,jscale<O>(jmul<O>(N2,fH(true)),-1.0)); F=jadd<O>(F,jmulS<O>(Nq,-2.0*(M.i4q*sconst(M.kap)))); }
  return F;}
struct Box{double u,hu,t,ht;};
static inline double lo(B1 a){return a.c-a.r;} static inline double mag(B1 a){return std::fabs(a.c)+a.r;}
// lower bound of F on the box; dir = best direction for a subdivision
static double lowerBound(const Model&Mc,const Model&Mb,double hs,int reg,const Box&B,int&dir,double*val=nullptr){
  double s,c; sincos_pt(B.t,s,c); B1 co={c,1e-14},si={s,1e-14}; J<double> F1=evalF<1>(Mc,reg,pt(B.u),co,si);
  B1 cb={c,(B.ht*(std::fabs(s)+0.5*B.ht)+1e-14)*INFL},sb={s,(B.ht*(std::fabs(c)+0.5*B.ht)+1e-14)*INFL}; J<double> F2=evalF<2>(Mb,reg,B1{B.u,B.hu},cb,sb);
  double h[3]={B.hu,B.ht,hs}; double L=lo(F1.v); if(val)*val=F1.v.c; double part[3]={0,0,0};
  for(int i=0;i<3;i++) part[i]+=h[i]*mag(F1.g[i]); int id[3]={0,3,5}; for(int i=0;i<3;i++) {double x=-lo(F2.h[id[i]]); part[i]+=0.5*h[i]*h[i]*(x<=0?0.0:(x<1e300?x:INFINITY));} // NaN and infinity give infinity
  double m01=h[0]*h[1]*mag(F2.h[1]),m02=h[0]*h[2]*mag(F2.h[2]),m12=h[1]*h[2]*mag(F2.h[4]); double tot=part[0]+part[1]+part[2]+m01+m02+m12;
  if(tot<1e100) dir=(part[0]+0.5*(m01+m02)>=part[1]+0.5*(m01+m12))?0:1; else dir=B.hu>=B.ht?0:1; double R=L-tot*(1+1e-12)-1e-15*std::fabs(L); return R==R?R:-INFINITY;}
