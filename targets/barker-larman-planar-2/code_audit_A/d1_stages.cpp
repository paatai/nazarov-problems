// Curated by Paata Ivanisvili
// Hostile audit A, N116: nonlinear correction stages for the TRUE separatrix of F_{f0}.
// usage: d1_stages delta type zetaX0 D gap w passes_1 passes_2 ...
//   window j: positions [X_j, X_j+3]; correction of place j: bhat' on [X_j+D+1-w, X_j+D+2+w]; X_{j+1} = X_j + gap (up to o(1)).
//   passes_j = number of repeated corrections at the same place (1 = the scheme of the claim).
// Environment: DISC_N, DISC_P: disc of radius sec(pi p/N) instead of sqrt 2; PANELS, NODES: resolution.
// All orbits start on the leaving curve of (pi/2,0); the splitting is measured on these orbits, so the interpolation
// of E only enters the definition of bhat' (where any function is allowed).
#include "dyn.hpp"
int main(int argc, char** argv) {
  if (getenv("DISC_N")) { int N = atoi(getenv("DISC_N")), p = getenv("DISC_P") ? atoi(getenv("DISC_P")) : 1; cK = (R)2 / N; TK = tanq(M_PIq * p / N); printf("disc of radius sec(%d pi/%d), K_+''(0)=%s\n", p, N, S(2 * cK * TK, 4).c_str()); }
  init(strtoflt128(argv[1], nullptr)); int s = atoi(argv[2]); R zX = strtoflt128(argv[3], nullptr), D = strtoflt128(argv[4], nullptr); int gap = atoi(argv[5]);
  stepw = strtoflt128(argv[6], nullptr);
  R X = -logq(zX) / kap; Side A; A.s = s; int n0 = (int)ceilq(X + 3 - xibase());
  int P = getenv("PANELS") ? atoi(getenv("PANELS")) : 24, m = getenv("NODES") ? atoi(getenv("NODES")) : 26;
  Track T; T.start(s, X - n0, 3, P, m); T.advance(A, n0); T.measure(s);
  printf("delta=%s kappa=%s type %+d D=%s gap=%d w=%s\nstart   zeta_X=%s  sup|E'|=%s  osc(E)/2=%s\n", S(del, 3).c_str(), S(kap, 4).c_str(), s, S(D, 1).c_str(), gap, S(stepw, 1).c_str(), S(expq(-kap * T.X), 2).c_str(), S(T.supEp, 3).c_str(), S(T.supE, 3).c_str());
  fflush(stdout);
  for (int j = 0; j + 7 < argc; j++) {
    int np = atoi(argv[7 + j]); Track T0 = T; Fun E = T.Ex; R prev = T.supE;
    for (int k = 0; k < np; k++) {
      Bump b; b.make(s, T0.X, D, E); A.B.push_back(b);
      R mb = 0, nu = 0; for (int i = 1; i < 300; i++) { R v = fabsq(b(b.lo + (b.hi - b.lo) * i / 300)); if (v > mb) mb = v; }
      for (int i = 1; i < 60; i++) { R t = b.lo + (b.hi - b.lo) * i / 60; R v = fabsq(pos(-s, A.Ninv(t)) - (t - 1)); if (v > nu) nu = v; }
      T = T0; T.advance(A, gap); T.measure(s);
      R zb = expq(-kap * (T0.X + D + 1.5Q));
      printf("place %d pass %d  zeta_b=%s  sup|bhat'|=%s  sup|nu|=%s  -> next window: sup|E'|=%s  osc(E)/2=%s  factor=%s  factor/zeta_b=%s  flux/osc=%s\n", j + 1, k + 1, S(zb, 2).c_str(), S(mb, 2).c_str(), S(nu, 2).c_str(), S(T.supEp, 3).c_str(), S(T.supE, 3).c_str(), S(T.supE / prev, 2).c_str(), S(T.supE / prev / zb, 2).c_str(), S(fabsq(T.Ex(T.X + 1.2Q) - T.Ex(T.X + 0.2Q)) / T.supE, 1).c_str());
      fflush(stdout); prev = T.supE;
      if (k + 1 < np) {                        // transport the new potential back to the same place by a translation
        Fun F = T.Ex; R sh = T.X - T0.X; E = Fun::build(T0.X, T0.X1 - 0.02Q, P, m, [&](R x) { return F(x + sh > F.b ? F.b : x + sh); }); }
    }
  }
}
