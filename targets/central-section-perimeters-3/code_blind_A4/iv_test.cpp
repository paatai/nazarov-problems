#include "iv.hpp"
#include <cstdlib>
int main(){srand(1);for(int i=0;i<400;i++){double x=(rand()/(double)RAND_MAX-.5)*8,y=std::fabs(x)+1e-3,z=x/4.0001;I a=iexp(I(x)),b=ilog(I(y)),c=iatan(I(x)),d=isin(I(x)),e=icos(I(x)),f=iasin(I(z)),g=isqrt(I(y));
printf("%a %a %a %a %a %a %a %a %a %a %a %a %a %a %a %a %a\n",x,y,z,a.lo,a.hi,b.lo,b.hi,c.lo,c.hi,d.lo,d.hi,e.lo,e.hi,f.lo,f.hi,g.lo,g.hi);}printf("%a %a\n",PI.lo,PI.hi);}
