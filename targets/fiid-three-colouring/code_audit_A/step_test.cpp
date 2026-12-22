// Curated by Paata Ivanisvili
// Hostile audit of Lemma 6 (evidence only): one sequential step from a state with g near its maximum, on a random 4-regular graph
// with 3 colours.  The state is produced by the sequential algorithm itself (type (3,2) activated).  For several eps the change of
// the type densities is averaged over independent repetitions of the step and compared with eps F(z; e_(3,2)), F = the vector
// field of Section 7 evaluated at the empirical z.  Lemma 6 predicts |dz - eps F| <= C eps^2.  Usage: ./step_test n s_target seed
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
const int d = 4, k = 3; int n; vector<int> nb; typedef vector<double> Vec;
static int id(int a, int c) { return a * 2 + (c - 2); }
struct St { vector<signed char> col; vector<unsigned char> L; };
static mt19937_64 rng;
static void paint(St& s, int v, int c) { static vector<int> q; q.assign(1, v); s.col[v] = c;
  while (!q.empty()) { int y = q.back(); q.pop_back(); for (int i = 0; i < d; i++) { int w = nb[y * d + i]; if (s.col[w] < 0 && (s.L[w] >> s.col[y] & 1)) { s.L[w] &= ~(1 << s.col[y]); if (!s.L[w]) { s.col[w] = 0; continue; } if (__builtin_popcount(s.L[w]) == 1) { s.col[w] = __builtin_ctz(s.L[w]); q.push_back(w); } } } } }
static Vec meas(const St& s, vector<signed char>& t) { Vec z(10, 0.0); for (int v = 0; v < n; v++) { t[v] = -1; if (s.col[v] >= 0) continue; int a = 0; for (int i = 0; i < d; i++) a += s.col[nb[v * d + i]] < 0; t[v] = id(a, __builtin_popcount(s.L[v])); z[t[v]] += 1.0 / n; } return z; }
static double S(const Vec& z) { double r = 0; for (int a = 0; a <= d; a++) for (int c = 2; c <= k; c++) r += a * z[id(a, c)]; return r; }
static double H(const Vec& z) { double r = S(z); for (int a = 0; a <= d; a++) r -= 2.0 / k * a * (a - 1) * z[id(a, 2)]; return r; }
static void step(St& s, const vector<signed char>& t, int T, double e) { uniform_real_distribution<double> U(0, 1); vector<pair<double, int>> A; for (int v = 0; v < n; v++) if (t[v] == T && U(rng) < e) A.push_back({U(rng), v}); sort(A.begin(), A.end());
  for (auto& x : A) { int v = x.second; if (s.col[v] >= 0) continue; int m = __builtin_popcount(s.L[v]), r = rng() % m, c = 0; for (;; c++) if (s.L[v] >> c & 1) { if (!r) break; r--; } paint(s, v, c); } }
int main(int argc, char** argv) { n = atoi(argv[1]); double target = atof(argv[2]); rng.seed(atoi(argv[3]));
  vector<int> st((size_t)n * d); for (size_t i = 0; i < st.size(); i++) st[i] = i / d; shuffle(st.begin(), st.end(), rng);
  nb.assign((size_t)n * d, 0); vector<int> cnt(n, 0); for (size_t i = 0; i + 1 < st.size(); i += 2) { nb[(size_t)st[i] * d + cnt[st[i]]++] = st[i + 1]; nb[(size_t)st[i + 1] * d + cnt[st[i + 1]]++] = st[i]; }
  St s; s.col.assign(n, -1); s.L.assign(n, 7); vector<signed char> t(n); Vec z = meas(s, t); double clock = 0;
  while (clock < target) { double zT = z[id(3, 2)]; bool first = zT < 0.01; int T = first ? id(4, 3) : id(3, 2); double e = 0.01; step(s, t, T, e); clock += e * (first ? 4 * z[id(4, 3)] : 3 * zT) / H(z); z = meas(s, t); }
  double h = H(z), SS = S(z), g = 1 - h / SS; Vec F(10, 0.0); double zT = z[id(3, 2)];
  for (int a = 1; a <= d; a++) for (int c = 2; c <= k; c++) { double x = a * z[id(a, c)] * 3 * zT / h; F[id(a, c)] -= x; F[id(a - 1, c)] += x * (k - c) / k; if (c > 2) F[id(a - 1, c - 1)] += x * c / k; } F[id(3, 2)] -= zT;
  printf("n = %d, clock s = %.3f, g = %.4f, S = %.4f, z(3,2) = %.4f\n", n, clock, g, SS, zT);
  printf("  F: (4,3) %.4f  (3,2) %.4f  (2,2) %.4f  (1,2) %.4f  (0,2) %.4f\n", F[id(4, 3)], F[id(3, 2)], F[id(2, 2)], F[id(1, 2)], F[id(0, 2)]);
  int ty[5] = {id(4, 3), id(3, 2), id(2, 2), id(1, 2), id(0, 2)}; vector<signed char> t2(n);
  for (double e : {0.04, 0.02, 0.01, 0.005, 0.0025}) { int R = min(60, max(6, (int)(0.1 / e))); Vec m(10, 0.0), v2(10, 0.0);
    for (int r = 0; r < R; r++) { St w = s; step(w, t, id(3, 2), e); Vec y = meas(w, t2); for (int j = 0; j < 10; j++) { double x = (y[j] - z[j]) / e; m[j] += x / R; v2[j] += x * x / R; } }
    printf("  eps = %.4f: (dz/eps - F)/eps:", e); for (int j : ty) printf("  %8.2f +- %.2f", (m[j] - F[j]) / e, sqrt(max(0.0, v2[j] - m[j] * m[j]) / R) / e); printf("   dz/eps for (4,3), (3,2): %.4f %.4f\n", m[ty[0]], m[ty[1]]); fflush(stdout); } }
