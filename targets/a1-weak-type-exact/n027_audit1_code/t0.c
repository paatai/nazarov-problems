/* Curated by Paata Ivanisvili */
/* quick consistency test of ustar.h: residual of (2.1), values against formula.py */
#include "ustar.h"
int main(int c,char**v){ load(v[1]); printf("Q=%g c*=%.10f\n",Q,CST); double w=0; for(int i=1;i<2000;i++){ double p=pow(1e-10,(double)i/2000); /* m=Q(1-p) */ double b=R(KAP*p); double e=fabs(integ(0,0,b,p,1.0)-0.5); if(e>w)w=e;} printf("max residual of (2.1): %.2e\n",w); double T[][3]={{1.25,3.75,Q},{1.25,1.25,Q},{2.5,2.5,(1+Q)/2},{3,5,1+0.75*(Q-1)},{1,1.5,1.2}}; for(int i=0;i<5;i++){double p; double u=Ustar(T[i][0],T[i][1],T[i][2],&p); printf("U*(%g,%g,%g)=%.10f p=%.6f\n",T[i][0],T[i][1],T[i][2],u,p);} }
