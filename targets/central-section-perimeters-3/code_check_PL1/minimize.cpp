// Curated by Paata Ivanisvili
// Check 1 of PLANAR_LOWER.md, part 3 (floating point, no part of the proof): direct minimization of a(S) over origin-symmetric convex polygons S with
// perimeter 2 pi, A0 = (0,rho0) on S, 0.56 <= rho_S <= M_*, and beta(|V|) <= rho_S(V^perp) <= b(|V|) for all V in S with |V| >= 1.
// Variables: the vertices of the half in {z >= 0} (A0 is a vertex, possibly flat).  Penalty method, random starts, coordinate search with shrinking steps.
// The perimeter is adjusted exactly by scaling the vertices other than +-A0.   ./minimize rho0 starts seed [nv]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef vector<double> D;
static const double PI = acos(-1.0), MU = 0.56, MS = sqrt(PI*PI/4-1); static double r0;
static double betaF(double nu) { double b = sqrt(max(PI*PI/4-nu*nu, 1.0)), t = PI/2*(1-1/b), x = 0, y = PI/2; for (int i = 0; i < 50; i++) { double m = (x+y)/2; (m-sin(m) > t ? y : x) = m; } return b*cos(x); }
static double BT[2001]; static double betaT(double nu) { double u = (nu-1)/(MS-1)*2000; if (u <= 0) return BT[0]; if (u >= 2000) return BT[2000]; int i = u; return BT[i]+(u-i)*(BT[i+1]-BT[i]); }
struct P2 { double z, s; };
static double edge(P2 a, P2 b) { double c = a.s*b.z-a.z*b.s, d = b.z-a.z; return c*(fabs(d) < 1e-9*(a.z+b.z) ? 2/(a.z+b.z) : log(b.z/a.z)/d); }
static double aval(const vector<P2> &V) { double a = r0*log(V[0].z/(2*r0))+r0*log(V.back().z/(2*r0)); for (size_t i = 0; i+1 < V.size(); i++) a += edge(V[i], V[i+1]); return a; }
static double len(const vector<P2> &V) { double l = hypot(V[0].z, V[0].s-r0)+hypot(V.back().z, V.back().s+r0); for (size_t i = 0; i+1 < V.size(); i++) l += hypot(V[i].z-V[i+1].z, V[i].s-V[i+1].s); return l; }
static bool decode(const D &x, vector<P2> &V) {                                              // x = (angle increments > 0 as logs, radii); scaled to length pi
  int k = x.size()/2; D w(k+1); double tot = 0; for (int i = 0; i <= k; i++) { w[i] = i < k ? exp(x[i]) : 1; tot += w[i]; } double r = 0; V.resize(k); D an(k); for (int i = 0; i < k; i++) { r += w[i]/tot*PI; an[i] = r; }
  auto L = [&](double c) { for (int i = 0; i < k; i++) V[i] = {c*x[k+i]*sin(an[i]), c*x[k+i]*cos(an[i])}; return len(V); };
  double a = 0.2, b = 3; if (L(a) > PI || L(b) < PI) return false; for (int i = 0; i < 60; i++) { double m = (a+b)/2; (L(m) > PI ? b : a) = m; } L((a+b)/2); return true; }
static double rad(const vector<P2> &C, double th) {                                            // radius of the closed symmetric polygon C at the angle th in [0,pi)
  double u = sin(th), v = cos(th); for (size_t i = 0; i+1 < C.size(); i++) { double c1 = v*C[i].z-u*C[i].s, c2 = v*C[i+1].z-u*C[i+1].s; if (c1 <= 1e-15 && c2 >= -1e-15) { double x = C[i].s*C[i+1].z-C[i].z*C[i+1].s; double den = (C[i+1].z-C[i].z)*v-(C[i+1].s-C[i].s)*u; return den > 1e-14 ? x/den : hypot(C[i].z, C[i].s); } } return hypot(C.back().z, C.back().s); }
static double viol(const vector<P2> &V, bool fine) {                                            // sum of the violations
  vector<P2> C; C.push_back({0, r0}); for (auto &p : V) C.push_back(p); C.push_back({0, -r0}); double pen = 0; int n = C.size();
  for (int i = 0; i < n-1; i++) { P2 a = i ? C[i-1] : P2{-C[n-2].z, -C[n-2].s}, b = C[i], c = C[i+1]; double e1z = b.z-a.z, e1s = b.s-a.s, e2z = c.z-b.z, e2s = c.s-b.s; double cr = (e1s*e2z-e1z*e2s)/(hypot(e1z, e1s)*hypot(e2z, e2s)+1e-300); if (cr < 0) pen += -cr; }
  for (int i = 0; i+1 < n; i++) { double ez = C[i+1].z-C[i].z, es = C[i+1].s-C[i].s, l = hypot(ez, es); double h = (C[i].s*C[i+1].z-C[i].z*C[i+1].s)/(l+1e-300); if (h < MU) pen += MU-h; }
  int m = fine ? 40 : 6; for (int i = 0; i+1 < n; i++) for (int j = 0; j < m; j++) { double t = double(j)/m; P2 p = {C[i].z+t*(C[i+1].z-C[i].z), C[i].s+t*(C[i+1].s-C[i].s)}; double nu = hypot(p.z, p.s); if (nu > MS) pen += nu-MS;
    if (nu >= 1) { double th = atan2(p.z, p.s)+PI/2; if (th >= PI) th -= PI; double q = rad(C, th), be = betaT(min(nu, MS)), b = sqrt(max(PI*PI/4-nu*nu, 1.0)); if (q < be) pen += be-q; if (q > b) pen += q-b; } }
  return pen; }
int main(int c, char **v) { r0 = atof(v[1]); int starts = atoi(v[2]); mt19937_64 g(atoi(v[3])); int nv = c > 4 ? atoi(v[4]) : 0; for (int i = 0; i <= 2000; i++) BT[i] = betaF(1+(MS-1)*i/2000);
  uniform_real_distribution<double> U(0, 1); normal_distribution<double> G; double best = 1e9; vector<P2> bv; int ok = 0;
  for (int st = 0; st < starts; st++) { int k = nv ? nv : 1+int(U(g)*8); D x(2*k); for (int i = 0; i < k; i++) { x[i] = 1.2*G(g); x[k+i] = 0.7+0.5*U(g); } vector<P2> V; double cost = 1e9; double W = 3;
    auto f = [&](const D &y) { for (int i = 0; i < k; i++) if (fabs(y[i]) > 14 || y[k+i] < 0.05) return 1e9; vector<P2> T; if (!decode(y, T)) return 1e9; return aval(T)+W*viol(T, false)+W*sqrt(viol(T, false))*0.02; };
    for (int rd = 0; rd < 4; rd++) { W = rd == 0 ? 3 : rd == 1 ? 15 : rd == 2 ? 80 : 400; cost = f(x); double h = rd ? 0.05 : 0.3; int fail = 0; while (h > 1e-7 && fail < 100000) { bool imp = false; for (int t = 0; t < 6*k; t++) { D y = x; if (U(g) < 0.5) { int i = int(U(g)*2*k); y[i] += h*G(g)*(i < k ? 3 : 1); } else for (auto &q : y) q += h*0.5*G(g); double z = f(y); if (z < cost-1e-13) { cost = z; x = y; imp = true; } } if (!imp) h *= 0.7; } }
    vector<P2> T; if (!decode(x, T)) continue; double pv = viol(T, true); if (pv < 2e-4) { ok++; double a = aval(T); if (a < best) { best = a; bv = T; } } }
  printf("%.5f  min a = %.5f  feasible starts %d/%d  vertices:", r0, best, ok, starts); for (auto &p : bv) printf(" (%.4f,%.4f)", p.z, p.s); printf("\n"); }
