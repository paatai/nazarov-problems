// Curated by Paata Ivanisvili
// Second check of Proposition N.  Own Monte Carlo for formula (N1): nu(T) = (1/pi) E_phi E[ W Phi(a) exp(T l - T^2 sigma^2/2) ], a_1 = 0, m modes,
// and for its T^4 coefficient  b = (1/(24 pi)) E[W Phi X].  Three kinds of small components: diameter <= rho, enclosed area <= pi j^2 (1+e), length <= 2 pi j (1+e).
// The nodal curve around the maximum of |g| is found on rays (star-shaped curves; others are counted).   usage: palm_T samples seed m
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <complex>
#include <algorithm>
using namespace std; typedef complex<double> cd;
int main(int c, char** v) {
  long N = atof(v[1]); mt19937_64 R(atoi(v[2])); const int m = atoi(v[3]), mm = 14, nt = 72, nr = 150; const double j = 2.404825557695773, rmax = 6.6;
  normal_distribution<double> N01; vector<double> Jt((mm + 1) * (nr + 2)); const double dr = rmax / nr; for (int k = 0; k <= mm; k++) for (int i = 0; i < nr + 2; i++) Jt[k * (nr + 2) + i] = jn(k, i * dr);
  vector<double> ct((mm + 1) * nt), stt((mm + 1) * nt); for (int k = 0; k <= mm; k++) for (int t = 0; t < nt; t++) { ct[k * nt + t] = cos(2 * M_PI * k * t / nt); stt[k * nt + t] = sin(2 * M_PI * k * t / nt); }
  const vector<double> rho = {5.0, 5.2, 5.5, 6.0, 6.5}, ea = {0.02, 0.05, 0.1, 0.2, 0.5}, T = {0.5, 0.7, 0.9, 1.1}; const int nT = T.size(), nq = 2 + nT;
  vector<double> s(15 * nq, 0), s2(15 * nq, 0); long acc = 0, nonstar = 0; double a[mm + 1], b[mm + 1], q[nt];
  double Ve = 1, Vo = 2; for (int k = 2; k <= m; k++) (k % 2 ? Vo : Ve) += 2;
  for (long n = 0; n < N; n++) {
    double a0 = fabs(N01(R)); a[0] = 1; b[0] = 0; a[1] = b[1] = 0; for (int k = 2; k <= mm; k++) { a[k] = N01(R) * sqrt(0.5) / a0; b[k] = N01(R) * sqrt(0.5) / a0; }
    if (a[2] * a[2] + b[2] * b[2] >= 1) continue;                      // 0 must be a maximum of g/a0
    bool ok = true; double cf[mm + 1];
    auto ray = [&](int t) -> double {                                   // first zero of g/a0 on the ray t; g/a0 <= 1 before it
      cf[0] = 1; for (int k = 2; k <= mm; k++) cf[k] = 2 * (a[k] * ct[k * nt + t] - b[k] * stt[k * nt + t]);
      double old = 1; for (int i = 1; i <= nr; i++) { double f = Jt[i]; for (int k = 2; k <= mm; k++) f += cf[k] * Jt[k * (nr + 2) + i]; if (f > 1 + 1e-9) return -1; if (f <= 0) return (i - 1 + old / (old - f)) * dr; old = f; } return -1; };
    for (int t = 0; t < nt && ok; t += 9) { q[t] = ray(t); if (q[t] < 0) ok = false; } if (!ok) continue;
    for (int t = 0; t < 36 && ok; t += 9) if (q[t] + q[t + 36] > 6.55) ok = false; if (!ok) continue;
    for (int t = 0; t < nt && ok; t++) if (t % 9) { q[t] = ray(t); if (q[t] < 0) ok = false; } if (!ok) continue;
    double A = 0, Le = 0, D = 0, jump = 0; cd z[nt]; for (int t = 0; t < nt; t++) z[t] = polar(q[t], 2 * M_PI * t / nt);
    // refine each zero by Newton-free secant is not needed: linear interpolation error is O(dr^2) = 2e-3
    for (int t = 0; t < nt; t++) { int u = (t + 1) % nt, w = (t + nt - 1) % nt; jump = max(jump, fabs(q[t] - q[u])); A += q[t] * q[t] * M_PI / nt; double dq = (q[u] - q[w]) * nt / (4 * M_PI); Le += sqrt(q[t] * q[t] + dq * dq) * 2 * M_PI / nt; for (int s_ = 0; s_ < t; s_++) D = max(D, abs(z[t] - z[s_])); }
    acc++; if (jump > 1) nonstar++;
    double W = a0 * a0 * fabs(1 - a[2] * a[2] - b[2] * b[2]) / 4, X = 0, E[8] = {0}; const int na = 24, np = 16;
    for (int r = 0; r < na; r++) { double P = 1, Q = 0; for (int k = 2; k <= m; k++) { double e = 2 * (a[k] * cos(2 * M_PI * k * r / na) - b[k] * sin(2 * M_PI * k * r / na)) * ((k / 2) % 2 ? -1 : 1); (k % 2 ? Q : P) += k % 2 ? -e : e; } P *= a0; Q *= a0;
      double p2 = P * P, q2 = Q * Q; X += (p2 * p2 - 6 * Ve * p2 + 3 * Ve * Ve + q2 * q2 - 6 * Vo * q2 + 3 * Vo * Vo + 2 * (p2 - Ve) * (q2 - Vo)) / na;
      for (int t = 0; t < nT; t++) for (int f = 0; f < np; f++) { double C = cos(2 * M_PI * (f + .5) / np), S = sin(2 * M_PI * (f + .5) / np); E[t] += exp(T[t] * (C * P + S * Q) - T[t] * T[t] * (C * C * Ve + S * S * Vo) / 2) / np / na; } }
    double val[8] = {W, W * X}; for (int t = 0; t < nT; t++) val[2 + t] = W * (E[t] - 1);
    for (int e = 0; e < 5; e++) { bool in[3] = {D <= rho[e], A <= M_PI * j * j * (1 + ea[e]), Le <= 2 * M_PI * j * (1 + ea[e])}; for (int g = 0; g < 3; g++) if (in[g]) for (int u = 0; u < nq; u++) { s[(g * 5 + e) * nq + u] += val[u]; s2[(g * 5 + e) * nq + u] += val[u] * val[u]; } }
  }
  printf("samples %.1e, m=%d, accepted %ld, not star-shaped (jump>1) %ld\n", (double)N, m, acc, nonstar); const char* nm[3] = {"diam<=", "area<=pi j^2(1+e), e=", "length<=2 pi j(1+e), e="};
  for (int g = 0; g < 3; g++) for (int e = 0; e < 5; e++) { auto M = [&](int u) { return s[(g * 5 + e) * nq + u] / N; }; auto er = [&](int u) { return sqrt(max(0.0, s2[(g * 5 + e) * nq + u] / N - M(u) * M(u)) / N); };
    if (M(0) <= 0) continue; printf("%s%.2f: nu(0)=%.3e(%.0e) 10^4 b=%.2f(%.2f) 24b/nu=%.1f(%.1f)", nm[g], g ? ea[e] : rho[e], M(0) / M_PI, er(0) / M_PI, 1e4 * M(1) / 24 / M_PI, 1e4 * er(1) / 24 / M_PI, M(1) / M(0), er(1) / M(0));
    if (g == 0) { printf("  (8/3)(nu(T)-nu(0))/T^4 e4, T=0.5,0.7,0.9,1.1:"); for (int t = 0; t < nT; t++) { double q_ = 1e4 * 8 / 3 / pow(T[t], 4) / M_PI; printf(" %.1f(%.1f)", q_ * M(2 + t), q_ * er(2 + t)); } } printf("\n"); }
}
