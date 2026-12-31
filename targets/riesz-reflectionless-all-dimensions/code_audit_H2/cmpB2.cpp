// Curated by Paata Ivanisvili
#include "own2.h"
int main(int ac,char**av){Cert C=loadc(av[1]);FILE*f=fopen(av[2],"r"),*g=fopen(av[3],"r");char s1[50],al[50],be[50];int c,m;char line[4000];double w1=0,w2=0,rel=0;int n=0,pos=0,out=0;double mn=1e9;
  while(fscanf(f,"%49s %d %d %49s %49s",s1,&c,&m,al,be)==5){if(!fgets(line,4000,g))break;double v0,w0;sscanf(line,"%lf %lf",&v0,&w0);Q_ s=strtod(s1,0);Mod M=setup(C,lim(s));Q_ lam=ldexpq(1,m);Pt y={c,lam*(Q_)strtod(al,0),lam*lam*(Q_)strtod(be,0)};double S=D(evalS(M,y,0).Sn),d=S-v0;n++;mn=min(mn,S);if(S<=0)pos++;bool near=c==0&&m<-5&&C.wa>0;if(near)w1=max(w1,fabs(d));else{w2=max(w2,fabs(d));if(fabs(d)>w0/2+1e-15)out++;}}
  printf("%s: %d points; |y|<1/16 (with tail): largest difference %.2e; others: %.2e, outside the enclosure %d; smallest own S %.3e, not positive %d\n",av[1],n,w1,w2,out,mn,pos);}
