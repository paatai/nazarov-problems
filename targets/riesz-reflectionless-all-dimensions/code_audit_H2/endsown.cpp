// Curated by Paata Ivanisvili
// own values of the normalized S at the borders of the end regions: min over 65 angles of X^qS on |y-x| = 2^-34, 2^-40; |y|^nu2 S on |y| = 2^-40 (16 radii of a period); W^qS on |y| = 2^27
#include "own2.h"
int main(int ac,char**av){for(int f=1;f<ac;f++){Cert C=loadc(av[f]);double m[4]={1e9,1e9,1e9,1e9};for(int i=0;i<=4;i++){Q_ s=C.sm+C.hw*(Q_)(i-2)/2;Mod M=setup(C,lim(s));for(int k=0;k<=64;k++){Q_ th=M_PIq*k/64,c=cosq(th),z=sinq(th);Q_ r=ldexpq(1,-34);m[0]=min(m[0],D(evalS(M,{1,r*c,r*r*z*z},0).Sx));r=ldexpq(1,-40);m[1]=min(m[1],D(evalS(M,{1,r*c,r*r*z*z},0).Sx));r=ldexpq(1,27);m[3]=min(m[3],D(evalS(M,{0,r*c,r*r*z*z},0).Si));if(k%4==0)for(int j=0;j<16;j++){Q_ q=ldexpq(1,-40)*pw(C.r,(Q_)j/16);m[2]=min(m[2],D(evalS(M,{0,q*c,q*q*z*z},0).S0));}}}
  printf("%s: X^qS on |y-x|=2^-34: %.6f, 2^-40: %.6f; normalized S on |y| about 2^-40: %.6f; W^qS on |y|=2^27: %.6f\n",av[f],m[0],m[1],m[2],m[3]);fflush(stdout);}}
