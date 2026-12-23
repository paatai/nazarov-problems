// Curated by Paata Ivanisvili
// Particle simulation (DSMC) of a stationary plane shock for the kernels |g|^gamma b(cos theta), int b dsigma = 1 (evidence only).
// Units rho_-=1, T_-=1.  Usage: dsmc_gamma gamma lo hi Mach Npc seed    (b = const on lo<=|t|<=hi, zero elsewhere)
// Output: fluxes, sup_x of  int_{lam<=|v|<4lam}|v|^2 f / P (sup over lam),  int|v|^2 f / P,  (1/rho) int|v|^2 f /(P/j)^2,
//         int |v|^4 f / (P (P/j)^2),  energy with |xi|<r|v| divided by r P.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
struct P { double x, a, b, c; };
int main(int argc, char **argv) {
  double gam = atof(argv[1]), lo = atof(argv[2]), hi = atof(argv[3]), M = atof(argv[4]); int npc = atoi(argv[5]); mt19937_64 R(atoi(argv[6]));
  uniform_real_distribution<double> U(0, 1); normal_distribution<double> G(0, 1);
  double um = M * sqrt(5. / 3), Tm = 1, rm = 1, j = rm * um, PP = rm * (um * um + Tm), E = rm * um * (um * um + 5 * Tm), a = PP / j, up = 1.25 * a - um, Tp = up * (a - up), rp = j / up;
  double m2 = 1 - (hi * hi * hi - lo * lo * lo) / (3 * (hi - lo)), sc = (2. / 3) / m2;      // transport scale
  double cm = pow(max(1.0, Tm), gam / 2), cp = pow(Tp, gam / 2);                          // typical |g|^gamma
  double lamu = um / (rm * pow(um, gam)) * sc, lamd = sqrt(Tp) / (rp * cp) * sc; (void)cm;
  double L1 = 14 * lamu + 6 * lamd, L2 = 30 * lamd, dx = 0.3 * lamd / sc; int nc = min(4000, (int)ceil((L1 + L2) / dx)); dx = (L1 + L2) / nc;
  double w = rm * dx / npc;                                                               // weight of one particle
  double gmax0 = 2 * (um + 6 * sqrt(Tp)), Kmax = pow(gmax0, gam);
  double dt = min(0.25 * dx / up, 0.2 / (rp * pow(3 * Tp, gam / 2) + 1e-30)); dt = min(dt, 0.8 * dx / um * 2);
  vector<P> p; auto maxw = [&](double x, double u, double T) { double s = sqrt(T); p.push_back({x, u + s * G(R), s * G(R), s * G(R)}); };
  auto fill = [&](double x0, double x1, double rho, double u, double T) { double n = rho * (x1 - x0) / w; long k = (long)n + (U(R) < n - floor(n)); for (long i = 0; i < k; i++) maxw(x0 + (x1 - x0) * U(R), u, T); };
  fill(-L1, 0, rm, um, Tm); fill(0, L2, rp, up, Tp); double N0 = p.size();
  const double B0 = 1e-2; const int NB = 60; auto bin = [&](double v) { int k = (int)floor(log(v * v / (B0 * B0 * um * um)) / log(2.0)); return max(0, min(NB - 1, k)); }; // ratio sqrt2 in |v|
  vector<double> S(nc * (NB + 12), 0.0); long ns = 0; vector<vector<int>> cell(nc);
  double Ttr = (L1 / um + L2 / up); long eq = (long)(3 * Ttr / dt), run = (long)(8 * Ttr / dt); long cap = 60000; if (eq + run > cap) { eq = cap / 4; run = cap - eq; }
  for (long st = 0; st < eq + run; st++) {
    // reservoirs: particles in a buffer of width bw outside the domain, moved in
    double bl = (um + 5 * sqrt(Tm)) * dt, br = (6 * sqrt(Tp)) * dt; size_t n0 = p.size();
    fill(-L1 - bl, -L1, rm, um, Tm); fill(L2, L2 + br, rp, up, Tp);
    for (size_t i = 0; i < p.size(); i++) p[i].x += p[i].a * dt; (void)n0;
    size_t k = 0; for (size_t i = 0; i < p.size(); i++) if (p[i].x > -L1 && p[i].x < L2) p[k++] = p[i]; p.resize(k);
    if (st % 20 == 19) { // re-centre the shock by the excess mass
      double sh = (p.size() - N0) * w / (rp - rm); sh = max(-dx, min(dx, sh)); for (auto &q : p) q.x += sh;
      if (sh > 0) fill(-L1, -L1 + sh, rm, um, Tm); else fill(L2 + sh, L2, rp, up, Tp);
      k = 0; for (size_t i = 0; i < p.size(); i++) if (p[i].x > -L1 && p[i].x < L2) p[k++] = p[i]; p.resize(k); }
    for (auto &c : cell) c.clear(); for (size_t i = 0; i < p.size(); i++) cell[min(nc - 1, (int)((p[i].x + L1) / dx))].push_back(i);
    for (auto &c : cell) { size_t n = c.size(); if (n < 2) continue; double nc0 = 0.5 * n * (n - 1) * w * Kmax * dt / dx; long nt = (long)nc0 + (U(R) < nc0 - floor(nc0));
      for (long q = 0; q < nt; q++) { size_t i = c[R() % n], l = c[R() % n]; if (i == l) { q--; continue; } P &A = p[i], &B = p[l];
        double ga = A.a - B.a, gb = A.b - B.b, gc = A.c - B.c, g = sqrt(ga * ga + gb * gb + gc * gc); if (g == 0) continue; double Kg = gam == 0 ? 1 : pow(g, gam); if (U(R) * Kmax > Kg) continue;
        double t = lo + (hi - lo) * U(R); if (U(R) < 0.5) t = -t; double s = sqrt(1 - t * t), f = 2 * M_PI * U(R); double e1 = ga / g, e2 = gb / g, e3 = gc / g, q1, q2, q3;
        if (fabs(e1) < 0.8) { q1 = 0; q2 = e3; q3 = -e2; } else { q1 = -e3; q2 = 0; q3 = e1; } double nq = sqrt(q1 * q1 + q2 * q2 + q3 * q3); q1 /= nq; q2 /= nq; q3 /= nq; double r1 = e2 * q3 - e3 * q2, r2 = e3 * q1 - e1 * q3, r3 = e1 * q2 - e2 * q1;
        double s1 = t * e1 + s * (cos(f) * q1 + sin(f) * r1), s2 = t * e2 + s * (cos(f) * q2 + sin(f) * r2), s3 = t * e3 + s * (cos(f) * q3 + sin(f) * r3);
        double c1 = (A.a + B.a) / 2, c2 = (A.b + B.b) / 2, c3 = (A.c + B.c) / 2; A.a = c1 + g / 2 * s1; A.b = c2 + g / 2 * s2; A.c = c3 + g / 2 * s3; B.a = c1 - g / 2 * s1; B.b = c2 - g / 2 * s2; B.c = c3 - g / 2 * s3; } }
    if (st >= eq && st % 5 == 0) { ns++; for (auto &q : p) { int c = min(nc - 1, (int)((q.x + L1) / dx)); double *s = &S[c * (NB + 12)]; double v2 = q.a * q.a + q.b * q.b + q.c * q.c, v = sqrt(v2); s[bin(v)] += v2; double *m = s + NB; m[0]++; m[1] += q.a; m[2] += q.a * q.a; m[3] += q.a * v2; m[4] += v2; m[5] += v2 * v2; for (int z = 0; z < 4; z++) if (fabs(q.a) < 0.4 / (1 << z) * v) m[6 + z] += v2; } }
  }
  double f = w / dx / ns, e1 = 0, e2 = 0, e3 = 0, X = 0, m2s = 0, th = 0, m4 = 0, rmax = 0, gr[4] = {0}; int c0 = nc / 50, cc = nc - c0;
  int gp = max(1, nc / 150);                                                              // average over gp cells to reduce noise
  for (int c = c0; c + gp <= cc; c += gp) { vector<double> s(NB + 12, 0.0); for (int d = 0; d < gp; d++) for (int z = 0; z < NB + 12; z++) s[z] += S[(c + d) * (NB + 12) + z] / gp; double *m = &s[NB]; double rho = m[0] * f;
    e1 = max(e1, fabs(m[1] * f / j - 1)); e2 = max(e2, fabs(m[2] * f / PP - 1)); e3 = max(e3, fabs(m[3] * f / E - 1)); m2s = max(m2s, m[4] * f / PP); th = max(th, m[4] / m[0] / (a * a)); m4 = max(m4, m[5] * f / PP / (a * a)); rmax = max(rmax, rho / rp);
    for (int z = 0; z < 4; z++) gr[z] = max(gr[z], m[6 + z] * f / PP / (0.4 / (1 << z)));
    for (int z = 0; z + 4 <= NB; z++) { double q = 0; for (int y = 0; y < 4; y++) q += s[z + y]; X = max(X, q * f / PP); } }
  printf("gamma=%.2f b on [%.2f,%.2f] M=%4.1f: N=%zu cells=%d | flux err j %.3f P %.3f E %.3f | sup shell/P %.3f  sup m2/P %.3f  sup <v^2>/(P/j)^2 %.3f  sup m4/(P a^2) %.2f  rho_max/rho_+ %.3f | grazing energy/(rP), r=.4,.2,.1,.05: %.2f %.2f %.2f %.2f\n", gam, lo, hi, M, p.size(), nc, e1, e2, e3, X, m2s, th, m4, rmax, gr[0], gr[1], gr[2], gr[3]);
}
