// Curated by Paata Ivanisvili
// Reads lines q1 q2 p1 p2 nu1 nu2 nu3 and prints the bound chordM of the blind reader's chord.h (../code_blind_part4).  Used by check_chord.py.
#include "chord.h"
#include <cstdio>
#include <cmath>
int main(){ double q[2],p[2],nu[3]; while(scanf("%lf %lf %lf %lf %lf %lf %lf",q,q+1,p,p+1,nu,nu+1,nu+2)==7){ printf("%.6f\n",chordM(q,p,nu,.2,1.)); fflush(stdout); } }
