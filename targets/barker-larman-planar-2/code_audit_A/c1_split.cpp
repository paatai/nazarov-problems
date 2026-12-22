// Curated by Paata Ivanisvili
// Hostile audit A, N116: splitting of the true separatrices of F_{f0} and the exactness relation 𝖶(ii).
// For each delta and both types: sup |E'| on a window, compared with exp(-pi^2/kappa); mean of E' over one period
// (a non-zero mean would be a flux and would make the correction impossible) and the residual of 𝖶(ii).
#include "dyn.hpp"
int main() {
  for (R d : { 0.35Q, 0.3Q, 0.25Q, 0.2Q, 0.17Q, 0.15Q }) {
    init(d);
    for (int s : { 1, -1 }) {
      Side A; A.s = s; R X = -logq(0.05Q) / kap;
      Fun Ep = Fun::build(X, X + 3, 6, 34, [&](R x) { return Eprime(A, x); }), E = Ep.integral();
      R sE = Ep.sup(), mean = E(X + 1) - E(X), res = 0, resn = 0;
      for (int i = 0; i <= 20; i++) {           // 𝖶(ii): E(x+1+eta) = E(x) - J(x)
        R x = X + 1.9Q * i / 20; R r = Ep(x) / dYx(s, x);
        R y = Yx(s, x), q = Wx(s, x) + r, q1 = q + phi0(y), y1 = y + kf(s, q1), x1 = pos(s, y1);
        // J by Gauss-Legendre-free quadrature: Simpson with 200 panels on a tiny interval
        R a = Yx(s, x + 1), b = y1, J = 0; int n = 20;
        auto ig = [&](R z) { R zz = pos(s, z); return Wx(s, zz) - Kf(s, z - y); };
        for (int k = 0; k <= n; k++) J += (k == 0 || k == n ? 1 : (k % 2 ? 4 : 2)) * ig(a + (b - a) * k / n);
        J *= (b - a) / (3 * n);
        R v = fabsq(E(x1) - E(x) + J); if (v > res) res = v;
        v = fabsq(E(x + 1) - E(x)); if (v > resn) resn = v; }
      printf("delta=%s type %+d  sup|E'|=%s  sup|E'|*exp(pi^2/kappa)=%s  | E(X+1)-E(X)=%s sup|E(x+1)-E(x)|=%s  residual of W(ii)=%s\n", S(del, 3).c_str(), s, S(sE, 3).c_str(),
             S(sE * expq(M_PIq * M_PIq / kap), 3).c_str(), S(mean, 2).c_str(), S(resn, 2).c_str(), S(res, 2).c_str());
      fflush(stdout);
    }
  }
}
