// Curated by Paata Ivanisvili
// Sanity check (evidence only): the J rounds and the colouring process on a random d-regular graph (pairing model) with N vertices.
// Compared with the formulas: P(o in F) = B_0(d)(1), P_n, and the fraction of F that is still uncoloured at time t.
// usage: simulate d q N seed
#include "criterion.hpp"
#include <random>
#include <numeric>
int main(int argc, char** argv) {
  int d = std::atoi(argv[1]), q = std::atoi(argv[2]); long N = std::atol(argv[3]); std::mt19937_64 rng(std::atoi(argv[4]));
  std::uniform_real_distribution<double> U(0, 1);
  auto c = thresholds(d);
  Model<double> M(d, c, d == 7 ? "constants_7.txt" : "constants_10.txt");
  // graph
  std::vector<int> he(N * d); std::iota(he.begin(), he.end(), 0); std::shuffle(he.begin(), he.end(), rng);
  std::vector<int> nb(N * d), mate(N * d);
  for (long i = 0; i < N * d; i += 2) { int a = he[i], b = he[i+1]; nb[a] = b / d; nb[b] = a / d; mate[a] = b; mate[b] = a; }
  { std::vector<int>().swap(he); }
  // rounds
  std::vector<char> A(N, 1), I(N, 0), R(N), Is(N);
  long alive = N;
  for (int n = 1; n <= M.J; n++) {
    double cn = c[n-1] / 1000.0; std::fill(R.begin(), R.end(), 0); std::fill(Is.begin(), Is.end(), 0);
    for (long v = 0; v < N; v++) if (A[v]) { int k = 0; for (int i = 0; i < d; i++) k += A[nb[v*d+i]]; if (U(rng) < cn - k) R[v] = 1; }
    for (long v = 0; v < N; v++) if (R[v]) { bool iso = true; for (int i = 0; i < d; i++) if (R[nb[v*d+i]]) iso = false; if (iso) Is[v] = I[v] = 1; }
    std::vector<int> rem;
    for (long v = 0; v < N; v++) if (A[v]) { bool out = R[v]; for (int i = 0; i < d && !out; i++) if (Is[nb[v*d+i]]) out = true; if (out) rem.push_back(v); }
    for (int v : rem) A[v] = 0; alive -= rem.size();
    if (n == 1 || n == 5 || n == 15 || n == 40 || n == M.J) {
      // P(o in A_n): o not activated and no neighbour in I_m for m <= n; compared through the one-sided numbers P_n (edge version)
      long e = 0, tot = 0; for (long v = 0; v < N; v++) if (A[v]) { for (int i = 0; i < d; i++) { tot++; e += A[nb[v*d+i]]; } }
      std::printf("round %3d: alive fraction %.5f, mean degree inside A_n %.4f\n", n, double(alive) / N, alive ? double(e) / alive : 0.0);
    }
  }
  long nF = 0, bad = 0; for (long v = 0; v < N; v++) { nF += !I[v]; if (I[v]) for (int i = 0; i < d; i++) bad += I[nb[v*d+i]]; }
  std::printf("P(o in F): simulation %.5f, formula %.5f;  adjacent pairs inside I: %ld\n", double(nF) / N, M.root1, bad);
  // colouring process on F
  struct Ev { double t; int v; };                      // v >= 0: vertex, v < 0: half-edge -v-1
  std::vector<Ev> ev;
  for (long v = 0; v < N; v++) if (!I[v]) { ev.push_back({U(rng), (int)v}); for (int i = 0; i < d; i++) { long h = v*d+i; if (h < mate[h] && !I[nb[h]]) ev.push_back({1 - std::cbrt(1 - U(rng)), (int)(-h-1)}); } }
  std::sort(ev.begin(), ev.end(), [](const Ev& a, const Ev& b) { return a.t < b.t; });
  std::vector<signed char> col(N, -1); std::vector<int> L(N, (1 << q) - 1); long unc = nF, conflicts = 0, forced = 0, maxav = 0;
  std::vector<int> st;
  auto paint = [&](int v, int k) { col[v] = k; unc--; for (int i = 0; i < d; i++) { int w = nb[(long)v*d+i]; if (!I[w] && col[w] < 0) { L[w] &= ~(1 << k); if (__builtin_popcount(L[w]) <= 1) st.push_back(w); } } };
  auto choose = [&](int v) {
    if (col[v] >= 0) return; int m = __builtin_popcount(L[v]), r = (int)(rng() % std::max(1, m)), k = 0; for (; k < q; k++) if (L[v] >> k & 1) { if (r == 0) break; r--; }
    st.clear(); paint(v, k); long av = 1;
    for (size_t h = 0; h < st.size(); h++) { int w = st[h]; if (col[w] >= 0) continue; int k2; if (L[w] == 0) { k2 = (int)(rng() % q); } else k2 = __builtin_ctz(L[w]); paint(w, k2); forced++; av++; }
    maxav = std::max(maxav, av);
  };
  std::vector<double> T = {0.002, 0.005, 0.010, 0.012, 0.0135, 0.014, 0.0145, 0.016, 0.02, 0.03, 0.05, 0.1, 0.2, 0.4}; size_t k = 0;
  std::vector<double> x(M.K, 1.0);
  auto report = [&](double t) {
    double om = 1 - t, r = om * om * om; for (int it = 0; it < 20000; it++) { auto y = Gmap(M, q, x, om); double e = 0; for (int a = 0; a < M.K; a++) e = std::max(e, std::fabs(y[a] - x[a])); x = y; if (e < 1e-12) break; }
    double u = 0; for (int j = 2; j <= q; j++) { std::vector<double> y(M.K); for (int a = 0; a < M.K; a++) y[a] = r * (1 - double(j) / q * (1 - x[a])); double rt; M.eval<double>(y, &rt); u += (j % 2 ? -1 : 1) * (j - 1) * binom(q, j) * rt / M.root1; }
    std::printf("t=%.4f  uncoloured fraction of F: simulation %.5f, formula %.5f\n", t, double(unc) / nF, om * u);
  };
  for (auto& e : ev) {
    while (k < T.size() && e.t > T[k]) report(T[k++]);
    if (e.v >= 0) choose(e.v); else { long h = -(long)e.v - 1; int a = h / d, b = nb[h]; if (rng() & 1) std::swap(a, b); choose(a); choose(b); }
  }
  for (long v = 0; v < N; v++) if (!I[v]) for (int i = 0; i < d; i++) { long h = v*d+i; if (h < mate[h] && !I[nb[h]] && col[v] == col[nb[h]]) conflicts++; }
  std::printf("N=%ld: monochromatic edges in F at the end: %ld (from cycles of the finite graph); forced moves %ld, largest avalanche %ld, uncoloured %ld\n", N, conflicts, forced, maxav, unc);
}
