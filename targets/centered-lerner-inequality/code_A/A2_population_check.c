/* Curated by Paata Ivanisvili
   N023, second question (constructor_A2.md, Section 9).  Independent Monte Carlo check of the exponent for the cylinder; numerical evidence only.
   Isotropic cylinder sqrt(d+2)B^d x [-sqrt3,sqrt3], n = d+1.  FIXED simple strategy (so there is no bias from a maximum over radii):
   radius r = c|y|/sqrt(d+2) with c = 1 if z1 <= z <= z2 and c = c0 otherwise, z = sqrt(d)|t|/|y|.
   The factor |y|^{2-d} is treated exactly: |y'| is sampled from the tilted law  d c^{-d} rho P(xi_1 >= (rho^2+1-c^2)/(2 rho)) drho  (|y| = 1).
   Population of walkers with weight rho^{-lambda} 1(|z'| <= zmax); growth(lambda) = mean log of the average weight; root lambda.
   Then alpha(K) <= d-2+lambda, and p_0(K) < q_0(K) if lambda < 1-2/d.
   Control: K = ball in R^n with the same kind of strategy must give lambda = 1.
   Compile: cc -O2 -o popcheck A2_population_check.c -lm ; run: ./popcheck */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s0 = 88172645463325252ULL, s1 = 362436069ULL;
static inline double U(void){ uint64_t a = s0, b = s1; s0 = b; a ^= a << 23; s1 = a ^ b ^ (a >> 17) ^ (b >> 26); return ((s1 + b) >> 11) * (1.0/9007199254740992.0); }
static double G(void){ double u = U(), v = U(); return sqrt(-2*log(u+1e-300))*cos(6.283185307179586*v); }
/* tail P(xi_1 >= a), xi uniform on S^{d-1}: table by numerical integration of c(1-x^2)^{(d-3)/2} */
#define NT 100001
static double *tailtab; static void maketail(int d){ int i; double h = 2.0/(NT-1), s = 0; if(!tailtab) tailtab = malloc(NT*sizeof(double)); tailtab[NT-1] = 0;
  for(i = NT-2; i >= 0; i--){ double x = -1+h*(i+0.5); s += pow(fmax(1-x*x,0),(d-3)/2.0)*h; tailtab[i] = s; } for(i = 0; i < NT; i++) tailtab[i] /= s; }
static double tail(double a){ if(a >= 1) return 0; if(a <= -1) return 1; double u = (a+1)/2*(NT-1); int i = (int)u; u -= i; return tailtab[i]*(1-u)+tailtab[i+1]*u; }
#define NQ 8192
#define NR 20001
typedef struct { double q[NQ+1]; double mass; } Tab;
static void maketab(Tab *T, int d, double c){ static double F[NR]; double lo = fmax(1-c,0), hi = 1+c, h = (hi-lo)/(NR-1), s = 0; int i, j; F[0] = 0;
  for(i = 1; i < NR; i++){ double r = lo+h*(i-0.5); s += d*exp(-d*log(c))*r*tail((r*r+1-c*c)/(2*r))*h; F[i] = s; } T->mass = s; j = 0;
  for(i = 0; i <= NQ; i++){ double t = s*i/NQ; while(j < NR-2 && F[j+1] < t) j++; double w = F[j+1] > F[j] ? (t-F[j])/(F[j+1]-F[j]) : 0; if(w<0) w=0; if(w>1) w=1; T->q[i] = lo+h*(j+w); } }
static inline double samp(const Tab *T){ double u = U()*NQ; int i = (int)u; if(i >= NQ) i = NQ-1; u -= i; return T->q[i]*(1-u)+T->q[i+1]*u; }
#define NW 100000
static double z[NW], zn[NW], cw[NW];
#define NS 64
static Tab TB[2][NS];
static double growth(int d, double lam, double c0, double z1, double z2, int ball, int burn, int steps){
  int i, k; double acc = 0, sd = sqrt(d), zmax = 12; Tab *A = &TB[0][0], *B = &TB[1][0];
  for(i = 0; i < NW; i++) z[i] = 0.7*G();
  for(k = 0; k < burn+steps; k++){ double S = 0;
    for(i = 0; i < NW; i++){ double a = fabs(z[i]); int jump = (a >= z1 && a <= z2); double c = jump ? 1.0 : c0, rho, dt;
      if(!ball){ rho = samp(jump ? B : A); dt = sqrt(3.0/(d+2))*c*(2*U()-1); }
      else { double g = sqrt(U()), v; do { v = 2*U()-1; } while(U() > pow(1-v*v, d/2.0)); (void)g; int m = (int)(fabs(v)*NS); if(m >= NS) m = NS-1; rho = samp(&TB[jump][m]); dt = c*(v > 0 ? 1 : -1)*(m+0.5)/NS; }
      double zz = (z[i]+sd*dt)/rho; zn[i] = zz; double w = fabs(zz) <= zmax ? exp(-lam*log(rho)) : 0; S += w; cw[i] = S; }
    if(k >= burn) acc += log(S/NW);
    double u = U(), st = S/NW; int j = 0; for(i = 0; i < NW; i++){ double t = (u+i)*st; while(j < NW-1 && cw[j] < t) j++; z[i] = zn[j]; } }
  return acc/steps; }
static double root(int d, double c0, double z1, double z2, int ball){ double lo = 0.5, hi = 1.2; int it; for(it = 0; it < 10; it++){ double m = (lo+hi)/2; if(growth(d,m,c0,z1,z2,ball,120,500) > 0) hi = m; else lo = m; } return (lo+hi)/2; }
int main(void){ int ds[] = {12, 19, 11, 14, 49}; int q, m; double c0 = 0.25, z1 = 1.15, z2 = 1.75;
  for(q = 0; q < 5; q++){ int d = ds[q]; maketail(d); maketab(&TB[0][0], d, c0); maketab(&TB[1][0], d, 1.0); double l = root(d,c0,z1,z2,0);
    printf("cylinder n=%3d: lambda = %.4f, 1-2/d = %.4f, %s;  alpha(K) <= %.4f, n-2 = %d; tilted mass %.5f %.5f\n", d+1, l, 1-2.0/d, l < 1-2.0/d ? "lambda < 1-2/d: gap" : "no gap", d-2+l, d-1, TB[0][0].mass, TB[1][0].mass); fflush(stdout); }
  for(q = 0; q < 2; q++){ int d = ds[q]; maketail(d); for(m = 0; m < NS; m++){ double v = (m+0.5)/NS; maketab(&TB[0][m], d, c0*sqrt(1-v*v)); maketab(&TB[1][m], d, sqrt(1-v*v)); }
    double l = root(d,c0,z1,z2,1); printf("control, ball in R^%d with the same strategy: lambda = %.4f (exact value 1)\n", d+1, l); fflush(stdout); }
  return 0; }
