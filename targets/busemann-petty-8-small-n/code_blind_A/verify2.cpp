// Curated by Paata Ivanisvili
// SECOND, independent rigorous check of certificate_short.json (Lemma 6). No library for interval arithmetic and no libm logarithm:
// long double end points; +,-,*,/,sqrt are correctly rounded (IEEE 754) and then widened by one unit outward; log by its series with a remainder bound.
// Plain interval evaluation (no derivative formulas) with adaptive bisection. Input: the text file written by  python3 to_text.py
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <iostream>
#include <algorithm>
typedef long double L;
static L dn(L x){return nextafterl(x,-INFINITY);} static L up(L x){return nextafterl(x,INFINITY);}
struct I{L l,h; I(L a=0):l(a),h(a){} I(L a,L b):l(a),h(b){}};
I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));} I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));} I operator-(I a){return I(-a.h,-a.l);}
I operator*(I a,I b){L p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h; return I(dn(std::min({p,q,r,s})),up(std::max({p,q,r,s})));}
I operator/(I a,I b){ if(!(b.l>0||b.h<0)) return I(-INFINITY,INFINITY); L p=a.l/b.l,q=a.l/b.h,r=a.h/b.l,s=a.h/b.h; return I(dn(std::min({p,q,r,s})),up(std::max({p,q,r,s})));}
I sqr(I a){ I b=a*a; if(a.l<=0&&a.h>=0) return I(0,b.h); return I(std::max((L)0,b.l),b.h);} 
I sq(I a){ return I(a.l<=0?0:std::max((L)0,dn(sqrtl(a.l))),up(sqrtl(a.h)));}
I pw(I a,int n){ // a>=0
  I r(1); I x(a.l),y(a.h); I p(1),q(1); for(int i=0;i<n;i++){p=p*x;q=q*y;} return I(std::max((L)0,p.l),q.h);}
I atanh2(I s){ // 2 atanh(s), |s|<=0.34 : 2 sum s^(2k+1)/(2k+1), remainder <= 2|s|^(2n+1)/((2n+1)(1-s^2))
  I t=s*s,p=s,r(0); const int n=48; for(int k=0;k<n;k++){ r=r+p/I(2*k+1); p=p*t; } L m=std::max(fabsl(p.l),fabsl(p.h)); L e=up(up(m*2)/(2*n+1)); e=up(e*1.2L); return I(2)*(r+I(-e,e)); }
static I LN2;
I logp(L x){ int e; L m=frexpl(x,&e); if(m<0.70710678L){m*=2;e--;} I M(m); return atanh2((M-I(1))/(M+I(1)))+I(e)*LN2; }
I lg(I a){ if(!(a.l>0)) return I(-INFINITY,a.h>0?logp(a.h).h:-INFINITY); return I(logp(a.l).l,logp(a.h).h);} 
I hull(I a,I b){return I(std::min(a.l,b.l),std::max(a.h,b.h));}
static I num(const std::string&s){ L x=strtold(s.c_str(),0); if(x==0) return I(0); return I(dn(x),up(x)); }
static I PI(){ // Machin: 16 atan(1/5)-4 atan(1/239)
  auto at=[](int q){ I x=I(1)/I(q),t=x*x,p=x,r(0); for(int k=0;k<40;k++){ I u=p/I(2*k+1); r=(k%2)?r-u:r+u; p=p*t;} L e=up(p.h); return r+I(-e,e); }; return I(16)*at(5)-I(4)*at(239);} 
long boxes=0;
template<class F> bool bis(F f,L a,L b,L*w){ std::vector<std::pair<L,L>> st{{a,b}}; long n=0; while(!st.empty()){ auto c=st.back(); st.pop_back(); boxes++; if(++n>200000000L){*w=c.first;return false;} if(f(c.first,c.second)) continue; L m=(c.first+c.second)/2; if(!(m>c.first&&m<c.second)||c.second-c.first<1e-14L){*w=m;return false;} st.push_back({c.first,m}); st.push_back({m,c.second}); } return true; }
int main(){ LN2=atanh2(I(1)/I(3)); I pi=PI(); I B=I(3)*pi/I(8)*sq(I(8)/I(5)); printf("log2=[%.18Lf,%.18Lf] pi=[%.18Lf,%.18Lf] B=[%.18Lf,%.18Lf]\n",LN2.l,LN2.h,pi.l,pi.h,B.l,B.h);
  I one(1); int nc; std::cin>>nc; bool all=true; std::string prev="0.5";
  for(int c=0;c<nc;c++){ auto rd=[&](){std::string s;std::cin>>s;return s;}; std::string s1=rd(),s2=rd(); int first=atoi(rd().c_str()); auto R=[&](){return num(rd());};
    if(s1!=prev){printf("gap!\n");all=false;} prev=s2;
    I M4=R(),Ma=R(),Mb1=R(),Mb2=R(), Qb=R(),Qa=R(),Qb1=R(),Qb2=R(), v=R(),vc=R(),vc0=R(),va=R(),vb1=R(),vb2=R(), zm=R(),A=R(),C=R(),A1=R(),C1=R(),Dm=R(),ka=R(),k=R(),k0=R(),d=R(),d0=R(),M0=R(),mu=R(),b1=R(),b2=R();
    I R1=num(s1),R2=num(s2),r=sq(R1),a=sq(r/(one+r)); L lo=r.l,hi=sq(I(5)*R2).h; bool ok=true; L w=0; auto rep=[&](const char*n,bool t){ if(!t){printf("   FAIL %s near %.12Lf\n",n,w);ok=false;} };
    auto om=[&](L t){ I x(t); I z=sq(x/r); return sq(r)*(sq(x*(r+x))-r*lg(z+sq(one+z*z))); }; I om1=om(1); auto Wp=[&](L t){return om(t)-om1;};
    auto dW=[&](L t){return sq(r*I(t)/(r+I(t)));};
    // y, X, G1, G2 on [u,v]: y,X increasing; G1=x^4(x^2-2R2), G2=x^4(2R1-x^2)
    struct P{I x,y,X,x4,G1,G2;}; auto pol=[&](L u,L t){ P p; p.x=I(u,t); I x3=pw(p.x,3); p.y=x3-one; p.X=pw(p.x,6)-one; p.x4=pw(p.x,4); I x2=pw(p.x,2); p.G1=p.x4*(x2-I(2)*R2); p.G2=p.x4*(I(2)*R1-x2); return p; };
    auto nonneg=[&](I t){return t.l>=0||t.h==0;}; if(!(nonneg(Mb1)&&nonneg(Mb2)&&nonneg(Qb1)&&nonneg(Qb2)&&nonneg(vb1)&&nonneg(vb2)&&nonneg(b1)&&nonneg(b2)&&nonneg(C)&&nonneg(C1)&&nonneg(Qb))) rep("signs",false);
    rep("M",bis([&](L u,L t){P p=pol(u,t); return (M4+Ma*p.y+Mb1*p.G1+Mb2*p.G2-p.x4).l>0;},lo,hi,&w));
    rep("Q",bis([&](L u,L t){P p=pol(u,t); I W(Wp(u).l,Wp(t).h); return (Qb+(Qa-a/I(3))*p.y+W+Qb1*p.G1+Qb2*p.G2).l>0;},lo,hi,&w));
    rep("V",bis([&](L u,L t){P p=pol(u,t); return (v+va*p.y+vb1*p.G1+vb2*p.G2-sqr(p.y)/I(25)-I(16)/I(225)*sqr(p.y-vc*p.X-vc0)).l>0;},lo,hi,&w));
    rep("z",(B*M4/sq(I(2)*R1)).h<=zm.l||B.h<=zm.l);
    auto j=[&](I t){return I(5)/I(2)+I(5)*t+I(15)/I(4)*t*t+t*t*t;};
    auto Jc=[&](I AA,I CC){ return [&,AA,CC](L u,L t){ I p(u,t),q=one-p; I ww(std::max((L)0,(one-I(t)*zm).l),(one-I(u)*zm).h); if(ww.h<0) ww.h=0;
        // 1-p z and 1-p decrease in p: ratio z0=(1-pz)/(1-p) decreases in p as well
        I z0(std::max((L)0,((one-I(t)*zm)/(one-I(t))).l),std::max((L)0,((one-I(u)*zm)/(one-I(u))).h)); I e5=p*pw(zm,5)+q*pw(z0,5),e4=p*pw(zm,4)+q*pw(z0,4); I vp=p*sqr(zm-one)/q;
        return (lg(e5)-I(5)/I(4)*lg(e4)-AA-CC*vp).h<0; }; };
    if(first){ rep("J1",C.l>=0&&A.l==0&&A.h==0&&A1.l==0&&A1.h==0&&C1.l>=0&& C.l>=j(zm-one).h&&C1.l>=j(zm-one).h); }
    else { L top=(one/zm).h; rep("J",bis(Jc(A,C),0,top,&w)); rep("J'",bis(Jc(A1,C1),0,top,&w)); }
    rep("k",lg(one+Dm).l>=(I(3)/I(4)*lg(M4)+A1+C1*v).h&&ka.l>0&&(ka*Dm).h<=lg(one+Dm).l);
    if(!first){ I lm=I(3)/I(4)*(lg(M0)-one);
      rep("F",bis([&](L u,L t){ P p=pol(u,t); I W(Wp(u).l,Wp(t).h); I T=k*p.X+k0; 
          I f=ka*(I(8)*sqr(W)+I(32)*W*T-I(16)*sqr(T)+I(24)*Qb*W)-I(24)*ka*Qb*a/I(3)*p.y-I(3)/I(4)/M0*p.x4-lm-A-C*(sqr(p.y)/I(25)+I(16)/I(225)*sqr(p.y-d*p.X-d0))-mu*p.y+b1*p.G1+b2*p.G2; return f.l>0; },lo,hi,&w)); }
    else { // F/(x-1)^2>=1/2 ; S,q increasing, enclosed by end point values
      auto Sv=[&](L t){ if(fabsl(t-1)>1e-3L) return Wp(t)/(I(t)-one); return hull(dW(t),dW(1)); };
      auto W2=[&](L t){ return sqr(r/(r+I(t)))/(I(2)*dW(t)); };
      auto qv=[&](L t){ if(fabsl(t-1)>1e-2L) return (a/I(3)*(pw(I(t),3)-one)-Wp(t))/sqr(I(t)-one); return hull(I(2)*a*I(t)-W2(t),I(2)*a-W2(1))/I(2); };
      auto f=[&](L u,L t){ I x(u,t); I S(Sv(u).l,Sv(t).h); L qh=qv(t).h; I P(0); for(int i=0;i<6;i++) P=P+pw(x,i); I Y=one+x+pw(x,2);
          I g=ka*(I(8)*sqr(S)+I(32)*k*S*P-I(16)*sqr(k*P)-I(24)*Qb*I(0,qh))-(I(3)/I(4)*pw(x,2)+x/I(2)+I(1)/I(4))-C*(sqr(Y)/I(25)+I(16)/I(225)*sqr(Y-d*P)); return g.l>=0.5L; };
      rep("F1-",bis(f,lo,1,&w)); rep("F1+",bis(f,1,hi,&w)); rep("F1 data",k0.l==0&&k0.h==0&&d0.l==0&&d0.h==0&&b1.h==0&&b2.h==0&&num("1").l<=M0.l+1e-18L&&fabsl(mu.l+1)<1e-18L); }
    all&=ok; printf("[%s,%s] %s  boxes so far %ld\n",s1.c_str(),s2.c_str(),ok?"ok":"FAILED",boxes); fflush(stdout); }
  // range: R_max=(1/2)(76*2^(3/2)/(75+5^(3/2)))^(2/3) < last R2, i.e. (2R2)^3 > (76*2^(3/2)/(75+5^(3/2)))^2
  I l=pw(I(2)*num(prev),3), m=sqr(I(76)*sq(I(8))/(I(75)+sq(I(125)))); printf("range covered: %s\n",l.l>m.h?"yes":"NO"); all&=l.l>m.h;
  printf(all?"ALL CELLS VERIFIED (second program)\n":"SOMETHING FAILED\n"); }
