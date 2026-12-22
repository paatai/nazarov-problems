// Rigorous verification of every numerical claim of the paper used in the proof
// of the two-point inequality and of the Poincare inequality.
#include "iv.hpp"
#include <functional>
#include <string>
#include <vector>
typedef std::function<double(double,double,double,double)> LB2;
typedef std::function<double(double,double)> LB1;
struct Stat{ long cells=0; int depth=0; double minlb=1e300; bool ok=true; double fx=0,fy=0; };
static void rec2(const LB2&f,double a,double b,double c,double d,double thr,int dep,int maxd,Stat&s){
  double v=f(a,b,c,d);
  if(v>thr){ s.cells++; s.depth=std::max(s.depth,dep); if(v<s.minlb) s.minlb=v; return; }
  if(dep>=maxd){ if(s.ok){ s.fx=a; s.fy=c; } s.ok=false; return; }
  double m=0.5*(a+b),n=0.5*(c+d);
  rec2(f,a,m,c,n,thr,dep+1,maxd,s); if(!s.ok) return;
  rec2(f,m,b,c,n,thr,dep+1,maxd,s); if(!s.ok) return;
  rec2(f,a,m,n,d,thr,dep+1,maxd,s); if(!s.ok) return;
  rec2(f,m,b,n,d,thr,dep+1,maxd,s);
}
static void rec1(const LB1&f,double a,double b,double thr,int dep,int maxd,Stat&s){
  double v=f(a,b);
  if(v>thr){ s.cells++; s.depth=std::max(s.depth,dep); if(v<s.minlb) s.minlb=v; return; }
  if(dep>=maxd){ if(s.ok) s.fx=a; s.ok=false; return; }
  double m=0.5*(a+b); rec1(f,a,m,thr,dep+1,maxd,s); if(!s.ok) return; rec1(f,m,b,thr,dep+1,maxd,s);
}
static void run2(const char*nm,const LB2&f,double a,double b,double c,double d,double claim,double better){
  for(double thr:{claim,better}){ Stat s; rec2(f,a,b,c,d,thr,0,18,s);
    if(s.ok) printf("%-34s [%g,%g]x[%g,%g]  > %-9.3g VERIFIED cells=%ld depth=%d min lower bound=%.6g\n",nm,a,b,c,d,thr,s.cells,s.depth,s.minlb);
    else printf("%-34s [%g,%g]x[%g,%g]  > %-9.3g FAILED near (%.8g,%.8g)\n",nm,a,b,c,d,thr,s.fx,s.fy); }
}
static void run1(const char*nm,const LB1&f,double a,double b,double claim,double better){
  for(double thr:{claim,better}){ Stat s; rec1(f,a,b,thr,0,30,s);
    if(s.ok) printf("%-34s [%g,%g]  > %-9.3g VERIFIED cells=%ld depth=%d min lower bound=%.6g\n",nm,a,b,thr,s.cells,s.depth,s.minlb);
    else printf("%-34s [%g,%g]  > %-9.3g FAILED near %.8g\n",nm,a,b,thr,s.fx); }
}
static void pr(const char*n,Iv v,const char*claim,bool ok){ printf("%-34s in [%.15g, %.15g]  claim: %-22s %s\n",n,v.lo,v.hi,claim,ok?"OK":"*** NOT VERIFIED ***"); }
int main(){
  Fun F; Iv one(1.0),two(2.0),h(0.5),r2=F.r2,rm=F.r2-Iv(1.0);
  printf("ln2 [%.17g,%.17g]  pi [%.17g,%.17g]\n",LN2().lo,LN2().hi,PI().lo,PI().hi);
  printf("--- single point evaluations ---\n");
  pr("I(1/(2w))",F.I0,"",true);
  pr("gamma",F.gamma,"[1.945,1.946]",F.gamma.lo>=1.945&&F.gamma.hi<=1.946);
  pr("J(1/2)",F.J(0.5),"=1/2",F.J(0.5).lo<=0.5&&F.J(0.5).hi>=0.5);
  pr("J(x1)",F.J(F.x1),"",true);
  { Iv v=-two*sqr(F.dJ(0.5))+Iv(8.0)-Iv(4.0)*F.gamma*F.J(F.x1)/h; pr("CaseJ.II: bound of F''",v,"in [0.08,0.09]",v.lo>=0.08&&v.hi<=0.09); }
  { Iv v=sqr(F.dJ(0.5))-F.gamma; pr("J'(1/2)^2-gamma",v,"<-1",v.hi<-1); v=sqr(F.dJ(0.75))-F.gamma; pr("J'(3/4)^2-gamma",v,"<-1",v.hi<-1); }
  { auto f2=[&](double y){ return -F.gamma*rm/F.J(y)-h*F.d2Q(Iv(y)/two); };
    auto f1=[&](double y){ return one+rm*F.dJ(y)-F.dQ(Iv(y)/two); };
    Iv v=f2(0.5); pr("LJQ f''(1/2)",v,">0.03",v.lo>0.03); v=f2(0.5625); pr("LJQ f''(9/16)",v,">0.05",v.lo>0.05);
    // 4/5 is not a double: use the enclosure [a,b] around 4/5 and monotonicity of J there
    { double a=dn(0.8),b=up(0.8); Iv Jv(F.Jlo(a,b),F.Jhi(a,b)); Iv w=-F.gamma*rm/Jv-h*F.d2Q(Iv(a,b)/two); pr("LJQ f''(4/5)",w,"<-0.2",w.hi<-0.2); }
    v=f1(0.5); pr("LJQ f'(1/2)  [not in paper]",v,">0 (needed)",v.lo>0);
    v=f1(0.5625); pr("LJQ f'(9/16)",v,">0.05",v.lo>0.05); v=f1(0.9375); pr("LJQ f'(15/16)",v,"<-0.08",v.hi<-0.08); }
  { Iv v=F.d2L(0.25)-h*F.d2Q(Iv(0.625)); pr("LJQ d_x^2 G at (1/4,1)",v,"<-0.6",v.hi<-0.6); }
  { Iv v=h+rm*F.J(0.75)+F.L(0.25)-one; pr("G_LJQ(1/4,3/4)",v,">0.01",v.lo>0.01); }
  { Iv v=-two+two*F.dL(0.125)-two*F.dJ(0.5); pr("LJ g' on (1/2,9/16]",v,">=0.26",v.lo>=0.26);
    v=-two+two*F.dL(0.1875)-two*F.dJ(0.5625); pr("LJ g' on [9/16,19/32]",v,">=0.3",v.lo>=0.3);
    v=-two+two*F.dL(0.25)-two*F.dJ(0.59375); pr("LJ g' on [19/32,5/8]",v,">=0.17",v.lo>=0.17); }
  { Iv v=F.dQ(Iv(33.0/64)); pr("Q'(33/64)",v,">0",v.lo>0); pr("zero q* of Q'",F.qstar,"",true); }
  { Iv v=F.dL(0.25)-F.dQ(Iv(0.25)); pr("L'(1/4)-Q'(1/4)",v,"<-0.12",v.hi<-0.12);
    v=F.d2L(0.25)-F.d2Q(Iv(0.25)); pr("L''(1/4)-Q''(1/4)",v,">0.5",v.lo>0.5);
    v=F.d2L(0.5)-F.d2Q(Iv(0.5)); pr("L''(1/2)-Q''(1/2)",v,">0",v.lo>0); }
  { Iv u=log(F.w*Iv(64.0)), e=h*log(u)/u+log(two*sqrt(PI()))/u; Iv v=r2/(two*F.w*F.I0)*(one-e); pr("(2.6): constant at x=1/64",v,">1",v.lo>1);
    v=h*sqrt(Iv(6.0))+h*sqrt(u)-two; pr("g_P1(1/64)",v,">0.2",v.lo>0.2); }
  printf("--- partitions (first with the constant claimed, then with a much larger constant) ---\n");
  auto mid=[](double a,double b){ return 0.5*(a+b); }; // exact for the dyadic cells used here
  // (3.3)
  run2("(3.3) G[B], case LJQ.I",[&](double x,double X,double y,double Y){
      Iv d(std::max(0.0,(Iv(y)-Iv(X)).lo)); Iv j(F.Jlo(y,Y));
      Iv m=imax(sqrt(sqr(d)+sqr(j)),d+rm*j);
      return (m+F.L(x)-two*F.Q(Iv(mid(X,Y)))).lo; },1/16.,.25,.5,.75,1e-6,0.0018);
  // (3.7)
  run1("(3.7) G_LJQ(1/16,y)",[&](double y,double Y){ return (Iv(y)-Iv(1/16.)+rm*Iv(F.Jlo(y,Y))+F.L(1/16.)-two*F.Q(Iv(1/32.)+Iv(Y)/two)).lo; },.5,.75,1e-4,0.00146);
  // (3.8)
  run1("(3.8) h_LJ1",[&](double c,double C){ return (two*Iv(c)-h+rm*Iv(F.Jlo(2*c-.25,2*C-.25))+F.L(.25)-two*Iv(F.Jhi(c,C))).lo; },.5,.625,0.01,0.028);
  // (3.11): literal formula
  run2("(3.11) h_QJQ1",[&](double x,double X,double y,double Y){
      return (Iv(y)-Iv(X)+F.J(Y)*F.dJ(Y)-(two*F.Q(Iv(mid(x,Y)))-F.Q(Iv(x)))*F.dQ(Iv(mid(x,y)))).lo; },.25,.5,.5,33/64.,1e-5,0.0066);
  // (3.12): literal formula of the paper (NOT a lower bound when (x+Y)/2>q*)
  run2("(3.12) literal formula",[&](double x,double X,double y,double Y){
      Iv d(std::max(0.0,(Iv(y)-Iv(X)).lo)); Iv j(F.Jlo(y,Y));
      return (sqr(d)+sqr(j)-sqr(two*F.Q(Iv(mid(x,Y)))-F.Q(Iv(x)))).lo; },.25,.5,33/64.,.75,1e-7,0.00104);
  // (3.12) with the correct supremum of 2Q((x+y)/2)-Q(x)
  run2("(3.12) repaired formula",[&](double x,double X,double y,double Y){
      Iv d(std::max(0.0,(Iv(y)-Iv(X)).lo)); Iv j(F.Jlo(y,Y));
      Iv D=two*Iv(F.Qhi(mid(x,y),mid(x,Y)))-F.Q(Iv(x)); // >=0
      return (sqr(d)+sqr(j)-sqr(D)).lo; },.25,.5,33/64.,.75,1e-7,0.00104);
  // (3.13)
  run2("(3.13) -(1/2) d_x g_QJ",[&](double x,double X,double y,double Y){
      double c=mid(x,y),C=mid(X,Y); Iv v=Iv(y)-Iv(X);
      Iv Mlo=two*Iv(F.Jlo(c,C))-F.Q(Iv(X)), Mhi=two*Iv(F.Jhi(c,C))-F.Q(Iv(x));
      if(C<F.x1) v=v+Mlo*F.dJ(C);
      else { Iv p=F.dJ(c),q=F.dJ(C); double a=std::max(std::max(std::fabs(p.lo),std::fabs(p.hi)),std::max(std::fabs(q.lo),std::fabs(q.hi))); v=v-Mhi*Iv(a); }
      return (v-Mhi*F.dQ(Iv(x))).lo; },.25,.5,.5,.625,1e-5,0.0098);
  // (3.14)
  run2("(3.14) h_QJ2",[&](double x,double X,double y,double Y){
      Iv d(std::max(0.0,(Iv(y)-Iv(X)).lo));
      return (sqrt(sqr(d)+sqr(F.J(Y)))+F.Q(Iv(x))-two*Iv(F.Jhi(mid(x,y),mid(X,Y)))).lo; },.25,.5,.625,1,1e-7,0.00048);
  // (4.2), (4.3)
  run1("(4.2) G_P",[&](double x,double X){ return (h*(F.L(x)+F.J(1-x))-two*Iv(X)*(one-Iv(x))).lo; },1/64.,.25,1e-4,0.0128);
  run1("(4.3) h_P2",[&](double x,double X){ return (-h*F.dQ(Iv(x))+h*F.dJ(1-x)-Iv(4.0)*Iv(X)+two).lo; },.25,.5,1e-4,0.033);
  printf("--- predecessor, beta=1/2 ---\n");
  { auto g=[&](double y,double Y){ Iv H(0.25); return (h/F.Q(Iv(Y))-(F.a0-two*F.a1*H+Iv(4.0)*F.a1*Iv(Y))-Iv(0.125)*sqr(H)/(F.Q(Iv(y))*sqr(F.Q(Iv(y))))).lo; };
    double u=g(.25,.375),v=g(.375,.5); printf("g_Q1(1/4,[1/4,3/8])>=%.9g claim >0.01 %s;  g_Q1(1/4,[3/8,1/2])>=%.9g claim >0.001 %s\n",u,u>0.01?"OK":"NO",v,v>0.001?"OK":"NO"); }
  run2("g_Q2 (beta=1/2) on [1/4,1/2]^2",[&](double a,double A,double y,double Y){
      return (-Iv(12.0)*F.a1*sqr(Iv(A))+(two*F.a0+Iv(8.0)*F.a1*Iv(y))*Iv(a)-Iv(6.0)*F.a1*sqr(F.Q(Iv(Y)))).lo; },.25,.5,.25,.5,0.01,0.1);
  printf("J evaluations cached: %zu\n",F.cache.size());
  return 0;
}
