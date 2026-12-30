// Curated by Paata Ivanisvili
// Hostile audit A: planar tests of Theorems 1, 2, 3 (N121): random polygons and hill climbing.
// Steiner point = sum of (exterior angle / 2 pi) * vertex; mean width = perimeter / pi; smallest circle by pairs and triples.
// g++ -O2 test_plane.cpp -o test_plane ; nice -n 10 ./test_plane seed starts steps
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;
typedef pair<double, double> P;
static vector<P> hull(vector<P> p) {
  sort(p.begin(), p.end()); int n = p.size(), k = 0; vector<P> h(2 * n);
  auto cr = [](P a, P b, P c) { return (b.first - a.first) * (c.second - a.second) - (b.second - a.second) * (c.first - a.first); };
  for (int i = 0; i < n; i++) { while (k > 1 && cr(h[k - 2], h[k - 1], p[i]) <= 0) k--; h[k++] = p[i]; }
  for (int i = n - 2, t = k + 1; i >= 0; i--) { while (k >= t && cr(h[k - 2], h[k - 1], p[i]) <= 0) k--; h[k++] = p[i]; }
  h.resize(max(0, k - 1)); return h;
}
static double dist(P a, P b) { return hypot(a.first - b.first, a.second - b.second); }
struct Out { double q[4]; };
static bool eval(const vector<P> &pts, Out &o, bool circ) {
  vector<P> v = hull(pts); int n = v.size(); if (n < 3) return false;
  double per = 0, sx = 0, sy = 0, A = 0, cx = 0, cy = 0, D = 0;
  for (int i = 0; i < n; i++) {
    P a = v[(i + n - 1) % n], b = v[i], c = v[(i + 1) % n]; per += dist(b, c);
    double e = atan2((b.first - a.first) * (c.second - b.second) - (b.second - a.second) * (c.first - b.first), (b.first - a.first) * (c.first - b.first) + (b.second - a.second) * (c.second - b.second));
    sx += e * b.first; sy += e * b.second; P z = v[0]; double x1 = b.first - z.first, y1 = b.second - z.second, x2 = c.first - z.first, y2 = c.second - z.second, cr = x1 * y2 - x2 * y1;
    A += cr / 2; cx += (x1 + x2) * cr / 6; cy += (y1 + y2) * cr / 6; for (int j = 0; j < i; j++) D = max(D, dist(v[i], v[j]));
  }
  if (A < 1e-12 * D * D) return false;
  cx = cx / A + v[0].first; cy = cy / A + v[0].second; sx /= 2 * M_PI; sy /= 2 * M_PI; double w = per / M_PI, sc = hypot(sx - cx, sy - cy);
  o.q[0] = sc / w; o.q[1] = sc / D; o.q[2] = o.q[3] = 0;
  if (circ) {
    double R = 1e300; P O;
    auto test = [&](P c, double r) { if (r >= R) return; for (auto &p : v) if (dist(p, c) > r * (1 + 1e-11)) return; R = r; O = c; };
    for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) test(P((v[i].first + v[j].first) / 2, (v[i].second + v[j].second) / 2), dist(v[i], v[j]) / 2);
    if (R > 1e299) for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) for (int k = 0; k < j; k++) {
      double ax = v[j].first - v[i].first, ay = v[j].second - v[i].second, bx = v[k].first - v[i].first, by = v[k].second - v[i].second, d = 2 * (ax * by - ay * bx);
      if (fabs(d) < 1e-14) continue; double a2 = ax * ax + ay * ay, b2 = bx * bx + by * by, ux = (by * a2 - ay * b2) / d, uy = (ax * b2 - bx * a2) / d;
      test(P(v[i].first + ux, v[i].second + uy), hypot(ux, uy));
    }
    if (R < 1e299) { o.q[2] = hypot(sx - O.first, sy - O.second) / w; o.q[3] = sc / R; }
  }
  return true;
}
int main(int c, char **a) {
  mt19937_64 g(c > 1 ? atoi(a[1]) : 1); int starts = c > 2 ? atoi(a[2]) : 40, steps = c > 3 ? atoi(a[3]) : 20000; normal_distribution<double> N; uniform_real_distribution<double> U;
  double bound[4] = {M_PI / 12, 1.0 / 6, 0.194512095399, 1.0 / 3}; const char *nm[4] = {"|s-c|/w (pi/12)", "|s-c|/diam (1/6)", "|s-o|/w (0.194512)", "|s-c|/R (1/3)"};
  double rnd[4] = {0, 0, 0, 0}; Out o;
  for (int t = 0; t < 200000; t++) { int n = 3 + g() % 6; double q = pow(10, -3 * U(g)); vector<P> p(n); for (auto &z : p) z = P(N(g), q * N(g)); if (eval(p, o, t % 4 == 0)) for (int k = 0; k < 4; k++) rnd[k] = max(rnd[k], o.q[k]); }
  for (int k = 0; k < 4; k++) {
    double top = 0; vector<P> bp;
    for (int s = 0; s < starts; s++) {
      int n = 3 + g() % 6; vector<P> p(n); double cur = -1; double q = pow(10, -1.5 * U(g)); if (k == 2) n = 8 + g() % 8, p.resize(n);
      for (int t = 0; t < n; t++) p[t] = (k == 2) ? P(cos(M_PI * t / (n - 1)), sin(M_PI * t / (n - 1)) * (0.5 + 0.5 * U(g))) : P(N(g), q * N(g));
      double h = 0.3; int fail = 0;
      for (int t = 0; t < steps; t++) { vector<P> r = p; int i = g() % n; r[i].first += h * N(g); r[i].second += h * N(g) * (k == 2 ? 1 : pow(10, -2 * U(g))); if (eval(r, o, k >= 2) && o.q[k] > cur) { cur = o.q[k]; p = r; fail = 0; } else if (++fail > 60) { h *= 0.8; fail = 0; if (h < 1e-9) h = 0.1; } }
      if (cur > top) { top = cur; bp = p; }
    }
    printf("%-20s random %.9f   climbing %.9f   bound %.9f   %s\n", nm[k], rnd[k], top, bound[k], max(top, rnd[k]) <= bound[k] + 1e-9 ? "ok" : "VIOLATION"); fflush(stdout);
  }
}
