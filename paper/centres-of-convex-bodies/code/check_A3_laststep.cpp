// Curated by Paata Ivanisvili
// Independent interval proof of the last step in the proof of Theorem 6(b) (Section 9.5 of the paper); output: check_A3_laststep.txt.
// Different from cert_N121_diam.py: other language, intervals with outward rounding (one or two ulps after every operation), compact
// variable x = V/(1+V) in [0,1] (so V runs up to infinity, no cut at V = 60 or V = 10), a test by the natural interval extension of
// the ORIGINAL inequality in (D,m,t,x) and, if this fails, the mean value theorem with interval gradients of the original function.
//   G(D,m,t,V) = phi(m) + h(V,t) - h(V+m,1-t) - g*(t^2 V - (1-t^2) m) - (pi/3)(D-1) < 0,   g = g(D) = pi/(3*area(D)),
//   h(V,s) = s*atan(V/s),  phi(m) = max_{M>=m}(atan M - g M).
// Regions: (A) 1.2 <= D <= 3, 0 <= m <= sqrt(D^2-1);  (A0) 2 phi(0) < (pi/3)(D-1) there;
//          (B) 1 <= D <= 1.2, 0 <= m <= sqrt(D^2-1) WITHOUT the corner {m <= 1/64, V <= 3/32}, which the text treats by hand;
//              here D enters in its own right (no reduction to S);
//          (B') g(1.2) > 1;   (C) A(t^2 V) + h(V,1-t) - h(V,t) > 0 for 1/2 <= t <= 0.9, 3/64 <= V <= 0.9.
// compile: g++ -O2 -frounding-math check_A3_laststep.cpp -o check_A3 ; run: nice -n 10 ./check_A3
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
const double INF = INFINITY;
static double dn(double x, int k = 1) { while (k--) x = nextafter(x, -INF); return x; }
static double up(double x, int k = 1) { while (k--) x = nextafter(x, INF); return x; }
struct I { double a, b; I(double x = 0) : a(x), b(x) {} I(double x, double y) : a(x), b(y) {} };
I operator+(I x, I y) { return I(dn(x.a + y.a), up(x.b + y.b)); }
I operator-(I x, I y) { return I(dn(x.a - y.b), up(x.b - y.a)); }
I operator-(I x) { return I(-x.b, -x.a); }
static double mul0(double x, double y) { return (x == 0 || y == 0) ? 0 : x * y; }        // 0*inf = 0 (limits of the products used here)
I operator*(I x, I y) {
  double p[4] = {mul0(x.a, y.a), mul0(x.a, y.b), mul0(x.b, y.a), mul0(x.b, y.b)};
  return I(dn(*min_element(p, p + 4)), up(*max_element(p, p + 4)));
}
I sq(I x) { double A = fabs(x.a), B = fabs(x.b), M = max(A, B), m = (x.a <= 0 && x.b >= 0) ? 0 : min(A, B); return I(m == 0 ? 0 : dn(m * m), up(M * M)); }
I divp(I x, I y) {                                  // y >= 0
  double lo, hi;                                    // x >= 0 or general
  if (x.a >= 0) { lo = (x.a == 0) ? 0 : (isinf(y.b) ? 0 : dn(x.a / y.b)); hi = (y.a == 0) ? (x.b == 0 ? 0 : INF) : up(x.b / y.a); return I(lo, hi); }
  if (y.a <= 0) { fprintf(stderr, "division\n"); exit(1); }
  return x * I(dn(1 / y.b), up(1 / y.a));
}
I atanI(I x) { return I(isinf(x.a) ? dn(M_PI_2, 2) : dn(atan(x.a), 2), isinf(x.b) ? up(M_PI_2, 2) : up(atan(x.b), 2)); }
I asinI(I x) { return I(dn(asin(max(-1.0, x.a)), 2), x.b >= 1 ? up(M_PI_2, 2) : up(asin(x.b), 2)); }
I sqrtI(I x) { return I(x.a <= 0 ? 0 : dn(sqrt(x.a)), up(sqrt(max(0.0, x.b)))); }
I cap(I x, I y) { return I(max(x.a, y.a), min(x.b, y.b)); }
const I PI3(dn(M_PI / 3, 3), up(M_PI / 3, 3));
const I ONE(1, 1);

I gam1(double D) {                                  // g at a point D >= 1
  I d(D); I ar = I(0.5) * sqrtI(sq(d) - ONE) + I(0.5) * sq(d) * asinI(divp(ONE, d));
  return divp(PI3, ar);
}
I gam(I D) { return I(gam1(D.b).a, gam1(D.a).b); }   // g decreases: area' = D*asin(1/D) > 0
I dgam(I D, I g) {                                   // g' = -g*area'/area = -g^2*area'/(pi/3)
  I ap = D * asinI(divp(ONE, D)); return -divp(sq(g) * ap, PI3);
}
// h(V,s) as an interval with z = V/s in [0,inf]
I hI(I V, I s) {                                     // h increases in V and in s (perspective of the concave function atan with atan(0) = 0)
  auto pt = [](double v, double s, bool upper) { if (s <= 0) return 0.0; I z = divp(I(v), I(s)); I r = I(s) * atanI(z); return upper ? r.b : r.a; };
  return I(max(0.0, pt(V.a, max(0.0, s.a), false)), pt(V.b, s.b, true));
}
I zI(I V, I s) { I ss(max(0.0, s.a), s.b); return divp(I(max(0.0, V.a), V.b), ss); }
I hV(I V, I s) { I z = zI(V, s); return I(isinf(z.b) ? 0 : dn(1 / up(1 + up(z.b * z.b))), min(1.0, up(1 / dn(1 + dn(z.a * z.a))))); }    // 1/(1+z^2)
I hs(I V, I s) {                                     // atan z - z/(1+z^2), increasing in z, from 0 to pi/2
  I z = zI(V, s);
  auto f = [](double z, bool upper) { if (isinf(z)) return upper ? up(M_PI_2, 2) : dn(M_PI_2, 2); I Z(z); I r = atanI(Z) - divp(Z, ONE + sq(Z)); return upper ? r.b : max(0.0, r.a); };
  return I(f(z.a, false), f(z.b, true));
}
double crit_up(double g) { if (g >= 1) return 0; return up(sqrt(up(up(1 / g) - 1))); }
double crit_dn(double g) { if (g >= 1) return 0; double q = dn(dn(1 / g) - 1); return q <= 0 ? 0 : dn(sqrt(q)); }
double phi_up(double m, double g) {                  // upper bound of max_{M>=m} atan M - g M for the number g
  // concave in M: evaluate at an enclosure of the maximum point
  double c1 = max(m, crit_dn(g)), c2 = max(m, crit_up(g));
  return up(up(atan(c2), 2) - dn(g * c1));
}
I dphi_m(I m, I g) { double lo = min(0.0, dn(dn(1 / up(1 + up(m.b * m.b))) - g.b)); double hi = min(0.0, up(up(1 / dn(1 + dn(m.a * m.a))) - g.a)); return I(lo, hi); }
I Mstar(I m, I g) { return I(max(m.a, crit_dn(g.b)), max(m.b, crit_up(g.a))); }

struct Box { I c[4]; };                               // D, m, t, x
I Vof(I x) { return I(x.a <= 0 ? 0 : dn(x.a / up(1 - x.a)), x.b >= 1 ? INF : up(x.b / dn(1 - x.b))); }

double natural(const Box &B) {
  I D = B.c[0], m = B.c[1], t = B.c[2], V = Vof(B.c[3]), s = I(max(0.0, dn(1 - t.b)), up(1 - t.a));
  I g = gam(D);
  double ph = phi_up(m.a, g.a);
  // -g(t^2 V - (1-t^2) m) = -g t^2 (V + m) + g m.  Two groupings; the second one uses phi(m) + g m = max(atan m, max_{M>=m} atan M - g(M-m))
  I W = V + m, h1 = hI(V, t), h2 = hI(W, s);
  double T = -(PI3 * (I(D.a) - ONE)).a;
  double r1 = up(up(up(ph + up(h1.b - h2.a)) + up(-dn(dn(g.a * dn(t.a * t.a)) * W.a) + up(g.b * m.b))) + T);
  double c = crit_up(g.a);
  double r2 = INF;
  if (m.a >= c) r2 = up(up(up(atan(m.b), 2) + up(h1.b - h2.a)) + up(-dn(dn(g.a * dn(t.a * t.a)) * W.a) + T));   // phi(m) = atan m - g m on the box
  return min(r1, r2);
}
double meanvalue(const Box &B, double *w) {
  I D = B.c[0], m = B.c[1], t = B.c[2], x = B.c[3];
  if (x.b > 0.97) { for (int i = 0; i < 4; i++) w[i] = B.c[i].b - B.c[i].a; return INF; }
  I V = Vof(x), s = I(max(0.0, dn(1 - t.b)), up(1 - t.a)), W = V + m, g = gam(D), t2 = sq(t);
  I X = t2 * V - (ONE - t2) * m;
  I GD = -(dgam(D, g) * (Mstar(m, g) + X)) - PI3;     // d/dD of -g*M* - g*X with the envelope theorem
  GD = dgam(D, g) * (-(Mstar(m, g) + X)) - PI3;
  I Gm = dphi_m(m, g) - hV(W, s) + g * (ONE - t2);
  I Gt = hs(V, t) + hs(W, s) - g * (I(2) * t * W);
  I GV = hV(V, t) - hV(W, s) - g * t2;
  I dVdx = divp(ONE, sq(ONE - x));
  I Gx = GV * dVdx;
  I gr[4] = {GD, Gm, Gt, Gx};
  Box M; double add = 0;
  for (int i = 0; i < 4; i++) {
    double c = 0.5 * (B.c[i].a + B.c[i].b); M.c[i] = I(c);
    double r = up(max(B.c[i].b - c, c - B.c[i].a)); double q = up(r * max(fabs(gr[i].a), fabs(gr[i].b)));
    w[i] = isfinite(q) ? q : 1e9 * r; add = up(add + q);
  }
  return up(natural(M) + add);
}
long run(const char *name, vector<Box> st, bool corner) {
  long n = 0, bad = 0;
  while (!st.empty()) {
    Box B = st.back(); st.pop_back(); n++;
    if (n > 60000000) { printf("%s: too many boxes\n", name); return -1; }
    I D = B.c[0], m = B.c[1];
    if (dn(m.a * m.a) > up(up(D.b * D.b) - 1)) continue;                            // m > sqrt(D^2-1) on the whole box
    if (corner && m.b <= 1.0 / 64 && Vof(B.c[3]).b <= 3.0 / 32) continue;               // the corner is done by hand
    // enforce D >= sqrt(1+m^2)
    double Dl = max(D.a, dn(sqrt(dn(1 + dn(m.a * m.a))))); if (Dl > D.b) continue; B.c[0].a = min(Dl, D.b);
    if (natural(B) < 0) continue;
    double w[4]; if (meanvalue(B, w) < 0) continue;
    int k = 0; for (int i = 1; i < 4; i++) if (w[i] > w[k]) k = i;
    double wd = B.c[k].b - B.c[k].a;
    if (wd < 1e-9) { bad++; printf("%s: FAILED near D=%.9g m=%.9g t=%.9g x=%.9g\n", name, B.c[0].a, B.c[1].a, B.c[2].a, B.c[3].a); if (bad > 5) return -1; continue; }
    double c = 0.5 * (B.c[k].a + B.c[k].b); Box P = B, Q = B; P.c[k].b = c; Q.c[k].a = c; st.push_back(P); st.push_back(Q);
  }
  printf("%s: %s, %ld boxes\n", name, bad ? "FAILED" : "proved", n); fflush(stdout); return n;
}
double G(double D, double m, double t, double V) {
  double ar = sqrt(D * D - 1) / 2 + D * D / 2 * asin(1 / D), g = M_PI / (3 * ar), c = g < 1 ? sqrt(1 / g - 1) : 0, M = max(m, c), s = 1 - t;
  double h1 = t > 0 ? t * atan(V / t) : 0, h2 = s > 0 ? s * atan((V + m) / s) : 0;
  return atan(M) - g * M + h1 - h2 - g * (t * t * V - (1 - t * t) * m) - M_PI / 3 * (D - 1);
}
void selftest() {                                    // the two upper bounds against the function at random points of random boxes
  srand(5); auto R = []() { return rand() / (double)RAND_MAX; }; long viol = 0, tests = 0; double tight = 0;
  for (int k = 0; k < 400000; k++) {
    double w = pow(10, -4 * R()); Box B; double lo[4] = {1, 0, 0, 0}, hi[4] = {3, 2.8, 1, 0.95};
    for (int i = 0; i < 4; i++) { double a = lo[i] + (hi[i] - lo[i]) * R(); B.c[i] = I(a, min(hi[i], a + w * (hi[i] - lo[i]) * R())); }
    double u1 = natural(B), wv[4], u2 = meanvalue(B, wv), best = -1e9;
    for (int j = 0; j < 6; j++) { double p[4]; for (int i = 0; i < 4; i++) p[i] = B.c[i].a + (B.c[i].b - B.c[i].a) * (j < 2 ? j : R());
      double v = G(p[0], p[1], p[2], p[3] / (1 - p[3])); best = max(best, v); tests++; if (v > u1 + 1e-12 || v > u2 + 1e-12) viol++; }
    if (w < 1e-3) tight = max(tight, min(u1, u2) - best);
  }
  printf("self-test: %ld point tests, %ld violations; largest excess of the bound on small boxes %.3g\n", tests, viol, tight);
}
int main() {
  selftest();
  double D0 = up(1.2), D00 = dn(1.2);
  // (B')
  printf("g(1.2) >= %.12f  %s\n", gam1(D0).a, gam1(D0).a > 1 ? "> 1 proved" : "FAILED");
  printf("g(3)   in [%.10f, %.10f]\n", gam1(3).a, gam1(3).b);
  // (A0)
  { vector<I> st{I(D00, 3)}; long n = 0; bool ok = true; while (!st.empty()) { I D = st.back(); st.pop_back(); n++; double v = up(2 * phi_up(0, gam(D).a) - (PI3 * (I(D.a) - ONE)).a);
      if (v < 0) continue; if (D.b - D.a < 1e-9) { ok = false; break; } double c = (D.a + D.b) / 2; st.push_back(I(D.a, c)); st.push_back(I(c, D.b)); }
    printf("(A0) 2 phi(0) < (pi/3)(D-1) on [1.2,3]: %s, %ld boxes\n", ok ? "proved" : "FAILED", n); }
  // (C)
  { struct T2 { I t, V; }; vector<T2> st{{I(0.5, up(0.9)), I(3.0 / 64, up(0.9))}}; long n = 0; bool ok = true;
    while (!st.empty()) { T2 q = st.back(); st.pop_back(); n++; I t = q.t, V = q.V, s(dn(1 - t.b), up(1 - t.a));
      I d = atanI(sq(t) * V) + hI(V, s) - hI(V, t); if (d.a > 0) continue;
      // mean value form with the gradient
      I z = sq(t) * V, dA = divp(ONE, ONE + sq(z)); I gt = dA * (I(2) * t * V) - hs(V, s) - hs(V, t), gV = dA * sq(t) + hV(V, s) - hV(V, t);
      double tc = (t.a + t.b) / 2, vc = (V.a + V.b) / 2; I Tc(tc), Vc(vc), sc(dn(1 - tc), up(1 - tc));
      I d0 = atanI(sq(Tc) * Vc) + hI(Vc, sc) - hI(Vc, Tc); double r = up((t.b - t.a) / 2) * up(max(fabs(gt.a), fabs(gt.b))) + up((V.b - V.a) / 2) * up(max(fabs(gV.a), fabs(gV.b)));
      if (d0.a - r * (1 + 1e-12) > 0) continue;
      if (t.b - t.a < 1e-9) { ok = false; break; }
      if (t.b - t.a > V.b - V.a) { double c = tc; st.push_back({I(t.a, c), V}); st.push_back({I(c, t.b), V}); } else { double c = vc; st.push_back({t, I(V.a, c)}); st.push_back({t, I(c, V.b)}); } }
    printf("(C): %s, %ld boxes\n", ok ? "proved" : "FAILED", n); }
  Box A; A.c[0] = I(D00, 3); A.c[1] = I(0, 2.83); A.c[2] = I(0, 1); A.c[3] = I(0, 1); run("(A)", {A}, false);
  Box B; B.c[0] = I(1, D0); B.c[1] = I(0, 0.6640625); B.c[2] = I(0, 1); B.c[3] = I(0, 1); run("(B)", {B}, true);
}
