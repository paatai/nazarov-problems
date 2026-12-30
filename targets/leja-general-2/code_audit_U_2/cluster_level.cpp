// Curated by Paata Ivanisvili
// Hostile audit no. 2 of n162_U: greedy process on the level of clusters, for the last stage of the process (few unvisited leaves), with D_I as large as we like.
// Model: a cluster I consists of D_I leaves on a circle of radius s_I (Lemma 7 with the O(1)-terms replaced by the exact values for the Leja order on
// D-th roots of unity, D a power of 2: with u leaves unvisited, log max|w_t| on the unvisited leaves of I =
//    -beta_I + log D_I + u_I log(1/s_I) - s_2(u_I-1) log 2 + sum_{J != I} u_J log(1/|c_I-c_J|) + Pi(c_I),   s_2 = binary digit sum;
// if u_I = 0: value on the visited leaves = -beta_I + log(2 theta) + sum_J u_J log(1/|c_I-c_J|) + Pi(c_I) (+ log(2 s_I/|c_I|) for each second node in I)).
// An error field err*uniform[-1,1] (fixed for every cluster and redrawn after every visit there) imitates the O(1)-uncertainty in Lemma 7.
// Start: quasi-equilibrium with at least umin unvisited leaves in every cluster.  L = log(min D_I) is a free parameter (in the text L >= 4 log M).
// Output: order of the visits that are not first visits, unvisited leaves by layer, oscillation of v on the layers <= lambda+1 (Step 6), final level of the centre.
// Compile: g++ -O3 -march=native -ffast-math cluster_level.cpp -o cluster_level
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <random>
#include <string>
#include <map>
#include <cstring>
#include <ctime>
using namespace std;
typedef complex<double> cd;
static const double PI = 3.14159265358979323846;
static bool solve2(vector<double>&A, vector<double>&b1, vector<double>&b2, int n) {
  for (int k = 0; k < n; k++) {
    int piv = k; for (int i = k + 1; i < n; i++) if (fabs(A[(size_t)i * n + k]) > fabs(A[(size_t)piv * n + k])) piv = i;
    if (piv != k) { for (int j = k; j < n; j++) swap(A[(size_t)k * n + j], A[(size_t)piv * n + j]); swap(b1[k], b1[piv]); swap(b2[k], b2[piv]); }
    double d = A[(size_t)k * n + k]; if (d == 0) return false;
    for (int i = k + 1; i < n; i++) { double f = A[(size_t)i * n + k] / d; if (f == 0) continue; double *pi = &A[(size_t)i * n], *pk = &A[(size_t)k * n]; for (int j = k; j < n; j++) pi[j] -= f * pk[j]; b1[i] -= f * b1[k]; b2[i] -= f * b2[k]; }
  }
  for (int i = n - 1; i >= 0; i--) { double s = b1[i], t = b2[i]; for (int j = i + 1; j < n; j++) { s -= A[(size_t)i * n + j] * b1[j]; t -= A[(size_t)i * n + j] * b2[j]; } b1[i] = s / A[(size_t)i * n + i]; b2[i] = t / A[(size_t)i * n + i]; }
  return true;
}
int main(int argc, char** argv) {
  map<string, double> P = {{"p",64},{"M",6},{"P0",16},{"descent",1.0},{"g0",2.0},{"eps",0.002},{"eps0",0.02},{"L",40},{"theta",0.03},{"umin",3},{"err",0},{"seed",1},{"maxS",3e8},{"verbose",1},{"passive",0},{"gp",2.0},{"outer",0}};
  for (int i = 1; i < argc; i++) { char* e = strchr(argv[i], '='); string k(argv[i], e - argv[i]); if (!P.count(k)) { printf("unknown %s\n", k.c_str()); return 1; } P[k] = atof(e + 1); }
  int p = P["p"], M = P["M"], passive = P["passive"]; double P0 = P["P0"], dl = P["descent"], eps = P["eps"], theta = P["theta"], err = P["err"], Lmin = P["L"]; mt19937_64 rng((unsigned long long)P["seed"]); clock_t T0 = clock();
  double al = 2 / sqrt((double)p), b = cos(al / 2), X = 1 + P0 / p; vector<cd> Lam(p); vector<double> dr(p);
  for (int r = 0; r < p; r++) { double th = PI * (r + .5) / p, t = 2 * acos(b * cos(th)); Lam[r] = polar(1.0, t); dr[r] = sin(th) / (p * sin(t / 2)); }
  vector<double> rad(M); for (int l = 0; l < M; l++) rad[l] = pow(X, l - M);
  auto logP = [&](int l, cd z) { double s = 0; for (int r = 0; r < p; r++) s += log(abs(1.0 - z / (rad[l] * Lam[r]))); return s; };
  vector<cd> c; vector<double> s, beta; vector<int> lay, mainc, site;
  c.push_back(0); s.push_back(P["eps0"] * rad[0]); beta.push_back(P["g0"]); lay.push_back(-1); mainc.push_back(0); site.push_back(-1);
  for (int l = 0; l < M; l++) for (int r = 0; r < p; r++) {
    cd q = rad[l] * Lam[r]; double be = -dl * l; for (int k = 0; k < l; k++) be += logP(k, q);
    c.push_back(q); s.push_back(eps * rad[l] * dr[r]); beta.push_back(be); lay.push_back(l); mainc.push_back(1); site.push_back(r);
    if (passive) { cd q2 = q + 0.1 * rad[l] * dr[r]; double best = -1e300, full = 0;
      for (int k = 0; k < M; k++) for (int rep = 0; rep < 3; rep++) { vector<double> lu(p, 0.0); vector<char> in(p, 0); double add = 0; uniform_real_distribution<double> U(0, rep == 0 ? 1e-9 : 1.0);
        for (int m = 0; m < p; m++) { double mx = -1e300; for (int j = 0; j < p; j++) if (!in[j]) mx = max(mx, lu[j]); best = max(best, -dl * k - mx + full + add + 0.3 * dl * abs(k - l)); int ch = -1; double bs = -1e300;
          for (int j = 0; j < p; j++) if (!in[j]) { double sc = lu[j] + U(rng) * 2; if (rep == 2 && k == l) sc = -fabs((double)((j - r + p) % p)); if (sc > bs) { bs = sc; ch = j; } }
          in[ch] = 1; add += log(abs(1.0 - q2 / (rad[k] * Lam[ch]))); for (int j = 0; j < p; j++) if (j != ch) lu[j] += log(abs(Lam[j] - Lam[ch])); }
        if (rep == 2) full += add; }
      c.push_back(q2); s.push_back(eps * rad[l] * dr[r]); beta.push_back(best + P["gp"]); lay.push_back(l); mainc.push_back(0); site.push_back(r); }
  }
  int Q = c.size(); vector<double> A((size_t)Q * Q), LD((size_t)Q * Q), w(Q, 1.0);
  for (int i = 0; i < Q; i++) for (int j = 0; j < Q; j++) { double v = i == j ? log(s[i]) : log(abs(c[i] - c[j])); LD[(size_t)i * Q + j] = v; A[(size_t)i * Q + j] = -v; }
  { vector<double> A1 = A, d(Q, 0.0); if (!solve2(A1, w, d, Q)) return 1; } double sum = 0; for (double x : w) sum += x; for (double& x : w) x /= sum; double wmin = *min_element(w.begin(), w.end());
  vector<double> L(Q); double logN = log(1 / wmin) + Lmin; for (int i = 0; i < Q; i++) L[i] = Lmin + log(w[i] / wmin);
  vector<double> q1(Q, 1.0), q2(Q); for (int i = 0; i < Q; i++) q2[i] = beta[i] - L[i]; if (!solve2(A, q1, q2, Q)) return 1; A.clear(); A.shrink_to_fit();
  double mu = -1e300; for (int i = 0; i < Q; i++) mu = max(mu, (P["umin"] - q2[i]) / q1[i]); vector<long> u(Q); double S = 0; for (int i = 0; i < Q; i++) { u[i] = max(1L, lround(mu * q1[i] + q2[i])); S += u[i]; }
  printf("p=%d M=%d P0=%g X=%.4f descent=%g L=%g err=%g passive=%d theta=%g: clusters %d, log N=%.1f, log(1/min omega)=%.2f, unvisited leaves at the start %.3g\n", p, M, P0, X, dl, Lmin, err, passive, theta, Q, logN, log(1 / wmin), S); fflush(stdout);
  if (S > P["maxS"]) { printf("  too many steps\n"); return 0; }
  uniform_real_distribution<double> U(-1, 1); vector<double> T(Q, 0.0), W(Q), er(Q); vector<int> sec(Q, 0);
  for (int i = 0; i < Q; i++) { double t = 0; for (int j = 0; j < Q; j++) if (j != i) t -= u[j] * LD[(size_t)i * Q + j]; T[i] = t; er[i] = err * U(rng); }
  auto base = [&](int i) { double v = -beta[i] + er[i]; if (u[i] > 0) v += L[i] - u[i] * log(s[i]) - __builtin_popcountll((unsigned long long)(u[i] - 1)) * log(2.0); else v += log(2 * theta); if (sec[i]) v += sec[i] * log(2 * s[i] / abs(c[i])); return v; };
  for (int i = 0; i < Q; i++) W[i] = base(i) + T[i];
  vector<double> LS((size_t)p * M * Q); vector<int> mi; for (int j = 0; j < Q; j++) if (mainc[j]) mi.push_back(j); vector<int> pos(Q, -1); for (size_t a = 0; a < mi.size(); a++) { pos[mi[a]] = a; for (int i = 0; i < Q; i++) LS[a * Q + i] = i == mi[a] ? 0 : log(abs(1.0 - c[i] / c[mi[a]])); }
  int ns = 0, wrong = 0, notex = 0, cl = -1; double maxosc = 0, ysum = 0; long steps = 0; vector<string> logs; double y0 = 0, yend = 0; vector<long> unv(M + 1, 0); for (int i = 0; i < Q; i++) unv[lay[i] + 1] += u[i];
  while (ns < p * M) {
    int J = 0; double bw = -1e300; for (int i = 0; i < Q; i++) if (W[i] > bw) { bw = W[i]; J = i; }
    steps++;
    const double* row;
    if (u[J] > 0) { u[J]--; unv[lay[J] + 1]--; row = &LD[(size_t)J * Q]; double keep = T[J]; double *t = T.data(), *ww = W.data(); for (int i = 0; i < Q; i++) { t[i] += row[i]; ww[i] += row[i]; } T[J] = keep; }
    else {
      ns++; int el = (ns - 1) / p; bool good = mainc[J] && !sec[J] && lay[J] == el;
      if (!good) { wrong++; if (wrong <= 8) { char bf[256]; snprintf(bf, 256, "    deviation: no. %d (expected layer %d): layer %d main %d site %d, second nodes there before: %d", ns, el, lay[J], mainc[J], site[J], sec[J]); logs.push_back(bf); } }
      long rest = 0; for (int l = 0; l <= min(M, el + 2); l++) rest += unv[l]; if (rest) notex++;
      // oscillation of v = potential of the unvisited leaves over the clusters of the layers <= el+1: T - Pi^{(own site)}
      if (el != cl || ns % p == p / 2) { double lo = 1e300, hi = -1e300; for (int i = 0; i < Q; i++) if (lay[i] <= el + 1) { double t = 0; for (int j = 0; j < Q; j++) if (j != i && u[j] > 0) t -= u[j] * LD[(size_t)i * Q + j]; lo = min(lo, t); hi = max(hi, t); } maxosc = max(maxosc, hi - lo);
        if (el != cl && P["verbose"] > 0) { printf("  non-first visit no. %d (cluster layer %d): oscillation of v on the layers <= %d: %.3f; unvisited leaves by layer:", ns, lay[J], el + 1, hi - lo); for (int l = 0; l <= M; l++) printf(" %ld", unv[l]); printf("\n"); fflush(stdout); } cl = el; }
      if (ns == 1) y0 = bw; if (ns == p * M) { yend = bw; double ce = -beta[0] + T[0]; printf("  level of the centre minus level at the end (= log(||w_n||/|w_n'|)-log(1/delta_0), without log(2 theta)): %.2f; descent*M=%.2f\n", bw - log(2 * theta) - ce, dl * M); }
      sec[J]++; if (mainc[J]) { row = &LS[(size_t)pos[J] * Q]; for (int i = 0; i < Q; i++) { T[i] += row[i]; W[i] += row[i]; } }
      else { for (int i = 0; i < Q; i++) if (i != J) { double v = LD[(size_t)J * Q + i] - log(abs(c[J]) + 1e-300 > 0 && abs(c[J]) > 0 ? abs(c[J]) : rad[0]); T[i] += v; W[i] += v; } }
    }
    er[J] = err * U(rng); W[J] = base(J) + T[J];
  }
  for (auto& x : logs) printf("%s\n", x.c_str());
  printf("  %d non-first visits: %d deviations from the order of Proposition 8, %d of them with an unvisited leaf in a layer <= lambda+1; largest oscillation of v seen %.3f; steps %ld, %.0f s\n", ns, wrong, notex, maxosc, steps, (double)(clock() - T0) / CLOCKS_PER_SEC);
  return 0;
}
