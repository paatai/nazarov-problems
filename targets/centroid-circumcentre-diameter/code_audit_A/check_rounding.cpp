// Curated by Paata Ivanisvili
// Test of the interval operations of indep.cpp as compiled (directed rounding), against 113-bit arithmetic.   g++ -O2 -march=native -frounding-math -ffp-contract=off -o check_rounding check_rounding.cpp
#define main main_B
#include "indep.cpp"
#undef main
typedef __float128 Q;
static double rnd(unsigned long &s) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (double(s >> 11)*0x1p-53*2-1)*((s&7) == 0 ? 1e-9 : 1); }
int main() { unsigned long s = 88172645463325252UL; long bad = 0, tight = 0, n = 5000000; fesetround(FE_UPWARD);
  for (long i = 0; i < n; i++) { double a = rnd(s), b = rnd(s), c = rnd(s), d = rnd(s); J x = mk(min(a, b), max(a, b)), y = mk(min(c, d), max(c, d)); double t = (s&1023)/1024.0, u = ((s >> 10)&1023)/1024.0; double p = min(max(x.h*t+L(x)*(1-t), L(x)), x.h), q = min(max(y.h*u+L(y)*(1-u), L(y)), y.h); // points of x,y
    Q P = p, R = q; auto in = [&](J z, Q v) { if (!(Q(L(z)) <= v && v <= Q(z.h))) bad++; }; in(x+y, P+R); in(x-y, P-R); in(x*y, P*R); in(Sq(x), P*P); in(-x, -P);
    J m = mk(p, p)*mk(q, q); in(m, P*R); tight += m.h != L(m); if (p != 0) { J y2 = mk(fabs(p), fabs(p)); J z = mk(q, q)/y2; if (!(Q(L(z))*Q(fabs(p)) <= R && R <= Q(z.h)*Q(fabs(p)))) bad++; J r = Sqrt(y2); if (!(Q(L(r))*Q(L(r)) <= Q(fabs(p)) && Q(fabs(p)) <= Q(r.h)*Q(r.h))) bad++; } }
  printf("%ld random tests of + - * / square, square root: %ld violations; products with a proper interval (rounding mode active): %.1f %%\n", n, bad, 100.0*tight/n); return bad != 0; }
