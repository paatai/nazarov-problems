// Curated by Paata Ivanisvili
// Sanity check of Proposition 7.1 of the paper for n = m = p = 2 (so r = 4).  Evidence only, not used in a proof.
// Norms L^4(w) x L^4(w) -> L^2(w) of the separated parts of the components R_1^{(1)} and R_2^{(1)} for the weights of
// Section 7: case a (u = v = e_2) and case b (u = e_2, v = -e_2).  The kernel of R_1^{(1)} vanishes at (s_1 e_2, s_2 e_2),
// the kernel of R_2^{(1)} does not.  The plane is divided into cells (dyadic annuli x angles, finer near the ray of
// the peaks), the kernel is evaluated at the centres of the cells, and pairs (y_1, y_2) near x are left out.
// The norm is estimated from below by alternating maximization from several starting points.
// Build: g++ -O3 -march=native -ffast-math -fopenmp -o zero_weights zero_weights.cpp
// Usage: ./zero_weights k case(a|b) component(1|2) [annuli = 4k] [starts = 4]
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
typedef vector<double> V;

struct Cell { double x, y, rad, ang, w, s; int annulus; };

int main(int argc, char** argv) {
  if (argc < 4) { printf("usage: zero_weights k case(a|b) component(1|2) [annuli] [starts]\n"); return 1; }
  const int k = atoi(argv[1]), comp = atoi(argv[3]);
  const char cs = argv[2][0];
  const int ann = argc > 4 ? atoi(argv[4]) : 4 * k, starts = argc > 5 ? atoi(argv[5]) : 4;
  const double PI = acos(-1.0), r = 4, q = (cs == 'a') ? 2.0 : 4.0 / 3, dir = (cs == 'a') ? PI / 2 : -PI / 2;

  auto Theta = [&](double phi) {
    double t = max(fabs(sin(phi / 2)), 1.0 / k);
    return pow(t, -1 - q) * (pow(k * t, -0.5) + sqrt(t));
  };

  // cells and their masses
  vector<Cell> c;
  const int La = (int)ceil(log2((double)k)) + 1;
  for (int i = 0; i < ann; i++)
    for (int sgn = -1; sgn <= 1; sgn += 2)
      for (int l = 0; l <= La; l++) {
        const double hi = PI * pow(2.0, -l), lo = (l < La) ? hi / 2 : 0;
        const int parts = (l == 0) ? 4 : (l == 1) ? 2 : 1;
        for (int h = 0; h < parts; h++) {
          const double a0 = lo + (hi - lo) * h / parts, a1 = lo + (hi - lo) * (h + 1) / parts;
          const double R0 = pow(2.0, -i), phi = sgn * (a0 + a1) / 2;
          Cell C{1.5 * R0 * cos(dir + phi), 1.5 * R0 * sin(dir + phi), 1.5 * R0, phi, 0, 0, i};
          const int g = 6;
          for (int u = 0; u < g; u++)
            for (int t = 0; t < g; t++) {
              const double rr = R0 * (1 + (u + .5) / g), pp = a0 + (a1 - a0) * (t + .5) / g;
              const double area = rr * R0 / g * (a1 - a0) / g, T = Theta(pp);
              double w, s;
              if (cs == 'a') { s = pow(rr, -2 + 1.0 / k) * pow(T, -1 / (r - 1)); w = pow(s, -(r - 1)); }
              else { w = pow(rr, -2 + 1.0 / k) * pow(T, -(r - 1)); s = pow(w, -1 / (r - 1)); }
              C.w += w * area;
              C.s += s * area;
            }
          c.push_back(C);
        }
      }

  // squares of distances, numerators of the kernel, near pairs
  const size_t N = c.size();
  V D(N * N), X(N * N);
  vector<char> nearby(N * N);
  auto size = [&](size_t a) { return c[a].rad * max(fabs(sin(c[a].ang / 2)), 1.0 / k); };
  for (size_t a = 0; a < N; a++)
    for (size_t b = 0; b < N; b++) {
      const double dx = c[a].x - c[b].x, dy = c[a].y - c[b].y;
      D[a * N + b] = dx * dx + dy * dy;
      X[a * N + b] = (comp == 1) ? dx : dy;
      nearby[a * N + b] = sqrt(D[a * N + b]) < 1.2 * min(size(a), size(b));
    }
  auto K = [&](size_t x, size_t y1, size_t y2) -> double {
    const size_t a = x * N + y1, b = x * N + y2;
    if (nearby[a] && nearby[b]) return 0;
    const double d = D[a] + D[b];
    return X[a] / (d * d * sqrt(d));
  };

  // alternating maximization of int T(f1 sigma, f2 sigma) g w over the unit balls
  mt19937 gen(1);
  normal_distribution<double> nd;
  auto unit = [&](V& f) {
    double s = 0;
    for (size_t i = 0; i < N; i++) s += pow(fabs(f[i]), 4) * c[i].s;
    for (auto& z : f) z /= pow(s, .25);
  };
  auto cube_root = [&](const V& G, V& f) {
    for (size_t a = 0; a < N; a++) f[a] = cbrt(G[a]);
    unit(f);
  };
  double best = 0;
  for (int start = 0; start < starts; start++) {
    V f1(N), f2(N), g(N), T(N), G(N);
    for (size_t i = 0; i < N; i++) {
      f1[i] = (start == 0 ? 1.0 : fabs(nd(gen))) * pow(c[i].s, -0.25);
      f2[i] = (start == 0 ? 1.0 : fabs(nd(gen))) * pow(c[i].s, -0.25);
    }
    unit(f1);
    unit(f2);
    double val = 0, old = 0;
    for (int it = 0; it < 40; it++) {
      double nn = 0;
#pragma omp parallel for reduction(+ : nn) schedule(dynamic, 8)
      for (size_t x = 0; x < N; x++) {
        double s = 0;
        for (size_t a = 0; a < N; a++) {
          double t = 0;
          for (size_t b = 0; b < N; b++) t += K(x, a, b) * f2[b] * c[b].s;
          s += t * f1[a] * c[a].s;
        }
        T[x] = s;
        nn += s * s * c[x].w;
      }
      val = sqrt(nn);
      for (size_t x = 0; x < N; x++) g[x] = T[x] / val;
      if (it > 5 && fabs(val - old) < 1e-4 * val) break;
      old = val;
#pragma omp parallel for schedule(dynamic, 8)
      for (size_t a = 0; a < N; a++) {
        double s = 0;
        for (size_t x = 0; x < N; x++) {
          double t = 0;
          for (size_t b = 0; b < N; b++) t += K(x, a, b) * f2[b] * c[b].s;
          s += t * g[x] * c[x].w;
        }
        G[a] = s;
      }
      cube_root(G, f1);
#pragma omp parallel for schedule(dynamic, 8)
      for (size_t b = 0; b < N; b++) {
        double s = 0;
        for (size_t x = 0; x < N; x++) {
          double t = 0;
          for (size_t a = 0; a < N; a++) t += K(x, a, b) * f1[a] * c[a].s;
          s += t * g[x] * c[x].w;
        }
        G[b] = s;
      }
      cube_root(G, f2);
    }
    best = max(best, val);
  }

  // sparse operator over the balls B_0, ..., B_k with the test functions of Section 7.4, and the characteristic
  V wB(ann + 1, 0), sB(ann + 1, 0);
  for (int j = ann - 1; j >= 0; j--) {
    wB[j] = wB[j + 1];
    sB[j] = sB[j + 1];
    for (auto& C : c) if (C.annulus == j) { wB[j] += C.w; sB[j] += C.s; }
  }
  const int J = min(k, ann - 1);
  auto area = [&](int j) { return PI * pow(2.0, -2 * j + 2); };
  double form = 0, charac = 0;
  if (cs == 'b') {
    double nf = 0, S = 0;
    V mass(ann + 1, 0);
    for (int j = ann - 1; j >= 0; j--) {
      mass[j] = mass[j + 1];
      if (j <= J) {
        const double co = area(j) / sB[j], ring = sB[j] - sB[j + 1];
        mass[j] += co * ring;
        nf += pow(co, 4) * ring;
      }
    }
    for (int j = 0; j <= J; j++) S += pow(mass[j] / area(j), 2) * wB[j];
    form = S / (sqrt(nf) * sqrt(wB[0]));
  } else {
    double S = 0, sum = 0;
    for (int j = 0; j <= J; j++) {
      sum += pow(sB[j] / area(j), 2);
      S += sum * sum * (wB[j] - wB[j + 1]);
    }
    form = sqrt(S / sB[0]);
  }
  for (int j = 0; j <= J; j++) charac = max(charac, wB[j] / area(j) * pow(sB[j] / area(j), 3));
  printf("case %c, R_%d^(1), k=%2d, %5zu cells: norm %.4g, norm/k^2 %.2f, norm/k^3 %.3f | sparse/k^3 %.3f | [w]/k^5 >= %.3f\n",
         cs, comp, k, N, best, best / (k * k), best / pow(k, 3), form / pow(k, 3), charac / pow(k, 5));
}
