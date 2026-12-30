// Curated by Paata Ivanisvili
// Hostile audit no. 2 of n162_U: independent simulation of the exact greedy (Leja) process on a small copy of the set K of Section 3.
// Geometry: p sites per layer on the arc with gap (Lemma 3), M layers, quotient X = 1+P0/p, main clusters of radius eps*d(c), central cluster,
// optionally one passive cluster next to every site (offset d(c)/10, as a tree with G = 1).
// Leaves: solutions of log Q(z) - log h_I(z) = 2 pi i l + s*theta, s in {-1,0,1} (three candidate points per leaf), Q = const*prod (z-c_I)^{D_I}.
// The potential is split into a near field (nodes in the same cluster, exact) and a far field (Taylor polynomial of degree TT at c_I, radius/distance <= 0.05,
// error < 1e-9); cluster maxima are kept with rigorous upper bounds, so the process is the exact greedy process up to rounding.
// Tests: (T1) balance -log|w'(x_i)| = -log|h_I(x_i)| + log delta_I + O(1) (Lemma 7, main term);
//        (T2) order of the visits that are not first visits (Proposition 8);  (T3) exhaustion of the layers <= lambda+1;  (T4) depth of the centre (Proposition 10).
// tau < 1: quasi-Leja choice; adv=1: takes, if possible, a visited leaf outside the plan with |w_t| >= tau*max.
// Compile: g++ -O3 -march=native -ffast-math -fopenmp-simd greedy_layers_fast.cpp -o greedy_layers_fast -lmvec -lm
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
static const int TT = 6;

static bool solve_gen(vector<double>&A, vector<double>&b, int n) {
  for (int k = 0; k < n; k++) {
    int piv = k; for (int i = k + 1; i < n; i++) if (fabs(A[(size_t)i * n + k]) > fabs(A[(size_t)piv * n + k])) piv = i;
    if (piv != k) { for (int j = k; j < n; j++) swap(A[(size_t)k * n + j], A[(size_t)piv * n + j]); swap(b[k], b[piv]); }
    double d = A[(size_t)k * n + k]; if (d == 0) return false;
    for (int i = k + 1; i < n; i++) { double f = A[(size_t)i * n + k] / d; if (f == 0) continue; double *pi = &A[(size_t)i * n], *pk = &A[(size_t)k * n];
      #pragma omp simd
      for (int j = k; j < n; j++) pi[j] -= f * pk[j];
      b[i] -= f * b[k]; }
  }
  for (int i = n - 1; i >= 0; i--) { double s = b[i]; for (int j = i + 1; j < n; j++) s -= A[(size_t)i * n + j] * b[j]; b[i] = s / A[(size_t)i * n + i]; }
  return true;
}

int main(int argc, char** argv) {
  map<string, double> P = {{"p",32},{"M",5},{"P0",12},{"descent",1.0},{"g0",2.0},{"eps",0.002},{"eps0",0.02},{"Dmin",20},{"theta",0.03},{"start",-1},{"passive",0},{"gp",2.0},{"tau",1.0},{"adv",0},{"seed",1},{"extra",10},{"verbose",1},{"maxN",3000000},{"gapfac",2.0},{"nogap",0}};
  for (int i = 1; i < argc; i++) { char* e = strchr(argv[i], '='); if (!e) { printf("bad option %s\n", argv[i]); return 1; } string k(argv[i], e - argv[i]); if (!P.count(k)) { printf("unknown %s\n", k.c_str()); return 1; } P[k] = atof(e + 1); }
  int p = P["p"], M = P["M"]; double P0 = P["P0"], dl = P["descent"], g0 = P["g0"], eps = P["eps"], eps0 = P["eps0"], Dmin = P["Dmin"], theta = P["theta"], tau = P["tau"]; int passive = P["passive"], adv = P["adv"];
  mt19937_64 rng((unsigned long long)P["seed"]); clock_t T0 = clock();
  double al = P["gapfac"] / sqrt((double)p), b = cos(al / 2), X = 1 + P0 / p; if (P["nogap"] > 0) b = 1;
  vector<cd> Lam(p); vector<double> dr(p);
  for (int r = 0; r < p; r++) { double th = PI * (r + .5) / p, t = 2 * acos(b * cos(th)); Lam[r] = polar(1.0, t); dr[r] = sin(th) / (p * sin(t / 2)); }
  vector<double> rad(M); for (int l = 0; l < M; l++) rad[l] = pow(X, l - M);
  auto logP = [&](int l, cd z) { double s = 0; for (int r = 0; r < p; r++) s += log(abs(1.0 - z / (rad[l] * Lam[r]))); return s; };
  double worst = 1e9; for (int j = 0; j < p; j++) { double lu = 0; for (int r = 0; r < p; r++) if (r != j) lu += log(abs(Lam[j] - Lam[r])); worst = min(worst, lu + log(X - 1)); }
  vector<cd> c; vector<double> s, beta; vector<int> lay, mainc, site;
  c.push_back(0); s.push_back(eps0 * rad[0]); beta.push_back(g0); lay.push_back(-1); mainc.push_back(0); site.push_back(-1);
  for (int l = 0; l < M; l++) for (int r = 0; r < p; r++) {
    cd q = rad[l] * Lam[r]; double be = -dl * l; for (int k = 0; k < l; k++) be += logP(k, q);
    c.push_back(q); s.push_back(eps * rad[l] * dr[r]); beta.push_back(be); lay.push_back(l); mainc.push_back(1); site.push_back(r);
    if (passive) { cd q2 = q + 0.1 * rad[l] * dr[r]; double best = -1e300, full = 0;
      for (int k = 0; k < M; k++) for (int rep = 0; rep < 3; rep++) {
        vector<double> lu(p, 0.0); vector<char> in(p, 0); double add = 0; uniform_real_distribution<double> U(0, rep == 0 ? 1e-9 : 1.0);
        for (int m = 0; m < p; m++) {
          double mx = -1e300; for (int j = 0; j < p; j++) if (!in[j]) mx = max(mx, lu[j]);
          best = max(best, -dl * k - mx + full + add + 0.3 * dl * abs(k - l)); int ch = -1; double bs = -1e300;
          for (int j = 0; j < p; j++) if (!in[j]) { double sc = lu[j] + U(rng) * 2; if (rep == 2 && k == l) sc = -fabs((double)((j - r + p) % p)); if (sc > bs) { bs = sc; ch = j; } }
          in[ch] = 1; add += log(abs(1.0 - q2 / (rad[k] * Lam[ch]))); for (int j = 0; j < p; j++) if (j != ch) lu[j] += log(abs(Lam[j] - Lam[ch]));
        }
        if (rep == 2) full += add;
      }
      c.push_back(q2); s.push_back(eps * rad[l] * dr[r]); beta.push_back(best + P["gp"]); lay.push_back(l); mainc.push_back(0); site.push_back(r); }
  }
  int Q = c.size(); vector<double> A((size_t)Q * Q), w(Q, 1.0);
  for (int i = 0; i < Q; i++) for (int j = 0; j < Q; j++) A[(size_t)i * Q + j] = i == j ? -log(s[i]) : -log(abs(c[i] - c[j]));
  vector<double> A2 = A, qb = beta;                       // charges with potential beta_I (so that the rounding errors are not biased)
  if (!solve_gen(A, w, Q) || !solve_gen(A2, qb, Q)) { printf("singular\n"); return 1; } A.clear(); A.shrink_to_fit(); A2.clear(); A2.shrink_to_fit();
  double sum = 0; for (double x : w) sum += x; double F0 = 1 / sum; for (double& x : w) x *= F0;
  double N0 = 0; for (int i = 0; i < Q; i++) N0 = max(N0, (Dmin - qb[i]) / w[i]); vector<long> D(Q); long N = 0; for (int i = 0; i < Q; i++) { D[i] = max(1L, lround(N0 * w[i] + qb[i])); N += D[i]; }
  printf("p=%d M=%d P0=%g X=%.4f alpha=%.3f%s descent=%g g0=%g eps=%g theta=%g Dmin=%g passive=%d tau=%g adv=%d start=%g seed=%g: worst gain of a layer %.3f, clusters %d, N=%ld, log N=%.2f, omega(centre)=%.3e\n", p, M, P0, X, al, P["nogap"] > 0 ? " (NO GAP)" : "", dl, g0, eps, theta, Dmin, passive, tau, adv, P["start"], P["seed"], worst, Q, N, log((double)N), w[0]);
  { vector<double> m(M + 1, 0), mx(M + 1, 0), mn(M + 1, 1e18); vector<int> n(M + 1, 0); for (int i = 0; i < Q; i++) { int l = lay[i] + 1; m[l] += D[i]; n[l]++; mx[l] = max(mx[l], (double)D[i]); mn[l] = min(mn[l], (double)D[i]); } printf("  D_I by layer (min/mean/max):"); for (int l = 0; l <= M; l++) printf(" [%d] %.0f/%.0f/%.0f", l - 1, mn[l], m[l] / n[l], mx[l]); printf("\n"); fflush(stdout); }
  if (N > P["maxN"]) { printf("  N too large\n"); return 0; }
  double logC = N0 * F0; /* potential of the charges N0*w+qb on the discs is N0*F0+beta_I */ const int NC = 3; double off[NC] = {-1, 0, 1};
  vector<long> first(Q + 1, 0); for (int i = 0; i < Q; i++) first[i + 1] = first[i] + D[i];
  vector<double> px(N * NC), py(N * NC); vector<int> cl(N); vector<double> hv(N), del(N); vector<double> rho(Q, 0.0); int bad = 0;
  for (int I = 0; I < Q; I++) {
    const int T = 18; cd mom[T + 1], mi[T + 1]; double K = logC + beta[I]; for (int m = 0; m <= T; m++) mom[m] = mi[m] = 0;
    for (int J = 0; J < Q; J++) if (J != I) { K += D[J] * log(abs(c[I] - c[J])); cd e = 1.0 / (c[J] - c[I]), q = 1; for (int m = 1; m <= T; m++) { q *= e; mom[m] -= (double)D[J] * q / (double)m; } }
    for (int l = 0; l < lay[I]; l++) for (int r = 0; r < p; r++) { cd e = 1.0 / (rad[l] * Lam[r] - c[I]), q = 1; for (int m = 1; m <= T; m++) { q *= e; mi[m] -= q / (double)m; } }
    long n = D[I]; double sc = s[I]; for (int m = 1; m <= T; m++) { double f = pow(sc, m); mom[m] *= f; mi[m] *= f; } // variable h = (z-c_I)/s_I
    double Ks = K + n * log(sc);
    for (long l = 0; l < n; l++) for (int a = 0; a < NC; a++) {
      cd rhs(off[a] * theta, 2 * PI * l), ze = (rhs - Ks) / (double)n; double st = 1;
      for (int it = 0; it < 100 && st > 1e-15; it++) { cd h = exp(ze), G = (double)n * ze + Ks - rhs, dG = n, q = 1; for (int m = 1; m <= T; m++) { q *= h; G += (mom[m] + mi[m]) * q; dG += (double)m * (mom[m] + mi[m]) * q; } cd step = G / dG; ze -= step; st = abs(step); }
      if (st > 1e-12) bad++;
      cd h = exp(ze); long id = first[I] + l; px[id * NC + a] = sc * h.real(); py[id * NC + a] = sc * h.imag(); cl[id] = I; rho[I] = max(rho[I], sc * abs(h)); // coordinates relative to c_I (no loss of precision)
      if (a == 1) { cd q = 1, s1 = 0; for (int m = 1; m <= T; m++) { q *= h; s1 += mi[m] * q; } hv[id] = beta[I] + s1.real(); del[id] = sc * abs(h) / n; }
    }
  }
  if (bad) printf("  Newton: %d failures\n", bad);
  auto logdist = [&](long a, long b2) { int I = cl[a / NC], J = cl[b2 / NC]; if (I == J) { double u = px[a] - px[b2], v = py[a] - py[b2]; return .5 * log(u * u + v * v); } return log(abs(c[I] - c[J] + cd(px[a] - px[b2], py[a] - py[b2]))); };
  { int m = min(N, 300L); double lo = 1e300, hi = -1e300; uniform_int_distribution<long> U(0, N - 1);
    for (int a = 0; a < m; a++) { long i = U(rng); double S = 0; for (long j = 0; j < N; j++) if (j != i) S -= logdist(i * NC + 1, j * NC + 1); double e = S - hv[i] - log(del[i]); lo = min(lo, e); hi = max(hi, e); }
    { double a1 = 1e300, a2 = 0; for (int I = 0; I < Q; I++) { a1 = min(a1, rho[I] / s[I]); a2 = max(a2, rho[I] / s[I]); } printf("  radius of the cluster / s_I in [%.3f,%.3f]\n", a1, a2); }
    printf("  (T1) spread of -log|w'(x_i)|-(-log|h_I(x_i)|+log delta_I) over %d random leaves: %.3f\n", m, hi - lo); fflush(stdout); }
  // greedy process with near and far fields
  long steps = N + (long)p * M + (long)P["extra"]; vector<double> L(N * NC, 0.0); vector<int> cnt(N, 0); vector<long> order; order.reserve(steps + 1);
  vector<cd> far((size_t)Q * (TT + 1), 0.0), ref((size_t)Q * (TT + 1), 0.0); vector<double> mx(Q, 0.0); vector<long> am(Q, 0); vector<double> ub(Q, 0.0);
  auto evalc = [&](int J) { // exact maximum of the cluster J with the present far field
    double a0 = far[(size_t)J * (TT + 1)].real(); double ar[TT + 1], ai[TT + 1]; for (int m = 1; m <= TT; m++) { ar[m] = far[(size_t)J * (TT + 1) + m].real(); ai[m] = far[(size_t)J * (TT + 1) + m].imag(); }
    double best = -1e300; long bi = -1; const double *X_ = px.data(), *Y_ = py.data(), *L_ = L.data(); long lo = first[J] * NC, hi = first[J + 1] * NC;
    #pragma omp simd reduction(max:best)
    for (long i = lo; i < hi; i++) { double x = X_[i], y = Y_[i], re = ar[TT], im = ai[TT]; for (int m = TT - 1; m >= 1; m--) { double r2 = re * x - im * y + ar[m], i2 = re * y + im * x + ai[m]; re = r2; im = i2; } double v = L_[i] + re * x - im * y; best = v > best ? v : best; }
    for (long i = lo; i < hi; i++) { double x = X_[i], y = Y_[i], re = ar[TT], im = ai[TT]; for (int m = TT - 1; m >= 1; m--) { double r2 = re * x - im * y + ar[m], i2 = re * y + im * x + ai[m]; re = r2; im = i2; } double v = L_[i] + re * x - im * y; if (v >= best - 1e-13 * (1 + fabs(best))) { bi = i; break; } }
    mx[J] = best + a0; am[J] = bi; ub[J] = mx[J]; for (int m = 0; m <= TT; m++) ref[(size_t)J * (TT + 1) + m] = far[(size_t)J * (TT + 1) + m]; };
  long cur; int sm = P["start"]; uniform_int_distribution<long> UI(0, N * NC - 1); if (sm == -1) cur = UI(rng); else if (sm == -2) cur = first[0] * NC; else cur = first[min(sm, Q - 1)] * NC;
  vector<long> unv(M + 1, 0); for (long i = 0; i < N; i++) unv[lay[cl[i]] + 1]++;
  int nsec = 0, wrong = 0, wrongex = 0, curlayer = -1; vector<char> done(Q, 0); double dmin = 0, dmax = 0; long nfin = -1; vector<string> logs; long evals = 0; double curmax = 0;
  vector<long> unvc(D.begin(), D.end());
  for (long t = 0; t < steps; t++) {
    long lf = cur / NC; int I = cl[lf];
    if (cnt[lf] > 0) {
      nsec++; int el = (nsec - 1) / p; bool good = mainc[I] && !done[I] && cnt[lf] == 1 && lay[I] == el;
      if (nsec <= p * M) {
        if (!good) { wrong++; if (wrong <= 10) { char bf[400]; snprintf(bf, 400, "    deviation: non-first visit no. %d (expected layer %d): cluster layer %d main %d site %d, second node there before: %d, visit no. %d of the leaf, unvisited leaves in this cluster %ld, t=%ld", nsec, el, lay[I], mainc[I], site[I], (int)done[I], cnt[lf] + 1, unvc[I], t); logs.push_back(bf); } }
        if (el != curlayer) { curlayer = el; if (P["verbose"] > 0) { printf("  non-first visit no. %d at t=%ld: cluster layer %d; unvisited leaves by layer:", nsec, t, lay[I]); for (int l = 0; l <= M; l++) printf(" %ld", unv[l]); printf("\n"); fflush(stdout); } }
        long rest = 0; for (int l = 0; l <= min(M, el + 2); l++) rest += unv[l]; if (rest > 0) wrongex++;
      }
      if (nsec == p * M) { nfin = t; dmin = 1e300; dmax = -1e300; for (long k = 0; k < t; k++) if (cl[order[k] / NC] == 0) { double S = 0; for (long j = 0; j < t; j++) if (j != k) S += logdist(order[k], order[j]); dmin = min(dmin, curmax - S); dmax = max(dmax, curmax - S); } }
      done[I] = 1;
    } else { unv[lay[I] + 1]--; unvc[I]--; }
    cnt[lf]++; order.push_back(cur);
    double x = px[cur], y = py[cur]; cd z = c[I] + cd(x, y);
    { double *X_ = px.data(), *Y_ = py.data(), *L_ = L.data(); long lo = first[I] * NC, hi = first[I + 1] * NC;
      #pragma omp simd
      for (long i = lo; i < hi; i++) { double u = X_[i] - x, v = Y_[i] - y; L_[i] += .5 * log(u * u + v * v + 1e-300); } }
    double best = -1e300;
    for (int J = 0; J < Q; J++) if (J != I) { cd e = 1.0 / (c[J] - z), q = 1; cd* f = &far[(size_t)J * (TT + 1)]; cd* rf = &ref[(size_t)J * (TT + 1)]; f[0] += log(abs(c[J] - z)); double sg = 1, d = 0, rp = 1; for (int m = 1; m <= TT; m++) { q *= e; f[m] += sg / m * q; sg = -sg; rp *= rho[J]; cd df = f[m] - rf[m]; d += (fabs(df.real()) + fabs(df.imag())) * rp; } ub[J] = mx[J] + f[0].real() - rf[0].real() + d + 1e-12; }
    evalc(I); best = mx[I]; long bi = am[I]; evals++;
    double thr = tau < 1 ? log(tau) : 0;
    while (true) { int bj = -1; double bu = best + 1e-11; for (int J = 0; J < Q; J++) if (ub[J] > bu && ub[J] > mx[J] + 0 - 1e300) { bool fresh = true; cd* f = &far[(size_t)J * (TT + 1)]; cd* rf = &ref[(size_t)J * (TT + 1)]; for (int m = 0; m <= TT; m++) if (f[m] != rf[m]) { fresh = false; break; } if (!fresh) { bu = ub[J]; bj = J; } } if (bj < 0) break; evalc(bj); evals++; if (mx[bj] > best) { best = mx[bj]; bi = am[bj]; } }
    if (tau < 1 && adv == 1) { // adversarial quasi-Leja choice: any admissible point in a visited leaf that is outside the plan
      for (int J = 0; J < Q; J++) if (ub[J] >= best + thr) { if (mainc[J] && !done[J] && lay[J] <= nsec / p) continue; evalc(J); if (mx[J] < best + thr) continue; cd* f = &far[(size_t)J * (TT + 1)]; bool found = false; for (long i = first[J] * NC; i < first[J + 1] * NC; i++) if (cnt[i / NC] > 0) { cd zz(px[i], py[i]), v = f[TT]; for (int m = TT - 1; m >= 1; m--) v = v * zz + f[m]; double val = L[i] + (v * zz).real() + f[0].real(); if (val >= best + thr) { bi = i; found = true; break; } } if (found) break; } }
    if (tau < 1 && adv == 2) { vector<long> cand; for (int J = 0; J < Q; J++) if (ub[J] >= best + thr) { evalc(J); if (mx[J] >= best + thr) cand.push_back(am[J]); } uniform_int_distribution<long> U(0, (long)cand.size() - 1); if (!cand.empty()) bi = cand[U(rng)]; }
    curmax = best; cur = bi;
  }
  for (auto& s1 : logs) printf("%s\n", s1.c_str());
  printf("  (T2) first %d non-first visits: %d deviations from the order of Proposition 8; (T3) non-first visits at which a leaf of a layer <= lambda+1 was unvisited: %d\n", p * M, wrong, wrongex);
  if (nfin >= 0) printf("  (T4) n=%ld, log n=%.2f: log(||w_n||/|w_n'(x_k)|) for the nodes of the centre in [%.2f,%.2f]; log(1/delta_0)=%.2f; sum: [%.2f,%.2f]; descent*M=%.2f; (evaluations per step %.1f, %.0f s)\n", nfin, log((double)nfin), dmin, dmax, log(D[0] / s[0]), dmin + log(D[0] / s[0]), dmax + log(D[0] / s[0]), dl * M, (double)evals / steps, (double)(clock() - T0) / CLOCKS_PER_SEC);
  fflush(stdout); return 0;
}
