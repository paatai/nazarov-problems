// Curated by Paata Ivanisvili
// Second check of Proposition N.  Law of the modes at the maximum of |g| in the homogeneous model (audit, 4.5):
//   density a0^2 exp(-a0^2/2 - sum|a_k|^2) on { max_phi [2x + q] <= D },  x (k even), q quadratic in the odd modes.
// Sampler: hit-and-run in u = a/a0 (the constraint along a line is a quadratic inequality for each phi; exact truncated normal step),
// exact chi^2 step for a0.  Independent of the Metropolis code in code_audit_A.   usage: model_law log10(D) sweeps seed [m]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <complex>
#include <algorithm>
using namespace std; typedef complex<double> cd; typedef vector<double> vd;
mt19937_64 R; normal_distribution<double> N01; uniform_real_distribution<double> U01;
double truncn(double mu, double s, double lo, double hi) {            // N(mu,s^2) on [lo,hi]
  double a = (lo - mu) / s, b = (hi - mu) / s; bool f = false; if (a + b < 0) { double t = a; a = -b; b = -t; f = true; }
  double z;
  if (a > 2) { for (;;) { double e = -log(U01(R)) / a; if (e < b - a && log(U01(R)) < -e * e / 2) { z = a + e; break; } if ((b - a) * a < 1e-3) { z = a + (b - a) * U01(R); break; } } }
  else if (b - a < 1) { double m = max(0.0, a); for (;;) { z = a + (b - a) * U01(R); if (log(U01(R)) < (m * m - z * z) / 2) break; } }
  else { for (;;) { z = N01(R); if (z >= a && z <= b) break; } }
  return mu + s * (f ? -z : z);
}
int main(int c, char** v) {
  double lD = atof(v[1]) * log(10.0); long sweeps = atol(v[2]); R.seed(atoi(v[3]));
  const double j = 2.404825557695773, J1 = jn(1, j);
  // kappa_k in logarithms: D may be 1e-80.  Even modes are scaled by D, odd ones by sqrt(D): X_k = kappa_k u_k / D, Z_k = kappa_k u_k / sqrt(D).
  auto lk = [&](int k) { double s = 0, t = 1; for (int i = 0; i < 60; i++) { s += t; t *= -(j * j / 4) / ((i + 1.0) * (k + i + 1.0)); } return k * log(j / 2) - lgamma(k + 1.0) + log(s) - log(J1); };
  auto dl = [&](int k) { return k / j - exp(lk(k + 1) - lk(k)); };
  int m = c > 4 ? atoi(v[4]) : 2; if (c <= 4) while (lk(m) > lD - log(3e3)) m++;
  int K = 2; while (lk(K) > lD) K++;
  vector<int> ks; for (int k = 2; k <= m; k++) if (k % 2 == 0 || lk(k) > lD / 2 - log(3e3)) ks.push_back(k);
  int n = ks.size(), Np = 8 * m; double Ve = 1, Vo = 2; for (int k : ks) (k % 2 ? Vo : Ve) += 2; double V = Ve + Vo;
  vd w(n), dk(n); for (int i = 0; i < n; i++) { w[i] = exp((ks[i] % 2 ? lD / 2 : lD) - lk(ks[i])); dk[i] = dl(ks[i]); }   // u_k = w_k * (scaled mode)
  vector<vector<cd>> E(n, vector<cd>(Np)); for (int i = 0; i < n; i++) for (int p = 0; p < Np; p++) E[i][p] = polar(1.0, 2 * M_PI * ks[i] * p / Np);
  vector<cd> X(n, 0), d(n); vd x(Np, 0), y = x, y1 = x, yp = x, dx = x, dy = x, dy1 = x, dyp = x; double a0 = sqrt(V);
  double s2 = 0; vd M(n, 0); double cX = 0, cXX = 0, cS = 0, cS2 = 0, cQ = 0, cY = 0; long cnt = 0; vector<double> bl(10, 0); vector<long> bn(10, 0); double maxS = 0;
  for (long sw = -sweeps / 5; sw < sweeps; sw++) {
    for (int st = 0; st < 2 * n; st++) {
      int mode = R() % 3;                                              // one mode / all even or all odd modes / all modes
      int i0 = R() % n, par = R() % 2;
      for (int i = 0; i < n; i++) { bool on = mode == 0 ? i == i0 : mode == 1 ? ks[i] % 2 == par : true; double sc = min(ks[i] % 2 ? 1.0 / ks[i] : 0.3, 1 / (a0 * w[i])); d[i] = on ? sc * cd(N01(R), N01(R)) : cd(0, 0); }
      for (int p = 0; p < Np; p++) dx[p] = dy[p] = dy1[p] = dyp[p] = 0;
      for (int i = 0; i < n; i++) if (d[i] != cd(0, 0)) for (int p = 0; p < Np; p++) { cd e = 2.0 * d[i] * E[i][p]; if (ks[i] % 2) { dy[p] += e.real(); dy1[p] += dk[i] * e.real(); dyp[p] -= ks[i] * e.imag(); } else dx[p] += e.real(); }
      double lo = -1e300, hi = 1e300;
      for (int p = 0; p < Np; p++) {
        double A = dy[p] * dy[p] / j + 2 * dy[p] * dy1[p] + dyp[p] * dyp[p] / j, B = 2 * dx[p] + 2 * (y[p] * dy[p] / j + y[p] * dy1[p] + dy[p] * y1[p] + yp[p] * dyp[p] / j);
        double C = min(0.0, 2 * x[p] + y[p] * y[p] / j + 2 * y[p] * y1[p] + yp[p] * yp[p] / j - 1);
        if (fabs(A) < 1e-14) { if (B > 0) hi = min(hi, -C / B); else if (B < 0) lo = max(lo, -C / B); continue; }
        double dis = B * B - 4 * A * C; if (dis <= 0) continue; double q = -0.5 * (B + (B >= 0 ? sqrt(dis) : -sqrt(dis))), r1 = q / A, r2 = q != 0 ? C / q : 0;
        for (double r : {r1, r2}) if (A > 0 || r1 * r2 >= 0) { if (r > 0 || (r == 0 && B > 0)) hi = min(hi, r); else lo = max(lo, r); }
      }
      if (!(hi > lo)) continue;
      double vv = 0, uv = 0; for (int i = 0; i < n; i++) { vv += norm(d[i]) * w[i] * w[i]; uv += (X[i] * conj(d[i])).real() * w[i] * w[i]; }
      double t = truncn(-uv / vv, 1 / (a0 * sqrt(2 * vv)), lo, hi);
      for (int i = 0; i < n; i++) X[i] += t * d[i];
      for (int p = 0; p < Np; p++) { x[p] += t * dx[p]; y[p] += t * dy[p]; y1[p] += t * dy1[p]; yp[p] += t * dyp[p]; }
      if (st % 4 == 0) { double nn = 1; for (int i = 0; i < n; i++) nn += 2 * norm(X[i]) * w[i] * w[i]; a0 = sqrt(2 * gamma_distribution<double>(V / 2, 1.0)(R) / nn); }
    }
    if (sw < 0) continue;
    double S = 0; for (int i = 0; i < n; i++) { double t = norm(X[i]) * w[i] * w[i] * a0 * a0; M[i] += t; S += t; }
    double Xa = 0, Ya = 0; int na = 32; for (int q = 0; q < na; q++) { double P = a0, Q = 0; for (int i = 0; i < n; i++) { double r = 2 * a0 * w[i] * (X[i] * polar(1.0, 2 * M_PI * ks[i] * q / na)).real() * ((ks[i] / 2) % 2 ? -1 : 1); (ks[i] % 2 ? Q : P) += r; }
      P *= P; Q *= Q; Xa += (P * P - 6 * Ve * P + 3 * Ve * Ve + Q * Q - 6 * Vo * Q + 3 * Vo * Vo + 2 * (P - Ve) * (Q - Vo)) / na; Ya += (P + Q - V) / na; }
    cX += Xa; cXX += Xa * Xa; cS += S; cS2 += S * S; cQ += a0 * a0 + 2 * S; cY += Ya; cnt++; maxS = max(maxS, S); int b = sw * 10 / sweeps; bl[b] += Xa; bn[b]++;
  }
  double ve = 1, vo = 2, sfree = 0; for (int i = 0; i < n; i++) { M[i] /= cnt; (ks[i] % 2 ? vo : ve) += 2 * (1 - M[i]); }
  double e = 0; for (int b = 0; b < 10; b++) e += pow(bl[b] / bn[b] - cX / cnt, 2); e = sqrt(e / 90);
  printf("D=1e%s K=%d modes=%d: <X>=%.1f(%.1f)  Ve=%.2f Vo=%.2f  exact frozen value -2(Ve^2+2VeVo-Vo^2-Ve-Vo)=%.1f  <X>/K^2=%.2f  [checks: <Q>/V=%.3f, <P^2+R^2-V>=%.2f]\n", v[1], K, n, cX / cnt, e, ve, vo, -2 * (ve * ve + 2 * ve * vo - vo * vo - ve - vo), cX / cnt / K / K, cQ / cnt / V, cY / cnt);
  printf("   partially frozen modes (0.01<M_k<0.97):"); for (int i = 0; i < n; i++) if (M[i] > 0.01 && M[i] < 0.97) printf(" M_%d=%.2f", ks[i], M[i]); double sm = 0; for (int i = 0; i < n; i++) if (M[i] < 0.97) sm += M[i];
  printf(";  sum of M_k over them = %.2f;  M_k of the free ones up to %.2f\n", sm, *max_element(M.begin(), M.end())); (void)s2; (void)sfree;
}
