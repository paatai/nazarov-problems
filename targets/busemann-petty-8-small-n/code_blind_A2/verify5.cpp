// Curated by Paata Ivanisvili
// RIGOROUS check of certificate5.json (Lemma 7 of the report, R^5). Own interval arithmetic: long double end points (64 bit mantissa); the operations
// +,-,*,/,sqrt are correctly rounded by IEEE 754, and every result is moved outward by 2^-62|x|+1e-4900; log and fifth roots are not taken from a library.
// Every inequality g>0 on an interval is proved by bisection with the mean value form g(m)+g'([u,v])([u,v]-m); g' is computed by automatic
// differentiation (forward mode, dual numbers with interval entries). Input: the text written by to_text5.py.
// g++ -O2 -std=c++17 -frounding-math -o verify5 verify5.cpp; python3 to_text5.py certificate5.json > cert5.txt; ./verify5 < cert5.txt
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <iostream>
#include <algorithm>
typedef long double L; static const L INF=INFINITY;
// |fl(z)-z|<=2^-64|fl(z)| for the rounded result (and at most the smallest subnormal number, which is below 1e-4900): a shift by 2^-62|x|+1e-4900 is outward
static inline L dn(L x){return x-(fabsl(x)*0x1p-62L+1e-4900L);} static inline L up(L x){return x+(fabsl(x)*0x1p-62L+1e-4900L);}
struct I{L l,h; I(L a=0):l(a),h(a){} I(L a,L b):l(a),h(b){}};
inline I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));} inline I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));} inline I operator-(I a){return I(-a.h,-a.l);}
inline I operator*(I a,I b){L p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h; if(!(p==p&&q==q&&r==r&&s==s)) return I(-INF,INF); return I(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));}
inline I operator/(I a,I b){ if(!(b.l>0||b.h<0)) return I(-INF,INF); L p=a.l/b.l,q=a.l/b.h,r=a.h/b.l,s=a.h/b.h; if(!(p==p&&q==q&&r==r&&s==s)) return I(-INF,INF); return I(dn(std::min(std::min(p,q),std::min(r,s))),up(std::max(std::max(p,q),std::max(r,s))));}
inline I sqrt(I a){ return I(a.l<=0?0:std::max((L)0,dn(sqrtl(a.l))),up(sqrtl(std::max(a.h,(L)0))));}
inline I sqr(I a){ L p=a.l*a.l,q=a.h*a.h; if(a.l<=0&&a.h>=0) return I(0,up(std::max(p,q))); return I(std::max((L)0,dn(std::min(p,q))),up(std::max(p,q)));}
struct D{I v,d; D(I a=I(0),I b=I(0)):v(a),d(b){} D(L a):v(a),d(0){}};
inline D operator+(D a,D b){return D(a.v+b.v,a.d+b.d);} inline D operator-(D a,D b){return D(a.v-b.v,a.d-b.d);} inline D operator*(D a,D b){return D(a.v*b.v,a.v*b.d+a.d*b.v);}
inline D operator/(D a,D b){ I q=a.v/b.v; return D(q,(a.d-q*b.d)/b.v);} inline D sqrt(D a){ I s=sqrt(a.v); return D(s,a.d/(I(2)*s));} inline D sqr(D a){return D(sqr(a.v),I(2)*a.v*a.d);}
template<class T> T pw(T a,int n){ T r=a; int k=1; if(n==1) return a; T b=pw(a,n/2); r=sqr(b); if(n%2) r=r*a; (void)k; return r; }
static I atanh2(I s){ I t=s*s,p=s,r(0); const int n=48; for(int k=0;k<n;k++){ r=r+p/I(2*k+1); p=p*t; } L m=std::max(fabsl(p.l),fabsl(p.h)); L e=up(up(m*2)/(2*n+1)); e=up(e*1.2L); return I(2)*(r+I(-e,e)); }
static I LN2; static I lg(I a){ auto f=[&](L x){ int e; L m=frexpl(x,&e); if(m<0.70710678L){m*=2;e--;} I M(m); return atanh2((M-I(1))/(M+I(1)))+I(e)*LN2; }; return I(f(a.l).l,f(a.h).h); }
static I num(const std::string&s){ L x=strtold(s.c_str(),0); if(x==0) return I(0); return I(dn(x),up(x)); }
// fifth root by bracketing: returns interval containing a^(1/5)
static I root5(I a){ auto p5=[&](L x){I y(x); return y*y*y*y*y;}; L g=powl(a.l,0.2L); L lo=g; while(p5(lo).h>a.l) lo-=1e-17L*fabsl(g)+1e-19L; L k=powl(a.h,0.2L); L hi=k; while(p5(hi).l<a.h) hi+=1e-17L*fabsl(k)+1e-19L; return I(lo,hi); }
static long boxes=0;
template<class F> bool bis(F g,L a,L b,L*w){ std::vector<std::pair<L,L>> st{{a,b}}; long n=0; while(!st.empty()){ auto c=st.back(); st.pop_back(); boxes++; if(++n>40000000L){*w=c.first;return false;}
    L u=c.first,v=c.second,m=(u+v)/2; int r=g(u,v); if(r==1) continue; if(!(m>u&&m<v)||v-u<1e-15L){*w=m;return false;} st.push_back({u,m}); st.push_back({m,v}); } return true; }
// proves f>0 on [u,v] by the mean value form
template<class F> int pos(F f,L u,L v){ L m=(u+v)/2; I X(u,v); D z=f(D(X,I(1))); if(z.v.l>0) return 1; I fm=f(D(I(m),I(0))).v; I e=fm+z.d*(X-I(m)); return e.l>0?1:0; }
int main(){ LN2=atanh2(I(1)/I(3)); int ns,nc; bool all=true; auto rd=[&](){std::string s;std::cin>>s;return s;}; auto R=[&](){return num(rd());}; std::cin>>ns>>nc; L w=0;
  std::vector<std::vector<I>> S; std::vector<std::vector<std::string>> Ss;
  // strips: l1 l2 hasLo lo[4] hi[4]
  for(int i=0;i<ns;i++){ std::string a=rd(),b=rd(); int h=atoi(rd().c_str()); std::vector<I> z; std::vector<std::string> t{a,b}; for(int k=0;k<8;k++){ std::string q=rd(); t.push_back(q); z.push_back(num(q)); } 
    I l1=num(a),l2=num(b); I lo=sqrt(I(3)*l1/I(7)),hi=sqrt(I(3)*l2); bool ok=true;
    auto G=[&](D x,D&y,D&x5,D&g3,D&g4){ D x2=sqr(x),x4=sqr(x2); y=x4-D(1); x5=x4*x; D x7=x5*x2; g3=x7-D(l2)*x5; g4=D(l1)*x5-x7; };
    if(h) { if(z[2].l<0||z[3].l<0) ok=false; ok&=bis([&](L u,L v){ return pos([&](D x){D y,x5,g3,g4;G(x,y,x5,g3,g4); return D(z[0])+D(z[1])*y+D(z[2])*g3+D(z[3])*g4+x5;},u,v);},lo.l,hi.h,&w); }
    if(z[6].l<0||z[7].l<0) ok=false; ok&=bis([&](L u,L v){ return pos([&](D x){D y,x5,g3,g4;G(x,y,x5,g3,g4); return D(z[4])+D(z[5])*y+D(z[6])*g3+D(z[7])*g4-x5;},u,v);},lo.l,hi.h,&w);
    if(i==0? a!="1.0" : a!=Ss.back()[1]) {printf("strip gap at %s\n",a.c_str()); ok=false;} if(!ok) printf("STRIP FAILED %s %s\n",a.c_str(),b.c_str()); all&=ok; S.push_back(z); Ss.push_back(t); }
  { I l=num(Ss.back()[1]); // lambda_max: l^2 > 1/(a+(b-a)A/(A+B)), a=9/49,b=9, A=(3/7)^(5/2)-(3/7)^(7/2), B=3^(7/2)-3^(5/2)
    I x=I(3)/I(7); I A=sqr(x)*sqrt(x)*(I(1)-x),Bb=I(9)*sqrt(I(3))*I(2); I E=I(9)/I(49)+(I(9)-I(9)/I(49))*A/(A+Bb); bool ok=(l*l*E).l>1; printf("strips %d, lambda range covered: %s, boxes %ld\n",ns,ok?"yes":"NO",boxes); all&=ok; }
  // records grouped by strips: kind l1 l2 N1 N2 ra hasrb rb  data
  int cur=0; std::string cN="",cR=""; bool okc=true; long cnt=0; std::string pl1="",pN1="",pN2="",prb=""; L worst=INF;
  for(int i=0;i<nc;i++){ std::string kind=rd(),a=rd(),b=rd(),n1=rd(),n2=rd(),sra=rd(); int hr=atoi(rd().c_str()); std::string srb=rd(); bool ok=true;
    I l1=num(a),l2=num(b),N1=num(n1),N2=num(n2),ra=num(sra),rb=num(srb);
    // ---- covering: strip order, N-cells contiguous, r0-cells contiguous
    if(i==0||a!=pl1){ if(i>0){ if(prb!="none"){okc=false;printf("r0 not closed before %s\n",a.c_str());} if(!(num(pN2).l>=S[cur][4].h||pN2==Ss[cur][6])){okc=false;printf("N not closed in strip %s: %s\n",Ss[cur][0].c_str(),pN2.c_str());} cur++; }
        if(cur>=ns||a!=Ss[cur][0]||b!=Ss[cur][1]){okc=false;printf("strip order %s\n",a.c_str());}
        // first N-cell starts at or below max(1,-lo)
        bool s0=n1=="1.0"||(cur>0&&(N1.h<=-S[cur][0].h||"-"+n1==Ss[cur][2])); if(!s0){okc=false;printf("N start %s\n",n1.c_str());}
        if(!(ra.h<=sqrt(I(3)*l1/I(7)).l)){okc=false;printf("r0 start %s\n",sra.c_str());} }
    else if(n1!=pN1){ if(prb!="none"||n1!=pN2){okc=false;printf("N gap %s\n",n1.c_str());} if(!(ra.h<=sqrt(I(3)*l1/I(7)).l)){okc=false;printf("r0 start %s\n",sra.c_str());} }
    else if(sra!=prb||n2!=pN2){okc=false;printf("r0 gap %s %s\n",sra.c_str(),prb.c_str());}
    pl1=a;pN1=n1;pN2=n2;prb=hr?srb:"none";
    L lo=ra.l,hi=sqrt(I(3)*l2).h; I one(1); I c5(0); if(hr&&!(rb.l>0&&rb.h<1)){ok=false;printf("   rb\n");} if(hr){ I bb=rb; c5=I(3)/I(2)*((one-bb)*(one-bb*bb)-(one-bb*bb*bb)/I(3)+I(2)*bb*lg(bb)+bb*(one-bb*bb)+bb-bb*bb); }
    auto fun=[&](D x,D&y,D&X,D*g,int side){ D x2=sqr(x),x4=sqr(x2),x5=x4*x,x7=x5*x2; y=x4-D(1); X=x7-D(1); g[0]=x5-D(N2); g[1]=D(N1)-x5; g[2]=x7-D(l2)*x5; g[3]=D(l1)*x5-x7; if(hr){ g[4]=D(c5)-(side<0?sqr(D(1)-x):D(0)); } else g[4]=D(0); };
    I sr=sqrt(ra); auto om=[&](D t){ D s=sqrt(D(ra)+t); return D(sr)*(D(I(2)/I(3))*s*s*s-D(I(2)*ra)*s); }; I om1=om(D(I(1),I(0))).v; auto Wf=[&](D x){return om(x)-D(om1);}; I a1=sqrt(ra/(one+ra));
    auto run=[&](const char*nm,auto f){ bool t=true; if(lo<1) t&=bis([&](L u,L v){return pos([&](D x){return f(x,-1);},u,v);},lo,1,&w); t&=bis([&](L u,L v){return pos([&](D x){return f(x,1);},u,v);},std::max(lo,(L)1),hi,&w); if(!t){ok=false;printf("   FAIL %s near %.10Lf\n",nm,w);} };
    auto nn=[&](I z,const char*m){ if(z.l<0&&!(z.l==0)){ if(!(z.h==0)) {ok=false;printf("   negative %s\n",m);} } };
    // section curve
    auto m0=[&](D c){return D(1)+c*(D(-2)+c*(D(2)+c*(D(-1)+c*D(I(1)/I(5)))));}; auto m2=[&](D c){return D(I(1)/I(3))+c*(D(-1)+c*(D(I(6)/I(5))+c*(D(-(I(2)/I(3)))+c*D(I(1)/I(7)))));}; I bq=I(8)*sqrt(I(7))/I(15); I iN=one/root5(N2);
    if(kind=="empty"){ I al=R(),e[5]; for(int k=0;k<5;k++){e[k]=R();nn(e[k],"E");} run("E",[&](D x,int sd){D y,X,g[5];fun(x,y,X,g,sd); D s=D(al)*y; for(int k=0;k<5;k++) s=s+D(e[k])*g[k]; return s;}); }
    else if(kind=="cell"){ I Nh=R(),de=R(),al=R(),gm=R(),w0=R(),hh=R(),Qb=R(),qa=R(),qb[5]; nn(de,"de");nn(gm,"gm");nn(hh,"hh"); for(int k=0;k<5;k++){qb[k]=R();nn(qb[k],"qb");} I Pb=R(),pa=R(),pb[5]; for(int k=0;k<5;k++){pb[k]=R();nn(pb[k],"pb");}
      // E W=-E Q lies in [-Qb,Pb]; this must be contained in [w0-hh,w0+hh]
      if(!((w0-hh+Qb).h<=0&&(w0+hh-Pb).l>=0)){ok=false;printf("   FAIL centre\n");} I k=R(),k0=R(),d=R(),d0=R(),mu=R(),fb[5]; for(int j=0;j<5;j++){fb[j]=R();nn(fb[j],"fb");}
      I r5=root5(Nh),vh=pw(r5,4),sl=I(4)/I(5)/r5,v2=pw(root5(N2),4); I th2=N2/sqrt(l1); if(th2.h>1) th2=I(1); I th1=N1/sqrt(l2); I xs=sqrt(l1/I(7))*iN;
      auto par=[&](D a){D t=a-D(1); return D(de)+D(al)*t+D(gm)*sqr(t);}; auto G0=[&](D a){D a5=pw(a,5); return a5*a-D(I(6)/I(5))*a5+D(I(1)/I(5));};
      bool t=bis([&](L u,L v){ auto A=[&](D c){D M=m0(c); return D(bq*th2)*sqrt(m2(c))/(M*sqrt(M));}; auto Xc=[&](D c){return D(xs)*sqrt(m0(c)/m2(c));};
          D cu=D(I(u,v),I(1)); I aa(A(D(I(u),I(0))).v.l,A(D(I(v),I(0))).v.h),xx(Xc(D(I(u),I(0))).v.l,Xc(D(I(v),I(0))).v.h); (void)cu;
          if(pos([&](D c){D a=A(c); return par(a)-G0(a);},u,v)) return 1; if((aa*xx).l>1) return pos([&](D c){D a=A(c),x=Xc(c),ix=D(1)/x; return par(a)-pw(a,6)*(D(1)-x)-(D(1)-pw(ix,5))*D(I(1)/I(5));},u,v); return 0; },0,1,&w);
      if(!t){ok=false;printf("   FAIL Gamma near c=%.10Lf\n",w);} L al0=(bq*sqrt(I(1)/I(3))*th1).l,al1=(bq*sqrt(I(1)/I(3))*th2).h; if(!bis([&](L u,L v){return pos([&](D a){return par(a)-G0(a);},u,v);},al0,al1,&w)){ok=false;printf("   FAIL Gamma0\n");}
      run("Q",[&](D x,int sd){D y,X,g[5];fun(x,y,X,g,sd); D s=D(Qb)+D(qa)*y-(D(a1/I(4))*y-Wf(x)); for(int j=0;j<5;j++) s=s+D(qb[j])*g[j]; return s;});
      run("P",[&](D x,int sd){D y,X,g[5];fun(x,y,X,g,sd); D s=D(Pb)+D(pa)*y+(D(a1/I(4))*y-Wf(x)); for(int j=0;j<5;j++) s=s+D(pb[j])*g[j]; return s;});
      run("F",[&](D x,int sd){D y,X,g[5];fun(x,y,X,g,sd); D W=Wf(x); D T=D(k)*X+D(k0),U=y-D(d)*X-D(d0),x5=g[0]+D(N2);
          // 28(W-w0)^2-18(W-T)^2=10W^2+W(36T-56w0)-18T^2+28w0^2
          D s=D(one-vh+sl*Nh-v2*de+I(28)*(sqr(w0)-sqr(hh)))+D(10)*sqr(W)+W*(D(36)*T-D(I(56)*w0))-D(18)*sqr(T)-D(sl)*x5-D(v2*gm/I(64))*(sqr(y)+D(3)*sqr(U))-D(mu)*y; for(int j=0;j<5;j++) s=s+D(fb[j])*g[j]; return s;}); }
    else { // ball
      I Cs=R(),Qb=R(),qa=R(),qb[5]; nn(Qb,"Qb"); for(int j=0;j<5;j++){qb[j]=R();nn(qb[j],"qb");} I k=R(),d=R(); I v2=pw(root5(N2),4); if(!(Cs.l>=3)||a!="1.0"||n1!="1.0"||hr) ok=false; I xs=sqrt(I(1)/I(7))*iN;
      auto j5=[&](I a){return I(1)/I(5)+a*(I(2)/I(5)+a*(I(3)/I(5)+a*(I(4)/I(5)+a)));};
      bool t=bis([&](L u,L v){ auto A=[&](D c){D M=m0(c); return D(bq)*sqrt(m2(c))/(M*sqrt(M));}; auto Xc=[&](D c){return D(xs)*sqrt(m0(c)/m2(c));}; I aa(A(D(I(u),I(0))).v.l,A(D(I(v),I(0))).v.h),xx(Xc(D(I(u),I(0))).v.l,Xc(D(I(v),I(0))).v.h);
          if(j5(aa).h<=Cs.l) return 1; if((aa*xx).l>1) return pos([&](D c){D a=A(c),x=Xc(c),ix=D(1)/x; return D(Cs)*sqr(a-D(1))-pw(a,6)*(D(1)-x)-(D(1)-pw(ix,5))*D(I(1)/I(5));},u,v); return 0; },0,1,&w); if(!t){ok=false;printf("   FAIL ball Gamma\n");}
      run("Q",[&](D x,int sd){D y,X,g[5];fun(x,y,X,g,sd); D s=D(Qb)+D(qa)*y-(D(a1/I(4))*y-Wf(x)); for(int j=0;j<5;j++) s=s+D(qb[j])*g[j]; return s;});
      auto Wp=[&](L t){return I(t)*sqrt(ra/(ra+I(t)));}; auto W2=[&](L t){I s=sqrt(ra+I(t)); return sr*(I(2)*ra+I(t))/(I(2)*s*s*s);}; auto Wv=[&](L t){return Wf(D(I(t),I(0))).v;};
      auto Sv=[&](L t){ if(fabsl(t-1)>1e-3L) return Wv(t)/(I(t)-one); I p=Wp(t),q=Wp(1); return I(std::min(p.l,q.l),std::max(p.h,q.h)); }; auto qv=[&](L t){ if(fabsl(t-1)>1e-2L) return (a1/I(4)*(pw(I(t),4)-one)-Wv(t))/sqr(I(t)-one); I p=I(3)*a1*sqr(I(t))-W2(t),q=I(3)*a1-W2(1); return I(std::min(p.l,q.l),std::max(p.h,q.h))/I(2); };
      auto f=[&](L u,L v){ I x(u,v); I Sx(Sv(u).l,Sv(v).h); L qh=qv(v).h; I P(1),Y(1),p(1); for(int j=1;j<7;j++){p=p*x; P=P+p; if(j<4) Y=Y+p;} I g=I(10)*sqr(Sx)+I(36)*k*Sx*P-I(18)*sqr(k*P)-I(28)*Qb*I(0,qh)-(I(1)/I(5)+x*(I(2)/I(5)+x*(I(3)/I(5)+x*I(4)/I(5))))-v2*Cs/I(64)*(sqr(Y)+I(3)*sqr(Y-d*P)); return g.l>=0.1L?1:0; };
      if(!bis(f,lo,1,&w)||!bis(f,1,hi,&w)){ok=false;printf("   FAIL F1 near %.10Lf\n",w);} }
    cnt++; all&=ok; if(!ok) printf("RECORD FAILED %s l[%s,%s] N[%s,%s] r0[%s,%s]\n",kind.c_str(),a.c_str(),b.c_str(),n1.c_str(),n2.c_str(),sra.c_str(),srb.c_str()); if(cnt%100==0){printf("records %ld boxes %ld\n",cnt,boxes);fflush(stdout);} }
  if(prb!="none"){okc=false;printf("r0 not closed at the end\n");} if(!(num(pN2).l>=S[cur][4].h||pN2==Ss[cur][6])){okc=false;printf("N not closed at the end\n");} if(cur!=ns-1){okc=false;printf("strips missing\n");}
  all&=okc; printf("records %ld, covering of (lambda,N,r0): %s, boxes %ld\n",cnt,okc?"complete":"INCOMPLETE",boxes); printf(all?"ALL VERIFIED\n":"SOMETHING FAILED\n"); return all?0:1; }
