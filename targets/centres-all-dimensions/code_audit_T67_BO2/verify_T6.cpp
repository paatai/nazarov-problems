// Curated by Paata Ivanisvili
// Verifier for the certificates of T67, Theorem 6 (d = 10, 11).  Input: a text file of integers.  Inequality (6.5) is checked in exact
// integer arithmetic (128 bit), the lower bound of J_phi in interval arithmetic (every operation is widened by one unit in the last place),
// the covering of the (t,zeta)-region in exact integer arithmetic.
//   t = T/10^5, zeta = Z/10^7, nodes = integer/1024, values of phi and C = integer/2^30, phi linear between the nodes, phi(m) = m phi(20)/20 for m >= 20,
//   phi(-m) = m phi(-20)/20 for m >= 20.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <map>
#include <set>
typedef __int128 LL; typedef long long ll;
static int NA, NB; static std::vector<ll> an, bn;             // nodes*1024, an[0]=bn[0]=0, last ones 20480
static const int SA = 8, SB = 4;                              // subdivision of the cells that meet the line alpha = c+beta/n
struct I { double a, b; };
static inline double dn(double x) { return std::nextafter(x, -INFINITY); }
static inline double up(double x) { return std::nextafter(x, INFINITY); }
static inline I mk(double x) { return {x, x}; }
static inline I operator+(I x, I y) { return {dn(x.a + y.a), up(x.b + y.b)}; }
static inline I operator-(I x, I y) { return {dn(x.a - y.b), up(x.b - y.a)}; }
static inline I operator*(I x, I y) { double p = x.a * y.a, q = x.a * y.b, r = x.b * y.a, s = x.b * y.b; return {dn(std::min(std::min(p, q), std::min(r, s))), up(std::max(std::max(p, q), std::max(r, s)))}; }
static inline I inv(I x) { if (x.a <= 0) { fprintf(stderr, "inv\n"); exit(3); } return {dn(1 / x.b), up(1 / x.a)}; }
static inline I operator/(I x, I y) { return x * inv(y); }
static inline I sq(I x) { return {x.a <= 0 ? 0 : dn(std::sqrt(x.a)), up(std::sqrt(std::max(0., x.b)))}; }

// ---- exact check of (6.5): F[i] = 2^30 phi(alpha_i), E[j] = 2^30 phi(-beta_j), E[0]=F[0]
static bool corner_ok(int d, ll Z, LL A, LL B, LL PA, LL PB, LL ha, LL hb, int br) {
  // A,B,ha,hb in units 2^-13; PA=phi(A), PB=phi(-B) in units 2^-33.   br=1:  4nG1-(n ha^2+(n-1)hb^2) > 0;  br=2: 4nG2-n hb^2 > 0
  LL n = d - 1;
  if (br == 1) { LL g = (A + B) * (n * A + (n - 1) * B) * ((LL)1 << 20) - n * (B * PA + A * PB); return 4 * g - (n * ha * ha + (n - 1) * hb * hb) * ((LL)1 << 20) > 0; }
  LL T = 10000000; LL g = (A + B) * ((LL)(d - 2) * Z * 8192 + n * T * B) * ((LL)1 << 20) - n * T * (B * PA + A * PB); return 4 * g - n * T * hb * hb * ((LL)1 << 20) > 0;
}
static bool cond65(int d, ll Z, const ll* F, const ll* E) {
  LL n = d - 1, T = 10000000; ll h1 = an[1], h2 = bn[1];
  // cell at 0: (c-phi(0))(h1+h2) > max(0, (sA+sB-1)) h1 h2
  LL X = (LL)(F[1] - F[0]) * h2 + (LL)(E[1] - F[0]) * h1 - (LL)h1 * h2 * ((LL)1 << 20); if (X < 0) X = 0;
  if (!(((LL)(d - 2) * Z * ((LL)1 << 30) - n * T * F[0]) * (h1 + h2) > n * T * X)) return false;
  for (int i = 0; i + 1 < NA; i++) for (int j = 0; j + 1 < NB; j++) {
    if (i + j == 0) continue;
    // does the cell meet the line alpha = c+beta/n ?   n alpha - beta - n c, times 1024*10^7
    LL lo = (LL)n * an[i] * T - (LL)bn[j + 1] * T - (LL)(d - 2) * Z * 1024, hi = (LL)n * an[i + 1] * T - (LL)bn[j] * T - (LL)(d - 2) * Z * 1024;
    bool cr = lo < 0 && hi > 0; int sa = cr ? SA : 1, sb = cr ? SB : 1;
    LL ha = (an[i + 1] - an[i]) * 8 / sa, hb = (bn[j + 1] - bn[j]) * 8 / sb;
    if (ha * sa != (an[i + 1] - an[i]) * 8 || hb * sb != (bn[j + 1] - bn[j]) * 8) { fprintf(stderr, "units\n"); exit(3); }
    for (int p = 0; p < sa; p++) for (int q = 0; q < sb; q++) {
      bool good = false; int first = lo >= 0 ? 1 : 2;
      for (int k = 0; k < 2 && !good; k++) {
        int br = k == 0 ? first : 3 - first; good = true;
        for (int u = 0; u < 2 && good; u++) for (int v = 0; v < 2 && good; v++) {
          LL A = (LL)an[i] * 8 + (p + u) * ha, B = (LL)bn[j] * 8 + (q + v) * hb;
          LL PA = ((LL)F[i] * sa + (LL)(p + u) * (F[i + 1] - F[i])) * (8 / sa), PB = ((LL)E[j] * sb + (LL)(q + v) * (E[j + 1] - E[j])) * (8 / sb);
          good = corner_ok(d, Z, A, B, PA, PB, ha, hb, br);
        }
      }
      if (!good) return false;
    }
  }
  // tails, L=20.  k0 = lower bound of 2 sqrt(1-1/n), k0 = K/10^5
  LL K = n == 9 ? 188561 : 189736; if (!(K * K * n <= 4 * (n - 1) * (LL)10000000000LL)) { fprintf(stderr, "kappa\n"); exit(3); }
  LL P30 = (LL)1 << 30, H = 100000; LL sp = F[NA - 1], sm = E[NB - 1];   // slopes: sp/(20*2^30), sm/(20*2^30)
  // both variables >= L: sp+sm <= 2-1/n+k0
  if (!((sp + sm) * n * H <= 20 * P30 * ((2 * n - 1) * H + n * K))) return false;
  // one variable y >= L, the other x in a cell of the other half line:  G1 = A2 y^2+y[(2-1/n-s)x-phi]+X2 x^2, n A2, n X2 integers
  for (int side = 0; side < 2; side++) {
    const std::vector<ll>& nd = side == 0 ? bn : an; const ll* f = side == 0 ? E : F; LL s = side == 0 ? sp : sm; LL A2 = side == 0 ? n : n - 1, X2 = side == 0 ? n - 1 : n;
    for (size_t j = 0; j + 1 < nd.size(); j++) {
      bool g1 = true, g2 = true;
      for (int v = 0; v < 2; v++) {
        LL x = nd[j + v], ph = f[j + v], h = nd[j + 1] - nd[j];
        // b := n[(2-1/n-s)x-phi]  in units 1/(1024*20*2^30)
        LL b = (2 * n - 1) * x * 20 * P30 - n * s * x - n * ph * 1024 * 20;
        // discriminant: b + n k0 x >= 0
        if (!(b * H + n * K * x * 20 * P30 >= 0)) g1 = false;
        // value at y=20: n A2.. : A2*400 + 20 b + X2 x^2 - X2 h^2/4 >= 0 (times 4*1024^2*20*2^30), derivative 2*20*A2+b >= 0
        LL U = (LL)1024 * 20 * P30; LL val = 4 * (A2 * 400 * U + 20 * b) * 1024 + (4 * X2 * x * x - X2 * h * h) * 20 * P30, der = 40 * A2 * U + b;
        if (!(val >= 0 && der >= 0)) g2 = false;
      }
      if (!(g1 || g2)) return false;
    }
  }
  return true;
}
// ---- lower bound of J_phi(tau)-C tau on [-T1/10^5, 1], interval arithmetic
static int Nint;
static double Jmin(ll T1, const ll* F, const ll* E, ll C, double want) {
  int K = NA + NB - 1; std::vector<double> m(K); std::vector<I> f(K), sl(K + 1), dl(K);
  for (int k = 0; k < K; k++) { if (k < NB - 1) { m[k] = -bn[NB - 1 - k] / 1024.; f[k] = mk(E[NB - 1 - k] / 1073741824.); } else { m[k] = an[k - NB + 1] / 1024.; f[k] = mk(F[k - NB + 1] / 1073741824.); } }   // exact: |F| < 2^53
  sl[0] = f[0] / mk(20.); sl[0] = {-sl[0].b, -sl[0].a}; sl[K] = f[K - 1] / mk(20.);
  for (int k = 1; k < K; k++) sl[k] = (f[k] - f[k - 1]) / mk(m[k] - m[k - 1]);
  for (int k = 0; k < K; k++) dl[k] = sl[k + 1] - sl[k];
  I A = mk(F[0] / 1073741824.), Bc = (sl[0] + sl[K]) * mk(.5); for (int k = 0; k < K; k++) A = A - mk(.5) * dl[k] * mk(std::fabs(m[k]));
  I lin = Bc * mk(.5) - mk(C / 1073741824.);
  std::vector<std::pair<double, double>> st; double t0 = dn(-(double)T1 / 100000.); int N0 = 48; std::vector<double> g(N0 + 1);
  for (int i = 0; i <= N0; i++) g[i] = t0 + (1 - t0) * (1 - std::cos(M_PI * i / N0)) / 2; g[0] = t0; g[N0] = 1; for (int i = 0; i < N0; i++) st.push_back({g[i], g[i + 1]});
  double res = 1e9; Nint = 0;
  while (!st.empty()) {
    auto [ta, tb] = st.back(); st.pop_back(); Nint++; double tm = .5 * (ta + tb); I sa = mk(.5) * A + lin * mk(ta), sb = mk(.5) * A + lin * mk(tb), q = mk(.25), S1 = mk(0), S2 = mk(0);
    for (int k = 0; k < K; k++) {
      I mm = mk(m[k]) * mk(m[k]) + mk(1.), n1 = mm - mk(2.) * mk(m[k]) * mk(ta), n2 = mm - mk(2.) * mk(m[k]) * mk(tb), v1, v2;
      double r = std::sqrt(std::max(1e-12, 1 + m[k] * m[k] - 2 * m[k] * tm)); I R = mk(r), i2 = inv(mk(2 * r));
      I c1 = sq(n1), c2 = sq(n2), u1 = (R * R + n1) * i2, u2 = (R * R + n2) * i2;                  // chord values and tangent values: chord <= sqrt <= tangent on [ta,tb]
      if (dl[k].a >= 0) { v1 = {c1.a, c1.a}; v2 = {c2.a, c2.a}; } else if (dl[k].b <= 0) { v1 = {u1.b, u1.b}; v2 = {u2.b, u2.b}; }
      else { v1 = {c1.a, u1.b}; v2 = {c2.a, u2.b}; }                                               // sign of the jump not determined (rounding): both
      S1 = S1 + dl[k] * v1; S2 = S2 + dl[k] * v2;
    }
    double lo = std::min((sa + q * S1).a, (sb + q * S2).a);
    if (lo > want) { res = std::min(res, lo); continue; }
    if (tb - ta < 1e-7) return -1e9;
    st.push_back({ta, tm}); st.push_back({tm, tb});
  }
  return res;
}
static I theta(int d) {   // gamma_d/(d-2), gamma_10 = 768/(945 pi), gamma_11 = 945/3840
  I pi = {3.141592653589793, up(3.141592653589793)}; if (d == 10) return mk(768.) / (mk(945.) * pi) / mk(8.); return mk(945.) / mk(3840.) / mk(9.);
}
static double target_minus(int d, ll T0, ll T1, ll Z1, bool& okreg) {   // upper bound of target - t0/(2n)
  I z = mk((double)Z1) / mk(1e7), t0 = mk((double)T0) / mk(1e5); I tar; okreg = true;
  if (T1 <= 90000) tar = z / (mk(1.) - theta(d)); else if (T0 >= 90000) tar = z + (mk(1.) - t0) / (mk((double)(13 * (d - 2))) / mk(10.)); else { okreg = false; return 1e9; }
  return (tar - t0 / mk(2. * (d - 1))).b;
}
extern "C" {
void set_nodes(int na, const ll* a, int nb, const ll* b) { NA = na; NB = nb; an.assign(a, a + na); bn.assign(b, b + nb); }
// returns the proved excess over the target, or -1 (6.5 fails), -2 (J fails)
double check(int d, ll T0, ll T1, ll Z0, ll Z1, const ll* F, const ll* E, ll C) {
  bool ok; double w = target_minus(d, T0, T1, Z1, ok); if (!ok) return -3; if (!cond65(d, Z0, F, E)) return -1; double v = Jmin(T1, F, E, C, w); return v < -1e8 ? -2 : dn(v - w); }
}
int main(int argc, char** argv) {
  FILE* fp = fopen(argv[1], "r"); int d; if (fp) { int ch = fgetc(fp); if (ch == 'C') while (ch != '\n' && ch != EOF) ch = fgetc(fp); else ungetc(ch, fp); }   // optional first line of text
  if (!fp || fscanf(fp, "%d %d %d", &d, &NA, &NB) != 3) return 3; an.resize(NA); bn.resize(NB);
  for (auto& x : an) if (fscanf(fp, "%lld", &x) != 1) return 3; for (auto& x : bn) if (fscanf(fp, "%lld", &x) != 1) return 3;
  if (an[0] || bn[0] || an[NA - 1] != 20480 || bn[NB - 1] != 20480) return 3; for (int i = 0; i + 1 < NA; i++) if (an[i + 1] <= an[i]) return 3; for (int i = 0; i + 1 < NB; i++) if (bn[i + 1] <= bn[i]) return 3;
  struct R { ll T0, T1, Z0, Z1; }; std::vector<R> rs; ll T0, T1, Z0, Z1, C; long bad = 0; double worst = 1e9; long ints = 0; std::vector<ll> F(NA), E(NB);
  while (fscanf(fp, "%lld %lld %lld %lld %lld", &T0, &T1, &Z0, &Z1, &C) == 5) {
    for (auto& x : F) if (fscanf(fp, "%lld", &x) != 1) return 3; E[0] = F[0]; for (int j = 1; j < NB; j++) if (fscanf(fp, "%lld", &E[j]) != 1) return 3;
    for (auto x : F) if (std::llabs(x) > (1LL << 37)) return 3; for (auto x : E) if (std::llabs(x) > (1LL << 37)) return 3;
    double v = check(d, T0, T1, Z0, Z1, F.data(), E.data(), C); if (!(v > 0)) { bad++; printf("NOT VERIFIED: %lld %lld %lld %lld (%g)\n", T0, T1, Z0, Z1, v); } else { worst = std::min(worst, v); rs.push_back({T0, T1, Z0, Z1}); ints += Nint; }
  }
  // covering: 0 <= t <= .945, 1-theta <= zeta <= 1+(1-t)/(d-2)
  I bt = mk(1.) - theta(d); ll zb = (ll)std::floor(bt.a * 1e7) - 1; std::set<ll> ts; for (auto& r : rs) { ts.insert(r.T0); ts.insert(r.T1); } bool cov = !ts.empty() && *ts.begin() == 0 && *ts.rbegin() >= 94500; std::vector<ll> tv(ts.begin(), ts.end());
  for (size_t k = 0; k + 1 < tv.size() && cov; k++) {
    std::vector<std::pair<ll, ll>> iv; for (auto& r : rs) if (r.T0 <= tv[k] && r.T1 >= tv[k + 1]) iv.push_back({r.Z0, r.Z1}); std::sort(iv.begin(), iv.end()); ll reach = zb; bool st = false;
    for (auto& p : iv) if (p.first <= reach) { reach = std::max(reach, p.second); st = true; }
    // reach/10^7 >= 1+(1-tv/10^5)/(d-2)  <=>  (reach-10^7)(d-2) >= 100(10^5-tv)
    if (!st || (LL)(reach - 10000000) * (d - 2) < (LL)100 * (100000 - tv[k])) { cov = false; printf("not covered: t in [%lld,%lld]/10^5, reached %lld\n", tv[k], tv[k + 1], reach); }
  }
  printf("d=%d: %zu rectangles verified, %ld not verified, smallest proved excess %.3e, %ld tau-intervals, region covered: %s\n", d, rs.size(), bad, worst, ints, cov ? "yes" : "NO"); return bad == 0 && cov ? 0 : 1;
}
