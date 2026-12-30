// Curated by Paata Ivanisvili
// C interface to own_t10.cpp for the tests in test_t10.py
#define main main_unused
#include "own_t10.cpp"
#undef main
extern "C" void bounds(const double*v,double s,double*o){ int old=fegetround(); fesetround(FE_UPWARD); Box b={v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9]}; double U=Uup(b),bv=LO(Sqrt(sq(Rat(5,7)*pt(U))-sq(pt(b.mb)/pt(7)))),th=min(1.,HI(pt(b.tb)*pt(b.yb))),e1=LO(tb(K_EPS1[0])*pt(b.ma)),e2=LO(tb(K_EPS2[0])*pt(b.ma)); if(e1<0)e1=0;if(e2<0)e2=0;
  o[0]=U;o[1]=bv; for(int i=0;i<5;i++){o[2+i]=second(b,KS[i],-1);o[7+i]=second(b,KS[i],s);} o[12]=first_H(b.ca,th,1);o[13]=first_H(b.ca,th,s);o[14]=AT(b.ca,th,e1,bv);o[15]=Dlow(b,th);o[16]=C1(b.ca,th,e2,bv,s); fesetround(old); }
