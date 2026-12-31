// Curated by Paata Ivanisvili
// Hostile audit A of N129 (measurable sets): numerical attack on Theorems A', B for small n = N+1.
//
// For an n-term sum p on I = [0,1] and 0 < delta < 1 let q_delta(p) be the level with |{|p| <= q_delta}| = delta.  The best set E with |E| = delta is a
// sublevel set, so  G_n(delta) = sup_p sup_I|p| / q_delta(p).  Theorem B: delta^N G_n(delta) -> 2^{2N-1}.
// We maximise   F(p) = delta^N sup_I|p| / q_delta(p)   by a random hill climb over the frequencies (gauge lambda_0 = 0) and N complex zeros of p
// (these determine p up to a factor).  Start families: small spread, progressions, two clusters, two scales, uniform random; zeros in one or two groups.
// Quadruple precision (113 bit).  Output: best F / 2^{2N-1} and F / (delta^N T_N(2/delta-1)) for each family.
//
// usage: attack_small_n N delta seed starts steps M [Smin]     (Smin: only sums with frequency spread >= Smin are admitted)
#include <quadmath.h>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <string>
#include <vector>
typedef __float128 R;
typedef __complex128 Cq;
static inline Cq mk(R a, R b) { Cq z; __real__ z = a; __imag__ z = b; return z; }
static inline R n2(Cq z) { return __real__ z * __real__ z + __imag__ z * __imag__ z; }

struct P { std::vector<double> lam, x, h; };  // frequencies, zeros x + i h

static bool coeffs(const P &p, int N, std::vector<Cq> &c) {
  // null vector of the N x (N+1) matrix e^{i lambda_j z_k}; Gaussian elimination with full pivoting
  std::vector<std::vector<Cq>> A(N, std::vector<Cq>(N + 1));
  for (int k = 0; k < N; k++)
    for (int j = 0; j <= N; j++) {
      R a = -(R)p.lam[j] * (R)p.h[k], b = (R)p.lam[j] * (R)p.x[k];
      R e = expq(a);
      A[k][j] = mk(e * cosq(b), e * sinq(b));
    }
  std::vector<int> col(N + 1);
  for (int j = 0; j <= N; j++) col[j] = j;
  for (int k = 0; k < N; k++) {
    int bi = k, bj = k; R best = -1;
    for (int i = k; i < N; i++) for (int j = k; j <= N; j++) { R v = n2(A[i][j]); if (v > best) { best = v; bi = i; bj = j; } }
    if (!(best > (R)1e-58Q)) return false;
    std::swap(A[k], A[bi]);
    if (bj != k) { for (int i = 0; i < N; i++) std::swap(A[i][k], A[i][bj]); std::swap(col[k], col[bj]); }
    for (int i = k + 1; i < N; i++) {
      Cq f = A[i][k] / A[k][k];
      for (int j = k; j <= N; j++) A[i][j] -= f * A[k][j];
    }
  }
  std::vector<Cq> u(N + 1);
  u[N] = mk(1, 0);
  for (int k = N - 1; k >= 0; k--) {
    Cq s = mk(0, 0);
    for (int j = k + 1; j <= N; j++) s += A[k][j] * u[j];
    u[k] = -s / A[k][k];
  }
  c.assign(N + 1, mk(0, 0));
  for (int j = 0; j <= N; j++) c[col[j]] = u[j];
  R m = 0; for (auto &z : c) m = fmaxq(m, n2(z));
  m = sqrtq(m);
  for (auto &z : c) z = z / m;
  return true;
}

static double value(const P &p, int N, double delta, int M, std::vector<double> &work) {
  std::vector<Cq> c;
  if (!coeffs(p, N, c)) return -1e9;
  std::vector<Cq> z(N + 1), st(N + 1);
  R h = (R)1 / M;
  for (int j = 0; j <= N; j++) {
    R b = (R)p.lam[j] * h;
    st[j] = mk(cosq(b), sinq(b));
    R b0 = b / 2;
    z[j] = c[j] * mk(cosq(b0), sinq(b0));
  }
  work.resize(M);
  double mx = -1e300;
  for (int i = 0; i < M; i++) {
    Cq s = mk(0, 0);
    for (int j = 0; j <= N; j++) { s += z[j]; z[j] *= st[j]; }
    double v = 0.5 * (double)logq(n2(s) + (R)1e-4000Q);
    work[i] = v; if (v > mx) mx = v;
  }
  double pos = delta * M;
  int i0 = (int)floor(pos - 0.5); if (i0 < 0) i0 = 0;
  std::nth_element(work.begin(), work.begin() + i0, work.end());
  double a = work[i0];
  double b = *std::min_element(work.begin() + i0 + 1, work.end());
  double w = pos - 0.5 - i0; if (w < 0) w = 0; if (w > 1) w = 1;
  double q = (1 - w) * a + w * b;
  return N * log(delta) + mx - q;
}

int main(int argc, char **argv) {
  int N = atoi(argv[1]); double delta = atof(argv[2]); int seed = atoi(argv[3]);
  int starts = atoi(argv[4]), steps = atoi(argv[5]), M = atoi(argv[6]); double Smin = argc > 7 ? atof(argv[7]) : 0;
  auto spread = [&](const P &p) { auto mm = std::minmax_element(p.lam.begin(), p.lam.end()); return *mm.second - *mm.first; };
  std::mt19937_64 g(seed * 7919 + N * 101);
  std::uniform_real_distribution<double> U(0, 1); std::normal_distribution<double> G(0, 1);
  double lim = (2 * N - 1) * log(2.0);
  double T = cosh(N * acosh(2 / delta - 1)), poly = N * log(delta) + log(T);
  const char *nm[5] = {"small spread", "progression", "two clusters", "two scales", "uniform"};
  std::vector<double> work;
  for (int fam = 0; fam < 5; fam++) {
    double best = -1e9; P bp;
    for (int s = 0; s < starts; s++) {
      P p; p.lam.assign(N + 1, 0); p.x.assign(N, 0); p.h.assign(N, 0);
      if (fam == 0) { double S = exp(log(0.05) + U(g) * log(100.0)); for (int j = 1; j <= N; j++) p.lam[j] = S * U(g); }
      if (fam == 1) { double st = exp(log(0.3) + U(g) * log(200.0)); for (int j = 1; j <= N; j++) p.lam[j] = st * j * (1 + 0.02 * G(g)); }
      if (fam == 2) { double S = exp(log(3.0) + U(g) * log(200.0)); int k = 1 + (int)(U(g) * N); for (int j = 1; j <= N; j++) p.lam[j] = (j >= k ? S : 0) + 3 * U(g); }
      if (fam == 3) { double S = exp(log(20.0) + U(g) * log(40.0)), st = 6 * U(g); for (int j = 1; j <= N; j++) p.lam[j] = (j % 2 ? S : 0) + st * (j / 2) + 0.1 * U(g); }
      if (fam == 4) { double S = exp(log(1.0) + U(g) * log(800.0)); for (int j = 1; j <= N; j++) p.lam[j] = S * U(g); }
      double y1 = U(g) < 0.5 ? delta * U(g) : U(g), y2 = U(g); bool two = U(g) < 0.3;
      if (fam == 1 && U(g) < 0.5) { y1 = delta / 2; y2 = 2 * M_PI / std::max(1.0, p.lam[1]); if (y2 > 1) y2 = 1 - delta / 2; two = true; }
      for (int k = 0; k < N; k++) { p.x[k] = ((two && k % 2) ? y2 : y1) + delta * (U(g) - 0.5); p.h[k] = U(g) < 0.5 ? 0 : delta * 0.2 * G(g); }
      if (spread(p) < Smin) { double f = Smin * 1.01 / std::max(1e-9, spread(p)); for (auto &l : p.lam) l *= f; }
      double cur = value(p, N, delta, M, work), sig = 0.3; int fail = 0;
      for (int it = 0; it < steps; it++) {
        P t = p; double r = U(g);
        if (r < 0.35) { int j = 1 + (int)(U(g) * N); if (j > N) j = N; double sc = U(g) < 0.5 ? (1 + fabs(t.lam[j])) : 1.0; t.lam[j] += sig * sc * G(g); }
        else if (r < 0.45) { double f = exp(sig * 0.5 * G(g)); for (auto &l : t.lam) l *= f; }
        else if (r < 0.80) { int k = (int)(U(g) * N); if (k >= N) k = N - 1; t.x[k] += sig * delta * G(g); }
        else if (r < 0.90) { double sh = sig * delta * G(g); for (auto &x : t.x) x += sh; }
        else { int k = (int)(U(g) * N); if (k >= N) k = N - 1; t.h[k] = U(g) < 0.5 ? 0 : t.h[k] + sig * delta * 0.3 * G(g); }
        double v = spread(t) < Smin ? -1e9 : value(t, N, delta, M, work);
        if (v > cur) { cur = v; p = t; fail = 0; } else if (++fail > 25) { sig *= 0.7; fail = 0; if (sig < 1e-4) sig = 0.3; }
      }
      if (cur > best) { best = cur; bp = p; }
    }
    double fine = value(bp, N, delta, 40 * M, work);
    printf("N=%d delta=%g Smin=%g %-13s F/2^(2N-1)=%.5f  F/(delta^N T_N)=%.5f  A-value e^(logF/N)=%.4f | lam:", N, delta, Smin, nm[fam], exp(fine - lim), exp(fine - poly), exp(fine / N));
    for (double l : bp.lam) printf(" %.4g", l);
    printf(" | zeros:");
    for (int k = 0; k < N; k++) printf(" %.4g%+.2gi", bp.x[k], bp.h[k]);
    printf("\n"); fflush(stdout);
  }
  printf("N=%d delta=%g polynomial value: delta^N T_N(2/delta-1)/2^(2N-1) = %.5f\n", N, delta, exp(poly - lim));
}
