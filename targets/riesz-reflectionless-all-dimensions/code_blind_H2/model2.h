// Curated by Paata Ivanisvili
// Text H2: s-dependent data of one test charge (file) for a ball s = (sc,hs). Pairs of (S1) and the first K pairs of (S2).
#pragma once
#include <array>
#include "jet.h"
#include <string>
#include <cstring>
#include <fstream>
#include <sstream>
struct Data{double sm,hw,g1,g2,k1,k2,T0,wT,h0,r,wa; std::vector<std::array<double,3>> k; std::vector<std::array<double,4>> P;};
static Data readData(const char*fn){Data D; std::ifstream f(fn); std::string l; std::vector<std::vector<double>> R; while(std::getline(f,l)){if(l.empty()||l[0]=='#')continue; std::istringstream is(l); std::vector<double> v; double x; while(is>>x)v.push_back(x); R.push_back(v);}
  if(R.size()<6||R[0].size()!=2||R[1].size()!=4||R[2].size()!=5){fprintf(stderr,"format error %s\n",fn);exit(1);}
  D.sm=R[0][0];D.hw=R[0][1];D.g1=R[1][0];D.g2=R[1][1];D.k1=R[1][2];D.k2=R[1][3];D.T0=R[2][0];D.wT=R[2][1];D.h0=R[2][2];D.r=R[2][3];D.wa=R[2][4];
  size_t i=3; int nk=(int)R[i++][0]; for(int j=0;j<nk;j++,i++) D.k.push_back({R[i][0],R[i][1],R[i][2]}); int n=(int)R[i++][0]; for(int j=0;j<n;j++,i++) D.P.push_back({R[i][0],R[i][1],R[i][2],R[i][3]});
  if(i!=R.size()){fprintf(stderr,"format error %s\n",fn);exit(1);} return D;}
struct Pair{B1 zx,z,b,T,lR; SJ<double> W,Tq,f,kz,Zd; double Tc; bool s2;};
struct Model{ int n; Data D; SJ<double> p,q,n0,e,i4q,mq,mp,po4q,mQ,dl,al[4],cS3,ca,kb; std::vector<Pair> P; std::vector<std::array<B1,3>> k; B1 T0,wT2,kap1,kap2,g1,g2,lT0;
  std::vector<B8> zx,z,b,T,iT,lT; std::vector<SJ<vd>> C1,C2,C4,C8,C9,W; std::vector<SJ<double>> s1,s2; std::vector<double> Tmin,Tmax; std::vector<char> isS2;
  SJ<double> pw(B1 arg,const SJ<double>&ex) const {return sexp(sconst(blog(arg))*ex);}
  SJ<double> kfun(B1 z,B1 b) const {SJ<double> h=sconst(pt(0)); for(auto&c:k){B1 d=z-c[1]; h=h+pw(d*d+b+c[2],mQ)*sconst(c[0]);} return h;}
  void build(const Data&D_,double sc,double hs,int K){ D=D_; B1 S={sc,hs};
    p={0.5*addc(S,1),pt(0.5),pt(0)}; q={0.5*(pt(3)-S),pt(-0.5),pt(0)}; n0={addc(S,-1),pt(1),pt(0)}; e={0.5*(3.0*S-pt(4)),pt(1.5),pt(0)}; mQ={addc(S,-2),pt(1),pt(0)}; dl={pt(1)-S,pt(-1),pt(0)};
    mq=-1.0*q; mp=-1.0*p; i4q=sinv(4.0*q); po4q=p*i4q; al[0]=al[2]={pt(3)-S,pt(-1),pt(0)}; al[1]={0.5*S,pt(0.5),pt(0)}; al[3]={addc(S,-1),pt(1),pt(0)};
    T0=dec(D.T0); wT2=2.0*dec(D.wT); kap1=dec(D.k1); kap2=dec(D.k2); g1=dec(D.g1); g2=dec(D.g2); lT0=blog(T0); k.clear(); for(auto&h:D.k) k.push_back({dec(h[0]),dec(h[1]),dec(h[2])});
    // (S3), second part: (1+tau)^{dl/2} in [1-T0,1], k(1,tau) in [k(1,T0),k(1,0)]: the constants that give a lower bound of S
    if(D.wT>=0){ca=sconst(pt(1)-T0); kb=ca*kfun(pt(1),T0);} else {ca=sconst(pt(1)); kb=kfun(pt(1),pt(0));}
    cS3=sexp(sconst(lT0)*(q+sconst(pt(-1))))*(2.0*i4q); B1 sm=dec(D.sm); P.clear();
    auto add=[&](B1 zx,B1 z,B1 b,B1 lR,SJ<double> W,bool s2){Pair a; a.zx=zx;a.z=z;a.b=b;a.T=zx*zx+b;a.lR=lR;a.W=W;a.s2=s2; SJ<double> lt=sconst(blog(a.T)); a.Tq=sexp(lt*mq); a.f=sexp(lt*mp); a.kz=kfun(z,b); a.Zd=sexp((0.5*dl)*sconst(lR)); a.Tc=a.T.c; P.push_back(a);};
    for(auto&a:D.P){B1 dx=dec(a[1]),b=dec(a[2]),w=2.0*dec(a[3]); B1 z=a[0]==1?addc(dx,1):dx,zx=a[0]==1?dx:addc(dx,-1); B1 R2=z*z+b,lR=blog(R2); if(a[0]==1) add(zx,z,b,lR,sconst(w),false);
      else {if(std::fabs(R2.c-1)<1e-9){fprintf(stderr,"|zeta|=1\n");exit(1);} double c=R2.c<1?-0.25:-0.5; add(zx,z,b,lR,sexp(c*(SJ<double>{S-sm,pt(1),pt(0)}*sconst(lR)))*sconst(w),false);}}
    B1 lh=blog(dec(D.h0)),lr=blog(dec(D.r)); for(int j=0;j<K;j++){B1 l=lh+(double)j*lr; add(pt(-1),pt(0),bexp(2.0*l),2.0*l,sexp(SJ<double>{pt(2)-0.5*S,pt(-0.5),pt(0)}*sconst(l))*sconst(2.0*dec(D.wa)),true);}
    std::stable_sort(P.begin(),P.end(),[](const Pair&a,const Pair&b){return a.Tc<b.Tc;}); if(P.size()%8){fprintf(stderr,"number of pairs not divisible by 8\n");exit(1);} n=P.size()/8; pack(); }
  void pack(){ auto pk=[&](int i,auto fn){double c[8],d[8]; for(int j=0;j<8;j++){B1 x=fn(P[8*i+j]); c[j]=x.c;d[j]=x.r;} return B8{_mm512_loadu_pd(c),_mm512_loadu_pd(d)};};
    auto pks=[&](int i,auto fn){double c[3][8],d[3][8]; for(int j=0;j<8;j++){SJ<double> x=fn(P[8*i+j]); c[0][j]=x.v.c;d[0][j]=x.v.r;c[1][j]=x.d.c;d[1][j]=x.d.r;c[2][j]=x.e.c;d[2][j]=x.e.r;} auto L=[&](int m){return B8{_mm512_loadu_pd(c[m]),_mm512_loadu_pd(d[m])};}; return SJ<vd>{L(0),L(1),L(2)};};
    zx.clear();z.clear();b.clear();T.clear();iT.clear();lT.clear();C1.clear();C2.clear();C4.clear();C8.clear();C9.clear();W.clear();Tmin.clear();Tmax.clear(); s1.assign(1,sconst(pt(0))); s2=s1;
    for(int i=0;i<n;i++){ zx.push_back(pk(i,[](const Pair&a){return a.zx;})); z.push_back(pk(i,[](const Pair&a){return a.z;})); b.push_back(pk(i,[](const Pair&a){return a.b;})); T.push_back(pk(i,[](const Pair&a){return a.T;}));
      iT.push_back(pk(i,[](const Pair&a){return inv(a.T);})); lT.push_back(pk(i,[](const Pair&a){return blog(a.T);})); W.push_back(pks(i,[](const Pair&a){return a.W;}));
      C1.push_back(pks(i,[](const Pair&a){return a.W*a.Tq;})); C2.push_back(pks(i,[](const Pair&a){return a.W*a.f;})); C4.push_back(pks(i,[&](const Pair&a){return a.W*a.f*po4q;}));
      C8.push_back(pks(i,[](const Pair&a){return 0.5*(a.W*a.Zd*a.kz);})); C9.push_back(pks(i,[](const Pair&a){return 0.5*(a.W*a.Zd);}));
      SJ<double> t1=s1.back(),t2=s2.back(); for(int j=0;j<8;j++){t1=t1+P[8*i+j].W*P[8*i+j].Tq; t2=t2+P[8*i+j].W*P[8*i+j].f;} s1.push_back(t1); s2.push_back(t2); Tmin.push_back(P[8*i].Tc); Tmax.push_back(P[8*i+7].Tc);} }
};
