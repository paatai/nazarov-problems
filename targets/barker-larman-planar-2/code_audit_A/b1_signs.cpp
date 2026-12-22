// Curated by Paata Ivanisvili
// Hostile audit A, N116: tests of Section 2, Lemma 4, (3.5)-(3.9), (8.1), Lemma 10(a), (9.1)-(9.4) at random points.
#include "dyn.hpp"
static R rnd(R a, R b) { return a + (b - a) * (R)((double)rand() / RAND_MAX); }
int main() {
  srand(5);
  auto upd = [](R& m, R v) { v = fabsq(v); if (v > m) m = v; };
  auto G = [](R t) { return tanq(t / 2 + M_PI_4q); };
  auto g = [](R S) { return 2 * atanq(S) - M_PI_2q; };
  for (R d : { 0.3Q, 0.1Q, 0.03Q, 0.003Q }) {
    init(d);
    R e[16]; for (auto& x : e) x = 0;
    for (int it = 0; it < 200; it++) {
      R t = rnd(-1, 1), q = rnd(-0.5Q, 0.5Q);
      upd(e[0], Kf(1, t) - (G(t) - 1)); upd(e[0], Kf(-1, t) - (1 - G(-t))); upd(e[0], kf(1, q) - g(1 + q)); upd(e[0], kf(-1, q) + g(1 - q));
      // (2.3) with a random function f
      R a = rnd(-0.1Q, 0.1Q), b = rnd(-0.1Q, 0.1Q);
      auto f = [&](R u) { return a * sinq(4 * u) + b * cosq(8 * u) + a * b * sinq(12 * u); };
      R u = rnd(-1, 1), Sv = 1 + rnd(-0.2Q, 0.2Q), S1 = Sv + f(u), u1 = u - g(S1);
      { R y = -u, qq = Sv - 1, q1 = qq + f(-y), y1 = y + kf(1, q1); upd(e[1], q1 - (S1 - 1)); upd(e[1], y1 + u1); }
      { R y = u, qq = 1 - Sv, q1 = qq - f(y), y1 = y + kf(-1, q1); upd(e[1], q1 - (1 - S1)); upd(e[1], y1 - u1); }
      for (int s : { 1, -1 }) {
        R x = rnd(-logq(0.12Q) / kap, -logq(0.01Q) / kap);
        // (3.1), (3.5)
        R Y0 = Yx(s, x), Ym = Yx(s, x - 1), Yp = Yx(s, x + 1);
        upd(e[2], (Kf(s, Yp - Y0) - Kf(s, Y0 - Ym) - phi0(Y0)) / (kap * kap * Y0));
        // arriving curve of type s is invariant under F_{s,phi0} and moves towards 0
        R q0 = Wx(s, x), q1 = q0 + phi0(Y0), y1 = Y0 + kf(s, q1);
        upd(e[3], (y1 - Yp) / Y0); upd(e[3], (q1 - Wx(s, x + 1)) / (kap * Y0)); if (!(y1 < Y0 && q0 < 0)) printf("WRONG DIRECTION\n");
        // (2.7): decreasing curve of type -s, reversed, is invariant under F_{s,phi0} and leaves 0
        R Yt = Yx(-s, x), ql = -Wx(-s, x + 1), ql1 = ql + phi0(Yt), yl1 = Yt + kf(s, ql1);
        upd(e[4], (yl1 - Yx(-s, x - 1)) / Yt); upd(e[4], (ql1 + Wx(-s, x)) / (kap * Yt)); if (!(yl1 > Yt && ql > 0)) printf("WRONG DIRECTION 2\n");
        // leaving curve of (pi/2,0): invariance, and formula of Lemma 10(a)
        R xi = -x; Pt p = leave(s, xi), p1 = leave(s, xi + 1); R qq = p.q + phi0(p.y), yy = p.y + kf(s, qq);
        upd(e[5], (yy - p1.y) / Y0); upd(e[5], (qq - p1.q) / (kap * Y0));
        R v = M_PI_2q - p.y, mv = Yx(s, pos(s, v) + 1); upd(e[6], (p.q + Kf(-s, v - mv)) / (kap * v));
        // (9.3) for the unperturbed curve: w(pi/2-v) = w0_s(v)+phi0(v)
        upd(e[7], (p.q - (Wx(s, pos(s, v)) + phi0(v))) / (kap * v));
        // Lemma 5/6: one step with random deviation: dJ = -r1 dy' + s dy
      }
      // (3.6): w0_-(y) = -w0_+(-y), checked through the series: calY_-(z) = -calY_+(-z)
      R z = rnd(-0.15Q, 0.15Q); upd(e[8], ser(-1).val(z) + ser(1).val(-z));
      auto w0 = [&](int s, R zz) { return Kf(s, ser(s).val(zz) - ser(s).val(zz / lam)); };
      upd(e[8], (w0(-1, z) + w0(1, -z)) / (kap * z));
    }
    R c2 = (1 - lam) * (1 + lam) / (2 * (1 + lam + lam * lam));
    printf("delta=%s kappa=%s\n", S(del, 3).c_str(), S(kap, 6).c_str());
    printf("  K,k from G,g %s | (2.3) %s | (3.1) %s | arriving invariant %s | (2.7) leaving invariant %s\n", S(e[0], 1).c_str(), S(e[1], 1).c_str(), S(e[2], 1).c_str(), S(e[3], 1).c_str(), S(e[4], 1).c_str());
    printf("  leaving curve of (pi/2,0) %s | L10(a) %s | (9.3) %s | (3.6) %s | c2 formula %s %s\n", S(e[5], 1).c_str(), S(e[6], 1).c_str(), S(e[7], 1).c_str(), S(e[8], 1).c_str(), S(SY[0].c[2] - c2, 1).c_str(), S(SY[1].c[2] + c2, 1).c_str());
    // Lemma 4: uniformity: max_k |c_k| over k>=3 and the limit arctan(zeta); drift
    R mx = 0; for (int k = 2; k <= 60; k++) if (fabsq(SY[0].c[k]) > mx) mx = fabsq(SY[0].c[k]);
    printf("  max_{2<=k<=60}|c_k| = %s ; c_3,c_5,c_7 = %s %s %s (arctan: -1/3, 1/5, -1/7); c_2/kappa,c_4/kappa,c_6/kappa = %s %s %s\n", S(mx, 4).c_str(), S(SY[0].c[3], 5).c_str(), S(SY[0].c[5], 5).c_str(), S(SY[0].c[7], 5).c_str(),
           S(SY[0].c[2] / kap, 5).c_str(), S(SY[0].c[4] / kap, 5).c_str(), S(SY[0].c[6] / kap, 5).c_str());
    for (int s : { 1, -1 }) { printf("  type %+d: a1(x)/((1-lambda) zeta) at zeta = 0.2,0.1,0.05,0.01,0.001:", s); for (R z : { 0.2Q, 0.1Q, 0.05Q, 0.01Q, 0.001Q }) { R x = -logq(z) / kap; printf(" %s", S(a1(s, x) / ((1 - lam) * z), 6).c_str()); } printf("   limit 2c_s/kappa = %s\n", S(2 * s * c2 / kap, 6).c_str()); }
  }
}
