// Curated by Paata Ivanisvili
// scan of the normalized S at the limit parameters: many points around x, 0, infinity and in the middle; several s
#include "own.h"
int main(int ac,char**av){Cert C=loadc(av[1]);int ns=atoi(av[2]);double dl=ac>3?atof(av[3]):0.5;int na=ac>4?atoi(av[4]):24;gl(12);
  for(int i=0;i<ns;i++){Q s=C.sm+C.hw*(ns>1?(Q)(2*i-(ns-1))/(ns-1):0);if(av[1][5]=='a'&&0){}Mod M=setup(C,lim(s));struct B{double v,l,th;}bx={1e9,0,0},b0=bx,bi=bx,bm=bx;long n=0,neg=0;
    // region x: rho=2^-l, l=1..40; region 0/inf: |y|=2^l, l=-45..40 (points with |y-x|<=1/2 left to region x)
    for(double l=-60;l<=-1;l+=dl)for(int k=0;k<=na;k++){double th=M_PI*k/na;Q rho=pw(2,l);Pt y={1,rho*(Q)cos(th),rho*rho*(Q)(sin(th)*sin(th))};Val v=evalS(M,y,0);double x=D(v.Sn);n++;if(x<=0)neg++;if(x<bx.v)bx={x,l,th};}
    for(double l=-60;l<=60;l+=dl)for(int k=0;k<=na;k++){double th=M_PI*k/na;Q R=pw(2,l);Pt y={0,R*(Q)cos(th),R*R*(Q)(sin(th)*sin(th))};if(Xof(y)<0.25)continue;Val v=evalS(M,y,0);double x=D(v.Sn);n++;if(x<=0)neg++;B&b=l<-4?b0:(l>4?bi:bm);if(x<b.v)b={x,l,th};}
    printf("%s s=%.6f: points %ld, not positive %ld; min of normalized S: near x %.4e (log2 %.1f, th %.2f); near 0 %.4e (%.1f, %.2f); middle %.4e (%.1f, %.2f); far %.4e (%.1f, %.2f)\n",av[1],D(s),n,neg,bx.v,bx.l,bx.th,b0.v,b0.l,b0.th,bm.v,bm.l,bm.th,bi.v,bi.l,bi.th);fflush(stdout);}
}
