// Curated by Paata Ivanisvili
// limits2 <dir> <group> <ns>: for all s in each s-part: lower bounds of the entries of the matrices (3.2), of L_x, L_oo (all j), L_0 (j=0), and constants for the asymptotic zones.
#include "eval2.h"
typedef SJ<double> S1; typedef SJ<vd> S8;
IN S8 ex8(const S8&a){B8 E=bexp(a.v); return {E,E*a.d,E*(a.e+a.d*a.d)};} IN S8 em8(const S8&a){B8 f=bexpm1(a.v),E=addc(f,1.0); return {f,E*a.d,E*(a.e+a.d*a.d)};}
IN S1 em1(const S1&a){B1 f=bexpm1(a.v),E=addc(f,1.0); return {f,E*a.d,E*(a.e+a.d*a.d)};} IN S8 sc8(B8 k,const S8&a){return {k*a.v,k*a.d,k*a.e};}
static S1 F3f(const Model&M,B1 T){B1 v=T*inv(M.T0),iv=M.T0*inv(T); return -1.0*em1(sconst(blog1p(iv))*M.mq)+sexp((-1.0*M.n0)*sconst(blog(v)))*em1(sconst(blog1p(v))*M.mq);}
static S1 J2f(const Model&M,B1 T){return sexp(M.n0*sconst(blog(T)))*em1(M.n0*sconst(blog1p(M.T0*inv(T))))*sinv(M.n0);} // int_0^T0 (T+tau)^{-Q}dtau, 1-Q=s-1
static const int NP=7,PA[NP]={0,1,2,3,0,1,2},PB[NP]={0,1,2,3,1,2,3};
struct Out{S1 E[NP],Lx[4],Li[4],L0; double err[NP];};
static Out all(const std::vector<Model>&F){ const Model&M=F[0]; int n=M.n; Out o; S1 zero1=sconst(pt(0)); S1 tot[NP],cr[4]; double ce[4]={0,0,0,0}; for(auto&t:tot)t=zero1; for(auto&t:cr)t=zero1;
  std::vector<S8> f(n),Tq(n),kz(n),Zd(n); auto pack=[&](int i,auto fn){double c[3][8],d[3][8]; for(int j=0;j<8;j++){S1 x=fn(M.P[8*i+j]); c[0][j]=x.v.c;d[0][j]=x.v.r;c[1][j]=x.d.c;d[1][j]=x.d.r;c[2][j]=x.e.c;d[2][j]=x.e.r;} auto L=[&](int m){return B8{_mm512_loadu_pd(c[m]),_mm512_loadu_pd(d[m])};}; return S8{L(0),L(1),L(2)};};
  for(int i=0;i<n;i++){f[i]=pack(i,[](const Pair&a){return a.f;});Tq[i]=pack(i,[](const Pair&a){return a.Tq;});kz[i]=pack(i,[](const Pair&a){return a.kz;});Zd[i]=pack(i,[](const Pair&a){return a.Zd;});}
  S8 po=bcS(M.po4q),mp=bcS(M.mp),mq=bcS(M.mq),mQ=bcS(M.mQ),n4=bcS(-1.0*(M.n0*M.i4q)); S1 k1=M.kfun(pt(1),pt(0)),k0=M.kfun(pt(0),pt(0));
  std::vector<S1> row(8*n*4); 
  #pragma omp parallel for schedule(dynamic,8)
  for(int i=0;i<8*n;i++){ const Pair&a=M.P[i]; B8 Z=bc(a.zx),Bb=bc(a.b); S8 FF=bcS(a.f),TQ=bcS(a.Tq),KK=bcS(a.kz),ZZ=bcS(0.5*a.Zd); S8 acc[4]; for(auto&x:acc) x={bc(pt(0)),bc(pt(0)),bc(pt(0))};
    for(int k=0;k<n;k++){ B8 d=Z-M.zx[k],D2=d*d+(Bb+M.b[k]),dT=d*(Z+M.zx[k])+(Bb-M.b[k]),LD=blog(D2); S8 P=ex8(sc8(LD,mq)),P2=ex8(sc8(LD,mQ)),F0=em8(sc8(blog1p(dT*M.iT[k]),mp))*f[k];
      S8 A=P*(sc8(0.25*(dT*inv(D2)),F0)+po*(FF+f[k]))+n4*(FF*Tq[k]+f[k]*TQ)+P2*(KK+kz[k])*(ZZ*Zd[k]); for(int j=0;j<4;j++) acc[j]=acc[j]+A*F[j].W[k];}
    for(int j=0;j<4;j++) row[4*i+j]={hsum(acc[j].v),hsum(acc[j].d),hsum(acc[j].e)};}
  for(int i=0;i<8*n;i++) for(int m=0;m<NP;m++) tot[m]=tot[m]+F[PA[m]].P[i].W*row[4*i+PB[m]];
  for(int i=0;i<8*n;i++){const Pair&a=M.P[i]; S1 cB=0.5*(a.Zd*(a.kz+k1)*J2f(M,a.T)),c=a.Tq*F3f(M,a.T)*M.cS3+cB; for(int j=0;j<4;j++){cr[j]=cr[j]+0.5*F[j].P[i].W*c; ce[j]+=0.5*mag(F[j].P[i].W.v)*mag(cB.v)*2.1*mag(M.T0);}}
  S1 I=(sconst(pt(3))+(-1.0)*sexp(sconst(blog(pt(2)))*(sconst(pt(2))+(-1.0)*M.q)))*(2.0*M.i4q)*sinv(0.5*M.n0); double Jb=mag(k1.v)*mag(M.T0)*mag(J2f(M,M.T0).v)*2;
  for(int m=0;m<NP;m++){int i=PA[m],j=PB[m]; B1 wi=0.5*F[i].wT2,wj=0.5*F[j].wT2; o.E[m]=0.25*tot[m]+sconst(wj)*cr[i]+sconst(wi)*cr[j]+sconst(wi*wj)*I; o.err[m]=(mag(wj)*ce[i]+mag(wi)*ce[j]+mag(wi)*mag(wj)*Jb)*(1+1e-9)+1e-9;}
  for(int j=0;j<4;j++){S1 a=zero1,b=zero1,c=zero1; for(auto&P:F[j].P){a=a+P.W*P.f; b=b+0.5*(P.W*P.Zd*P.kz); if(j==0) c=c+0.5*(P.W*(k0+P.kz)*sexp((0.5*M.dl+M.mQ)*sconst(P.lR)));}
    o.Lx[j]=(-1.0)*(M.n0*M.i4q)*a+M.cS3*sconst(F[j].wT2)+(-2.0)*(M.i4q*sconst(F[j].kap1)); o.Li[j]=b+(-2.0)*(M.i4q*sconst(F[j].kap1))+sconst(-F[j].kap2); if(j==0) o.L0=c+sconst(-F[0].kap2);} return o;}
// sup over |y|<=1e-17 of |2 int_{(S1)} K0 dsigma|+|K0-part of (S3)|+|kap_1 phi|+|G_0| (natural enclosure, sum of absolute values)
static double restK(const Model&M){ double R=1e-17; B1 y={0,R},r2={R*R/2,R*R/2*INFL},X=addc(r2-2.0*y,1),lX=blog(X); S1 fy=sexp(sconst(lX)*M.mp),Xq=sexp(sconst(lX)*M.mq); double sum=0;
  for(auto&P:M.P){ if(P.s2) continue; B1 d=y-P.z,D2=d*d+r2+P.b,Pq=bexp(blog(D2)*M.mq.v); B1 K=0.25*((fy.v-P.f.v)*(X-P.T)*Pq*inv(D2))+M.po4q.v*(fy.v+P.f.v)*Pq-M.n0.v*M.i4q.v*(fy.v*P.Tq.v+P.f.v*Xq.v); sum+=mag(P.W.v)*mag(K);}
  return (sum+mag(M.wT2*M.cS3.v*Xq.v*F3f(M,X).v)+2*mag(M.kap1)*mag(M.i4q.v)*mag(Xq.v)+mag(M.n0.v)*mag(fy.v))*(1+1e-9);}
static double lowMV(const S1&c,const S1&b,double h){return lo(c.v)-h*mag(c.d)-0.5*h*h*mag(b.e)*(1+1e-9)-1e-12;}
int main(int ac,char**av){ const char*nm[4]={"_0","_a","_b","_i"}; std::string g=av[2]; int ns=atoi(av[3]); std::vector<Data> D; for(auto x:nm) D.push_back(readData((std::string(av[1])+"/"+g+x+".txt").c_str())); bool ok=true; double md[3]={9,9,9},mL[4][3]; for(auto&x:mL) for(double&y:x)y=1e9; double r1=std::exp(-100.0)*(1+1e-9);
  for(int is=0;is<ns;is++){ double slo=D[0].sm-D[0].hw,shi=D[0].sm+D[0].hw,hs=(shi-slo)/(2*ns)*(1+1e-12)+1e-15,sc=slo+(shi-slo)*(is+0.5)/ns; std::vector<Model> Fc(4),Fb(4); for(int j=0;j<4;j++){Fc[j].build(D[j],sc,0,99);Fb[j].build(D[j],sc,hs,99);} Out c=all(Fc),b=all(Fb); double m[NP];
    for(int q=0;q<NP;q++){int i=PA[q],j=PB[q]; S1 dot=sconst(0.5*(Fc[i].kap1*Fc[j].g1+Fc[i].kap2*Fc[j].g2+Fc[j].kap1*Fc[i].g1+Fc[j].kap2*Fc[i].g2)); m[q]=lowMV(dot+(-1.0)*c.E[q],(-1.0)*b.E[q],hs)-b.err[q];}
    printf("%s s in [%.6f,%.6f]:",g.c_str(),sc-hs,sc+hs); for(int i=0;i<3;i++){double a=m[i],d=m[i+1],e=m[4+i]; bool t=a>0&&d>0&&(e>0||e*e<a*d*(1-1e-9)); ok=ok&&t; md[i]=std::min(md[i],std::min(a,d)); printf(" (%d,%d) M11>=%.6f M22>=%.6f M12>=%.6f %s;",i,i+1,a,d,e,t?"ok":"FAIL");}
    double s1=sc+hs; printf("\n     L_x,L_oo[,L_0] >="); for(int j=0;j<4;j++){double x=lowMV(c.Lx[j],b.Lx[j],hs),y=lowMV(c.Li[j],b.Li[j],hs),z=j==0?lowMV(c.L0,b.L0,hs):0; double sA=0,sB=0,sC=0,sK=0; const Model&B=Fb[j]; S1 k0=B.kfun(pt(0),pt(0)); for(auto&P:B.P){double w=0.5*mag(P.W.v); sA+=w*mag(P.Tq.v)/std::sqrt(lo(P.T)); sC+=w*mag(P.f.v)*(1+std::sqrt(mag(P.T)))+w*mag(P.Tq.v); if(!P.s2) sB+=w*(mag(k0.v)+mag(P.kz.v))*mag(sexp((0.5*B.dl+B.mQ)*sconst(P.lR)).v); sK+=w*mag(P.kz.v)*mag(P.Zd.v)*(1+std::sqrt(mag(P.T)));}
      double Ex=(3.21*sA+0.05)*std::pow(r1,3-2*s1)*(1+1e-9)+1e-9; mL[j][0]=std::min(mL[j][0],x-Ex); mL[j][1]=std::min(mL[j][1],y); if(j==0) mL[j][2]=std::min(mL[j][2],z); printf(" j=%d: %.5f %.5f",j,x,y); if(j==0) printf(" %.5f",z); printf(" (E_x %.1e, C_K %.3g, C_B %.3g, sums %.3g %.3g %.3g)",Ex,restK(B),sB*1.02,sA,sC,sK); ok=ok&&x-Ex>0&&y>0.001&&(j>0||z>0.001);} printf("\n"); fflush(stdout);}
  printf("%s: smallest diagonal entries for (0,1),(1,2),(2,3): %.6f %.6f %.6f; L_x-E_x:",g.c_str(),md[0],md[1],md[2]); for(auto&x:mL) printf(" %.5f",x[0]); printf("; L_oo:"); for(auto&x:mL) printf(" %.5f",x[1]); printf("; L_0 (j=0): %.5f; %s\n",mL[0][2],ok?"ALL OK":"NOT OK"); }
