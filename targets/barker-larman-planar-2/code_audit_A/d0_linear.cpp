// Curated by Paata Ivanisvili
// Hostile audit A, N116: the linear part of one stage, (6.8)-(6.12), for delta -> 0.
// E is an arbitrary 1-periodic datum of size 1; Enew(x) = E(x) + sum_i [bhat(psi(x+i)+1) - bhat(psi(x+i))].
// Reported: sup|Enew + c_E| / (zeta_b * sup|E|) and the same for the derivative (zeta_b = e^{-kappa(X+D+1.5)}).
// If the linear term contained a hidden factor 1/kappa, these numbers would grow like 1/kappa.
#include "dyn.hpp"
int main() {
  stepw = 0.2Q; const R D = 5;
  for (int freq : { 1, 3 }) for (R zX : { 0.05Q, 0.005Q }) {
    printf("datum E = cos(2 pi %d x)+0.3 sin(2 pi x), e^{-kappa X} = %s\n", freq, S(zX, 2).c_str());
    for (R d : { 0.3Q, 0.1Q, 0.03Q, 0.01Q, 0.003Q, 0.001Q }) {
      init(d);
      for (int s : { 1, -1 }) {
        R X = -logq(zX) / kap;
        Fun E = Fun::build(X, X + 3, 12, 40, [&](R x) { return cosq(2 * M_PIq * freq * (x - X)) + 0.3Q * sinq(2 * M_PIq * (x - X)); });
        Bump B; B.make(s, X, D, E);
        Fun bh = Fun::build(B.lo, B.hi, 60, 36, [&](R t) { return B(t); }).integral();
        auto b = [&](R t) -> R { return (t <= B.lo || t >= B.hi) ? (R)0 : bh(t); };
        R endv = bh(B.hi - 1e-20Q);                       // compact support of bhat
        Fun En = Fun::build(X + 0.3Q, X + 2.7Q, 40, 30, [&](R x) { R a = E(x) + B.cE; for (int i = 0; i <= 9; i++) { R p = psi(s, x + i); a += b(p + 1) - b(p); } return a; });
        R zb = expq(-kap * (X + D + 1.5Q)), m = 0, md = 0, h = 1e-9Q;
        for (int i = 1; i < 400; i++) { R x = X + 0.3Q + 2.4Q * i / 400; R v = fabsq(En(x)); if (v > m) m = v; v = fabsq((En(x + h) - En(x - h)) / (2 * h)); if (v > md) md = v; }
        printf("  delta=%s type %+d  sup|bhat'|*kappa*zeta_b=%s  bhat(end)/sup=%s   sup|Enew+cE|/zeta_b=%s  sup|Enew'|/zeta_b=%s\n", S(del, 1).c_str(), s, S(Fun::build(B.lo, B.hi, 60, 36, [&](R t) { return B(t); }).sup() * kap * zb, 3).c_str(), S(endv / bh.sup(), 1).c_str(), S(m / zb, 4).c_str(), S(md / zb, 4).c_str());
        fflush(stdout);
      }
    }
  }
}
