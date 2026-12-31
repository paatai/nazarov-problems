// Curated by Paata Ivanisvili
// Test of ivlevel.h against levup6.h (double) and simple exact cases.
#include <time.h>
#include "ivlevel.h"
int main(void){ fesetround(FE_UPWARD); double t0=clock();
  iv L1[2]={ex(.5),ex(.5)},G1[1]={ex(1e-3)}; printf("[.5|.001|.5]: %.17g %.17g\n",levelup(2,L1,G1,0),levelup(2,L1,G1,1));
  iv L2[2]={ex(.88),ex(.12)},G2[1]={ex(.0275)}; printf("W(.12;.0275) = %.17g, level of the short block %.17g\n",levelup(2,L2,G2,0),levelup(2,L2,G2,1));
  iv L3[3]={ex(.12),ex(.76),ex(.12)},G3[2]={ex(.013),ex(.013)}; printf("loss Psi_2(a,a) = %.17g\n",1-levelup(3,L3,G3,1));
  iv L4[4]={ex(.03),ex(.8),ex(.05),ex(.12)},G4[3]={ex(.003),ex(.013),ex(.02)}; for(int i=0;i<4;i++) printf("n=4 block %d: %.17g\n",i,levelup(4,L4,G4,i));
  iv L5[2]={ex(.88),ex(.12)},G5[1]={ex(1e-14)}; printf("W(.12;1e-14) = %.17g\n",levelup(2,L5,G5,0)); iv L6[3]={ex(1),ex(1e-5),ex(1e-6)},G6[2]={ex(1e-3),ex(1e-7)}; printf("small block %.17g\n",levelup(3,L6,G6,1));
  long N=20000; double s=0; t0=clock(); for(long i=0;i<N;i++){ G4[2]=ex(.02+1e-7*i); s+=levelup(4,L4,G4,1); } printf("time per evaluation, n=4: %.2f us (%g)\n",(clock()-t0)/CLOCKS_PER_SEC/N*1e6,s/N); t0=clock(); for(long i=0;i<N;i++){ G3[1]=ex(.02+1e-7*i); s+=levelup(3,L3,G3,1); } printf("n=3: %.2f us\n",(clock()-t0)/CLOCKS_PER_SEC/N*1e6); return 0; }
