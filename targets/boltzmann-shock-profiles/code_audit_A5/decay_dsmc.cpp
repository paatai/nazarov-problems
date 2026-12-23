// Curated by Paata Ivanisvili
// Particle simulation (DSMC) of the hard-sphere shock: decay towards the end states (evidence only).
// Units rho_-=1, T_-=1.  Usage: decay_dsmc 1 0 1 Mach Npc seed.   lambda_- = 1/sqrt... mean free path upstream = u_-/nu_-.
// Output, against x: rho-rho_-, density of the particles with xi<0 (hot particles that run upstream), density of
// |v|^2 > (u_-+7)^2 (fat tail), T-T_+ and u-u_+ downstream; and exponential rates fitted on two windows.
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
    if (st >= eq && st % 5 == 0) { ns++; for (auto &q : p) { int c = min(nc - 1, (int)((q.x + L1) / dx)); double *s = &S[c * (NB + 12)]; double v2 = q.a * q.a + q.b * q.b + q.c * q.c, v = sqrt(v2); s[bin(v)] += v2; double *m = s + NB; m[0]++; m[1] += q.a; m[2] += q.a * q.a; m[3] += q.a * v2; m[4] += v2; m[5] += v2 * v2; if (q.a < 0) m[10] += 1; if (v2 > (um + 7) * (um + 7)) m[11] += 1; for (int z = 0; z < 4; z++) if (fabs(q.a) < 0.4 / (1 << z) * v) m[6 + z] += v2; } }
  }
  double f = w / dx / ns; int gp = max(1, nc / 110); vector<double> X, D1, D2, D3, D4; double c0 = -1;
  for (int c = 0; c + gp <= nc; c += gp) { double m[12] = {0}; for (int d = 0; d < gp; d++) for (int z = 0; z < 12; z++) m[z] += S[(c + d) * (NB + 12) + NB + z] / gp; double rho = m[0] * f, u = m[1] / m[0], T = (m[4] / m[0] - u * u) / 3, x = -L1 + (c + 0.5 * gp) * dx;
    if (c0 < 0 && rho > 0.5 * (rm + rp)) c0 = x; X.push_back(x); D1.push_back(rho - rm); D2.push_back(m[10] * f); D3.push_back(m[11] * f); D4.push_back(fabs(rho / rp - 1) + fabs(u / up - 1) + fabs(T / Tp - 1)); }
  printf("Mach %.1f, T_+/T_- = %.2f, mean free path upstream %.3f, particles %zu\n  x/lambda_-   rho-rho_-   density(xi<0)   density(|v|>u_-+7)   downstream deviation\n", M, Tp, lamu, p.size());
  for (size_t i = 0; i < X.size(); i += 3) printf("  %8.2f   %10.3e   %10.3e   %10.3e   %10.3e\n", (X[i] - c0) / lamu, D1[i], D2[i], D3[i], D4[i]);
  auto rate = [&](vector<double> &D, double a0, double a1) { double n = 0, sx = 0, sy = 0, sxx = 0, sxy = 0; for (size_t i = 0; i < X.size(); i++) { double y = (X[i] - c0) / lamu; if (y < a0 || y > a1 || D[i] <= 0) continue; double l = log(D[i]); n++; sx += y; sy += l; sxx += y * y; sxy += y * l; } return (n * sxy - sx * sy) / (n * sxx - sx * sx); };
  printf("  rates per lambda_- on [-4,-2] and [-7,-4]: rho-rho_- %.3f %.3f | xi<0: %.3f %.3f | tail: %.3f %.3f\n", rate(D1, -4, -2), rate(D1, -7, -4), rate(D2, -4, -2), rate(D2, -7, -4), rate(D3, -4, -2), rate(D3, -7, -4));
}
