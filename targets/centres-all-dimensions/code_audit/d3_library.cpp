// Curated by Paata Ivanisvili
// The UNCHANGED program cert_N121_d3_sb_iv.cpp (md5 409aefb51e5de90b919705446b1ee068) as a shared library, for the tests d3_random_boxes.py and n121_audit3_code/test_h1_chain.py.
// g++ -O2 -shared -fPIC -pthread -ffp-contract=off -I<folder of the program> d3_library.cpp -o libd3.so
#define main main_of_the_program
#include "cert_N121_d3_sb_iv.cpp"
#undef main
static Box B8(const D*b){ return {b[0],b[1],b[2],b[3],b[4],b[5],b[6],b[7],0,{0,0,0,0}}; }
static Par P10(const D*p){ return {p[0],p[1],{p[2],p[3]},{p[4],p[5]},{p[6],p[7]},{p[8],p[9]}}; }      // sigma, lambda, theta, kappa0, kappa1, xi (for z1, z2)
extern "C" int lib_init(){ init(); return initV(); }
extern "C" double lib_LB(const D*b,const D*p){ Box B=B8(b); Pre P; pre(B,P); PreV Q; preV(B,P,Q); return LBI(B,P,Q,P10(p)); }      // the interval version, not the search version
extern "C" double lib_search(const D*b,D*p,int it){ Box B=B8(b); Pre P; pre(B,P); Par q=P10(p); D f=search(B,P,q,it); D r[10]={q.sg,q.l,q.th[0],q.th[1],q.k0[0],q.k0[1],q.k1[0],q.k1[1],q.xi[0],q.xi[1]}; for(int i=0;i<10;i++)p[i]=r[i]; return f; }
extern "C" double lib_Eplus(double q){ return EpU1(q); }
// 1 = left out by (E1), 2 = left out by (E2), 0 = has to be checked: the two lines of the function solve
extern "C" int lib_left_out(const D*c){ Box b=B8(c); if(b.z1>=1./3+.05585||b.m1>=(6/PI)*(1-b.z1)*(1+1e-12)||sqrt(1+b.a1*b.a1)>=6*(1-b.z1)*(1+1e-12)) return 1; if(b.m2<=1.000001e-3&&(b.a1>=15*sqrt(b.m2)||b.z2<=1./3-21.7*b.m2||b.z1>=1./3+3.3*b.m2||b.T1>=.5)) return 2; return 0; }
