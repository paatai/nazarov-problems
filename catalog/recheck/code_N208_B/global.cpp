// Global check without case distinctions: rigorous lower bound of G[B_w] on boxes covering the whole triangle 0<=x<=y<=1.
// Boxes that stay undecided at the finest level are listed by their distance to the zero set {x=y} u {x=0} u {(0,1)}.
#define main main_verify
#include "verify.cpp"
#undef main
static long nok=0,nun=0; static double maxh_un_far=0; static int fine;
static std::vector<std::array<int,4>> und;
#include <array>
static double Gl(int x1,int x2,int y1,int y2,iv s2m1){ iv two(2.0); iv h=D(std::max(0,y1-x2)); iv by(Bmin(2*y1,2*y2)),bx(Bmin(2*x1,2*x2)),bc(Bmax(x1+y1,x2+y2)); iv r=bx-two*bc; return std::max((isqrt(sqr(h)+sqr(by))+r).lo,(h+s2m1*by+r).lo);} 
static void go(int x1,int x2,int y1,int y2,iv s){ if(x1>=y2) return; if(Gl(x1,x2,y1,y2,s)>0){nok++;return;} int d=x2-x1; if(d<=fine){ nun++; und.push_back({x1,x2,y1,y2}); return;} int mx=(x1+x2)/2,my=(y1+y2)/2; go(x1,mx,y1,my,s);go(mx,x2,y1,my,s);go(x1,mx,my,y2,s);go(mx,x2,my,y2,s);} 
int main(int argc,char**argv){ K=atoi(argv[1]); N=1<<K; fine=1; iv_init(); const iv one(1.0),two(2.0),half(0.5); iv s2m1=SQ2-one; SLN2=one/isqrt(LN2); A_=iv(4.0)*SQ2-iv(3.0); B_=iv(12.0)-iv(8.0)*SQ2; al0=iv(4.0)*SQ2-iv(5.0); al1=iv(3.0)-two*SQ2; t0=Phi_inv(iv(16.0)/iv(29.0)); iv p=INVSQ2PI*iexp(-(sqr(t0)*half)); kap=one/(two*(iv(29.0)/iv(32.0))*p); gam=sqr(kap); IX1=35*(2*N)/64; tables(); Jx1=iv(0.5)*iexp(sqr(t0)*half); TJ[IX1]=Jx1; TB[IX1]=Jx1;
 go(0,N,0,N,s2m1);
 double hmax=0,xmax=0; long nd=0,nx=0,nc=0,nother=0; double hh=0.0; 
 for(auto&b:und){ double x=b[0]/(double)N,y=b[2]/(double)N,h=(b[3]-b[0])/(double)N; double dc=std::hypot(x,1-b[3]/(double)N); 
   bool diag=h<=0.0625, left=(b[1]/(double)N)<=1/64.; bool corner=dc<=1/32.; if(diag)nd++; else if(left)nx++; else if(corner)nc++; else {nother++; if(nother<10)printf("  other: x=%g y=%g\n",x,y);} if(!left&&!corner) hmax=std::max(hmax,h); if(!diag&&!corner) xmax=std::max(xmax,b[1]/(double)N);} 
 printf("K=%d: boxes proved %ld, undecided at the finest level %ld: near diagonal (y-x<=1/16) %ld, x<=1/64 %ld, near (0,1) %ld, elsewhere %ld; largest y-x among undecided with x>1/64: %.4f; largest x among undecided with y-x>1/16: %.5f\n",K,nok,nun,nd,nx,nc,nother,hmax,xmax);
}
