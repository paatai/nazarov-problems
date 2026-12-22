// Curated by Paata Ivanisvili
// Second verification of second_n6_certificates.json (Section 7.5 of the paper "The eighth Busemann-Petty problem in dimensions five and six").
// It shares no code with second_n6.py and uses other methods: own interval arithmetic
// (long double end points, operations +,-,*,/,sqrt correctly rounded, every result moved outward by 2^-62|x|+1e-4900), mean value forms with automatic
// differentiation and bisection; Gamma_0 by the mean value form in a with an enclosure of y_*; near x=1 the second derivative of F is bounded from below.
// g++ -O2 -std=c++17 -frounding-math -o second_n6 second_n6.cpp; python3 convert_second_n6.py second_n6_certificates.json | ./second_n6
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <iostream>
#include <algorithm>
typedef long double L; static const L INF=INFINITY; using std::vector; using std::string;
static inline L dn(L x){return x-(fabsl(x)*0x1p-62L+1e-4900L);} static inline L up(L x){return x+(fabsl(x)*0x1p-62L+1e-4900L);}
struct I{L l,h; I(L a=0):l(a),h(a){} I(L a,L b):l(a),h(b){}};
static I hull(L p,L q,L r,L s){ if(!(p==p&&q==q&&r==r&&s==s)) return I(-INF,INF); return I(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s)))); }
inline I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));} inline I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));} inline I operator-(I a){return I(-a.h,-a.l);}
inline I operator*(I a,I b){return hull(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h);} inline I operator/(I a,I b){ if(!(b.l>0||b.h<0)) return I(-INF,INF); return hull(a.l/b.l,a.l/b.h,a.h/b.l,a.h/b.h);}
inline I sqrt(I a){ return I(a.l<=0?0:std::max((L)0,dn(sqrtl(a.l))),up(sqrtl(std::max(a.h,(L)0))));}
inline I sqr(I a){ L p=a.l*a.l,q=a.h*a.h; if(a.l<=0&&a.h>=0) return I(0,up(std::max(p,q))); return I(std::max((L)0,dn(std::min(p,q))),up(std::max(p,q)));}
struct D{I v,d; D(I a=I(0),I b=I(0)):v(a),d(b){} D(L a):v(a),d(0){}};                      // value and derivative
inline D operator+(D a,D b){return D(a.v+b.v,a.d+b.d);} inline D operator-(D a,D b){return D(a.v-b.v,a.d-b.d);} inline D operator*(D a,D b){return D(a.v*b.v,a.v*b.d+a.d*b.v);}
inline D operator/(D a,D b){ I q=a.v/b.v; return D(q,(a.d-q*b.d)/b.v);} inline D sqrt(D a){ I s=sqrt(a.v); return D(s,a.d/(I(2)*s));} inline D sqr(D a){return D(sqr(a.v),I(2)*a.v*a.d);}
struct J{I v,d,e; J(I a=I(0),I b=I(0),I c=I(0)):v(a),d(b),e(c){} J(L a):v(a),d(0),e(0){}};    // value and two derivatives
inline J operator+(J a,J b){return J(a.v+b.v,a.d+b.d,a.e+b.e);} inline J operator-(J a,J b){return J(a.v-b.v,a.d-b.d,a.e-b.e);} inline J operator*(J a,J b){return J(a.v*b.v,a.v*b.d+a.d*b.v,a.v*b.e+I(2)*a.d*b.d+a.e*b.v);}
inline J sqr(J a){return J(sqr(a.v),I(2)*a.v*a.d,I(2)*(sqr(a.d)+a.v*a.e));}
template<class T> T pw(T a,int n){ if(n==1) return a; T b=sqr(pw(a,n/2)); if(n==1||n/2==0) return a; return n%2? b*a:b; }
template<> I pw(I a,int n){ if(n==1) return a; I b=sqr(pw(a,n/2)); return n%2? b*a:b; }
static I num(const string&s){ L x=strtold(s.c_str(),0); if(x==0) return I(0); return I(dn(x),up(x)); }
static I root(I a,int k){ auto P=[&](L x){return pw(I(x),k);}; L lo=powl(a.l,1.0L/k),hi=powl(a.h,1.0L/k); while(P(lo).h>a.l) lo-=1e-18L*fabsl(lo)+1e-30L; while(P(hi).l<a.h) hi+=1e-18L*fabsl(hi)+1e-30L; return I(lo,hi); }
static I at(L k){ I x=I(1)/I(k),x2=x*x,p=x,s(0); for(int i=0;i<40;i++){ I t=p/I(2*i+1); s=i%2?s-t:s+t; p=p*x2; } L e=p.h; return s+I(-e,e); } static I PI;
static I sn(I x,int c){ L m=(x.l+x.h)/2; I M(m),t(1),s(0); int n=c?0:1; if(!c) t=M; for(;n<90;n+=2){ s=s+t; t=-(t*M*M)/I((L)(n+1)*(n+2)); } L e=std::max(fabsl(t.l),fabsl(t.h))*2+up((x.h-x.l)/2); return s+I(-e,e); } // |x|<=14, |sin'|,|cos'|<=1
static I cap(I r){ return I(8)/(I(3)*PI)*(I(3)*r/I(8)-sn(I(2)*r,0)/I(4)+sn(I(4)*r,0)/I(32)); }
static long boxes=0;
template<class F> bool bis(F g,L a,L b,L*w,L mn=1e-13L){ vector<std::pair<L,L>> st{{a,b}}; long n=0; while(!st.empty()){ auto c=st.back(); st.pop_back(); boxes++; if(++n>20000000L){*w=c.first;return false;} L u=c.first,v=c.second,m=(u+v)/2; if(g(u,v)) continue; if(!(m>u&&m<v)||v-u<mn){*w=m;return false;} st.push_back({u,m}); st.push_back({m,v}); } return true; }
template<class F> bool pos(F f,L u,L v){ L m=(u+v)/2; I X(u,v); D z=f(D(X,I(1))); if(z.v.l>0) return true; I e=f(D(I(m),I(0))).v+z.d*(X-I(m)); return e.l>0; }
static const int PP[7]={1,3,4,6,8,12,20}; static I T[7][40][2]; static bool usedK[7][40]; static I phB,q9,nud;
struct Dat{ I l1,l2,N1,N2; I c[7]; I R; };
static Dat mk(I l1,I l2,I N1,I N2,const int*ki){ Dat d; d.l1=l1;d.l2=l2;d.N1=N1;d.N2=N2; I s=sqrt(l2)/N1; d.R=sqrt(I(7)*l2/I(2)); for(int j=0;j<7;j++){ usedK[j][ki[j]]=true; I a=T[j][ki[j]][0],l=T[j][ki[j]][1]; int p=PP[j]; I r=sqrt(p>2?l2:l1); I c=p>2?a+l*s:a-l*s; if(!(c.l>0)){printf("moment constant not positive\n");exit(3);} d.c[j]=c*pw(r,p); } return d; }
template<class S> void GG(const Dat&d,S x,S*g){ S x2=sqr(x),x4=sqr(x2),x6=x4*x2,x8=sqr(x4); g[0]=x8-S(d.l2)*x6; g[1]=S(d.l1)*x6-x8; g[2]=x6-S(d.N2); g[3]=S(d.N1)-x6; g[4]=S(d.c[0])*x6-x6*x; for(int j=1;j<7;j++){ int p=PP[j]; g[4+j]=(x6*pw(x,p)-S(d.c[j])*x6)*S(I(1)/pw(d.R,p)); } }
typedef vector<I> V; static string rd(){string s; if(!(std::cin>>s)){printf("input ends\n");exit(2);} return s;} static I R(){return num(rd());} static V RV(int n){V v; for(int i=0;i<n;i++) v.push_back(R()); return v;}
static bool nonneg(I z){return z.l>=0||(z.l==0&&z.h==0);}
template<class S> S comb(const Dat&d,const V&c,S x){ S g[11]; GG(d,x,g); S s=S(c[0])+S(c[1])*(pw(x,5)-S(I(1))); for(int i=0;i<11;i++) if(!(c[2+i].l==0&&c[2+i].h==0)) s=s+S(c[2+i])*g[i]; return s; }
static bool sg(const V&c){ for(size_t i=2;i<c.size();i++) if(!nonneg(c[i])) return false; return true; }
static I val(I b,I y){return b*(I(1)/y-y)+(I(1)-I(1)/pw(y,6))/I(3);} static D val(D b,D y){return b*(D(I(1))/y-y)+(D(I(1))-D(I(1))/pw(y,6))*D(I(1)/I(3));}
// enclosure of y_*(a) for all a in the interval A
static I ystar(I A){ I b=pw(A,7); auto f=[&](L y,I bb){return bb*(pw(I(y),5)+pw(I(y),7));}; L lo=.25L,hi=5; for(int i=0;i<44;i++){L m=(lo+hi)/2; if(f(m,I(b.h)).h<=2) lo=m; else hi=m;} L lo2=.25L,hi2=5; for(int i=0;i<44;i++){L m=(lo2+hi2)/2; if(f(m,I(b.l)).l>=2) hi2=m; else lo2=m;} if(!(f(lo,I(b.h)).h<=2&&f(hi2,I(b.l)).l>=2)) return I(-INF,INF); return I(lo,hi2); }
template<class T> T m0(T t){ T o(I(1)); return (((((t+o)*t+o)*t+o)*t+o)*t+o)*T(I(1)/I(6)); } template<class T> T m2(T t){ return (((((T(I(21))*t+T(I(15)))*t+T(I(10)))*t+T(I(6)))*t+T(I(3)))*t+T(I(1)))*T(I(1)/I(168)); }
template<class T> T bU(T t){ T m=m0(t); return sqrt(m2(t))/(T(I(2)*phB)*m*sqrt(m)); } template<class T> T hU(T t){ return sqrt(m0(t)/m2(t)); }
struct Gt{ vector<I> z,g; };                                                                    // z[0] is not used (level 0)
static bool gamOK(I de,I al,I gm,I K,I Lh,I alow,const Gt&G,bool ball,L*w){
  auto ph=[&](auto a){ typedef decltype(a) S; S t=a-S(I(1)); return S(de)+S(al)*t+S(gm)*sqr(t); };
  auto G0ok=[&](L a1,L a2,I g){ I A(a1,a2); I ys=ystar(A); I d=al+I(2)*gm*(A-I(1))-I(7)*pw(A,6)*(I(1)/ys-ys); L m=(a1+a2)/2; I M(m),ym=ystar(M),b=pw(M,7); L gu=(b*(I(1)/I(ym.l)-I(ym.l))).h; L g2=((I(1)-I(1)/pw(I(ym.h),6))/I(3)).h; I e=ph(M)-g-I(up(gu+g2))+d*(A-M); return e.l>0; };
  for(size_t i=0;i<G.z.size();i++){ I z=G.z[i],g=G.g[i];
    bool ok=bis([&](L u,L v){ I aU=K*bU(I(u)),aL=K*bU(I(v)),HL=Lh*hU(I(v)),HU=Lh*hU(I(u)); I b=pw(I(aL.l),7);
        if(ball&&i==0&&aL.l>0.97L&&aU.h<1.03L) return true;                                     // here the value psi of Section 7.5 is used
        auto big=[&](I x){return (b*(pw(x,5)+pw(x,7))).l>2;};
        if(i>0&&HL.l<z.h&&big(z)&&pos([&](D t){D a=D(K)*bU(t); return ph(a)-D(g)-val(pw(a,7),D(z));},u,v)) return true;
        if(big(I(HL.l))&&(i==0||HU.h>=z.l)&&pos([&](D t){D a=D(K)*bU(t); return ph(a)-D(g)-val(pw(a,7),D(Lh)*hU(t));},u,v)) return true;   // Gamma(a,max(H,z))<=Gamma(a,H)
        return G0ok(aL.l,aU.h,g); },0,1,w,1e-9L); if(!ok) return false;
    L a1=alow.l,a2=(K*bU(I(1))).h; if(a1<a2&&!bis([&](L u,L v){ if(i>0&&(pw(I(u),7)*(pw(z,5)+pw(z,7))).l>2&&pos([&](D a){return ph(a)-D(g)-val(pw(a,7),D(z));},u,v)) return true; return G0ok(u,v,g); },a1,a2,w,1e-9L)) return false; }
  return true; }
static I Bj(I xj,I M,const Gt&G,I s6){ // lower bound of B_j/M_j
  if(M.h>1) M=I(1); L be=0; { L lo=0,hi=3.15L; for(int i=0;i<55;i++){L m=(lo+hi)/2; if(cap(I(m)).h<=M.l) lo=m; else hi=m;} be=lo; } I s(0); for(size_t i=1;i<G.z.size();i++){ I c=G.z[i]*s6/xj; if(!(c.h<1)) continue; L lo=0,hi=1.58L; for(int k=0;k<55;k++){L m=(lo+hi)/2; if(sn(I(m),1).l>=c.h) lo=m; else hi=m;} I r=I(be)+I(lo); L v; if(r.l>=PI.h) v=1; else v=cap(I(std::min(r.l,PI.l))).l; s=s+(G.g[i]-G.g[i-1])*I(std::max((L)0,v)); } return I(std::max((L)0,(s/M).l)); }
int main(){ PI=I(16)*at(5)-I(4)*at(239); phB=I(16)/(I(5)*PI*sqrt(I(8))); q9=I(9)/I(1225); nud=I(1)/I(25)-q9; int ns=atoi(rd().c_str()),nc=atoi(rd().c_str()),nk=atoi(rd().c_str()); bool all=true; L w=0;
  for(int j=0;j<7;j++) for(int i=0;i<nk;i++){T[j][i][0]=R();T[j][i][1]=R();}
  struct St{string l1,l2; I lo,hi;}; vector<St> S; auto KI=[&](int*k){for(int j=0;j<7;j++) k[j]=atoi(rd().c_str());}; int ki[7];
  for(int i=0;i<ns;i++){ St s; s.l1=rd(); s.l2=rd(); V lo=RV(13),hi=RV(13); KI(ki); I l1=num(s.l1),l2=num(s.l2); Dat d=mk(l1,l2,I(1),sqrt(l2),ki); L a=sqrt(I(3)*l1/I(8)).l,b=d.R.h; s.lo=lo[0]; s.hi=hi[0];
    bool ok=sg(lo)&&sg(hi)&&bis([&](L u,L v){return pos([&](D x){return comb(d,lo,x)+pw(x,6);},u,v);},a,b,&w)&&bis([&](L u,L v){return pos([&](D x){return comb(d,hi,x)-pw(x,6);},u,v);},a,b,&w); if(i==0? s.l1!="1.0": s.l1!=S.back().l2) ok=false; if(!ok) printf("interval %d fails\n",i); all&=ok; S.push_back(s); }
  { bool ok=(I(3)*num(S.back().l2)).l>=8; printf("intervals of lambda %d, [1,8/3] covered: %s\n",ns,ok?"yes":"NO"); all&=ok; }
  int cur=-1; string pN="",pl=""; bool cov=true; int bad=0; auto close=[&](){ if(cur>=0&&!(num(pN).l>=S[cur].hi.h||strtold(pN.c_str(),0)==(S[cur].hi.l+S[cur].hi.h)/2)){cov=false;printf("N not covered at lambda=%s\n",S[cur].l1.c_str());} };
  for(int r=0;r<nc;r++){ string kind=rd(),s1=rd(),s2=rd(),n1=rd(),n2=rd(); KI(ki); I l1=num(s1),l2=num(s2),N1=num(n1),N2=num(n2); Dat d=mk(l1,l2,N1,N2,ki); L lo=sqrt(I(3)*l1/I(8)).l,hi=d.R.h; vector<string> f; bool ok=true; auto chk=[&](bool t,const char*m){ if(!t){ok=false;f.push_back(m);} };
    if(s1!=pl){ close(); cur++; if(cur>=ns||S[cur].l1!=s1||S[cur].l2!=s2){cov=false;printf("order\n");} if(!(n1=="1.0"||N1.h<=(-S[cur].lo).l||strtold(n1.c_str(),0)==-(S[cur].lo.l+S[cur].lo.h)/2)){cov=false;printf("start of N at %s\n",s1.c_str());} } else if(n1!=pN){cov=false;printf("gap in N\n");} pl=s1; pN=n2; if(!(N1.h<N2.l)) cov=false;
    if(kind=="empty"){ V e(1,I(0)); V q=RV(12); e.insert(e.end(),q.begin(),q.end()); chk(sg(e)&&bis([&](L u,L v){return pos([&](D x){return comb(d,e,x);},u,v);},lo,hi,&w),"empty"); }
    else { bool B=kind=="ball"; I Nh,de(0),al(0),gm,w0,hh,k,k0(1),d0(0),mu,t0,B1; V b,cu,cd; if(!B){ Nh=R();de=R();al=R();gm=R();w0=R();hh=R();k=R();k0=R();d0=R();mu=R();b=RV(11);cu=RV(13);cd=RV(13); } else { gm=R();k=R();t0=R();cd=RV(13); B1=-cd[0]; chk(B1.h<=1&&t0.l>0,"B1,t0"); }
      int nz=atoi(rd().c_str()); V z=RV(nz),gl=RV(nz); I x1=R(),ep=R(); V cX=RV(13); I x2=R(),dd=R(),ey=R(); V cY=RV(13); int nl=atoi(rd().c_str()); vector<I> xj,om; vector<V> cM; for(int i=0;i<nl;i++){xj.push_back(R());om.push_back(R());cM.push_back(RV(13));}
      chk(nonneg(de)&&nonneg(gm)&&ep.l>0&&ey.l>0,"signs"); I one(1); I X1=pw(x1,8)-one,Y2=(pw(x2,5)-one)-dd*(pw(x2,8)-one);
      auto X=[&](auto x){typedef decltype(x) S;return pw(x,8)-S(I(1));}; auto Yy=[&](auto x){typedef decltype(x) S;return pw(x,5)-S(I(1))-S(dd)*(pw(x,8)-S(I(1)));};
      auto run=[&](auto f,L u,L v){ return u>=v||bis([&](L p,L q){return pos(f,p,q);},u,v,&w); };
      if(!B){ chk(sg(cu)&&run([&](D x){return comb(d,cu,x)-sqr(x);},lo,hi),"cu"); chk((w0+hh-cu[0]).l>=-1e-18L&&(w0-hh+cd[0]).h<=1e-18L&&hh.l>=0,"centre"); }
      chk(sg(cd)&&run([&](D x){return comb(d,cd,x)+sqr(x);},lo,hi),"cd");
      chk(sg(cX)&&run([&](D x){return comb(d,cX,x);},lo,x1.h)&&run([&](D x){return comb(d,cX,x)-(X(x)-D(X1));},x1.l,hi),"cX"); chk(sg(cY)&&run([&](D x){return comb(d,cY,x);},lo,x2.h)&&run([&](D x){return comb(d,cY,x)-(Yy(x)-D(Y2));},x2.l,hi)&&run([&](D x){return comb(d,cY,x)+(Yy(x)-D(Y2));},x2.l,hi),"cY");
      Gt G; G.z.push_back(I(0)); G.g.push_back(I(0)); for(int i=0;i<nz;i++) if(gl[i].l>G.g.back().h){ G.z.push_back(z[i]); G.g.push_back(gl[i]); if(G.z.size()>2) chk(G.z[G.z.size()-2].h<z[i].l,"z"); }
      I th2=N2/sqrt(l1); if(th2.h>1) th2=I(std::min(th2.l,(L)1),1); I th1=N1/sqrt(l2),s6=root(N2,6);
      if(th2.l<1&&th2.h==1) th2=I(1);                                                               // 1/s<=1 always
      if(B){ I ys=ystar(I(0.97L)); I y=I(ys.h),g=pw(y,4)*pw(one+sqr(y),3)/(I(2)*(I(5)+I(7)*sqr(y))),s(0); for(int j=0;j<7;j++) s=s+(j?pw(I(1.03L),j):one); chk((g/I(2)*sqr(s)).h<=gm.l,"C"); }
      chk(gamOK(de,al,gm,th2,sqrt(l1/I(8))/s6,th1*bU(I(1)),G,B,&w),"Gamma"); I v1=sqr(root(N1,3)),v2=sqr(root(N2,3)),so(0); vector<I> hj; for(int i=0;i<nl;i++){ chk(nonneg(om[i])&&cM[i][0].l>0&&sg(cM[i])&&run([&](D x){return comb(d,cM[i],x);},lo,xj[i].h)&&run([&](D x){return comb(d,cM[i],x)-D(I(1));},xj[i].l,hi),"cM"); so=so+om[i]; hj.push_back(v1*om[i]*Bj(xj[i],cM[i][0],G,s6)); } chk(so.h<=1,"sum omega");
      I BX(std::max((L)0,cX[0].h)),BY(std::max((L)0,cY[0].h)),cy=v2*gm*nud,r3,Nv; if(!B){ r3=root(Nh,3); Nv=sqr(r3); }
      vector<I> br{x1,x2}; for(auto&q:xj) br.push_back(q); std::sort(br.begin(),br.end(),[](I a,I b){return a.l<b.l;});
      auto F=[&](auto x,bool fa,bool fb,int sgn,I step){ typedef decltype(x) S; S x2_=sqr(x),x4=sqr(x2_),x6=x4*x2_,y=pw(x,5)-S(I(1)); S s=x4+S(step);
          if(!B) s=s+S(I(8))*sqr(x2_-S(w0))-S(I(8)*sqr(hh)+Nv-I(2)/I(3)/r3*Nh)-S(I(2)/I(3)/r3)*x6-S(v2*de); else s=s+S(I(8))*(x4-S(one+B1)*x2_+S(B1))-S(I(1)/I(3))-S(I(2)/I(3))*x6-S(t0)*sqr(x-S(I(1)));
          s=s-S(v2*gm*q9)*sqr(y)-S(B?I(16)/I(5)*(one-B1):mu)*y-S(I(5)*(one+ep))*sqr(x2_-S(k)*(fa?S(X1):X(x))-S(k0))-S(cy*(one+ey))*sqr((fb?S(Y2):Yy(x))-S(d0));
          if(fa) s=s-S(I(100)*(one+one/ep)*sqr(k)*BX)*(X(x)-S(X1)); if(fb) s=s-S(I(20)*cy*(one+one/ey)*BY)*S(I((L)sgn))*(Yy(x)-S(Y2)); if(!B){ S g[11]; GG(d,x,g); for(int i=0;i<11;i++) s=s+S(b[i])*g[i]; } return s; };
      if(ok) for(size_t i=0;i<=br.size();i++){ L u=i?br[i-1].l:lo,v=i<br.size()?br[i].h:hi; if(v>hi) v=hi; if(u>=v) continue; L c=(u+v)/2; if(i&&i<br.size()&&br[i-1].h>=br[i].l) continue; bool fa=i&&x1.h<=br[i-1].h,fb=i&&x2.h<=br[i-1].h; I st(0); for(int j=0;j<nl;j++) if(i&&xj[j].h<=br[i-1].h) st=st+hj[j]; (void)c;
          for(int s=1;s>=(fb?-1:1);s-=2){ if(B&&i==0){ L e=0.04L; bool t=bis([&](L p,L q){ J r=F(J(I(p,q),I(1),I(0)),false,false,1,st); return r.e.l>0; },1-e,1+e,&w)&&run([&](D x){return F(x,false,false,1,st);},u,1-e)&&run([&](D x){return F(x,false,false,1,st);},1+e,v); chk(t,"F near the ball"); }   // F(1)=F'(1)=0 by Section 7
              else chk(run([&](D x){return F(x,fa,fb,s,st);},u,v),"F"); } } }
    if(!ok){ bad++; printf("RECORD %d FAILED (%s, lambda %s, N %s):",r,kind.c_str(),s1.c_str(),n1.c_str()); for(auto&s:f) printf(" %s",s.c_str()); printf("  near %.8Lf\n",w); } if((r+1)%25==0){printf("records %d, failed %d, boxes %ld\n",r+1,bad,boxes);fflush(stdout);} }
  close(); if(cur!=ns-1) cov=false; all&=cov&&bad==0; printf("records %d, failed %d; covering of (lambda,N): %s\n",nc,bad,cov?"complete":"INCOMPLETE");
  int nm=0; for(int j=0;j<7;j++){ int p=PP[j]; I e(1); if(p==1) e=I(16)/(I(15)*PI); else if(p==3) e=I(32)/(I(105)*PI); else for(int i=0;i<p/2;i++) e=e*I(2*i+1)/I(2*(3+i)); I bp=e*I(6)*pw(sqrt(I(8)),p)/I(6+p);
    for(int i=0;i<nk;i++) if(usedK[j][i]){ nm++; I A=T[j][i][0],l=T[j][i][1]; auto Jq=[&](int m,D b){ D c=D(I(1))-b,s=pw(b,m+1)*D(I(1)/I(m+1)); I cf=I(1)/I(6); for(int k=0;k<=m;k++){ D t=c*D(cf); if(m-k>0) t=t*pw(b,m-k); if(k>0) t=t*pw(c,k); s=s+t; cf=cf*I(m-k)/I(7+k); } return s; };          // C(m,k)B(k+1,6)
        auto f=[&](D b){ D j0=Jq(0,b),j2=Jq(2,b),jp=Jq(p,b),w_=sqrt(j0/j2); D c=jp/j0*pw(w_,p)*D(I(1)/bp),ph=D(l)/(D(I(2)*phB)*j0*w_); return p>2? D(A)+ph-c : c+ph-D(A); };
        if(!(nonneg(l)&&bis([&](L u,L v){return pos(f,u,v);},0,1,&w))){all=false;printf("moment constant p=%d no %d fails near %.6Lf\n",p,i,w);} } }
  printf("moment constants checked: %d, boxes %ld\n",nm,boxes); puts(all?"ALL VERIFIED":"SOMETHING FAILED"); return all?0:1; }
