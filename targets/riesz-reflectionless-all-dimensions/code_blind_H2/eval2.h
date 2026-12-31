// Curated by Paata Ivanisvili
// Text H2: enclosure of F = N*S^-(y;s) and its derivatives in (u,theta,s). Regions: 0: y=x+e^u(cos,sin), N=|y-x|^{2q}; 1: y=e^u(cos,sin), N=|y|^{s/2};
// 2: the same y, N=|y|^{2q}; 3: the same y, N=|y|^{s-1}. S^- <= S: in the second part of (S3) the slowly varying factor is replaced by a constant (model2.h).
#pragma once
#include "model2.h"
template<int O> static J<double> evalF(const Model&M,int reg,B1 u,B1 co,B1 si){
  typedef YJ<double> Y; typedef J<double> JD; const SJ<double>&al=M.al[reg]; B1 r=bexp(u),yc=r*co,rs=r*si,r2=r*r,rho2v=rs*rs,z0=pt(0);
  Y Yv={yc,{yc,-rs},{yc,-rs,-yc}}, R2={r2,{2.0*r2,z0},{4.0*r2,z0,z0}}, rho2={rho2v,{2.0*rho2v,2.0*(rs*yc)},{4.0*rho2v,4.0*(rs*yc),2.0*(yc*yc-rho2v)}}, Lu={2.0*u,{pt(2),z0},{z0,z0,z0}};
  auto addk=[](Y a,double k){a.v=addc(a.v,k); return a;}; Y y1,y1x,X,Y2,lx,l2; double sh;
  if(reg==0){y1x=Yv; y1=addk(Yv,1); X=R2; Y t=yadd<O>(yscale<O>(Yv,2.0),R2); Y2=addk(t,1); lx=Lu; l2=ylog1p<O>(t); sh=0;}
  else {y1=Yv; y1x=addk(Yv,-1); Y t=yadd<O>(yscale<O>(Yv,-2.0),R2); X=addk(t,1); lx=ylog1p<O>(t); Y2=R2; l2=Lu; sh=-2;}
  JD lN={al.v*u,{al.v,z0,al.d*u},{z0,z0,al.d,z0,z0,z0}}, lNf,lNq;
  if(reg==0){SJ<double> k={-2.0*M.n0.v,pt(-2),z0}; lNf={k.v*u,{k.v,z0,k.d*u},{z0,z0,k.d,z0,z0,z0}}; lNq=jzero(1.0);} else {lNf=jadd<O>(lN,ys<O>(lx,M.mp)); lNq=jadd<O>(lN,ys<O>(lx,M.mq));}
  JD lM=jadd<O>(lN,ys<O>(l2,0.5*M.dl)); JD Nf=jexp<O>(lNf),Nq=jexp<O>(lNq); Y iX=yinv<O>(X);
  auto fk=[&](bool P){JD h=jzero(1.0); for(auto&c:M.k){Y a; if(!P){Y d=y1; d.v=d.v-c[1]; a=yadd<O>(ymul<O>(d,d),rho2); a.v=a.v+c[2];} else a=addk(yadd<O>(yscale<O>(y1,-2.0*c[1]),yscale<O>(Y2,c[1]*c[1]+c[2])),1);
      h=jadd<O>(h,jmulS<O>(jexp<O>(ys<O>(ylog<O>(a),M.mQ)),sconst(c[0])));} return h;};
  JD Ky=fk(false);
  int n=M.n,i1=0; double Xlo=X.v.c-X.v.r,Xhi=X.v.c+X.v.r; while(i1<n&&M.Tmax[i1]<=0.25*Xlo) i1++; int i2=i1; while(i2<n&&M.Tmin[i2]<4*Xhi) i2++;
  YJ<vd> VX=bcY(X),ViX=bcY(iX),Vyx=bcY(y1x),VY=bcY(Yv),Vr=bcY(rho2),Vlx=bcY(lx); J<vd> VlN=bcJ(lN),VlNq=bcJ(lNq),VlM=bcJ(lM); SJ<vd> mq=bcS(M.mq),mp=bcS(M.mp),mQ=bcS(M.mQ),po=bcS(M.po4q),po2=bcS(2.0*M.po4q); B8 Nv=bc(bexp(lN.v)),Nqv=bc(Nq.v); vd zv=set1(0);
  J<vd> A0=jzero(zv),A6=A0,AI=A0,AII=A0,BB=A0,B5=A0; SJ<vd> uno={{set1(1),zv},{zv,zv},{zv,zv}};
  auto second=[&](const YJ<vd>&LD,int i){J<vd> P2=jexp<O>(jadd<O>(VlM,ys<O>(LD,mQ))); BB=jadd<O>(BB,jmulS<O>(P2,M.C8[i])); B5=jadd<O>(B5,jmulS<O>(P2,M.C9[i]));};
  for(int i=0;i<i1;i++){ // class II: T <= X/4
    YJ<vd> kp=yscale<O>(ViX,M.T[i]), om=ysub<O>(kp,yscale<O>(ymul<O>(Vyx,ViX),2.0*M.zx[i])); YJ<vd> o1=om; o1.v=addc(om.v,1.0); YJ<vd> iO=yinv<O>(o1),L=ycomp<O>(om,blog1p(om.v),iO.v,-(iO.v*iO.v));
    J<vd> ph=ys<O>(L,mq),E0=jexpm1<O>(ph); YJ<vd> k1=yscale<O>(kp,-1.0); k1.v=addc(k1.v,1.0); YJ<vd> R=yscale<O>(ymul<O>(k1,iO),0.25);
    J<vd> Rm=addS<O>(ys<O>(yscale<O>(R,-1.0),uno),po); YJ<vd> q0=yadd<O>(ymul<O>(R,om),yscale<O>(kp,0.25)); AII=jadd<O>(AII,jmulS<O>(addY<O>(jmul<O>(E0,Rm),q0),M.C2[i]));
    B8 Pv=Nqv*addc(E0.v,1.0); J<vd> P=jexplike<O>(jadd<O>(ph,VlNq),Pv,Pv); A6=jadd<O>(A6,jmulS<O>(jmul<O>(P,addS<O>(ys<O>(R,uno),po)),M.W[i])); second(yadd<O>(L,Vlx),i);}
  for(int i=i1;i<i2;i++){ // class III
    YJ<vd> d1=VY,sp=VY; B8 za=(reg==0)?M.zx[i]:M.z[i]; d1.v=VY.v-za; sp.v=addc(VY.v+za,sh); YJ<vd> D2=yadd<O>(ymul<O>(d1,d1),Vr),De=yadd<O>(ymul<O>(d1,sp),Vr); D2.v=D2.v+M.b[i]; De.v=De.v-M.b[i];
    YJ<vd> iD=yinv<O>(D2),R=yscale<O>(ymul<O>(De,iD),0.25),LD=ycomp<O>(D2,blog(D2.v),iD.v,-(iD.v*iD.v)); J<vd> P=jexp<O>(jadd<O>(VlN,ys<O>(LD,mq)));
    J<vd> F0=jexpm1<O>(ys<O>(ylog1p<O>(yscale<O>(De,M.iT[i])),mp)); J<vd> G=addS<O>(jmul<O>(F0,addS<O>(ys<O>(R,uno),po)),po2); A0=jadd<O>(A0,jmul<O>(P,jmulS<O>(G,M.C2[i]))); second(LD,i);}
  for(int i=i2;i<n;i++){ // class I: T >= 4X
    YJ<vd> kp=yscale<O>(VX,M.iT[i]), om=ysub<O>(kp,yscale<O>(Vyx,2.0*(M.zx[i]*M.iT[i]))); YJ<vd> o1=om; o1.v=addc(om.v,1.0); YJ<vd> iO=yinv<O>(o1),L=ycomp<O>(om,blog1p(om.v),iO.v,-(iO.v*iO.v));
    J<vd> ph=ys<O>(L,mq),E0=jexpm1<O>(ph); YJ<vd> k1=yscale<O>(kp,-1.0); k1.v=addc(k1.v,1.0); YJ<vd> R=yscale<O>(ymul<O>(k1,iO),0.25);
    J<vd> Rm=addS<O>(ys<O>(yscale<O>(R,-1.0),uno),po); YJ<vd> q0=yadd<O>(ymul<O>(R,om),yscale<O>(kp,0.25)); AI=jadd<O>(AI,jmulS<O>(addY<O>(jmul<O>(E0,Rm),q0),M.C1[i]));
    YJ<vd> LD=L; LD.v=L.v+M.lT[i]; J<vd> lP=jadd<O>(VlN,ys<O>(LD,mq)); A0=jadd<O>(A0,jmul<O>(jexp<O>(lP),addS<O>(ys<O>(R,M.C2[i]),M.C4[i]))); second(LD,i);}
  JD F=hsumJ(A0,O); if(i1>0){F=jadd<O>(F,jmul<O>(hsumJ(A6,O),jexp<O>(ys<O>(lx,M.mp)))); F=jadd<O>(F,jmul<O>(hsumJ(AII,O),Nq));}
  F=jadd<O>(F,jmul<O>(hsumJ(AI,O),Nf)); SJ<double> n4=-1.0*(M.n0*M.i4q); F=jadd<O>(F,jmulS<O>(Nq,n4*(M.s2[n]+(-1.0)*M.s2[i1]))); F=jadd<O>(F,jmulS<O>(Nf,n4*M.s1[i2]));
  F=jadd<O>(F,jadd<O>(hsumJ(BB,O),jmul<O>(hsumJ(B5,O),Ky)));
  { Y v=yscale<O>(X,inv(M.T0)),iv=yscale<O>(iX,M.T0),lv=lx; lv.v=lx.v-M.lT0; Y L1=ylog1p<O>(iv),L2=ylog1p<O>(v); JD t1=jexpm1<O>(ys<O>(L1,M.mq)),t2=jexpm1<O>(ys<O>(L2,M.mq)); // (S3)
    JD F3=jadd<O>(jscale<O>(t1,-1.0),jmul<O>(jexp<O>(ys<O>(lv,-1.0*M.n0)),t2)); F=jadd<O>(F,jmulS<O>(jmul<O>(F3,Nq),M.cS3*sconst(M.wT2)));
    JD J2=jmulS<O>(jmul<O>(jexp<O>(jadd<O>(lM,ys<O>(lx,M.n0))),jexpm1<O>(ys<O>(L1,M.n0))),sinv(M.n0)*sconst(0.5*M.wT2)); F=jadd<O>(F,jmul<O>(J2,addS<O>(jmulS<O>(Ky,M.ca),M.kb))); }
  if(M.D.g1!=0) F=jadd<O>(F,jmulS<O>(jmul<O>(Nf,jexpm1<O>(ys<O>(l2,0.5*M.e))),(-1.0*M.n0)*sconst(M.g1)));
  if(M.D.g2!=0){SJ<double> s4={-0.5*M.al[1].v,pt(-0.25),pt(0)}; JD N2; if(reg==1){N2=jzero(1.0); N2.v=pt(1);} else N2=jexp<O>(jadd<O>(lN,ys<O>(l2,s4))); F=jadd<O>(F,jmulS<O>(jmul<O>(N2,fk(true)),sconst(-M.g2)));}
  F=jadd<O>(F,jmulS<O>(Nq,-2.0*(M.i4q*sconst(M.kap1)))); F=jadd<O>(F,jmulS<O>(jexp<O>(jadd<O>(lM,ys<O>(lx,M.mQ))),sconst(-M.kap2))); return F;}
struct Box{double u,hu,t,ht;};
static inline double lo(B1 a){return a.c-a.r;} static inline double mag(B1 a){return std::fabs(a.c)+a.r;}
static double lowerBound(const Model&Mc,const Model&Mb,double hs,int reg,const Box&B,int&dir,double*val=nullptr){
  double s,c; sincos_pt(B.t,s,c); J<double> F1=evalF<1>(Mc,reg,pt(B.u),B1{c,1e-14},B1{s,1e-14});
  B1 cb={c,(B.ht*(std::fabs(s)+0.5*B.ht)+1e-14)*INFL},sb={s,(B.ht*(std::fabs(c)+0.5*B.ht)+1e-14)*INFL}; J<double> F2=evalF<2>(Mb,reg,B1{B.u,B.hu},cb,sb);
  double h[3]={B.hu,B.ht,hs},L=lo(F1.v),part[3]={0,0,0}; if(val)*val=F1.v.c; int id[3]={0,3,5};
  for(int i=0;i<3;i++){double x=-lo(F2.h[id[i]]); part[i]=h[i]*mag(F1.g[i])+0.5*h[i]*h[i]*(x<=0?0.0:(x<1e300?x:INFINITY));} // NaN and infinity give infinity
  double m01=h[0]*h[1]*mag(F2.h[1]),m02=h[0]*h[2]*mag(F2.h[2]),m12=h[1]*h[2]*mag(F2.h[4]),tot=part[0]+part[1]+part[2]+m01+m02+m12;
  if(tot<1e100) dir=(part[0]+0.5*(m01+m02)>=part[1]+0.5*(m01+m12))?0:1; else dir=B.hu>=B.ht?0:1; double R=L-tot*(1+1e-12)-1e-15*std::fabs(L); return R==R?R:-INFINITY;}
