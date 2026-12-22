// Curated by Paata Ivanisvili
// Audit A of zygmund-exponent-3: the measure gain in the growth step of the proof of Proposition B (Section 4 of audit_hostile_A.md), tested on random multi-scale unions of cells
// of a circle with N = 4096 cells. (A run with N = 16384 was stopped by a time limit after eta = 1/2: 1500 sets, smallest value 36.70.)
// F = union of cells; H = F and all cells whose centre has F-density >= 1-eta on both sides at a common scale; U = extension of the short components of H (length <= 8 delta*) by 1/16 of
// their length on both sides. Claim: H is the circle, or |H minus F| >= gamma |F|, or |U minus H| >= gamma |H|, gamma = eta/288. Printed: the smallest value of max(gain of H, gain of U)/gamma.
// Second part: adding to F random sets of small measure does not enlarge the set of the points with density on both sides by more than a small amount (contrast: the theta-closure).
#include <cstdio>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std; typedef vector<char> V; mt19937_64 rg(11);
double U01() { return uniform_real_distribution<double>(0, 1)(rg); } int RI(int a, int b) { return uniform_int_distribution<int>(a, b)(rg); }
V dense(const V& F, double eta) {
  int N = F.size(); vector<int> S(3*N+1, 0); for (int i = 0; i < 3*N; i++) S[i+1] = S[i]+(F[i%N] ? 0 : 1); V H = F;
  for (int i = 0; i < N; i++) if (!F[i]) for (int k = 0; k < N/2; k++) { double r = eta*(k+0.5)-0.5; if (r < 0) continue;
    if (S[i+N]-S[i+N-k] <= r && S[i+N+1+k]-S[i+N+1] <= r) { H[i] = 1; break; } }
  return H; }
int cnt(const V& F) { int c = 0; for (char x : F) c += x; return c; }
double gainU(const V& H) {
  int N = H.size(), z = 0; while (H[z]) z++; vector<double> a, b; for (int i = 1; i <= N; i++) { bool x = H[(z+i)%N], y = H[(z+i-1)%N]; if (x && !y) a.push_back(z+i); if (!x && y) b.push_back(z+i); }
  int K = a.size(); vector<double> l(K); double T = 0; for (int i = 0; i < K; i++) T += l[i] = b[i]-a[i]; vector<double> s = l; sort(s.rbegin(), s.rend()); double c = 0, med = 0; for (double x : s) { c += x; if (c >= T/2) { med = x; break; } }
  double g = 0; for (int i = 0; i < K; i++) { double lo = b[i], hi = i+1 < K ? a[i+1] : a[0]+N, L = 0, R = 0; // gap (lo,hi)
    for (int j = 0; j < K; j++) if (l[j] <= med) for (int w = -1; w <= 1; w++) { double A = a[j]+w*N, B = b[j]+w*N, h = l[j]/16; if (B <= lo) L = max(L, B+h-lo); if (A >= hi) R = max(R, hi-(A-h)); }
    g += min(hi-lo, L+R); }
  return g/T; }
V randomset(int N) {
  V F(N, 0); int type = RI(0, 3);
  if (type == 0) { int p = RI(0, N-1); while (true) { int l = 1 << RI(0, 10), g = max(1, int(l*pow(2.0, -8*U01()+1))); static thread_local int used; if (!p) used = 0; for (int i = 0; i < l; i++) F[(p+i)%N] = 1; p += l+g; if (U01() < 0.02 || p > 2*N) break; } }
  else { int A = RI(1, 6); for (int q = 0; q < A; q++) { int p = RI(0, N-1), l = RI(N/200, N/6); for (int i = 0; i < l; i++) F[(p+i)%N] = 1; }
    int L = RI(1, 9); double tot = pow(2.0, -7*U01()); for (int j = 0; j < L; j++) { int d = 1 << RI(3, 12); double w = tot/L*d; int h = int(w)+(U01() < w-int(w)); if (h < 1 || h >= d) continue; int o = RI(0, d-h);
      for (int c = 0; c+d <= N; c += d) { if (type > 1) o = RI(0, d-h); for (int i = 0; i < h; i++) F[c+o+i] = 0; } } }
  return F; }
int main() {
  int N = 1 << 12; for (double eta : {0.5, 0.25, 0.0625}) { double g = eta/288, worst = 1e9; int full = 0, byH = 0, byU = 0, tests = 1500;
    for (int t = 0; t < tests; t++) { V F = randomset(N); int f = cnt(F); if (!f || f == N) { t--; continue; } V H = dense(F, eta); int h = cnt(H); if (h == N) { full++; continue; }
      double gh = double(h-f)/f, gu = gainU(H), m = max(gh, gu)/g; (gh >= gu ? byH : byU)++; worst = min(worst, m); if (m < 1) printf("VIOLATION\n"); }
    printf("eta=%.4f: %d sets, H = circle %d, larger gain from H %d, from U %d; smallest max(gain)/gamma = %.2f (claimed >= 1)\n", eta, tests, full, byH, byU, worst); fflush(stdout); }
  double eta = 0.125, w1 = 0; for (int t = 0; t < 300; t++) { V F(N, 0); int A = RI(1, 3); for (int q = 0; q < A; q++) { int p = RI(0, N-1), l = RI(N/50, N/8); for (int i = 0; i < l; i++) F[(p+i)%N] = 1; }
    V G = F; int d = 0; for (int i = 0; i < N/500; i++) { int p = RI(0, N-1); d += !G[p]; G[p] = 1; } V H1 = dense(G, eta), H2 = dense(F, 2*eta); int e = 0; for (int i = 0; i < N; i++) e += H1[i] && !H2[i]; w1 = max(w1, double(e)/d); }
  printf("small sets D added: largest |D_eta(F u D) minus D_(2 eta)(F)| / |D| = %.2f\n", w1); }
