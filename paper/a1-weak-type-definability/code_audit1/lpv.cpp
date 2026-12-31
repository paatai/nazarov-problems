// Curated by Paata Ivanisvili
// Variant of lp.cpp: V(t)=fV*2^(-q-3) for 2^(-q-1)<t<=2^-q (t>t*), as in the input of the blind reader; environment FV, EPS1.
// Own crude computation of P[pi+](log2 b) for the majorant Phi of Section 6 (data file h64.bin), written from the text only.
// Double precision, Runge-Kutta in t, no error control. usage: lp h64.bin b Rrho refEta stepsPerCell [mode]
// mode 0: datum pi+ (Phi for t>=t*, t log2(1/t)+zeta(t) below); mode 1: the same with F instead of Phi; 
#include <bits/stdc++.h>
using namespace std; typedef long double LD; typedef double D;
static const int m=64; static vector<LD> X; static int n;            // lattice without 0: X[k]=2^-q(1-r/128), ascending
static LD A(LD t){return t*(1-t);} static LD lg(LD x){return log2l(x);}
static const LD fV=getenv("FV")?atof(getenv("FV")):0;
static const LD s=ldexpl(1,-8),eps1=getenv("EPS1")?atof(getenv("EPS1")):5e-6L,a0=2.85L*(1-eps1);
static LD L(LD V,LD v){ if(V<=0||v>=V||v<=0)return 0; if(v>=V/2)return V-v; return L(V,2*v)/2+v; }
static int M0,n0; static vector<double> x0,F0;
static int qexp(LD x){ int q=0; while(ldexpl(1,-(q+1))>=x)q++; return q; }  // 2^-(q+1)<x<=2^-q
static LD step(LD x){ int q=qexp(x); LD d=ldexpl(1,-q)/128; if(x==ldexpl(1,-q)&&q>0)d*=2; return d; }
static LD h1,tstar,g2s;
static LD gam(LD x){ if(x<=s)return x; if(x<2*s)return s+(g2s-s)*(x-s)/s; if(x==2*s)return g2s; LD d=step(x); return A(x)+(1+1e-4L)*d*d/4; } // at lattice points
static LD file(LD x,LD y){ auto id=[&](LD v){ int i=int(lower_bound(x0.begin(),x0.end(),(double)v)-x0.begin()); if(x0[i]!=(double)v){printf("no node %.10Lg\n",v);exit(1);} return i; }; int i=id(x),j=id(y); return max(F0[(size_t)i*n0+j],F0[(size_t)j*n0+i]); }
static LD Vp(LD x){ return x==1?ldexpl(1,-7):ldexpl(1,-qexp(x)-3); }
static vector<LD> row1x,row1;                                           // F(1,.) for y>2^-8
static LD Fraw(LD x,LD y){ return (1-eps1)*file(x,y)+eps1*y*(gam(x)*lg(1/y)+x*lg(1/x)); }
static LD beta1;
static LD F(LD x,LD y){ if(y>x)swap(x,y); if(y<=0)return 0; if(x<=s)return x*y*(lg(1/(x*y))-a0); if(x==1){ LD V1=ldexpl(1,-7); if(y<=V1)return beta1*y+(gam(1)-0)*L(V1,y); int i=int(lower_bound(row1x.begin(),row1x.end(),y)-row1x.begin()); return row1[i]; }
  if(y<=Vp(x)/2)return F(x,2*y)/2+gam(x)*y; return Fraw(x,y); }
struct Blk{LD r,V;}; static vector<Blk> bl;
static LD Vcell(LD t){ if(t<tstar)return 0; if(fV>0&&t<1){ int q=0; while(ldexpl(1,-(q+1))>t)q++; return fV*ldexpl(1,-q-3); } for(auto&b:bl)if(t<b.r)return b.V; return bl.back().V; }  // value on the cell to the right of t
int main(int ac,char**av){
  FILE*f=fopen(av[1],"rb"); if(!f||fread(&n0,4,1,f)!=1||fread(&M0,4,1,f)!=1)return 1; x0.resize(n0);F0.resize((size_t)n0*n0); if(fread(x0.data(),8,n0,f)!=(size_t)n0||fread(F0.data(),8,F0.size(),f)!=F0.size())return 1; fclose(f);
  const D b=atof(av[2]); const int Rr=atoi(av[3]),ref=atoi(av[4]),ns=atoi(av[5]); const int mode=ac>6?atoi(av[6]):0;
  h1=floorl(sqrtl(1+1e-4L)*ldexpl(1,47))*ldexpl(1,-47)*ldexpl(1,-14); tstar=2*s+h1; g2s=A(2*s)+h1*h1;
  for(int q=25;q>=0;q--)for(int r=63;r>=0;r--)X.push_back(ldexpl(1,-q)*(1-(LD)r/128)); n=X.size();
  bl={{133/16384.L,15/16384.L},{159/8192.L,67/65536.L},{159/4096.L,5/2048.L},{159/2048.L,5/1024.L},{161/1024.L,5/512.L},{161/512.L,81/4096.L},{149/256.L,79/2048.L},{255/256.L,1/16.L},{2,1/128.L}};
  { LD V1=ldexpl(1,-7); beta1=0; for(LD y:X)if(y>V1/2&&y<=V1)beta1=max(beta1,(Fraw(1,y)-gam(1)*L(V1,y))/y); vector<LD> xs={0},vs={0}; for(LD y:X)if(y>V1/4){ xs.push_back(y); vs.push_back(y<=V1?beta1*y+gam(1)*L(V1,y):Fraw(1,y)); } vector<int> st; for(int j=0;j<(int)xs.size();j++){ while(st.size()>=2){int a=st[st.size()-2],d=st.back(); if((vs[d]-vs[a])*(xs[j]-xs[a])<=(vs[j]-vs[a])*(xs[d]-xs[a]))st.pop_back(); else break;} st.push_back(j);} for(size_t k=0;k+1<st.size();k++)for(int j=st[k];j<st[k+1];j++)vs[j]=vs[st[k]]+(vs[st[k+1]]-vs[st[k]])*(xs[j]-xs[st[k]])/(xs[st[k+1]]-xs[st[k]]); row1x=xs;row1=vs; for(size_t j=0;j<xs.size();j++)if(xs[j]>V1)row1[j]+=1e-12L*(xs[j]-V1)*(2-xs[j]); }
  // t-nodes: lattice points, t*, the eight points; from 1 down
  vector<LD> tn; for(LD x:X)if(x>tstar)tn.push_back(x); tn.push_back(tstar); if(mode==0)for(int i=0;i<8;i++)tn.push_back(bl[i].r); sort(tn.begin(),tn.end());
  // Phi(t,v)/v for v=2^-16(1+r/64), at the ends of every t-cell, and the coefficient of d_i
  const int R=m*ref; const int Mp=16; vector<LD> vv(m); for(int r=0;r<m;r++)vv[r]=ldexpl(1+(LD)r/m,-Mp);
  auto latt=[&](LD t,int&lo,LD&w){ int i=int(upper_bound(X.begin(),X.end(),t)-X.begin())-1; lo=i; w=(i+1<n)?(t-X[i])/(X[i+1]-X[i]):0; };
  auto Ft=[&](LD t,LD v){ int i;LD w; latt(t,i,w); LD a=F(X[i],v); return w>0?(1-w)*a+w*F(X[i+1],v):a; }; auto gt=[&](LD t){ int i;LD w; latt(t,i,w); LD a=gam(X[i]); return w>0?(1-w)*a+w*gam(X[i+1]):a; };
  auto Vst=[&](LD t)->LD{ if(mode==1)return 0; if(t==tstar)return fV>0?Vcell(tstar):bl[0].V; if(t==1)return ldexpl(1,-7); LD Vr=Vcell(t),Vl=Vcell(nextafterl(t,0)); return min(Vr,Vl); };
  auto Bt=[&](LD t,LD v){ return Ft(t,v)-(gt(t)-A(t))*L(Vst(t),v); };
  struct Cell{LD lo,hi;vector<D> a,bb,l;}; vector<Cell> C; for(size_t i=tn.size()-1;i>=1;i--){ Cell c; c.lo=tn[i-1];c.hi=tn[i]; for(int r=0;r<m;r++){ c.bb.push_back((D)(Bt(c.hi,vv[r])/vv[r])); c.a.push_back((D)(Bt(c.lo,vv[r])/vv[r])); c.l.push_back(mode==1?0:(D)(L(Vcell(c.lo),vv[r])/vv[r])); } C.push_back(c); }
  const D lb=log2(b); const int E0=-34,E1=36,N=(E1-E0)*R; vector<D> eta(N); for(int j=0;j<N;j++)eta[j]=b*ldexp(1+(D)(j%R)/R,E0+j/R);
  const int P0=-40,P1=24,K=(P1-P0)*Rr+1; vector<D> rho(K+1); rho[0]=0; for(int i=1;i<=K;i++)rho[i]=ldexp(1+(D)((i-1)%Rr)/Rr,P0+(i-1)/Rr);
  vector<D> G(K+1,0.),J(N),Ho(R); vector<int> hs(N);
  auto Gat=[&](const vector<D>&g,D r)->D{ if(r<=0)return g[0]; if(r>=rho[K])return g[K]; if(r<rho[1])return g[0]+(g[1]-g[0])*r/rho[1]; int e; D x=2*frexp(r,&e);e--; int i=1+(e-P0)*Rr+min(Rr-1,(int)((x-1)*Rr)); D w=(r-rho[i])/(rho[i+1]-rho[i]); return g[i]+w*(g[i+1]-g[i]); };
  const Cell*cc=nullptr;
  auto rhs=[&](D t,const vector<D>&g,vector<D>&k){ const D At=t*(1-t); // H/eta at v=2^-16(1+r/R): eta=v b 2^(e+16)
    for(int r=0;r<R;r++){ D h; if(cc){ D wt=(t-(D)cc->lo)/(D)(cc->hi-cc->lo),dd=((D)cc->hi-t)*(t-(D)cc->lo); int r0=r/ref; D fr=(D)(r%ref)/ref; auto ph=[&](int q){ int qq=q%m; D sc=q<m?1:0; D v=(D)vv[qq]*(q<m?1:2); D val=((1-wt)*cc->a[qq]+wt*cc->bb[qq])+dd*cc->l[qq]; if(!sc)val-=At; return val*v; }; D v=(D)ldexp(1+(D)r/R,-Mp); h=((1-fr)*ph(r0)+fr*ph(r0+1))/v; } else { D v=ldexp(1+(D)r/R,-Mp); D z=-2.76*max(0.,t-ldexp(1,-15))+10*pow(max(0.,t-ldexp(1,-7)),2); h=-At*log2(v)-t*log2(t)+z; } Ho[r]=h-At*lb; }
    int j0=int(lower_bound(eta.begin(),eta.end(),t*t/4*(1-1e-14))-eta.begin());
    for(int j=N-1;j>=j0-1;j--){ const int e=E0+j/R; D r=t*(2*eta[j]-t*t/2); D cr=max(r,0.)*(1-t)+t*Gat(g,r); if(j>=N-R)J[j]=eta[j]*(Ho[j%R]-At*(e+Mp))+t*g[K]-At*t*t/2; else J[j]=(J[j+R]+cr)/2; }
    int ns_=0; for(int j=j0;j<N;j++){ while(ns_>=2){int a=hs[ns_-2],d=hs[ns_-1]; if((J[d]-J[a])*(eta[j]-eta[a])<=(J[j]-J[a])*(eta[d]-eta[a]))ns_--; else break;} hs[ns_++]=j; }
    int p=0; for(int i=0;i<=K;i++){ D c=rho[i]*(1-t)+t*g[i]; auto val=[&](int q){return (J[hs[q]]-c)/eta[hs[q]];}; while(p+1<ns_&&val(p+1)>=val(p))p++; while(p>0&&val(p-1)>val(p))p--; k[i]=val(p); } };
  vector<D> k1(K+1),k2(K+1),k3(K+1),k4(K+1),g(K+1); long st=0; D t=1; int lo=0;
  auto rk=[&](D t0,D t1){ D h=t0-t1; rhs(t0,G,k1); for(int i=0;i<=K;i++)g[i]=G[i]+h/2*k1[i]; rhs(t0-h/2,g,k2); for(int i=0;i<=K;i++)g[i]=G[i]+h/2*k2[i]; rhs(t0-h/2,g,k3); for(int i=0;i<=K;i++)g[i]=G[i]+h*k3[i]; rhs(t1,g,k4); for(int i=0;i<=K;i++)G[i]+=h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]); st++; };
  auto rep=[&](){ int o=(int)floor(-log2(t)+1e-9); if(o>lo){lo=o; printf("t=%.6g steps %ld G_0=%.10f  6G_0=%.8f\n",t,st,G[0],6*G[0]);fflush(stdout);} };
  for(auto&c:C){ cc=&c; D hi=(D)c.hi,l=(D)c.lo; int q=max(1,(int)ceil(ns*(hi-l)/(hi/64))); for(int i=0;i<q;i++){ D a=hi-(hi-l)*i/q,bb=i==q-1?l:hi-(hi-l)*(i+1)/q; rk(a,bb); t=bb; rep(); } }
  cc=nullptr; vector<LD> t2={tstar}; for(int o=7;o<14;o++)for(int i=0;i<64;i++){ LD x=ldexpl(1-(LD)i/128,-o); if(x<tstar)t2.push_back(x);} t2.push_back(ldexpl(1,-14)); for(size_t i=0;i+1<t2.size();i++){ int q=ns; for(int z=0;z<q;z++){ D a=(D)(t2[i]-(t2[i]-t2[i+1])*z/q),bb=(D)(t2[i]-(t2[i]-t2[i+1])*(z+1)/q); rk(a,bb); t=bb; rep(); } }
  printf("b=%g Rrho=%d refEta=%d steps/cell=%d mode %d: P = 6 G_0(2^-14) = %.8f\n",b,Rr,ref,ns,mode,6*G[0]);
}
