// Curated by Paata Ivanisvili
// Second paper audit of N121: adversarial test of Theorems 6 and 7, Remark 9.2(b) in the plane (evidence only).
// Random polygons followed by random local search that tries to INCREASE the quotients
//   |s-g|/diam (1/6), |s-g|/R (1/3), |s-g|/wbar (pi/12), |s-o|/wbar (0.194512...), |s-b|/wbar (pi/8, upper bound of Remark 9.2(b)).
// compile: g++ -O2 n121_polygons.cpp -o /tmp/poly
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;
struct P { double x, y; };
static P operator-(P a, P b) { return {a.x - b.x, a.y - b.y}; }
static double cr(P a, P b) { return a.x * b.y - a.y * b.x; }
static double len(P a) { return hypot(a.x, a.y); }
vector<P> hull(vector<P> p) {
  sort(p.begin(), p.end(), [](P a, P b) { return a.x < b.x || (a.x == b.x && a.y < b.y); });
  int n = p.size(), k = 0; vector<P> h(2 * n + 2);
  for (int i = 0; i < n; i++) { while (k >= 2 && cr(h[k - 1] - h[k - 2], p[i] - h[k - 2]) <= 0) k--; h[k++] = p[i]; }
  for (int i = n - 2, t = k + 1; i >= 0; i--) { while (k >= t && cr(h[k - 1] - h[k - 2], p[i] - h[k - 2]) <= 0) k--; h[k++] = p[i]; }
  h.resize(max(0, k - 1)); return h;
}
void mec(const vector<P> &p, P &c, double &R) {      // smallest enclosing circle by trying pairs and triples (small n)
  int n = p.size(); R = 1e300; auto ok = [&](P q, double r) { for (auto &a : p) if (len(a - q) > r * (1 + 1e-12)) return false; return true; };
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { P q{(p[i].x + p[j].x) / 2, (p[i].y + p[j].y) / 2}; double r = len(p[i] - p[j]) / 2; if (r < R && ok(q, r)) { R = r; c = q; } }
  if (R < 1e299) return;
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = j + 1; k < n; k++) {
    P a = p[j] - p[i], b = p[k] - p[i]; double d = 2 * cr(a, b); if (fabs(d) < 1e-14) continue; double A = a.x * a.x + a.y * a.y, B = b.x * b.x + b.y * b.y;
    P u{(b.y * A - a.y * B) / d, (a.x * B - b.x * A) / d}; double r = len(u); P q{p[i].x + u.x, p[i].y + u.y}; if (r < R && ok(q, r)) { R = r; c = q; } }
}
bool quot(const vector<P> &pts, double *q) {
  vector<P> h = hull(pts); int n = h.size(); if (n < 3) return false;
  double A = 0, gx = 0, gy = 0, L = 0, bx = 0, by = 0, sx = 0, sy = 0, D = 0;
  for (int i = 0; i < n; i++) { P a = h[i], b = h[(i + 1) % n], z = h[(i + n - 1) % n]; double c = cr(a, b); A += c; gx += (a.x + b.x) * c; gy += (a.y + b.y) * c;
    double l = len(b - a); L += l; bx += l * (a.x + b.x) / 2; by += l * (a.y + b.y) / 2;
    P e1 = a - z, e2 = b - a; double ang = atan2(cr(e1, e2), e1.x * e2.x + e1.y * e2.y); sx += ang * a.x; sy += ang * a.y;
    for (int j = i + 1; j < n; j++) D = max(D, len(h[i] - h[j])); }
  if (A < 1e-9 * D * D) return false;
  P g{gx / (3 * A), gy / (3 * A)}, b{bx / L, by / L}, s{sx / (2 * M_PI), sy / (2 * M_PI)}, o; double R; mec(h, o, R);
  double wb = L / M_PI; q[0] = len(s - g) / D; q[1] = len(s - g) / R; q[2] = len(s - g) / wb; q[3] = len(s - o) / wb; q[4] = len(s - b) / wb; return true;
}
int main() {
  mt19937_64 rng(12345); uniform_real_distribution<double> U(0, 1); normal_distribution<double> N(0, 1);
  const char *nm[5] = {"|s-g|/diam", "|s-g|/R", "|s-g|/wbar", "|s-o|/wbar", "|s-b|/wbar"}; double cst[5] = {1.0 / 6, 1.0 / 3, M_PI / 12, 0.194512095398552, M_PI / 8};
  double rnd[5] = {0}, best[5] = {0};
  for (int it = 0; it < 400000; it++) { int n = 3 + rng() % 8; vector<P> p(n); double sq = pow(10, -2 * U(rng)); for (auto &a : p) a = {N(rng), sq * N(rng)}; double q[5]; if (quot(p, q)) for (int k = 0; k < 5; k++) rnd[k] = max(rnd[k], q[k]); }
  for (int k = 0; k < 5; k++) for (int st = 0; st < 40; st++) {
    int n = (k == 3) ? 6 + rng() % 9 : 3 + rng() % 8; vector<P> p(n); double sq = pow(10, -1.0 * U(rng)); for (auto &a : p) a = {N(rng), sq * N(rng)}; double q[5]; if (!quot(p, q)) continue; double v = q[k], h = 0.3;
    for (int it = 0; it < 30000; it++) { auto r = p; int i = rng() % n; r[i].x += h * N(rng); r[i].y += h * N(rng); if (quot(r, q) && q[k] > v) { v = q[k]; p = r; h = min(1.0, h * 1.5); } else h = max(1e-7, h * 0.985); }
    best[k] = max(best[k], v); }
  for (int k = 0; k < 5; k++) printf("%-11s constant %.9f   largest random %.9f   largest after search %.9f   %s\n", nm[k], cst[k], rnd[k], best[k], best[k] <= cst[k] ? "no violation" : "VIOLATION");
}
