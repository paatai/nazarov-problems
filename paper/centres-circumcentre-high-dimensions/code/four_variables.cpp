// Curated by Paata Ivanisvili
// Verification of the two inequalities in Lemma 2.3 and Lemma 2.4 (Sections 2.3 and 2.4) (Theorem 1), for d = 8, n = 7, by branch and bound in the variables (c,t,y,h).
//   theta = t y,  m = h t sqrt(1-y^2),  kappa in {0,.2,.4,.6,.8,1}
//   J_kappa = 1/2 int_0^{pi/2} max(t cos, kappa theta cos + sqrt(R2 sin^2 - V cos^2)_+),  R2 = 1-theta+kappa theta(y-t)-kappa^2 m^2,  V = theta-kappa theta(y-t)-kappa^2 theta^2
//   A       = 1/2 int max(c cos, sqrt(sin^2-theta)_+)
//   D       = 1/2 int max(c cos, sqrt((m^2/theta) sin^2-theta cos^2)_+, ((c+y) cos + (m/t-sqrt(1-t^2)/n) sin)/2)
// Region 1: 0<=t<=.9,       claim max J + max(A,D) > rho^+(c,t)
// Region 2: .9<=t<=.9875,   claim max J + max(A,D) > c + (c-t)_+/6 + (1-t)/3
// All operations are rounded outwards (class I: one unit in the last place after every operation; cos and sin by Taylor polynomials with remainder).
// Usage: g++ -O2 -o four_variables four_variables.cpp ; ./four_variables
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
struct I { double a, b; };
static inline double dn(double x) { return std::nextafter(x, -INFINITY); }
static inline double up(double x) { return std::nextafter(x, INFINITY); }
static inline I mk(double x) { return {x, x}; }
static inline I q(double p, double r) { return {dn(p / r), up(p / r)}; }          // p, r integers
static inline I operator+(I x, I y) { return {dn(x.a + y.a), up(x.b + y.b)}; }
static inline I operator-(I x, I y) { return {dn(x.a - y.b), up(x.b - y.a)}; }
static inline I operator*(I x, I y) { double p = x.a * y.a, r = x.a * y.b, s = x.b * y.a, t = x.b * y.b; return {dn(std::min(std::min(p, r), std::min(s, t))), up(std::max(std::max(p, r), std::max(s, t)))}; }
static inline I inv(I x) { if (x.a <= 0) { printf("division\n"); exit(3); } return {dn(1 / x.b), up(1 / x.a)}; }
static inline I operator/(I x, I y) { return x * inv(y); }
static inline I sq(I x) { double l = x.a > 0 ? x.a : (x.b < 0 ? -x.b : 0), u = std::max(-x.a, x.b); return {l == 0 ? 0 : dn(l * l), up(u * u)}; }
static inline I rt(I x) { return {x.a <= 0 ? 0 : dn(std::sqrt(x.a)), up(std::sqrt(std::max(0., x.b)))}; }      // sqrt of the positive part
static const int N = 600;                                                        // cells of [0,pi/2]
static const I PI = {3.14159265358979311, 3.14159265358979356};
static double Clo[N + 1], Chi[N + 1], Slo[N + 1];                                 // bounds for cos and sin at i*pi/(2N)
static I tay(I x, bool sine) { I x2 = sq(x), t = sine ? x : mk(1), s = t; for (int k = 1; k <= 14; k++) { double u = sine ? (2 * k) * (2 * k + 1) : (2 * k - 1) * (2 * k); t = t * x2 / mk(u); s = (k % 2) ? s - t : s + t; } double r = up(t.b); return {dn(s.a - r), up(s.b + r)}; }
struct B { double c0, c1, t0, t1, y0, y1, h0, h1; };
static I iv(double a, double b) { return {a, b}; }
static double J(const B& b, int k) {                                              // lower bound of J_kappa, kappa = k/5
  I ka = q(k, 5), t = iv(b.t0, b.t1), y = iv(b.y0, b.y1), th = t * y, m2 = sq(iv(b.h0, b.h1)) * sq(t) * (mk(1) - sq(y)), L = ka * th * (y - t);
  double R2 = std::max(0., (mk(1) - th + L - sq(ka) * m2).a), V = std::max(0., (th - L - sq(ka) * sq(th)).b), kt = std::max(0., (ka * th).a), S = 0;
  for (int i = 0; i < N; i++) { double z = dn(dn(R2 * dn(Slo[i] * Slo[i])) - up(V * up(Chi[i] * Chi[i]))); double w = dn(kt * Clo[i + 1]); if (z > 0) w = dn(w + dn(std::sqrt(z))); S = dn(S + std::max(dn(b.t0 * Clo[i + 1]), w)); }
  return dn(dn(S * PI.a) / (4. * N)); }
static double AD(const B& b) {                                                    // lower bound of max(A,D); on boxes with t0 = 0 only A is used
  I t = iv(b.t0, b.t1), y = iv(b.y0, b.y1), th = t * y; double SA = 0, SD = 0, thb = th.b;
  double r = b.y1 > 0 ? (sq(mk(b.h0)) * mk(b.t0) * (mk(1) - sq(mk(b.y1))) / mk(b.y1)).a : 0; r = std::max(0., r);
  double mt = (mk(b.h0) * rt(mk(1) - sq(mk(b.y1))) - rt(mk(1) - sq(mk(b.t0))) / mk(7)).a, cy = dn(b.c0 + b.y0);
  for (int i = 0; i < N; i++) { double s2 = dn(Slo[i] * Slo[i]), C = dn(b.c0 * Clo[i + 1]), z = dn(s2 - thb); SA = dn(SA + std::max(C, z > 0 ? dn(std::sqrt(z)) : 0.));
    double w = dn(dn(r * s2) - up(thb * up(Chi[i] * Chi[i]))), u = dn(dn(cy * Clo[i + 1]) + dn(mt * (mt >= 0 ? Slo[i] : 1.))); SD = dn(SD + std::max(std::max(C, dn(u / 2)), w > 0 ? dn(std::sqrt(w)) : 0.)); }
  if (!(b.t0 > 0)) SD = 0; return dn(dn(std::max(SA, SD) * PI.a) / (4. * N)); }
static I G8, TH;                                                                  // gamma_8 = 32/(35 pi), theta_8 = gamma_8/6
static double target(const B& b, int reg) {                                       // upper bound of the right side
  I c = iv(b.c0, b.c1), t = iv(b.t0, b.t1);
  if (reg == 2) return (mk(b.c1) + mk(std::max(0., up(b.c1 - b.t0))) / mk(6) + (mk(1) - mk(b.t0)) / mk(3)).b;
  double ze = ((mk(7) * mk(b.c1) - mk(b.t0)) / mk(6)).b, X = ((mk(7) * mk(b.c0) - mk(b.t0)) * mk(b.t0) / mk(8)).a, best = 0; const int K = 400;   // (7c-t)t increases in c and in t, because 7c > 2t
  for (int i = 0; i < K; i++) { I mu = {i ? dn(.4 * i / K) : 0, up(.4 * (i + 1) / K)}; I Z = mk(1) - sq(mu) - q(2, 9) * (mk(1) - q(9, 8) * mu + mk(X)); double Nn = (q(4, 3) * rt(Z)).b; best = std::max(best, std::min(up(ze + up(up(mu.b) / 6)), Nn)); }
  return std::min(best, (mk(ze) / (mk(1) - TH)).b); }
static I c0(I t) { return (mk(6) * (mk(1) - TH) + t) / mk(7); }
int main() {
  for (int i = 0; i <= N; i++) { I x = PI * mk(i) / mk(2. * N); I c = tay(x, false), s = tay(x, true); Clo[i] = std::max(0., c.a); Chi[i] = std::min(1., c.b); Slo[i] = std::max(0., s.a); }
  G8 = mk(32) / (mk(35) * PI); TH = G8 / mk(6); printf("gamma_8 in [%.12f,%.12f], theta in [%.12f,%.12f]\n", G8.a, G8.b, TH.a, TH.b);
  for (int reg = 1; reg <= 2; reg++) {
    double t0 = reg == 1 ? 0 : .9, t1 = reg == 1 ? up(.9) : .9875; std::vector<B> st; const int nt = 40;
    for (int i = 0; i < nt; i++) { double a = i ? t0 + (t1 - t0) * i / nt : dn(t0), b = i + 1 < nt ? t0 + (t1 - t0) * (i + 1) / nt : t1; if (a < 0) a = 0;
      double cl = c0(mk(a)).a; for (int j = 0; j < 8; j++) for (int p = 0; p < 8; p++) for (int r = 0; r < 8; r++) st.push_back({j ? cl + (1 - cl) * j / 8 : cl, j < 7 ? cl + (1 - cl) * (j + 1) / 8 : 1, a, b, p / 8., (p + 1) / 8., r / 8., (r + 1) / 8.}); }
    long n = 0, ok = 0, out = 0; double worst = 9;
    while (!st.empty()) { B b = st.back(); st.pop_back(); n++; if (b.c1 < c0(mk(b.t0)).a) { out++; continue; }
      double T = target(b, reg), ad = AD(b), best = -1; for (int k = 0; k <= 5 && !(best > 0); k++) best = std::max(best, dn(dn(J(b, k) + ad) - T));
      if (best > 0) { ok++; worst = std::min(worst, best); continue; }
      double wc = .8 * (b.c1 - b.c0), wt = b.t1 - b.t0, wy = .5 * (b.y1 - b.y0), wh = .5 * (b.h1 - b.h0); if (std::max(std::max(wc, wt), std::max(wy, wh)) < 1e-5) { printf("OPEN c %.6f t %.6f y %.6f h %.6f\n", b.c0, b.t0, b.y0, b.h0); return 1; }
      B x = b, z = b; if (wc >= wt && wc >= wy && wc >= wh) x.c1 = z.c0 = (b.c0 + b.c1) / 2; else if (wt >= wy && wt >= wh) x.t1 = z.t0 = (b.t0 + b.t1) / 2; else if (wy >= wh) x.y1 = z.y0 = (b.y0 + b.y1) / 2; else x.h1 = z.h0 = (b.h0 + b.h1) / 2; st.push_back(x); st.push_back(z); }
    printf("region %d: %ld boxes examined, %ld verified, %ld outside of the domain, none open, smallest proved excess %.2e\n", reg, n, ok, out, worst); fflush(stdout); }
  return 0; }
