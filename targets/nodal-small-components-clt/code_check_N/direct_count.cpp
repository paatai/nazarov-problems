// Curated by Paata Ivanisvili
// Second check of Proposition N.  Direct count (no Kac-Rice formula, no modes): density nu_rho(T) of the nodal components of diameter <= rho of
// g + T cos(y1 + phi), g the random plane wave.  Small components <-> nodal domains of diameter <= rho (rho < 2 sqrt2 j).
// g = sum over N equally spaced directions with independent Gaussian amplitudes; covariance J_0 up to J_N(|x|).   usage: direct_count windows seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int c, char** v) {
  int nw = atoi(v[1]); mt19937_64 R(atoi(v[2])); normal_distribution<double> N01; uniform_real_distribution<double> U01;
  const double h = 0.15, inner = 50, marg = 7.05, L = inner + 2 * marg; const int n = int(L / h) + 1, N = 132;
  const vector<double> rho = {5.0, 5.2, 5.5, 6.0, 6.5}, T = {0, 0.5, 0.7, 0.9, 1.1}; const int nr = rho.size(), nT = T.size();
  vector<float> Cx(N * n), Sx(N * n), Cy(N * n), Sy(N * n);
  for (int l = 0; l < N; l++) for (int i = 0; i < n; i++) { double p = 2 * M_PI * (l + 0.5) / N, x = i * h - L / 2; Cx[l * n + i] = cos(x * cos(p)); Sx[l * n + i] = sin(x * cos(p)); Cy[l * n + i] = cos(x * sin(p)); Sy[l * n + i] = sin(x * sin(p)); }
  vector<double> s(nT * nr, 0), d2(nT * nr, 0); vector<float> g(n * n), f(n * n); vector<int> lab(n * n), st; double var = 0;
  for (int w = 0; w < nw; w++) {
    fill(g.begin(), g.end(), 0.f);
    for (int l = 0; l < N; l++) {
      float a = N01(R) / sqrt(N), b = N01(R) / sqrt(N); const float *cx = &Cx[l * n], *sx = &Sx[l * n], *cy = &Cy[l * n], *sy = &Sy[l * n];
      for (int i = 0; i < n; i++) { float p = a * cx[i] + b * sx[i], q = b * cx[i] - a * sx[i]; float* G = &g[i * n]; for (int k = 0; k < n; k++) G[k] += p * cy[k] + q * sy[k]; }
    }
    for (float z : g) var += z * z; double phi = 2 * M_PI * U01(R); vector<double> cnt(nT * nr, 0);
    for (int t = 0; t < nT; t++) {
      for (int i = 0; i < n; i++) { float W = T[t] * cos(i * h + phi); for (int k = 0; k < n; k++) f[i * n + k] = g[i * n + k] + W; }
      fill(lab.begin(), lab.end(), 0); int id = 0;
      for (int q0 = 0; q0 < n * n; q0++) if (!lab[q0]) {
        id++; st.assign(1, q0); lab[q0] = id; bool pos = f[q0] > 0; int i0 = 1 << 30, i1 = -1, k0 = i0, k1 = -1; double sx = 0, sy = 0;
        for (size_t u = 0; u < st.size(); u++) { int i = st[u] / n, k = st[u] % n; i0 = min(i0, i); i1 = max(i1, i); k0 = min(k0, k); k1 = max(k1, k); sx += i; sy += k;
          for (int e = 0; e < 4; e++) { int I = i + (e == 0) - (e == 1), Q = k + (e == 2) - (e == 3); if (I < 0 || Q < 0 || I >= n || Q >= n) continue; int z = I * n + Q; if (!lab[z] && (f[z] > 0) == pos) { lab[z] = id; st.push_back(z); } } }
        if ((i1 - i0) * h > rho[nr - 1] || (k1 - k0) * h > rho[nr - 1] || i0 == 0 || k0 == 0 || i1 == n - 1 || k1 == n - 1) continue;
        double mx = sx / st.size() * h - L / 2, my = sy / st.size() * h - L / 2; if (fabs(mx) > inner / 2 || fabs(my) > inner / 2) continue;
        vector<double> X, Y; for (int z : st) for (int e = 0; e < 4; e++) { int y = z + (e == 0) * n - (e == 1) * n + (e == 2) - (e == 3); if ((f[y] > 0) != pos) { double q = f[z] / (f[z] - f[y]); X.push_back((z / n + ((e == 0) - (e == 1)) * q) * h); Y.push_back((z % n + ((e == 2) - (e == 3)) * q) * h); } }
        double D = 0; for (size_t a = 0; a < X.size(); a++) for (size_t b = 0; b < a; b++) D = max(D, (X[a] - X[b]) * (X[a] - X[b]) + (Y[a] - Y[b]) * (Y[a] - Y[b])); D = sqrt(D);
        for (int r = 0; r < nr; r++) if (D <= rho[r]) cnt[t * nr + r]++;
      }
    }
    for (int t = 0; t < nT; t++) for (int r = 0; r < nr; r++) { double z = cnt[t * nr + r] - (t ? cnt[r] : 0); s[t * nr + r] += z; d2[t * nr + r] += z * z; }
  }
  double A = inner * inner; printf("windows %d, area %.2e, variance of g %.4f\n", nw, nw * A, var / nw / n / n);
  for (int r = 0; r < nr; r++) { double m = s[r] / nw / A; printf("rho=%.1f: nu(0)=%.3e(%.0e);  10^4 (8/3)(nu(T)-nu(0))/T^4 for T=0.5,0.7,0.9,1.1:", rho[r], m, sqrt(d2[r] / nw - pow(s[r] / nw, 2)) / sqrt(nw) / A);
    for (int t = 1; t < nT; t++) { double q = 1e4 * 8 / 3 / pow(T[t], 4) / A; printf("  %.1f(%.1f)", q * s[t * nr + r] / nw, q * sqrt(d2[t * nr + r] / nw - pow(s[t * nr + r] / nw, 2)) / sqrt(nw)); } printf("\n"); }
}
