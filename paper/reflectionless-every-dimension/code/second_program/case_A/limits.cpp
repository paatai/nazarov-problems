// Curated by Paata Ivanisvili
// Enclosures, for all s in each s-interval, of A[sigma], of the limits L_x, L_oo, and of the constants in the asymptotic zones.
#include <array>
#include "eval.h"
#include <cstring>
typedef SJ<double> S1; typedef SJ<vd> S8;
template<class T> IN SJ<T> expl_(const Ball<T>&f,const Ball<T>&E,const SJ<T>&a){return {f,E*a.d,E*(a.e+a.d*a.d)};}
IN S8 exp8(const S8&a){B8 E=bexp(a.v); return expl_(E,E,a);} IN S8 em8(const S8&a){B8 f=bexpm1(a.v); return expl_(f,addc(f,1.0),a);}
IN S1 em1(const S1&a){B1 f=bexpm1(a.v); return expl_(f,addc(f,1.0),a);}
IN S8 sc8(B8 k,const S8&a){return {k*a.v,k*a.d,k*a.e};} IN S8 neg(const S8&a){return -1.0*a;}
struct Out{S1 E,Lx,Li;};
static S1 F3f(const Model&M,B1 T){B1 v=T*inv(M.T0),iv=M.T0*inv(T); S1 a=em1(sconst(blog1p(iv))*M.mq),b=em1(sconst(blog1p(v))*M.mq); S1 k={-M.n0.v,pt(-1),pt(0)}; return -1.0*a+sexp(k*sconst(blog(v)))*b;}
static Out all(const Model&M,double*aux){ Out o; int n=M.n; S1 i4q=M.i4q; // ---- double sum over pairs, W = 2w ----
  std::vector<S8> f(n),Tq(n),Hz(n); S1 tot=sconst(pt(0)); S8 po=bcS(M.po4q),mp=bcS(M.mp),mq=bcS(M.mq),i4=bcS(i4q),n4=bcS(-1.0*(M.n0*i4q));
  auto rd=[](B8 a,int j){double c[8],r[8]; _mm512_storeu_pd(c,a.c); _mm512_storeu_pd(r,a.r); return B1{c[j],r[j]};}; auto rds=[&](const S8&a,int j){return S1{rd(a.v,j),rd(a.d,j),rd(a.e,j)};};
  S1 sLx=sconst(pt(0)),sLi=sconst(pt(0)),cr=sconst(pt(0)); B1 hs3=pt(0); double a1=0,a2=0,a3=0,a4=0; double wT=mag(M.wT2)/2; double H1=mag(M.H1m.v)*(1+1e-4);
  for(int i=0;i<n;i++){f[i]=exp8(sc8(M.lT[i],mp)); Tq[i]=M.Tq[i]; Hz[i]=neg(neg(SJ<vd>{zero(M.zx[i]),zero(M.zx[i]),zero(M.zx[i])})); for(auto&h:M.H){B8 d=M.z[i]-bc(h[1]); Hz[i]=Hz[i]+sc8(bc(h[0]),exp8(sc8(blog(d*d+M.b[i]+bc(h[2])),mq)));}}
  for(int i=0;i<n;i++) for(int j=0;j<8;j++){ S1 W=rds(M.W[i],j),fi=rds(f[i],j),Ti=rds(Tq[i],j),Hi=rds(Hz[i],j); B1 T=rd(M.T[i],j),zx=rd(M.zx[i],j),b=rd(M.b[i],j);
    B8 Z=bc(zx),Bb=bc(b); S8 F=bcS(fi),TQ=bcS(Ti),HH=bcS(Hi),acc=neg(neg(SJ<vd>{zero(Z),zero(Z),zero(Z)}));
    for(int k=0;k<n;k++){ B8 d=Z-M.zx[k],D2=d*d+(Bb+M.b[k]),dT=d*(Z+M.zx[k])+(Bb-M.b[k]); S8 P=exp8(sc8(blog(D2),mq)); S8 F0=em8(sc8(blog1p(dT*M.iT[k]),mp))*f[k]; // f_i-f_k
      S8 A=P*(sc8(0.25*(dT*inv(D2)),F0)+po*(F+f[k])+i4*(HH+Hz[k]))+n4*(F*Tq[k]+f[k]*TQ); acc=acc+A*M.W[k];}
    S1 r={hsum(acc.v),hsum(acc.d),hsum(acc.e)}; tot=tot+W*r; sLx=sLx+W*fi; sLi=sLi+W*Hi; cr=cr+W*Ti*F3f(M,T);
    double w=mag(W.v)/2,t=mag(T); hs3=hs3+B1{0,2*w*wT*mag(i4q.v)*(mag(Hi.v)+H1)*mag(M.T0)*mag(Ti.v)*1.0000001};
    a1+=w*mag(Ti.v)/std::sqrt(lo(T)); a2+=w*mag(fi.v)*std::sqrt(t); a3+=w*mag(Ti.v); a4+=w*mag(Hi.v)*std::sqrt(t);}
  aux[0]=a1*(1+1e-9);aux[1]=a2*(1+1e-9);aux[2]=a3*(1+1e-9);aux[3]=a4*(1+1e-9);
  S1 q=M.q,q1={0.5*M.n0.v,pt(0.5),pt(0)}; S1 I=(sconst(pt(3))+(-1.0)*sexp(sconst(blog(pt(2)))*(sconst(pt(2))+(-1.0)*q)))*(2.0*i4q)*sinv(q1); S1 wTs=sconst(0.5*M.wT2);
  double J=mag(M.T0)*mag(bexp(blog(M.T0)*q1.v)*inv(q1.v)); hs3=hs3+B1{0,2*wT*wT*mag(i4q.v)*H1*J*1.0000001};
  o.E=0.25*tot+wTs*M.cS3*cr+wTs*wTs*I; o.E.v=o.E.v+hs3; o.E.v.r+=2e-8; // hs3: H-part of (S3); 2e-8: pairs k>=99 of (S2)
  o.Lx=(-1.0)*(M.n0*i4q)*sLx+M.cS3*sconst(M.wT2)+sconst(-2.0*M.kap)*i4q; o.Li=(sLi+sconst(-2.0*M.kap))*i4q; return o;}
// sup of |2A[S1](y)|+|2A[S3](y)|+kap phi(y-x)+n_0||y|^e-1|f_y over |y|<=1.66e-12, natural enclosure, sum of absolute values
static double rest0(const Model&M){ double R=1.66e-12; B1 y={0,R},r2={R*R/2,R*R/2*INFL}; B1 X=addc(r2-2.0*y,1); B1 lX=blog(X); double sum=0; S1 fy=sexp(sconst(lX)*M.mp),Xq=sexp(sconst(lX)*M.mq); double Hmax=0; for(auto&h:M.H) Hmax+=mag(h[0])*mag(bexp(blog(h[2])*M.mq.v));
  for(int i=0;i<M.n;i++) for(int j=0;j<8;j++){ auto g=[&](const B8&a){double c[8],r[8]; _mm512_storeu_pd(c,a.c); _mm512_storeu_pd(r,a.r); return B1{c[j],r[j]};}; B1 z=g(M.z[i]),zx=g(M.zx[i]),b=g(M.b[i]),T=g(M.T[i]),W=g(M.W[i].v),Tq=g(M.Tq[i].v); if(z.c==0&&z.r==0) continue; // (S2)
    B1 f=bexp(blog(T)*M.mp.v),d=y-z,D2=d*d+r2+b,P=bexp(blog(D2)*M.mq.v); B1 K=0.25*((fy.v-f)*(X-T)*P*inv(D2))+M.po4q.v*(fy.v+f)*P-M.n0.v*M.i4q.v*(fy.v*Tq+f*Xq.v); sum+=mag(W)*(mag(K)+2*Hmax*mag(M.i4q.v)*mag(P)); }
  B1 s3=M.wT2*M.cS3.v*Xq.v*F3f(M,X).v; double s3h=mag(M.wT2)*mag(M.i4q.v)*2*Hmax*mag(M.T0)*mag(Xq.v); return (sum+mag(s3)+s3h+2*mag(M.kap)*mag(M.i4q.v)*mag(Xq.v)+mag(M.n0.v)*mag(fy.v))*(1+1e-9);}
static double lowMV(const S1&c,const S1&b,double h){return (lo(c.v)-h*mag(c.d)-0.5*h*h*mag(b.e))-1e-12;}
int main(int ac,char**av){ for(int a=1;a<ac;a++){Data D=readData(av[a]); int ns=4; double slo=std::max(D.sm-D.hw,1.3333333),shi=D.sm+D.hw; for(int is=0;is<ns;is++){double hs=(shi-slo)/(2*ns)*(1+1e-12)+1e-15,sc=slo+(shi-slo)*(is+0.5)/ns; Model Mc,Mb; Mc.build(D,sc,0,99); Mb.build(D,sc,hs,99);
      double x1[4],x2[4]; Out c=all(Mc,x1),b=all(Mb,x2); S1 mE=-1.0*c.E,mEb=-1.0*b.E; double k=lo(Mc.kap)+lowMV(mE,mEb,hs); double C0=rest0(Mb); double Lx=lowMV(c.Lx,b.Lx,hs),Li=lowMV(c.Li,b.Li,hs); double s1=sc+hs,r=std::exp(-46.0625)*(1+1e-9);
      double Ex=3.21*std::pow(r,3-2*s1)*(1+1e-9)*x2[0]+1e-6;
      printf("%s s in [%.7f,%.7f]: kap-A >= %.6f | L_x >= %.6f, E_x <= %.6f | L_oo >= %.6f | C_rest <= %.4g | sums %.4g %.4g %.4g %.4g | E centre %.8f +- %.1e\n",av[a]+strlen(av[a])-10,sc-hs,sc+hs,k,Lx,Ex,Li,C0,x2[0],x2[1],x2[2],x2[3],c.E.v.c,c.E.v.r);} } }
