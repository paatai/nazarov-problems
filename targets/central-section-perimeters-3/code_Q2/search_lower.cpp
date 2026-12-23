// Curated by Paata Ivanisvili
// direct search (floating point) for the minimum of a(S) over origin-symmetric convex polygons of perimeter 2 pi with rho in [mu,M], (6.1), and a boundary point of radius rho0
// usage: search mu seed seconds rho0 [rho0 ...]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
using namespace std;
const double PI = 3.14159265358979323846; static double MU, MM = sqrt(PI * PI / 4 - 1);
static double beta(double v) { static vector<double> T; static const int N = 4000; if (T.empty()) { T.resize(N + 2); for (int i = 0; i <= N + 1; i++) { double nu = .9 + .32 * i / N, b2 = PI * PI / 4 - nu * nu, b = b2 > 1 ? sqrt(b2) : 1, k = PI / 2 * (1 - 1 / b), lo = 0, hi = PI / 2; for (int j = 0; j < 50; j++) { double m = (lo + hi) / 2; if (m - sin(m) < k) lo = m; else hi = m; } T[i] = b * cos(hi); } }
  double x = (v - .9) / .32 * N; if (x < 0) return 0; int i = min((int)x, N); return T[i] + (x - i) * (T[i + 1] - T[i]); }
struct P2 { double x, y; };
typedef vector<P2> Poly;                                                     // m vertices, half turn; the others are the negatives
static double cr(P2 a, P2 b) { return a.x * b.y - a.y * b.x; }
struct Res { double a, pen; int e; double t; };
static double radius(const Poly &V, double c, double s) { int n = V.size(); for (int i = 0; i < n; i++) { P2 A = V[i], B = i + 1 < n ? V[i + 1] : P2{-V[0].x, -V[0].y}; double u = A.x * s - A.y * c, w = B.x * s - B.y * c; // cross(A,d), cross(B,d)
    if ((u >= 0 && w <= 0) || (u <= 0 && w >= 0)) { double d = u - w; if (fabs(d) < 1e-15) return hypot(A.x, A.y); double t = u / d; return hypot(A.x + t * (B.x - A.x), A.y + t * (B.y - A.y)); } } return 0; }
static double halfint(const Poly &V, P2 A, int e, int dir, double r0) {        // from A on edge e (V[e],V[e+1]) going in direction dir to the ray orthogonal to A
  int n = V.size(); double ux = A.x / r0, uy = A.y / r0; auto vert = [&](int k) { int q = ((k % (2 * n)) + 2 * n) % (2 * n); P2 v = V[q % n]; if (q >= n) { v.x = -v.x; v.y = -v.y; } return v; };
  double tot = 0, z0 = 0, s0 = r0; int k = dir > 0 ? e + 1 : e; bool first = true; for (int c = 0; c <= 2 * n; c++, k += dir) { P2 v = vert(k); double s = v.x * ux + v.y * uy, z = fabs(v.x * uy - v.y * ux); if (first && z < 1e-9) continue; bool last = s <= 0; if (last) { double t = s0 / (s0 - s); z = z0 + t * (z - z0); s = 0; }
    if (first) { tot = r0 * log(z / (2 * r0)); first = false; } else { double d = z - z0; if (fabs(d) < 1e-9) tot += (s0 - s) / z0; else tot += (s0 * z - s * z0) / d * log(z / z0); } z0 = z; s0 = s; if (last) break; } return tot; }
static Res eval(const Poly &V0, double r0) { int n = V0.size(); Res R{1e9, 1e9, -1, 0}; double per = 0; for (int i = 0; i < n; i++) { P2 A = V0[i], B = i + 1 < n ? V0[i + 1] : P2{-V0[0].x, -V0[0].y}; per += hypot(A.x - B.x, A.y - B.y); } double sc = PI / per; Poly V = V0; for (auto &v : V) { v.x *= sc; v.y *= sc; }
  double pen = 0; for (int i = 0; i < n; i++) { P2 A = V[i], B = i + 1 < n ? V[i + 1] : P2{-V[(i + 1) % n].x, -V[(i + 1) % n].y}, C = i + 2 < n ? V[i + 2] : P2{-V[(i + 2) % n].x, -V[(i + 2) % n].y}; double c = (B.x - A.x) * (C.y - B.y) - (B.y - A.y) * (C.x - B.x); if (c < 0) pen += 30 * sqrt(-c) + 5; if (cr(A, B) <= 1e-6) return R; }
  double rv; for (int i = 0; i < n; i++) { P2 A = V[i], B = i + 1 < n ? V[i + 1] : P2{-V[0].x, -V[0].y}; rv = hypot(A.x, A.y); if (rv > MM) pen += 20 * (rv - MM); if (rv < MU) pen += 20 * (MU - rv); double L = hypot(A.x - B.x, A.y - B.y), t = -(A.x * (B.x - A.x) + A.y * (B.y - A.y)) / (L * L + 1e-300); if (t > 0 && t < 1) { double d = cr(A, B) / L; if (d < MU) pen += 20 * (MU - d); }
    if (rv >= 1) { double q = radius(V, -A.y / rv, A.x / rv), be = beta(min(rv, MM)); if (q < be) pen += 20 * (be - q); } }
  if (pen < 3) { for (int j = 0; j < 36; j++) { double th = PI * j / 36, c = cos(th), s = sin(th), r = radius(V, c, s); if (r >= 1) { double q = radius(V, -s, c), be = beta(min(r, MM)); if (q < be) pen += 10 * (be - q); } }
    // also the directions orthogonal to the vertices and to the feet of the edges
    for (int i = 0; i < n; i++) { double r1 = hypot(V[i].x, V[i].y), r = radius(V, -V[i].y / r1, V[i].x / r1); if (r >= 1) { double be = beta(min(r, MM)); if (r1 < be) pen += 20 * (be - r1); } P2 A = V[i], B = i + 1 < n ? V[i + 1] : P2{-V[0].x, -V[0].y}; double L = hypot(A.x - B.x, A.y - B.y), nx = (B.y - A.y) / L, ny = -(B.x - A.x) / L; double d = radius(V, nx, ny), q = radius(V, -ny, nx); if (q >= 1 && d < beta(min(q, MM))) pen += 20 * (beta(min(q, MM)) - d); if (d >= 1 && q < beta(min(d, MM))) pen += 20 * (beta(min(d, MM)) - q); } }
  double best = 1e9; for (int i = 0; i < n; i++) { P2 A = V[i], B = i + 1 < n ? V[i + 1] : P2{-V[0].x, -V[0].y}; double dx = B.x - A.x, dy = B.y - A.y, a = dx * dx + dy * dy, b = A.x * dx + A.y * dy, c = A.x * A.x + A.y * A.y - r0 * r0, D = b * b - a * c; if (D < 0) continue; for (int s = -1; s <= 1; s += 2) { double t = (-b + s * sqrt(D)) / a; if (t < 0 || t > 1) continue; P2 Q{A.x + t * dx, A.y + t * dy}; double v = halfint(V, Q, i, 1, r0) + halfint(V, Q, i, -1, r0); if (v < best) { best = v; R.e = i; R.t = t; } } }
  if (best > 1e8) { double m = 9; for (auto &v : V) m = min(m, fabs(hypot(v.x, v.y) - r0)); R.a = 5 + m; R.pen = pen; return R; } R.a = best; R.pen = pen; return R; }
int main(int c, char **v) { MU = atof(v[1]); mt19937_64 g(atol(v[2])); double secs = atof(v[3]); uniform_real_distribution<double> U(0, 1); normal_distribution<double> G;
  for (int q = 4; q < c; q++) { double r0 = atof(v[q]); auto t0 = chrono::steady_clock::now(); double B = 1e9; Poly Bp; vector<pair<double, int>> top; long runs = 0;
    while (chrono::duration<double>(chrono::steady_clock::now() - t0).count() < secs) { runs++; int n = 2 + (int)(U(g) * 5); Poly V(n); if (!Bp.empty() && U(g) < .35) { V = Bp; n = V.size(); if (U(g) < .5 && n < 7) { int i = (int)(U(g) * n); P2 A = V[i], C = i + 1 < n ? V[i + 1] : P2{-V[0].x, -V[0].y}; double t = U(g); V.insert(V.begin() + i + 1, P2{A.x + t * (C.x - A.x), A.y + t * (C.y - A.y)}); n++; } double s = .1 * U(g); for (auto &p : V) { p.x += s * G(g); p.y += s * G(g); } }
      else { vector<double> th(n); for (auto &t : th) t = PI * U(g); sort(th.begin(), th.end()); for (int i = 0; i < n; i++) { double r = .6 + .6 * U(g); V[i] = {r * cos(th[i]), r * sin(th[i])}; } }
      Res R = eval(V, r0); double f = R.a + R.pen, st = .1; int fail = 0; for (int it = 0; it < 6000 && st > 1e-7; it++) { Poly W = V; if (U(g) < .5) { int i = (int)(U(g) * n); W[i].x += st * G(g); W[i].y += st * G(g); } else for (auto &p : W) { p.x += st * .6 * G(g); p.y += st * .6 * G(g); } Res S = eval(W, r0); double h = S.a + S.pen; if (h < f) { f = h; V = W; R = S; fail = 0; st *= 1.3; } else if (++fail > 12 + 4 * n) { st *= .6; fail = 0; } }
      if (R.pen < 2e-4 && R.a < B) { B = R.a; Bp = V; } }
    double per = 0; int n = Bp.size(); for (int i = 0; i < n; i++) { P2 A = Bp[i], C = i + 1 < n ? Bp[i + 1] : P2{-Bp[0].x, -Bp[0].y}; per += hypot(A.x - C.x, A.y - C.y); } printf("%.4f %.5f  runs %ld  n %d :", r0, B, runs, n); Res R = eval(Bp, r0); printf(" pen %.1e edge %d t %.3f  radii/angles", R.pen, R.e, R.t); for (auto &p : Bp) printf(" %.4f@%.1f", hypot(p.x, p.y) * PI / per, atan2(p.y, p.x) * 180 / PI); printf("\n"); fflush(stdout); } }
