// Curated by Paata Ivanisvili
// Type A check on true separatrices of truncated random functions.
// h = e^{zeta u}u^2, V~(r) = - int_r^{that} e^{-2u} d h; compare Q(h,h) with the main term
// int a^2 |y|^2/|y-2|^2 (Im y + c_I) dr, and the cross terms Q(h_j,h_l)/sqrt(Main_j Main_l).
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <vector>
#include <algorithm>
using namespace std;
typedef complex<double> cd;
static const int N = 60;
struct Fun { cd c[N + 1]; };
static void ev(const Fun &f, cd z, cd &p, cd &p1, cd &p2) {
  p = f.c[N]; p1 = 0; p2 = 0;
  for (int k = N - 1; k >= 0; --k) { p2 = p2 * z + p1; p1 = p1 * z + p; p = p * z + f.c[k]; }
  p2 *= 2.0;
}
static cd Xof(const Fun &f, cd z) { cd p, a, b; ev(f, z, p, a, b); return z - conj(a / p); }
struct Path { vector<cd> u, X; vector<double> al; double dr; cd e; cd s; };

int main(int argc, char **argv) {
  int seed = argc > 1 ? atoi(argv[1]) : 1, reps = argc > 2 ? atoi(argv[2]) : 40;
  mt19937_64 g(seed);
  normal_distribution<double> nd(0, sqrt(0.5));
  uniform_real_distribution<double> ud(0, 1);
  const double dr = 2e-5, RHO0 = 0.05;
  int cnt = 0, viol = 0, mixed = 0, curves = 0;
  double Ls[4] = {30, 100, 300, 1000};
  double worst[4] = {0, 0, 0, 0}, worstc[4] = {0, 0, 0, 0};
  int ntest[4] = {0, 0, 0, 0};
  for (int rep = 0; rep < reps; ++rep) {
    Fun f;
    double lg = 0;
    for (int k = 0; k <= N; ++k) { if (k) lg += log((double)k); f.c[k] = cd(nd(g), nd(g)) * exp(-0.5 * lg); }
    vector<cd> sad;
    for (int a = 0; a < 9; ++a) for (int b = 0; b < 9; ++b) {
      cd z(-1.1 + 2.2 * a / 8, -1.1 + 2.2 * b / 8);
      bool ok = false;
      for (int it = 0; it < 40; ++it) {
        cd p, p1, p2; ev(f, z, p, p1, p2);
        cd gg = p1 / p, X = z - conj(gg), F = p2 / p - gg * gg;
        double A = 1 - F.real(), B = F.imag(), D = 1 + F.real(), det = A * D - B * B;
        double sx = (-X.real() * D + X.imag() * B) / det, sy = (-X.imag() * A + X.real() * B) / det;
        cd st(sx, sy); if (abs(st) > 0.3) st *= 0.3 / abs(st);
        z += st; if (abs(st) < 1e-13) { ok = true; break; } if (abs(z) > 3) break;
      }
      if (!ok || abs(z) > 1.2) continue;
      cd p, p1, p2; ev(f, z, p, p1, p2); cd F = p2 / p - (p1 / p) * (p1 / p);
      if (abs(F) < 1.02) continue;
      bool nw = true; for (cd w : sad) if (abs(w - z) < 1e-6) nw = false;
      if (nw) sad.push_back(z);
    }
    for (cd s : sad) for (int sg = -1; sg <= 1; sg += 2) {
      cd p, p1, p2; ev(f, s, p, p1, p2); cd F = p2 / p - (p1 / p) * (p1 / p);
      cd e = polar(1.0, -arg(F) / 2 + M_PI / 2) * (double)sg;
      cd z = s + 1e-5 * e;
      Path P; P.dr = dr; P.s = s; P.e = e;
      bool started = false; bool bad = false;
      for (long it = 0; it < 1500000; ++it) {
        cd k1 = Xof(f, z), k2 = Xof(f, z + 0.5 * dr * k1), k3 = Xof(f, z + 0.5 * dr * k2), k4 = Xof(f, z + dr * k3);
        if (abs(k1) > 12) break;
        if (!started && abs(z - s) >= RHO0) started = true;
        if (started) { P.u.push_back(z - s); P.X.push_back(k1); }
        z += dr / 6 * (k1 + 2.0 * k2 + 2.0 * k3 + k4);
        if (abs(z) > 4.0) { bad = true; break; }
        if (it % 20 == 0) { ev(f, z, p, p1, p2); if (abs(p) * exp(-norm(z) / 2) < 5e-3 * 1.0) break; }
      }
      size_t n = P.u.size(); if (n < 2000) continue;
      ++curves;
      P.al.resize(n);
      for (size_t i = 0; i < n; ++i) { cd zz = s + P.u[i]; ev(f, zz, p, p1, p2); cd Fz = p2 / p - (p1 / p) * (p1 / p); cd c = Fz * P.X[i] * P.X[i] / norm(P.X[i]); P.al[i] = c.imag(); }
      for (int iL = 0; iL < 4; ++iL) {
        // several zetas for one curve
        const int nz = 4; vector<cd> zs; vector<vector<cd>> Ws, gs; vector<double> Mains; vector<int> sgn; vector<size_t> ends;
        cd z0 = Ls[iL] * (1 + 0.8 * ud(g)) * polar(1.0, -arg(e) + (ud(g) - 0.5) * 2 * M_PI / 3);
        for (int q = 0; q < nz; ++q) {
          cd zeta = q == 0 ? z0 : z0 * (1.0 + 0.15 * polar(1.0, 2 * M_PI * (q - 1) / 3.0 + 0.3));
          vector<double> J(n); double Psi = -1e300; size_t kmax = 0;
          for (size_t i = 0; i < n; ++i) { J[i] = (zeta * P.u[i]).real() - i * dr; if (J[i] > Psi) { Psi = J[i]; kmax = i; } }
          if (kmax < 10 || kmax + 10 > n) continue;
          size_t last = kmax; for (size_t i = kmax; i < n; ++i) if (J[i] >= Psi - 12) last = i;
          size_t end = 0; for (size_t i = last; i < n; ++i) if (J[i] < Psi - 25) { end = i; break; }
          if (!end) continue;
          { double xm = 0; for (size_t i = 0; i <= end; ++i) if (J[i] >= Psi - 25) xm = max(xm, abs(P.X[i])); if (xm > 6) continue; }
          vector<cd> W(n, 0), G(n, 0);
          double Main = 0; double smin = 1, smax = -1;
          for (size_t i = 0; i <= end; ++i) {
            double x = abs(P.X[i]); cd u = P.u[i]; cd y = zeta * P.X[i] + 2.0 * P.X[i] / u;
            double amp = norm(u) * exp(J[i] - Psi) / x; double ph = (zeta * u).imag() + 2 * arg(u);
            G[i] = y * polar(amp, ph);
            double wgt = (i == 0 || i == end) ? 0.5 : 1;
            Main += wgt * dr * amp * amp * norm(y) / norm(y - 2.0) * (y.imag() + P.al[i]);
            if (J[i] >= Psi - 6) { double t = y.imag() > 0 ? 1 : -1; smin = min(smin, t); smax = max(smax, t); }
          }
          for (size_t i = end; i-- > 0;) {
            double fac = exp(-dr) * abs(P.X[i + 1]) / abs(P.X[i]);
            W[i] = fac * W[i + 1] - 0.5 * dr * (G[i] + fac * G[i + 1]);
          }
          double Q = 0;
          for (size_t i = 0; i <= end; ++i) Q += dr * ((conj(W[i]) * G[i]).imag() + norm(W[i]) * P.al[i]);
          ++cnt; ++ntest[iL];
          if (smin < smax) ++mixed;
          if (Q * Main <= 0) { ++viol; printf("VIOL L=%g Q=%g Main=%g mixed=%d r*=%g  x*=%g y*=(%g,%g) tot=%g x_end=%g end=%g\n", abs(zeta), Q, Main, smin < smax, kmax * dr, abs(P.X[kmax]), (zeta*P.X[kmax]).real(), (zeta*P.X[kmax]).imag(), n*dr, abs(P.X[end]), end*dr); }
          double d = fabs(Q / Main - 1); worst[iL] = max(worst[iL], d);
          Ws.push_back(W); gs.push_back(G); Mains.push_back(fabs(Main)); zs.push_back(zeta);
        }
        for (size_t a = 0; a < Ws.size(); ++a) for (size_t b = a + 1; b < Ws.size(); ++b) {
          cd q = 0; for (size_t i = 0; i < n; ++i) q += dr * ((conj(Ws[a][i]) * gs[b][i] - Ws[b][i] * conj(gs[a][i])) / cd(0, 2) + conj(Ws[a][i]) * Ws[b][i] * P.al[i]);
          worstc[iL] = max(worstc[iL], abs(q) / sqrt(Mains[a] * Mains[b]));
        }
      }
    }
  }
  printf("curves %d tests %d violations %d mixed-sign sets %d\n", curves, cnt, viol, mixed);
  for (int i = 0; i < 4; ++i) printf("L=%6g tests %5d  worst |Q/Main-1| = %.4f   worst |Q_jl|/sqrt(Main_j Main_l) = %.4f\n", Ls[i], ntest[i], worst[i], worstc[i]);
}
