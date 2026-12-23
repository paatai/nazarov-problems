// Curated by Paata Ivanisvili
// Audit A, program 3: Monte Carlo test of the formulas of Sections 2-4 on a random d-regular multigraph (configuration model).
// Mode "fixed":   thresholds as given (small J).  Output: class frequencies of the directed edges of F, and for every class the empirical mean of
//                 prod_w y_{lambda(w)} over the other F-neighbours w of v, for a random vector y (to be compared with Phi_kappa(y), formula (3.5)).
// Mode "control": in round n the threshold is recomputed such that the activated fraction of the available half-edges is the alpha_n of the tree (input file),
//                 because on a finite graph fixed thresholds amplify the fluctuations of the first rounds.
// Then phase 2 (times U_v with exponent max(1,3D-2), forced colours at once) with q colours on F.  Output: fraction of vertices of F uncoloured at given
// times, number of vertices that see all q colours before they are coloured (conflicts; impossible on a tree), largest forced cluster.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;
int main(int argc, char** argv) {
  int d = atoi(argv[1]), q = atoi(argv[2]); long N = atol(argv[3]); unsigned seed = atoi(argv[4]); bool control = !strcmp(argv[5], "control"); FILE* f = fopen(argv[6], "r");
  vector<double> par; double z; while (fscanf(f, "%lf", &z) == 1) par.push_back(z); fclose(f); int J = par.size();     // thresholds c_n, or alpha_n
  mt19937_64 g(seed); uniform_real_distribution<double> U01(0, 1); vector<int> nb(N*d), pt(N*d); for (long i = 0; i < N*d; i++) pt[i] = i;
  for (long i = N*d-1; i > 0; i--) { long j = g()%(i+1); swap(pt[i], pt[j]); } for (long i = 0; i < N*d; i += 2) { nb[pt[i]] = pt[i+1]/d; nb[pt[i+1]] = pt[i]/d; } vector<int>().swap(pt);
  vector<char> av(N, 1), act(N), nav(N), inI(N, 0), rin(N, 0); vector<short> ell(N, J+1); vector<char> D(N);
  for (int n = 1; n <= J; n++) { vector<double> cnt(d+2, 0.0); for (long v = 0; v < N; v++) if (av[v]) { int c = 0; for (int i = 0; i < d; i++) c += av[nb[v*d+i]]; D[v] = c; cnt[c]++; }
    double c = par[n-1]; if (control) { double tot = 0; for (int i = 1; i <= d; i++) tot += i*cnt[i]; double need = par[n-1]*tot; int i = 1; while (i < d && need > i*cnt[i]) { need -= i*cnt[i]; i++; } c = i+min(1.0, need/(i*cnt[i])); 
      // thresholds of this form activate everything below i and a part of i; the thresholds of the text can overlap (c_n - i < 1 for two values of i never happens)
    }
    for (long v = 0; v < N; v++) act[v] = av[v] && U01(g) < c-D[v];
    for (long v = 0; v < N; v++) { nav[v] = av[v] && !act[v]; if (act[v]) { bool b = false; for (int i = 0; i < d; i++) if (act[nb[v*d+i]]) b = true; ell[v] = n; rin[v] = 1; if (!b) inI[v] = 2; } }
    for (long v = 0; v < N; v++) if (nav[v]) for (int i = 0; i < d; i++) if (inI[nb[v*d+i]] == 2) { nav[v] = 0; ell[v] = n; break; }
    for (long v = 0; v < N; v++) { if (inI[v] == 2) inI[v] = 1; av[v] = nav[v]; } }
  long nI = 0; for (long v = 0; v < N; v++) nI += inI[v]; printf("density_I %.6f\n", (double)nI/N);
  if (!control) { int NC = 4*J+1; vector<double> y(NC), cnt(NC, 0.0), sum(NC, 0.0), sq(NC, 0.0); mt19937_64 gy(777); for (int k = 0; k < NC; k++) { y[k] = 0.3+0.7*U01(gy); } printf("y"); for (double a : y) printf(" %.17g", a); printf("\n");
    auto cls = [&](long u, long v) { int m = min(ell[u], ell[v]); if (m == J+1) return 4*J; int b = 4*(m-1); if (ell[v] > m) return b+3; if (!rin[v]) return b; return rin[u] && ell[u] == m ? b+2 : b+1; };
    double root = 0; for (long v = 0; v < N; v++) if (!inI[v]) { double p = 1; int c[16]; for (int i = 0; i < d; i++) { long w = nb[v*d+i]; c[i] = inI[w] ? -1 : cls(v, w); if (c[i] >= 0) p *= y[c[i]]; } root += p;
      for (int i = 0; i < d; i++) if (c[i] >= 0) { int k = cls(nb[v*d+i], v); double r = p/y[c[i]]; cnt[k]++; sum[k] += r; sq[k] += r*r; } }
    printf("root %.7f\n", root/N); for (int k = 0; k < NC; k++) printf("class %d %.7f %.7f %.7f\n", k, cnt[k]/(N*(double)d), cnt[k] ? sum[k]/cnt[k] : 0.0, cnt[k] > 1 ? sqrt(max(0.0, sq[k]/cnt[k]-pow(sum[k]/cnt[k], 2))/cnt[k]) : 0.0); }
  // phase 2
  vector<double> T(N, 2.0); vector<int> ord; for (long v = 0; v < N; v++) if (!inI[v]) { int c = 0; for (int i = 0; i < d; i++) c += !inI[nb[v*d+i]]; T[v] = 1-pow(1-U01(g), 1.0/max(1, 3*c-2)); ord.push_back(v); }
  sort(ord.begin(), ord.end(), [&](int a, int b) { return T[a] < T[b]; }); vector<char> col(N, 0), mask(N, 0); long conflicts = 0, big = 0; double ts[6] = {.005, .01, .02, .03, .1, .3}; int ti = 0; long done = 0, F = ord.size(); vector<int> st; int full = (1<<q)-1; vector<long> hist(64, 0);
  auto paint = [&](long v, int c) { col[v] = c+1; done++; for (int i = 0; i < d; i++) { long w = nb[v*d+i]; if (inI[w] || col[w]) continue; int o = mask[w]; mask[w] |= 1<<c; if (mask[w] == o) continue; int k = __builtin_popcount(mask[w]); if (k == q-1) st.push_back(w); else if (k == q) { conflicts++; } } };
  printf("uncoloured"); for (int v : ord) { while (ti < 6 && T[v] > ts[ti]) { printf(" %.4f:%.6f", ts[ti], (double)(F-done)/N); ti++; } if (col[v]) continue; int a[8], k = 0; for (int c = 0; c < q; c++) if (!(mask[v]>>c&1)) a[k++] = c; long s0 = done; if (!k) { col[v] = 100; done++; continue; } paint(v, a[g()%k]);
    while (!st.empty()) { int w = st.back(); st.pop_back(); if (col[w]) continue; int r = full&~mask[w]; if (!r) { col[w] = 100; done++; continue; } paint(w, __builtin_ctz(r)); } big = max(big, done-s0); hist[min(63L, done-s0)]++; }
  while (ti < 6) { printf(" %.4f:%.6f", ts[ti], 0.0); ti++; }
  long bad = 0; for (long v = 0; v < N; v++) if (!inI[v]) { if (col[v] == 100) bad++; else for (int i = 0; i < d; i++) { long w = nb[v*d+i]; if (w != v && !inI[w] && col[w] == col[v] && w > v) bad++; } }
  printf("\nN %ld conflicts %ld uncolourable_or_monochromatic %ld largest_cluster %ld\n", N, conflicts, bad, big); return 0; }
