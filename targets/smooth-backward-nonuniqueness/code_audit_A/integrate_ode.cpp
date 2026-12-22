// Curated by Paata Ivanisvili
// Hostile audit A, check 3: direct numerical integration of A e' = -(I - cS - R(t)) e for a truncated
// number of blocks (constructor_A.md, Section 3), in 113-bit arithmetic, by an extrapolation method of
// order 16 (Gragg-Bulirsch-Stoer), starting from e(0).  Only R(t) is taken from the report; the
// computed solution is then compared with the claimed one, e = sum a_k chi_k v_k.
// The step function used here is h(x) = g(x)/(g(x)+g(1-x)), g = exp(-x^{-2}) (Gevrey order 3/2);
// the identities of the report hold for every smooth step function.
// Build: g++ -O2 -o integrate_ode integrate_ode.cpp -lquadmath        Usage: ./integrate_ode dmin nblocks noR stepfactor
// Note: the claimed solution is unstable relative to errors in the slower blocks: a relative error is amplified by
// about exp(6 d) per block and transiently by exp(4.5 d).  So with 34 digits several blocks can be followed only for d=2;
// for d=5 the first block is followed to 3e-4 and then the computed vector falls onto a slower solution, as it must.
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
typedef __float128 Q;
static const Q c = 0.125Q, q = 1 + c / 8;
static Q alpha_ = 2.0Q / 3.0Q;
struct B { Q mu, T, L, th, tau, sig, loga; int d, off; };
static std::vector<B> b;            // b[0] is the block before k0 (only its theta, sigma are used)
static int nb, N;
static bool useR = true;
static Q hfac = 0.25Q;

static Q g0(Q x) { return x <= 0 ? 0 : expq(-1 / (x * x)); }
static Q h(Q x) { if (x <= 0) return 0; if (x >= 1) return 1; Q a = g0(x), z = g0(1 - x); return a / (a + z); }
static Q dh(Q x) {
  if (x <= 0 || x >= 1) return 0;
  Q a = g0(x), z = g0(1 - x), y = 1 - x;
  Q da = a * 2 / (x * x * x), dz = -z * 2 / (y * y * y);
  return (da * z - a * dz) / ((a + z) * (a + z));
}
static Q logell(int k, Q t) { Q u = b[k].mu * (t - b[k].tau), s = c * u; return -u - s * s / (2 * b[k].L); }
static void Qs(int k, Q t, std::vector<Q>& o) {
  Q s = c * b[k].mu * (t - b[k].tau); int d = b[k].d; o.assign(d + 1, 0); o[0] = 1; o[1] = -s / b[k].L;
  for (int i = 1; i < d; i++) o[i + 1] = -(s * o[i] + i * o[i - 1]) / b[k].L;
}
static Q on(int k, Q t) { return k == 1 ? (Q)1 : h((t - b[k - 1].sig + b[k - 1].th / 2) / (b[k - 1].th / 4)); }
static Q off(int k, Q t) { return k == nb ? (Q)1 : h((b[k].sig + b[k].th / 2 - t) / (b[k].th / 4)); }
static Q don(int k, Q t) { return k == 1 ? (Q)0 : dh((t - b[k - 1].sig + b[k - 1].th / 2) / (b[k - 1].th / 4)) / (b[k - 1].th / 4); }
static Q doff(int k, Q t) { return k == nb ? (Q)0 : -dh((b[k].sig + b[k].th / 2 - t) / (b[k].th / 4)) / (b[k].th / 4); }
static Q eta(int k, Q t) {
  Q x = h((t - b[k - 1].sig + b[k - 1].th) / (b[k - 1].th / 2));
  return k == nb ? x : x * h((b[k].sig + b[k].th - t) / (b[k].th / 2));
}
// right hand side: e' = A^{-1} ( -e + cS e + R e )
static void rhs(Q t, const std::vector<Q>& e, std::vector<Q>& f) {
  static std::vector<Q> o, w;
  for (int k = 1; k <= nb; k++)
    for (int j = 0; j < b[k].d; j++) f[b[k].off + j] = -e[b[k].off + j] + (j ? c * e[b[k].off + j - 1] : (Q)0);
  if (useR) for (int k = 1; k <= nb; k++) {
    Q et = eta(k, t);
    Q last = e[b[k].off + b[k].d - 1];
    if (et != 0) { Qs(k, t, o); f[b[k].off] += c * et * o[b[k].d] * last; }
    if (k < nb) {
      Q dn = don(k + 1, t), df = doff(k, t);
      if (dn != 0) {
        Q D = b[k + 1].loga - b[k].loga + logell(k + 1, t) - logell(k, t);
        Q fac = dn * expq(D) / b[k + 1].mu * last; Qs(k + 1, t, w);
        for (int j = 0; j < b[k + 1].d; j++) f[b[k + 1].off + j] += fac * w[b[k + 1].d - 1 - j];
      }
      if (df != 0) {
        Q D = b[k + 1].loga - b[k].loga + logell(k + 1, t) - logell(k, t);
        Q fac = df * expq(-D) / b[k].mu * e[b[k + 1].off + b[k + 1].d - 1]; Qs(k, t, w);
        for (int j = 0; j < b[k].d; j++) f[b[k].off + j] += fac * w[b[k].d - 1 - j];
      }
    }
  }
  for (int k = 1; k <= nb; k++) for (int j = 0; j < b[k].d; j++) f[b[k].off + j] *= b[k].mu;
}
static void step(Q t, Q H, std::vector<Q>& y) {   // GBS, order 16
  const int K = 8; static std::vector<Q> T[8], z0, z1, z2, f; z0.resize(N); z1.resize(N); z2.resize(N); f.resize(N);
  for (int m = 0; m < K; m++) {
    int n = 2 * (m + 1); Q hh = H / n;
    z0 = y; rhs(t, z0, f); for (int i = 0; i < N; i++) z1[i] = z0[i] + hh * f[i];
    for (int s = 1; s < n; s++) { rhs(t + s * hh, z1, f); for (int i = 0; i < N; i++) { z2[i] = z0[i] + 2 * hh * f[i]; } z0.swap(z1); z1.swap(z2); }
    rhs(t + H, z1, f); std::vector<Q> cur(N); for (int i = 0; i < N; i++) cur[i] = (z0[i] + z1[i] + hh * f[i]) / 2;
    // Aitken-Neville in 1/n^2
    std::vector<Q> prev = cur; 
    for (int l = 1; l <= m; l++) { Q r = (Q)(m + 1) / (Q)(m + 1 - l); Q den = r * r - 1; std::vector<Q> nxt(N);
      for (int i = 0; i < N; i++) nxt[i] = prev[i] + (prev[i] - T[l - 1][i]) / den; T[l - 1] = prev; prev = nxt; }
    T[m] = prev;
  }
  y = T[K - 1];
}
static void claimed(Q t, std::vector<Q>& e, Q& lref) {
  std::vector<Q> o; lref = -1e4000Q; for (int k = 1; k <= nb; k++) if (on(k, t) * off(k, t) != 0) lref = fmaxq(lref, b[k].loga + logell(k, t));
  e.assign(N, 0);
  for (int k = 1; k <= nb; k++) { Q x = on(k, t) * off(k, t); if (x == 0) continue; Qs(k, t, o); Q f = x * expq(b[k].loga + logell(k, t) - lref);
    for (int j = 0; j < b[k].d; j++) e[b[k].off + j] = f * o[b[k].d - 1 - j]; }
}
static Q nrm(const std::vector<Q>& e) { Q s = 0; for (Q x : e) s += x * x; return sqrtq(s); }

int main(int argc, char** argv) {
  double dmin = argc > 1 ? atof(argv[1]) : 5; if (argc > 4) hfac = atof(argv[4]); nb = argc > 2 ? atoi(argv[2]) : 4; useR = !(argc > 3 && atoi(argv[3]) == 1);
  int k0 = (int)ceil(log(dmin) / ((double)alpha_ * log((double)q)));
  b.resize(nb + 2);
  for (int i = 0; i <= nb + 1; i++) { b[i].mu = powq(q, k0 - 1 + i); b[i].d = (int)ceilq(powq(b[i].mu, alpha_)); b[i].L = 64 * b[i].d; b[i].T = b[i].L / (c * b[i].mu); }
  for (int i = 0; i <= nb; i++) b[i].th = fminq(b[i].T, b[i + 1].T) / 8;
  b[1].tau = 0; b[0].sig = -0.375Q * b[1].T; b[1].loga = 0;
  for (int i = 1; i <= nb; i++) { b[i].sig = b[i].tau + 0.375Q * b[i].T; b[i + 1].tau = b[i].tau + 0.375Q * (b[i].T + b[i + 1].T); b[i + 1].loga = b[i].loga + logell(i, b[i].sig) - logell(i + 1, b[i].sig); }
  N = 0; for (int i = 1; i <= nb; i++) { b[i].off = N; N += b[i].d; }
  printf("k0=%d nblocks=%d N=%d d=", k0, nb, N); for (int i = 1; i <= nb; i++) printf("%d ", b[i].d); printf(" R %s\n", useR ? "on" : "OFF");
  std::vector<Q> y, z; Q l0; claimed(0, y, l0); Q lg = l0;
  Q t = 0; long steps = 0;
  std::vector<std::pair<Q, const char*>> stops;
  for (int i = 1; i <= nb; i++) { if (i > 1) stops.push_back({b[i].tau, "tau"}); stops.push_back({b[i].sig - b[i].th * 0.375Q, "W+ middle"}); stops.push_back({b[i].sig, "sigma"}); if (i < nb) stops.push_back({b[i].sig + b[i].th * 0.375Q, "W- middle"}); }
  for (auto& st : stops) {
    while (t < st.first) {
      int i = 1; while (i < nb && t > b[i].sig) i++;
      Q H = hfac / b[std::min(i + 1, nb)].mu; if (t + H > st.first) H = st.first - t;
      step(t, H, y); t += H; steps++;
      Q n = nrm(y); lg += logq(n); for (Q& x : y) x /= n;
    }
    Q lr; claimed(t, z, lr); Q nz = nrm(z), ny = nrm(y); Q dist = 0; for (int i = 0; i < N; i++) { Q w = y[i] / ny - z[i] / nz; dist += w * w; }
    printf("  t=%-10.6f %-10s log|e| integrated %-16.8f claimed %-16.8f  direction error %.2e\n", (double)t, st.second, (double)lg, (double)(lr + logq(nz)), (double)sqrtq(dist));
    fflush(stdout);
  }
  printf("  steps %ld\n", steps);
}
