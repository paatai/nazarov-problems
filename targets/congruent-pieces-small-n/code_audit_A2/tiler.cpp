// Curated by Paata Ivanisvili
// Direct search for dissections of an equilateral triangle (side 1) into n congruent convex quadrilaterals with prescribed angles.
// No number theory of the audited file is used.  The closed quadrilaterals with given angles form a one-parameter family.  One side of the
// triangle is a sum of x_j sides j, x_1+...+x_4 <= n, and L^2 = n*(area of a piece) is then a quadratic equation for the parameter.  So for
// every n there are finitely many possible shapes.  For every shape: exhaustive search, always filling the smallest free sector (oldest
// vertex first); all placements of a corner with one side along the border of the sector; pieces are tested for overlap (separating axes)
// and for being inside the triangle.  Directions are exact integers (degrees), lengths in floating point: a control, not a proof.
// usage: ./tiler n [all [k]]     all: print every order of angles;  k: skip the first k orders (k = 1 skips the trapezoid 60,60,120,120, whose search is long)
#include <bits/stdc++.h>
using namespace std;
static const double EPS = 1e-7, PI = acos(-1.0);
static double CO[360], SI[360];
static int norm_(int a) { a %= 360; return a < 0 ? a + 360 : a; }
typedef array<double, 4> V4;
struct Pc { double x[4], y[4]; int dir[4], ang[4]; };
static int K = 4;
static const double H = sqrt(3.0) / 2;

struct Tiler {
  int n; V4 s; array<int, 4> a; bool fill[361]; vector<Pc> p; vector<array<double, 2>> pts; long long nodes = 0, limit = 50000000; bool over = false;
  void init(int n_, V4 s_, array<int, 4> a_) {
    n = n_; s = s_; a = a_; fill[0] = true;
    for (int t = 1; t <= 360; t++) { fill[t] = false; for (int j = 0; j < K; j++) if (t >= a[j] && fill[t - a[j]]) fill[t] = true; }
    p.clear(); pts = {{0, 0}, {1, 0}, {0.5, H}}; nodes = 0; over = false;
  }
  bool okSector(int g) { return fill[g] || (g >= 180 && fill[g - 180]); }
  static bool inside(const Pc& q) { for (int i = 0; i < K; i++) { double x = q.x[i], y = q.y[i]; if (y < -EPS || 2 * H * x - y < -EPS || 2 * H * (1 - x) - y < -EPS) return false; } return true; }
  static bool sepBy(const Pc& A, const Pc& B) { // a side of A separates A from B
    for (int i = 0; i < K; i++) { double nx = -SI[A.dir[i]], ny = CO[A.dir[i]]; bool ok = true; for (int j = 0; j < K && ok; j++) if ((B.x[j] - A.x[i]) * nx + (B.y[j] - A.y[i]) * ny > EPS) ok = false; if (ok) return true; }
    return false;
  }
  // free sectors at a point; returns false if some sector cannot be filled; (gs, gd) = smallest free sector and its first direction
  bool sectors(double X, double Y, int& gs, int& gd) {
    static thread_local vector<pair<int, int>> c; c.clear(); // covered: start, length
    bool b0 = fabs(Y) < EPS, b1 = fabs(2 * H * (1 - X) - Y) < 2 * EPS, b2 = fabs(2 * H * X - Y) < 2 * EPS;
    if (b0 && b1) c.push_back({180, 300}); else if (b1 && b2) c.push_back({300, 300}); else if (b0 && b2) c.push_back({60, 300});
    else if (b0) c.push_back({180, 180}); else if (b1) c.push_back({300, 180}); else if (b2) c.push_back({60, 180});
    for (auto& q : p) { bool done = false; for (int i = 0; i < K; i++) if (fabs(q.x[i] - X) < EPS && fabs(q.y[i] - Y) < EPS) { c.push_back({q.dir[i], q.ang[i]}); done = true; break; }
      if (!done) for (int i = 0; i < K; i++) { double dx = X - q.x[i], dy = Y - q.y[i], t = dx * CO[q.dir[i]] + dy * SI[q.dir[i]], h = -dx * SI[q.dir[i]] + dy * CO[q.dir[i]]; int j = (i + 1) % K; double len = hypot(q.x[j] - q.x[i], q.y[j] - q.y[i]); if (fabs(h) < EPS && t > EPS && t < len - EPS) { c.push_back({q.dir[i], 180}); break; } } }
    gs = 1000; sort(c.begin(), c.end()); int m = c.size(); int tot = 0; for (auto& e : c) tot += e.second; if (tot > 360) return false;
    for (int i = 0; i < m; i++) { int en = c[i].first + c[i].second, nx = i + 1 < m ? c[i + 1].first : c[0].first + 360; int g = nx - en; if (g < 0) return false; if (g == 0) continue; if (!okSector(g)) return false; if (g < gs) { gs = g; gd = norm_(en); } }
    if (m == 0) return false;
    return true;
  }
  bool rec() {
    if ((int)p.size() == n) return true;
    if (++nodes > limit) { over = true; return false; }
    int bs = 1000, bd = 0; double bx = 0, by = 0;
    for (auto& q : pts) { int g, d; if (!sectors(q[0], q[1], g, d)) return false; if (g < bs) { bs = g; bd = d; bx = q[0]; by = q[1]; } }
    if (bs >= 180) { return false; } // cannot happen for a partial filling
    for (int j = 0; j < K; j++) if (a[j] <= bs && fill[bs - a[j]]) for (int o = 0; o < 2; o++) {
        Pc q; int d = bd; double x = bx, y = by; // boundary of the piece counterclockwise from the corner j, first side in direction bd
        for (int m = 0; m < K; m++) { int cor = o == 0 ? (j + m) % K : ((j - m) % K + K) % K, sd = o == 0 ? cor : (cor + K - 1) % K; if (m) d = norm_(d + 180 - a[cor]); q.x[m] = x; q.y[m] = y; q.dir[m] = d; q.ang[m] = a[cor]; x += s[sd] * CO[d]; y += s[sd] * SI[d]; }
        if (!inside(q)) continue;
        bool ok = true; for (auto& r : p) if (!sepBy(r, q) && !sepBy(q, r)) { ok = false; break; }
        if (!ok) continue;
        size_t old = pts.size(); p.push_back(q); for (int m = 0; m < K; m++) { bool nw = true; for (auto& r : pts) if (fabs(r[0] - q.x[m]) < EPS && fabs(r[1] - q.y[m]) < EPS) { nw = false; break; } if (nw) pts.push_back({q.x[m], q.y[m]}); }
        if (rec()) return true;
        p.pop_back(); pts.resize(old);
        if (over) return false;
      }
    return false;
  }
};
static vector<double> dirsOf(const array<int, 4>& a) { vector<double> d(K); int t = 0; for (int i = 0; i < K; i++) { if (i) t += 180 - a[i]; d[i] = t; } return d; }
static double area(const array<int, 4>& a, const V4& s) { auto d = dirsOf(a); double x[4], y[4], X = 0, Y = 0, S = 0; for (int i = 0; i < K; i++) { x[i] = X; y[i] = Y; X += s[i] * cos(d[i] * PI / 180); Y += s[i] * sin(d[i] * PI / 180); } for (int i = 0; i < K; i++) { int j = (i + 1) % K; S += x[i] * y[j] - x[j] * y[i]; } return S / 2 / (sqrt(3.0) / 4); }
// can the sides, x_j of the kind j, be put on a side of the triangle?  (only the angles at the vertices on this side are tested)
static bool sequence(const array<int, 4>& a, const bool* fill, array<int, 4> x) {
  set<pair<array<int, 4>, int>> dead; function<bool(array<int, 4>, int)> go = [&](array<int, 4> y, int last) { // last = angle at the end reached (240 = corner)
    if (y[0] + y[1] + y[2] + y[3] == 0) return fill[60 - min(60, last)] && last <= 60;
    if (dead.count({y, last})) return false;
    for (int j = 0; j < 4; j++) if (y[j]) for (int o = 0; o < 2; o++) { int st = a[(j + o) % 4], en = a[(j + 1 - o) % 4]; int room = last < 0 ? 60 - st : 180 - last - st; if (room < 0 || !fill[room]) continue; auto z = y; z[j]--; if (go(z, en)) return true; }
    dead.insert({y, last}); return false; };
  return go(x, -1);
}
int main(int argc, char** argv) {
  for (int i = 0; i < 360; i++) { CO[i] = cos(i * PI / 180); SI[i] = sin(i * PI / 180); }
  int n = atoi(argv[1]); bool verbose = argc > 2; int skip = argc > 3 ? atoi(argv[3]) : 0;
  vector<array<int, 4>> ord = {{60, 60, 120, 120}, {60, 120, 60, 120}, {60, 90, 120, 90}, {60, 30, 120, 150}, {60, 80, 120, 100}, {60, 90, 90, 120}, {60, 30, 150, 120}, {60, 150, 30, 120}, {30, 90, 120, 120}, {30, 120, 90, 120}, {60, 60, 90, 150}, {60, 90, 60, 150}};
  for (auto t : vector<array<int, 4>>{{20, 80, 120, 140}, {40, 60, 100, 160}, {15, 90, 120, 135}, {30, 45, 120, 165}, {45, 60, 105, 150}, {60, 75, 90, 135}, {60, 72, 96, 132}}) { ord.push_back({t[0], t[1], t[2], t[3]}); ord.push_back({t[0], t[1], t[3], t[2]}); ord.push_back({t[0], t[2], t[1], t[3]}); }
  for (int th : {10, 20, 36, 40, 45, 50, 70, 75, 84}) { ord.push_back({60, th, 120, 180 - th}); ord.push_back({60, th, 180 - th, 120}); ord.push_back({60, 180 - th, th, 120}); }
  ord.erase(ord.begin(), ord.begin() + skip); long long total = 0; int found = 0; printf("n = %d\n", n);
  for (auto& a : ord) {
    auto d = dirsOf(a); // plane of closed quadrilaterals: null space of two rows; extreme rays of the positive cone
    double M[2][4]; for (int i = 0; i < 4; i++) { M[0][i] = cos(d[i] * PI / 180); M[1][i] = sin(d[i] * PI / 180); }
    vector<V4> rays; for (int z = 0; z < 4; z++) { int u[3], c = 0; for (int i = 0; i < 4; i++) if (i != z) u[c++] = i; V4 v; v[z] = 0; v[u[0]] = M[0][u[1]] * M[1][u[2]] - M[0][u[2]] * M[1][u[1]]; v[u[1]] = M[0][u[2]] * M[1][u[0]] - M[0][u[0]] * M[1][u[2]]; v[u[2]] = M[0][u[0]] * M[1][u[1]] - M[0][u[1]] * M[1][u[0]];
      double mx = 0, sm = 0; for (double q : v) { mx = max(mx, fabs(q)); sm += q; } if (mx < 1e-9 || fabs(sm) < 1e-9) continue; for (double& q : v) q /= sm; bool ok = true; for (double q : v) if (q < -1e-9) ok = false; if (!ok) continue; bool nw = true; for (auto& r : rays) { double e = 0; for (int i = 0; i < 4; i++) e = max(e, fabs(r[i] - v[i])); if (e < 1e-9) nw = false; } if (nw) rays.push_back(v); }
    if (rays.size() != 2) { printf("%d %d %d %d: %zu extreme rays\n", a[0], a[1], a[2], a[3], rays.size()); return 1; }
    auto at = [&](double t) { V4 s; for (int i = 0; i < 4; i++) s[i] = (1 - t) * rays[0][i] + t * rays[1][i]; return s; };
    double A0 = area(a, at(0)), A1 = area(a, at(1)), Ah = area(a, at(0.5)); double q2 = 2 * (A0 + A1 - 2 * Ah), q1 = A1 - A0 - q2; // A(t) = A0 + q1 t + q2 t^2
    bool fill[361]; fill[0] = true; for (int t = 1; t <= 360; t++) { fill[t] = false; for (int j = 0; j < 4; j++) if (t >= a[j] && fill[t - a[j]]) fill[t] = true; }
    vector<double> ts; int comps = 0;
    for (int x0 = 0; x0 <= n; x0++) for (int x1 = 0; x0 + x1 <= n; x1++) for (int x2 = 0; x0 + x1 + x2 <= n; x2++) for (int x3 = 0; x0 + x1 + x2 + x3 <= n; x3++) { if (x0 + x1 + x2 + x3 == 0) continue; array<int, 4> x = {x0, x1, x2, x3};
            double l0 = 0, l1 = 0; for (int i = 0; i < 4; i++) { l0 += x[i] * rays[0][i]; l1 += x[i] * rays[1][i]; } l1 -= l0; double c0 = l0 * l0 - n * A0, c1 = 2 * l0 * l1 - n * q1, c2 = l1 * l1 - n * q2; vector<double> rt; if (fabs(c2) < 1e-12) { if (fabs(c1) > 1e-12) rt.push_back(-c0 / c1); } else { double D = c1 * c1 - 4 * c0 * c2; if (D > -1e-12) { D = sqrt(max(D, 0.0)); rt.push_back((-c1 + D) / 2 / c2); rt.push_back((-c1 - D) / 2 / c2); } }
            bool any = false; for (double t : rt) if (t > 1e-9 && t < 1 - 1e-9) any = true; if (!any) continue; if (!sequence(a, fill, x)) continue; comps++; for (double t : rt) if (t > 1e-9 && t < 1 - 1e-9) ts.push_back(t); }
    sort(ts.begin(), ts.end()); vector<double> u; for (double t : ts) if (u.empty() || t - u.back() > 1e-9) u.push_back(t);
    long long nd = 0; int f = 0, ov = 0; string ex;
    for (double t : u) { V4 s = at(t); double A = area(a, s), L = sqrt(n * A); for (double& q : s) q /= L; Tiler T; T.init(n, s, a); bool r = T.rec(); nd += T.nodes; ov += T.over; if (r) { f++; char b[200]; snprintf(b, 200, " (%.5f,%.5f,%.5f,%.5f)", s[0], s[1], s[2], s[3]); if (f <= 4) ex += b; } }
    total += u.size(); found += f;
    if (verbose || f || ov) { printf("%3d %3d %3d %3d: compositions %5d shapes %5zu nodes %10lld dissections for %d shapes%s%s\n", a[0], a[1], a[2], a[3], comps, u.size(), nd, f, ex.c_str(), ov ? "  LIMIT REACHED" : ""); fflush(stdout); }
  }
  printf("n = %d: %zu orders of angles, %lld shapes, %d shapes with a dissection\n", n, ord.size(), total, found);
}
