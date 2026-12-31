// Curated by Paata Ivanisvili
// scan of the normalized S_j: args cert s eta step na mode ; |y-x|, |y| from 2^-70 to 2^70 ; limits at the ends
#include "own2.h"
int main(int ac,char**av){Cert C=loadc(av[1]);Q_ s=strtoflt128(av[2],0),eta=strtoflt128(av[3],0);double dl=atof(av[4]);int na=atoi(av[5]),mode=atoi(av[6]);gl(12);Mod M=setup(C,eta==0?lim(s):pert(s,eta));
  struct B{double v,l,th;}b[4]={{1e9,0,0},{1e9,0,0},{1e9,0,0},{1e9,0,0}};long n=0,neg=0;
  for(double l=-70;l<=-1;l+=dl)for(int k=0;k<=na;k++){double th=M_PI*k/na;Q_ r=pw(2,l),c=cosq((Q_)th),z=sinq((Q_)th);double x=D(evalS(M,{1,r*c,r*r*z*z},mode).Sn);n++;if(x<=0)neg++;if(x<b[0].v)b[0]={x,l,th};}
  for(double l=-70;l<=70;l+=dl)for(int k=0;k<=na;k++){double th=M_PI*k/na;Q_ r=pw(2,l),c=cosq((Q_)th),z=sinq((Q_)th);Pt y={0,r*c,r*r*z*z};if(Xof(y)<0.25)continue;double x=D(evalS(M,y,mode).Sn);n++;if(x<=0)neg++;B&w=l<-4?b[1]:(l>4?b[3]:b[2]);if(x<w.v)w={x,l,th};}
  Q_ e=ldexpq(1,-90);Val vx=evalS(M,{1,e*0.6Q,e*e*0.64Q},mode),vi=evalS(M,{0,0.6Q/e,0.64Q/(e*e)},mode);double f0=1e9;for(int j=0;j<40;j++){Q_ r=e*pw(C.r,(Q_)j/40);f0=min(f0,D(evalS(M,{0,r*0.6Q,r*r*0.64Q},mode).S0));}
  printf("%s s=%.6f eta=%.0e: points %ld, not positive %ld; min near x %.4e (%.1f,%.2f); near 0 %.4e (%.1f,%.2f); middle %.4e (%.1f,%.2f); far %.4e (%.1f,%.2f); limits x %.6f, 0 %.6f, inf %.6f\n",av[1],D(s),D(eta),n,neg,b[0].v,b[0].l,b[0].th,b[1].v,b[1].l,b[1].th,b[2].v,b[2].l,b[2].th,b[3].v,b[3].l,b[3].th,D(vx.Sx),f0,D(vi.Si));fflush(stdout);}
