// Curated by Paata Ivanisvili
// Finite-scale illustration of Proposition 4 of blind_reconstruction_A.md (evidence only, not part of any proof).
// nu_b = natural measure of C_a + b^m C_b, E_n(b) = a^{-n s(b)} C_{nu_b}(a^n), C_{nu_b}(r) = P(|A + b^m B_b| <= r).
// For intervals J centred at b0 the program prints a sampled average of E_n over J (uniform random points, fixed seed), and E_n(b0).
// C_{nu_b}(r) is bracketed by splitting difference cells (weights 1/4, 1/2, 1/4) down to size r/32; the midpoint is used.
// usage: ./local_average a b0 m samples n1 n2 step len1 len2 ...
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
using namespace std;
typedef long double ld;
struct Par { ld a, b; ld pa[90], pb[90]; };   // pb[j] = b^{m+j}
static void rec(const Par &P, ld c, int i, int j, ld r, ld eps, ld mass, ld &lo, ld &hi) {
  ld w = P.pa[i] + P.pb[j], d = fabsl(c);
  if (d > r + w) return;
  if (d + w <= r) { lo += mass; hi += mass; return; }
  if (w <= eps) { hi += mass; return; }
  if (P.pa[i] >= P.pb[j]) {
    ld t = (1 - P.a) * P.pa[i];
    rec(P, c - t, i + 1, j, r, eps, mass / 4, lo, hi); rec(P, c, i + 1, j, r, eps, mass / 2, lo, hi); rec(P, c + t, i + 1, j, r, eps, mass / 4, lo, hi);
  } else {
    ld t = (1 - P.b) * P.pb[j];
    rec(P, c - t, i, j + 1, r, eps, mass / 4, lo, hi); rec(P, c, i, j + 1, r, eps, mass / 2, lo, hi); rec(P, c + t, i, j + 1, r, eps, mass / 4, lo, hi);
  }
}
static double E(ld a, ld b, int m, int n) {
  Par P; P.a = a; P.b = b; P.pa[0] = 1; P.pb[0] = powl(b, m);
  for (int i = 1; i < 90; i++) { P.pa[i] = P.pa[i - 1] * a; P.pb[i] = P.pb[i - 1] * b; }
  ld r = P.pa[n], lo = 0, hi = 0; rec(P, 0, 0, 0, r, r / 32, 1, lo, hi);
  double s = log(2.0) / log(1 / (double)a) + log(2.0) / log(1 / (double)b);
  return (double)((lo + hi) / 2 * powl(r, -(ld)s));
}
int main(int argc, char **v) {
  ld a = strtold(v[1], 0), b0 = strtold(v[2], 0); int m = atoi(v[3]), S = atoi(v[4]), n1 = atoi(v[5]), n2 = atoi(v[6]), st = atoi(v[7]);
  printf("a=%.6g b0=%.6g m=%d s(b0)=%.4f alpha(b0)=%.6f samples=%d\n", (double)a, (double)b0, m,
         log(2.0) / log(1 / (double)a) + log(2.0) / log(1 / (double)b0), (double)(logl(a) / logl(b0)), S);
  printf("%4s %12s", "n", "E_n(b0)"); for (int q = 8; q < argc; q++) printf("  avg |J|=%-8s", v[q]); printf("\n");
  for (int n = n1; n <= n2; n += st) {
    printf("%4d %12.3f", n, E(a, b0, m, n));
    for (int q = 8; q < argc; q++) {
      ld len = strtold(v[q], 0); mt19937_64 R(1000 * q + n); uniform_real_distribution<double> U(-0.5, 0.5);
      double sum = 0; for (int t = 0; t < S; t++) sum += E(a, b0 + len * (ld)U(R), m, n);
      printf("  %16.3f", sum / S);
    }
    printf("\n"); fflush(stdout);
  }
}
