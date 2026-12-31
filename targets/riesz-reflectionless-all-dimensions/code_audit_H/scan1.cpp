// Curated by Paata Ivanisvili
// fine scan of the normalized S for one s in the region 2^-20 <= |y-x|, 2^-20 <= |y| <= 2^20 (where the rings live), followed by a local minimization from the 40 lowest points
#include "own.h"
struct P3{double v,l,th;int c;};
static double ev(const Mod&M,int c,double l,double th){Q r=pw(2,l);double co=cos(th),si=sin(th);Pt y={c,r*(Q)co,r*r*(Q)si*(Q)si};return D(evalS(M,y,0).Sn);}
int main(int ac,char**av){Cert C=loadc(av[1]);Q s=strtoflt128(av[2],0);double dl=atof(av[3]);int na=atoi(av[4]);Mod M=setup(C,lim(s));vector<P3> A;long n=0,neg=0;
  for(int c=1;c>=0;c--)for(double l=-20;l<=(c?-1:20);l+=dl)for(int k=0;k<=na;k++){double th=M_PI*k/na;if(c==0){double r=pow(2.,l);if(r*r-2*r*cos(th)+1<.25)continue;}double v=ev(M,c,l,th);n++;if(v<=0)neg++;A.push_back({v,l,th,c});}
  sort(A.begin(),A.end(),[](const P3&a,const P3&b){return a.v<b.v;});P3 best=A[0];
  for(int i=0;i<40&&i<(int)A.size();i++){P3 p=A[i];double hl=dl/2,ht=M_PI/na/2;while(hl>1e-4){bool imp=false;for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)if(a||b){double th=p.th+b*ht;if(th<0||th>M_PI)continue;double v=ev(M,p.c,p.l+a*hl,th);if(v<p.v){p={v,p.l+a*hl,th,p.c};imp=true;}}if(!imp){hl/=2;ht/=2;}}if(p.v<best.v)best=p;}
  printf("%s s=%s: %ld points, %ld not positive; grid minimum %.5e; after local minimization %.5e at centre %d, log2 %.3f, th %.3f\n",av[1],av[2],n,neg,A[0].v,best.v,best.c,best.l,best.th);}
