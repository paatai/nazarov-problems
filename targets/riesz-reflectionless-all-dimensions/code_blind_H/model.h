// Curated by Paata Ivanisvili
// Enclosure of F = N*S^-(y;s) and its derivatives in (u,theta,s) on a box. Regions: 0: y=x+e^u(cos,sin), N=|y-x|^{2q};
// 1: y=e^u(cos,sin), N=|y|^{s/2}; 2: y=e^u(cos,sin), N=|y|^{2q}.  S^- <= S: H(1,sqrt(tau)) is replaced by its minimum over 0<tau<T_0.
#pragma once
#include "jet.h"
#include <string>
#include <fstream>
#include <sstream>
struct Data{double sm,hw,T0,kap,wT,h0,r,wa; std::vector<std::array<double,3>> H; std::vector<std::array<double,4>> P;};
static Data readData(const char*fn){Data D; std::ifstream f(fn); std::string l; std::vector<std::vector<double>> R; while(std::getline(f,l)){if(l.empty()||l[0]=='#')continue; std::istringstream is(l); std::vector<double> v; double x; while(is>>x)v.push_back(x); R.push_back(v);}
  size_t i=0; D.sm=R[i][0];D.hw=R[i][1];i++; D.T0=R[i][0];D.kap=R[i][1];D.wT=R[i][2];D.h0=R[i][3];D.r=R[i][4];D.wa=R[i][5];i++;
  int nh=(int)R[i++][0]; for(int k=0;k<nh;k++,i++) D.H.push_back({R[i][0],R[i][1],R[i][2]}); int n=(int)R[i++][0]; for(int k=0;k<n;k++,i++) D.P.push_back({R[i][0],R[i][1],R[i][2],R[i][3]});
  if(i!=R.size()||(int)D.P.size()!=n){fprintf(stderr,"format error\n");exit(1);} return D;}
struct Pair{B1 zx,z,b,T; SJ<double> W,Tq,f,Hz; double Tc;};
struct Model{ // everything that depends on s only, for a ball s=(sc,hs)
  int n; SJ<double> p,q,n0,e,i4q,mq,mp,po4q,al[3]; std::vector<B8> zx,z,b,T,iT,lT; std::vector<SJ<vd>> C1,C2,C4,C5,C7,Tq,W; std::vector<SJ<double>> s1,s2; std::vector<double> Tmin,Tmax;
  std::vector<std::array<B1,3>> H; B1 T0,wT2,kap,lT0; SJ<double> H1m,cS3;
  SJ<double> Hq(B1 arg) const {return sexp(sconst(blog(arg))*mq);}  // arg^{-q}
  void build(const Data&D,double sc,double hs,int K){
    B1 S={sc,hs}; p={0.5*addc(S,1),pt(0.5),pt(0)}; q={0.5*(pt(3)-S),pt(-0.5),pt(0)}; n0={addc(S,-1),pt(1),pt(0)}; e={0.5*(3.0*S-pt(4)),pt(1.5),pt(0)};
    mq=-1.0*q; mp=-1.0*p; i4q=sinv(4.0*q); po4q=p*i4q; al[0]=al[2]={pt(3)-S,pt(-1),pt(0)}; al[1]={0.5*S,pt(0.5),pt(0)};
    T0=dec(D.T0); wT2=2.0*dec(D.wT); kap=dec(D.kap); lT0=blog(T0); H.clear(); for(auto&h:D.H) H.push_back({dec(h[0]),dec(h[1]),dec(h[2])});
    H1m=sconst(pt(0)); for(auto&h:H){B1 d=pt(1)-h[1]; H1m=H1m+Hq(d*d+h[2]+T0)*sconst(h[0]);}
    cS3=sexp(sconst(lT0)*(q+sconst(pt(-1))))*(2.0*i4q);
    std::vector<Pair> P; B1 sm=dec(D.sm);
    auto add=[&](B1 zx,B1 z,B1 b,SJ<double> W){Pair a; a.zx=zx;a.z=z;a.b=b;a.T=zx*zx+b;a.W=W; SJ<double> lt=sconst(blog(a.T)); a.Tq=sexp(lt*mq); a.f=sexp(lt*mp); a.Hz=sconst(pt(0));
      for(auto&h:H){B1 d=z-h[1]; a.Hz=a.Hz+Hq(d*d+b+h[2])*sconst(h[0]);} a.Tc=a.T.c; P.push_back(a);};
    for(auto&a:D.P){B1 dx=dec(a[1]),b=dec(a[2]),w=2.0*dec(a[3]); if(a[0]==1) add(dx,addc(dx,1),b,sconst(w)); else {B1 R2=dx*dx+b; if(std::fabs(R2.c-1)<1e-9){fprintf(stderr,"|zeta|=1\n");exit(1);} double c=R2.c<1?-0.75:-0.5;
        SJ<double> ex=c*(SJ<double>{S-sm,pt(1),pt(0)}*sconst(blog(R2))); add(addc(dx,-1),dx,b,sexp(ex)*sconst(w));}}
    B1 lh=blog(dec(D.h0)),lr=blog(dec(D.r)); for(int k=0;k<K;k++){B1 l=lh+(double)k*lr; SJ<double> ex=SJ<double>{pt(3)-1.5*S,pt(-1.5),pt(0)}*sconst(l); add(pt(-1),pt(0),bexp(2.0*l),sexp(ex)*sconst(2.0*dec(D.wa)));}
    std::sort(P.begin(),P.end(),[](const Pair&a,const Pair&b){return a.Tc<b.Tc;}); if(P.size()%8){fprintf(stderr,"number of pairs not divisible by 8\n");exit(1);} n=P.size()/8;
    auto pk=[&](int i,auto fn){B8 r; double c[8],d[8]; for(int j=0;j<8;j++){B1 x=fn(P[8*i+j]); c[j]=x.c;d[j]=x.r;} r.c=_mm512_loadu_pd(c); r.r=_mm512_loadu_pd(d); return r;};
    auto pks=[&](int i,auto fn){SJ<vd> r; r.v=pk(i,[&](const Pair&a){return fn(a).v;}); r.d=pk(i,[&](const Pair&a){return fn(a).d;}); r.e=pk(i,[&](const Pair&a){return fn(a).e;}); return r;};
    zx.clear();z.clear();b.clear();T.clear();iT.clear();lT.clear();C1.clear();C2.clear();C4.clear();C5.clear();C7.clear();Tq.clear();W.clear();Tmin.clear();Tmax.clear();
    s1.assign(1,sconst(pt(0))); s2=s1;
    for(int i=0;i<n;i++){ zx.push_back(pk(i,[](const Pair&a){return a.zx;})); z.push_back(pk(i,[](const Pair&a){return a.z;})); b.push_back(pk(i,[](const Pair&a){return a.b;})); T.push_back(pk(i,[](const Pair&a){return a.T;}));
      iT.push_back(pk(i,[](const Pair&a){return inv(a.T);})); lT.push_back(pk(i,[](const Pair&a){return blog(a.T);})); W.push_back(pks(i,[](const Pair&a){return a.W;})); Tq.push_back(pks(i,[](const Pair&a){return a.Tq;}));
      C1.push_back(pks(i,[](const Pair&a){return a.W*a.Tq;})); C2.push_back(pks(i,[](const Pair&a){return a.W*a.f;})); C5.push_back(pks(i,[&](const Pair&a){return a.W*i4q;}));
      C7.push_back(pks(i,[&](const Pair&a){return a.W*a.Hz*i4q;})); C4.push_back(pks(i,[&](const Pair&a){return a.W*a.f*po4q+a.W*a.Hz*i4q;}));
      SJ<double> t1=s1.back(),t2=s2.back(); for(int j=0;j<8;j++){t1=t1+P[8*i+j].W*P[8*i+j].Tq; t2=t2+P[8*i+j].W*P[8*i+j].f;} s1.push_back(t1); s2.push_back(t2); Tmin.push_back(P[8*i].Tc); Tmax.push_back(P[8*i+7].Tc);}
  }
};
