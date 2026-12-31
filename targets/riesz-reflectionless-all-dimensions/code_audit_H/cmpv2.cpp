// Curated by Paata Ivanisvili
// where do own S and verify_A (mode P) differ? differences by region; the bound EXTRA of the program is recomputed from mode D
#include "own.h"
int main(int ac,char**av){Cert C=loadc(av[1]);FILE*f=fopen(av[2],"r"),*g=fopen(av[3],"r");char s1[50],al[50],be[50];int c,m;char line[4000];double w1=0,w2=0,w3=0;int n1=0,n2=0,out=0,out2=0;
  while(fscanf(f,"%49s %d %d %49s %49s",s1,&c,&m,al,be)==5){if(!fgets(line,4000,g))break;double v0,w0;sscanf(line,"%lf %lf",&v0,&w0);Q s=strtod(s1,0);Mod M=setup(C,lim(s));Q lam=ldexpq(1,m);Pt y={c,lam*(Q)strtod(al,0),lam*lam*(Q)strtod(be,0)};Val v=evalS(M,y,0);double d=D(v.Sn)-v0;
    if(c==0&&m<-5){n1++;w1=max(w1,fabs(d));if(fabs(d)>w0)out++;if(ac>4&&fabs(d)>1e-9)printf("  m %d al %s be %s: own %.9e program %.9e diff %.2e width %.1e\n",m,al,be,D(v.Sn),v0,d,w0);}else{n2++;w2=max(w2,fabs(d));w3=max(w3,fabs(d)/w0);if(fabs(d)>w0/2)out2++;}}
  printf("%s: cells with |y|<1/16: %d points, largest difference %.2e (%d outside the interval without the remainder term); all other: %d points, largest difference %.2e, largest ratio to the width %.3f, outside %d\n",av[1],n1,w1,out,n2,w2,w3,out2);}
