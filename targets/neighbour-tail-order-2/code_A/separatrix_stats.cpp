// Curated by Paata Ivanisvili
// N066: statistics of descending separatrices of the GEF potential U = log|f| - |z|^2/2.
// For every saddle s in D(0,RS) and both separatrices gamma (clock: r=0 at distance 0.1 from s) we compute
//   life tau, and for a = 0.5,1,2,3,4 (if tau > a): |V_a|, V_a = int_{-inf}^a e^{-2r} d gamma, and nu_a = norm on the
//   Fock space of g -> int_{-inf}^a e^{-2r} d[(g/f)(gamma(r))]; minimal |X| after leaving D(s,0.1).
// Usage: separatrix_stats seed fields outfile
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
typedef complex<double> cd;

static const double RS = 4.0;     // saddles in D(0,RS)
static const double RMAX = 13.0;  // the path is followed inside D(0,RMAX)
static const int DEG = 330;
static double isq[DEG + 2];
static cd xi[DEG + 1];

struct Loc { cd f, X, F; double U; };

// f*exp(-|z|^2/2), X = z - conj(f'/f), F = (f'/f)'
static Loc evalf(cd z) {
  cd t = exp(-0.5 * norm(z));
  cd s0 = 0, s1 = 0, s2 = 0;
  // e_k = z^k/sqrt(k!) ; e_k' = sqrt(k) e_{k-1} ; e_k'' = sqrt(k(k-1)) e_{k-2}
  cd tm1 = 0, tm2 = 0;
  for (int k = 0; k <= DEG; k++) {
    s0 += xi[k] * t;
    if (k >= 1) s1 += xi[k] * tm1 * sqrt((double)k);
    if (k >= 2) s2 += xi[k] * tm2 * sqrt((double)k * (k - 1));
    tm2 = tm1; tm1 = t;
    t *= z * isq[k + 1];
  }
  Loc L;
  L.f = s0;
  cd q = s1 / s0;
  L.X = z - conj(q);
  L.F = s2 / s0 - q * q;
  L.U = log(abs(s0));
  return L;
}

static cd fieldX(cd z) {
  cd t = exp(-0.5 * norm(z)), s0 = 0, s1 = 0, tm1 = 0;
  for (int k = 0; k <= DEG; k++) {
    s0 += xi[k] * t;
    if (k >= 1) s1 += xi[k] * tm1 * sqrt((double)k);
    tm1 = t;
    t *= z * isq[k + 1];
  }
  return z - conj(s1 / s0);
}

static void basis_over_f(cd z, vector<cd>& out) {
  cd t = exp(-0.5 * norm(z)), s0 = 0;
  for (int k = 0; k <= DEG; k++) { out[k] = t; s0 += xi[k] * t; t *= z * isq[k + 1]; }
  cd inv = 1.0 / s0;
  for (int k = 0; k <= DEG; k++) out[k] *= inv;
}

int main(int argc, char** argv) {
  long seed = argc > 1 ? atol(argv[1]) : 1;
  int fields = argc > 2 ? atoi(argv[2]) : 10;
  FILE* out = argc > 3 ? fopen(argv[3], "w") : stdout;
  for (int k = 1; k <= DEG + 1; k++) isq[k] = 1.0 / sqrt((double)k);
  mt19937_64 rng(seed);
  normal_distribution<double> nd(0.0, sqrt(0.5));
  fprintf(out, "# Curated by Paata Ivanisvili\n# field, saddle index, sign, absF, abs f(s), life (clock 0.1), minX, maxdist, flag(0 captured,1 left disc,2 time limit), then absV_a and nu_a for a=0.5,1,2,3,4 (-1 if life<a)\n");
  vector<cd> bs(DEG + 1), b0(DEG + 1), acc(DEG + 1), prev(DEG + 1), cur(DEG + 1);
  const double rho = 0.1, delta = 1e-3, TLIM = 12.0;
  for (int it = 0; it < fields; it++) {
    for (int k = 0; k <= DEG; k++) xi[k] = cd(nd(rng), nd(rng));
    vector<cd> crit;
    for (double x = -RS - 0.3; x <= RS + 0.3; x += 0.25)
      for (double y = -RS - 0.3; y <= RS + 0.3; y += 0.25) {
        cd z(x, y);
        bool ok = false;
        for (int n = 0; n < 40; n++) {
          Loc L = evalf(z);
          double den = 1.0 - norm(L.F);
          cd eta = -(L.X + conj(L.F * L.X)) / den;
          double st = abs(eta);
          if (st > 0.3) eta *= 0.3 / st;
          z += eta;
          if (abs(z) > RS + 2) break;
          if (st < 1e-12) { ok = true; break; }
        }
        if (!ok || !(abs(z) <= RS)) continue;
        bool dup = false;
        for (cd c : crit) if (abs(c - z) < 1e-7) { dup = true; break; }
        if (!dup) crit.push_back(z);
      }
    int idx = 0;
    for (cd s : crit) {
      Loc L = evalf(s);
      if (abs(L.F) <= 1.0) continue;
      double lam = 1 + abs(L.F);
      // unstable direction e: e - conj(F e) = lam e  =>  conj(F e) = -|F| e
      double phi = arg(L.F);
      cd e = polar(1.0, (M_PI - phi) / 2.0);
      basis_over_f(s, bs);
      for (int sg = -1; sg <= 1; sg += 2) {
        cd z = s + delta * (double)sg * e;
        double r = log(delta / rho) / lam;
        // contribution of r'<r : linear part, gamma - s ~ delta e exp(lam (r'-r))
        // int e^{-2r'} dgamma = delta e lam/(lam-2) e^{-2r}
        cd V = (z - s) * lam / (lam - 2.0) * exp(-2 * r);
        basis_over_f(z, b0);
        for (int k = 0; k <= DEG; k++) { acc[k] = (b0[k] - bs[k]) * lam / (lam - 2.0) * exp(-2 * r); prev[k] = b0[k]; }
        double minX = 1e9, maxd = 0, r0 = 0; bool passed = false; int flag = 2;
        const int NA = 5; const double AA[NA] = {0.5, 1, 2, 3, 4}; double va[NA], na[NA]; int ia = 0;
        for (int j = 0; j < NA; j++) va[j] = na[j] = -1;
        while (r < TLIM) {
          cd k1 = fieldX(z);
          double ax = abs(k1);
          if (!(ax <= 60)) { flag = 0; break; }
          double h = 0.02;
          if (h * ax > 0.03) h = 0.03 / ax;
          cd k2 = fieldX(z + 0.5 * h * k1), k3 = fieldX(z + 0.5 * h * k2), k4 = fieldX(z + h * k3);
          cd dz = h / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4);
          double w = exp(-2 * (r + 0.5 * h));
          // a stage of the scheme may hit a zero of f: then the point is captured within this step
          if (!(abs(dz) <= 1.0)) { flag = 0; break; }
          z += dz;
          V += w * dz;
          if (ia < NA) {
            basis_over_f(z, cur);
            for (int k = 0; k <= DEG; k++) { acc[k] += w * (cur[k] - prev[k]); prev[k] = cur[k]; }
          }
          r += h;
          double d = abs(z - s);
          if (!passed && d > rho) { passed = true; r0 = r; }
          if (passed && ax < minX) minX = ax;
          if (d > maxd) maxd = d;
          while (passed && ia < NA && r - r0 >= AA[ia]) {
            double nu2 = 0;
            for (int k = 0; k <= DEG; k++) nu2 += norm(acc[k]);
            double sh = exp(2 * r0);
            va[ia] = abs(V) * sh; na[ia] = sqrt(nu2) * sh; ia++;
          }
          if (abs(z) > RMAX) { flag = 1; break; }
        }
        fprintf(out, "%d %d %d %.5f %.5f %.5f %.5f %.4f %d", it, idx, sg, abs(L.F), abs(L.f), r - r0, minX, maxd, flag);
        for (int j = 0; j < NA; j++) fprintf(out, " %.4e %.4e", va[j], na[j]);
        fprintf(out, "\n");
      }
      idx++;
    }
    fflush(out);
  }
  return 0;
}
