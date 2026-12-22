// prints enclosures at pseudo-random points; compared with 40-digit mpmath values by selftest.py
#include "iv.hpp"
#include <random>
int main() {
    iv_init();
    printf("C ln2 %.17g %.17g\nC sq2 %.17g %.17g\nC pi %.17g %.17g\nC isp %.17g %.17g\n", LN2.lo, LN2.hi, SQ2.lo, SQ2.hi, PI_.lo, PI_.hi, INVSQ2PI.lo, INVSQ2PI.hi);
    std::mt19937_64 g(12345);
    std::uniform_real_distribution<double> U(0, 1);
    for (int i = 0; i < 4000; i++) {
        double x = std::ldexp(U(g) + 1e-9, (int)(U(g) * 40) - 30);
        iv a = log_pt(x); printf("L %.17g %.17g %.17g\n", x, a.lo, a.hi);
        double y = (U(g) - 0.5) * 80; a = exp_pt(y); printf("E %.17g %.17g %.17g\n", y, a.lo, a.hi);
        double t = (U(g) - 0.5) * 12; a = Phi_pt(t); printf("P %.17g %.17g %.17g\n", t, a.lo, a.hi);
        double q = i % 2 ? U(g) : std::ldexp(U(g), -(int)(U(g) * 24)); if (q < 1e-8) q = 1e-8; if (q > 0.999999) q = 0.999999;
        a = Phi_inv(iv(q)); printf("Q %.17g %.17g %.17g\n", q, a.lo, a.hi);
    }
}
