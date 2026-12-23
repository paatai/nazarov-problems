// (3.12) with the printed formula, only on cells meeting x+y<=1; every accepted cell must satisfy (x_+y^)/2<q* (then the printed formula IS a lower bound)
#include "iv.hpp"
static long cells=0,skipped=0,tot=0; static int md=0; static double mn=1e9; static bool ok=true;
static void rec(Fun&F,double x,double X,double y,double Y,int d,double thr){
  if(x+y>1){ skipped++; return; }
  Iv D(std::max(0.0,(Iv(y)-Iv(X)).lo)), j(F.Jlo(y,Y)); double c=0.5*(x+Y);
  double v=(sqr(D)+sqr(j)-sqr(Iv(2.0)*F.Q(Iv(c))-F.Q(Iv(x)))).lo;
  if(v>thr && c<F.qstar.lo){ cells++; if(d>md)md=d; if(v<mn)mn=v; return; }
  if(d>18){ ok=false; return; }
  double m=0.5*(x+X),n=0.5*(y+Y); rec(F,x,m,y,n,d+1,thr); rec(F,m,X,y,n,d+1,thr); rec(F,x,m,n,Y,d+1,thr); rec(F,m,X,n,Y,d+1,thr); }
int main(){ Fun F; for(double thr:{1e-7,0.00104}){ cells=skipped=0; md=0; mn=1e9; rec(F,.25,.5,33/64.,.75,0,thr); printf("%s thr=%g cells=%ld skipped(outside x+y<=1)=%ld depth=%d min=%.6g\n",ok?"VERIFIED":"FAILED",thr,cells,skipped,md,mn);} }
