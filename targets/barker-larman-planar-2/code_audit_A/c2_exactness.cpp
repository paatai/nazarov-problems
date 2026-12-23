// Curated by Paata Ivanisvili
// Hostile audit A, N116: exactness relation 𝖶(ii) for LARGE splitting (delta = 0.25, 0.3, 0.35), without interpolation in x.
// The leaving curve is parametrised by the label xi of its orbits (total time t = xi+n).  With P(t) = (y(t), q(t)):
//   E(t) = int (q - w0(y)) dy along the curve,   J(t) = int_{m(y)}^{y'} [w0(z) - K(z-y)] dz,   claim: E(t+1) - E(t) + J(t) = 0.
// The curve need not be a graph over y for this identity.  Reported: resolution study and the turning number of y'(t).
#include "dyn.hpp"
static R GX[40], GW[40]; static int GN = 40;
static void gauss() { for (int i = 0; i < GN; i++) { R x = cosq(M_PIq * (i + 0.75Q) / (GN + 0.5Q)), d = 0; for (int it = 0; it < 60; it++) { R p0 = 1, p1 = x; for (int k = 2; k <= GN; k++) { R p2 = ((2 * k - 1) * x * p1 - (k - 1) * p0) / k; p0 = p1; p1 = p2; } d = GN * (x * p1 - p0) / (x * x - 1); R dx = p1 / d; x -= dx; if (fabsq(dx) < 1e-33Q) break; } GX[i] = x; GW[i] = 2 / ((1 - x * x) * d * d); } }
int main() {
  gauss();
  for (R d : { 0.25Q, 0.3Q, 0.35Q }) {
    init(d);
    for (int s : { 1, -1 }) {
      Side A; A.s = s; R X = -logq(0.05Q) / kap; int n = (int)ceilq(X + 3 - xibase()); R xa = X - n;
      auto w0 = [&](R y) { R z = ser(s).inv(y); return Kf(s, ser(s).val(z) - ser(s).val(z / lam)); };
      for (int P : { 10, 40, 160 }) {
        int m = 24; auto pt = [&](R t) { return orbit(A, t, n); };
        Fun Yf = Fun::build(xa, xa + 2, P, m, [&](R t) { return pt(t).y; });
        // dE/dt = (q-w0(y)) dy/dt ; dy/dt by differences of the interpolant is avoided: integrate by parts on each panel with Gauss nodes
        auto dy = [&](R t) { R h = 1e-8Q; return (pt(t + h).y - pt(t - h).y) / (2 * h); };
        auto Eint = [&](R a, R b) { R S0 = 0; for (int p = 0; p < P; p++) { R u = a + (b - a) * p / P, v = a + (b - a) * (p + 1) / P; for (int i = 0; i < GN; i++) { R t = (u + v) / 2 + (v - u) / 2 * GX[i]; Pt q = pt(t); S0 += GW[i] * (v - u) / 2 * (q.q - w0(q.y)) * dy(t); } } return S0; };
        R worst = 0, sc = 0, mindy = 1;
        for (int k = 0; k < 6; k++) {
          R t = xa + 0.9Q * k / 6; Pt p0 = pt(t), p1 = pt(t + 1); R z0 = Yx(s, pos(s, p0.y) + 1), J = 0;
          for (int i = 0; i < GN; i++) { R z = (z0 + p1.y) / 2 + (p1.y - z0) / 2 * GX[i]; J += GW[i] * (p1.y - z0) / 2 * (w0(z) - Kf(s, z - p0.y)); }
          R e = Eint(t, t + 1), v = fabsq(e + J); if (v > worst) worst = v; if (fabsq(J) > sc) sc = fabsq(J);
          if (P >= 40 && k == 5) break; }
        for (int i = 0; i < 400; i++) { R v = -dy(xa + (R)i / 400) / (kap * pt(xa + (R)i / 400).y); if (v < mindy) mindy = v; }
        printf("delta=%s type %+d panels %3d : sup|E(t+1)-E(t)+J(t)| = %s  (sup|J| = %s), min of -y'(t)/(kappa y) = %s %s\n", S(d, 2).c_str(), s, P, S(worst, 1).c_str(), S(sc, 1).c_str(), S(mindy, 2).c_str(), mindy < 0 ? "NOT A GRAPH" : "");
        fflush(stdout); if (P == 40 && worst < 1e-24Q) break;
      }
    }
  }
}
