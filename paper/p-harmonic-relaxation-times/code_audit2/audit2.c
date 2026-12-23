/* Curated by Paata Ivanisvili
   Paper audit 2 of paper/p-harmonic-relaxation-times: numerical tests (evidence only).
   gcc -O2 -o audit2 audit2.c -lm ;  ./audit2 <test> <seed> <repetitions>
   1 stability (Prop. 4.1, 5.1, p = infinity) and the steps (4.9), (4.12), (4.15);  2 Lemmas 3.1 and 7.1;
   3 Lemmas 8.1, 8.2 for several orders;  4 a path, adversarial orders (Prop. 8.3);  5 sweeps (Theorem 5);
   6 p = 2 (Theorem 4);  7 one-step inequality in the proof of Prop. 7.2;  8 p = infinity, random order;
   9 optional part: the graphs that answer the question of Gan, Peres and Zuo (|I||E|diam);  10 optional part: h = 0, stability with r|E|;
   11 optional part: p = infinity, stability with lambda (1 + log(1 + d_u)) on structured graphs. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MX 200
#define INFP 1e9                       /* code for p = infinity */
typedef struct { int n, N, m; int deg[MX], di[MX], nb[MX][MX]; double D; } Graph;
static unsigned long long S = 88172645463325252ULL;
static double U(void) { S ^= S << 13; S ^= S >> 7; S ^= S << 17; return (S >> 11) * (1.0 / 9007199254740992.0); }
static int R(int k) { int x = (int)(U() * k); return x < k ? x : k - 1; }
static double phi(double x, double p) { return x > 0 ? pow(x, p - 1) : x < 0 ? -pow(-x, p - 1) : 0; }
static void init(Graph *G, int n, int N) { memset(G, 0, sizeof *G); G->n = n; G->N = N; }
static void edge(Graph *G, int a, int b) {
  if (a == b || (a >= G->n && b >= G->n)) return;
  for (int i = 0; i < G->deg[a]; i++) if (G->nb[a][i] == b) return;
  G->nb[a][G->deg[a]++] = b; G->nb[b][G->deg[b]++] = a; G->m++;
}
static int finish(Graph *G) {          /* average inner degree; every vertex connected to B ? */
  int ei = 0, st[MX], k = 0, seen[MX] = {0}, c = 0;
  for (int u = 0; u < G->n; u++) { G->di[u] = 0; for (int i = 0; i < G->deg[u]; i++) if (G->nb[u][i] < G->n) G->di[u]++; ei += G->di[u]; }
  G->D = fmax(1.0, (double)ei / G->n);
  for (int b = G->n; b < G->N; b++) { st[k++] = b; seen[b] = 1; }
  while (k) { int x = st[--k]; c++; for (int i = 0; i < G->deg[x]; i++) { int y = G->nb[x][i]; if (!seen[y]) { seen[y] = 1; st[k++] = y; } } }
  return c == G->N;
}
static void randgraph(Graph *G, int nmax) {
  do {
    int n = 1 + R(nmax), nb = 1 + R(2 * n); double a[4] = {0.1, 0.3, 0.6, 1.0}, pi = a[R(4)], pb = 0.4 * U() * U();
    init(G, n, n + nb);
    for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (U() < pi) edge(G, i, j);
    for (int i = 0; i < n; i++) for (int b = n; b < n + nb; b++) if (U() < pb) edge(G, i, b);
    if (U() < 0.7) for (int i = 0; i + 1 < n; i++) edge(G, i, i + 1);
    for (int b = n; b < n + nb; b++) if (!G->deg[b]) edge(G, U() < 0.5 ? 0 : R(n), b);
  } while (!finish(G));
}
static void gamma1(Graph *G, int m, int L) {
  int n = m + L - 1; init(G, n, n + 1);
  for (int i = 0; i < m; i++) for (int j = 0; j < i; j++) edge(G, i, j);
  int a = 0; for (int k = 1; k <= L; k++) { int b = k < L ? m + k - 1 : n; edge(G, a, b); a = b; } finish(G);
}
static void gamma2(Graph *G, int m, int L) {
  int n = m + 2 * L - 2; init(G, n, n + 2);
  for (int i = 0; i < m; i++) for (int j = 0; j < i; j++) edge(G, i, j);
  int a = 0; for (int k = 1; k <= L; k++) { int b = k < L ? m + k - 1 : n; edge(G, a, b); a = b; }
  a = 0; for (int k = 1; k <= L; k++) { int b = k < L ? m + L - 1 + k - 1 : n + 1; edge(G, a, b); a = b; } finish(G);
}
static double mean(const Graph *G, const double *f, int u, double p) {
  double lo = 1e300, hi = -1e300, s = 0; int d = G->deg[u];
  for (int i = 0; i < d; i++) { double x = f[G->nb[u][i]]; s += x; if (x < lo) lo = x; if (x > hi) hi = x; }
  if (p == 2) return s / d;
  if (p == INFP || d <= 2) return 0.5 * (lo + hi);
  double w = hi - lo; if (w < 1e-15) return 0.5 * (lo + hi);
  double a = lo, b = hi;
  for (int k = 0; k < 52 && b - a > 1e-15 * (1 + fabs(a)) * 0.1; k++) {
    double y = 0.5 * (a + b), v = 0; for (int i = 0; i < d; i++) v += phi((y - f[G->nb[u][i]]) / w, p);
    if (v > 0) b = y; else a = y;
  }
  return 0.5 * (a + b);
}
/* F = M F + s on I, boundary values fixed: monotone iteration accelerated by damped Newton */
static int solve(const Graph *G, double *F, const double *s, double p) {
  int n = G->n; static double J[MX][MX + 1]; double MF[MX], best = 1e300;
  for (int it = 0; it < 3000; it++) {
    double r = 0; for (int u = 0; u < n; u++) { MF[u] = mean(G, F, u, p); r = fmax(r, fabs(F[u] - MF[u] - s[u])); }
    if (r < 1e-13) return 1; if (r < best) best = r;
    int newton = (p != INFP) && (it % 4 != 3);
    if (newton) {
      for (int u = 0; u < n; u++) {
        double w[MX], t = 0; for (int v = 0; v <= n; v++) J[u][v] = 0; J[u][u] = 1; J[u][n] = F[u] - MF[u] - s[u];
        double sc = 0; for (int i = 0; i < G->deg[u]; i++) sc = fmax(sc, fabs(MF[u] - F[G->nb[u][i]]));
        for (int i = 0; i < G->deg[u]; i++) { double x = fabs(MF[u] - F[G->nb[u][i]]) / (sc + 1e-300) + 1e-7; w[i] = pow(x, p - 2); t += w[i]; }
        for (int i = 0; i < G->deg[u]; i++) if (G->nb[u][i] < n) J[u][G->nb[u][i]] -= w[i] / t;
      }
      for (int c = 0; c < n; c++) {
        int q = c; for (int i = c + 1; i < n; i++) if (fabs(J[i][c]) > fabs(J[q][c])) q = i;
        if (fabs(J[q][c]) < 1e-14) { newton = 0; break; }
        if (q != c) for (int k = c; k <= n; k++) { double t = J[c][k]; J[c][k] = J[q][k]; J[q][k] = t; }
        for (int i = 0; i < n; i++) if (i != c && J[i][c] != 0) { double t = J[i][c] / J[c][c]; for (int k = c; k <= n; k++) J[i][k] -= t * J[c][k]; }
      }
      if (newton) {
        double g[MX], t = 1; int ok = 0; memcpy(g, F, sizeof(double) * G->N);
        for (; t > 1e-4; t *= 0.5) {
          for (int u = 0; u < n; u++) g[u] = F[u] - t * J[u][n] / J[u][u];
          double r2 = 0; for (int u = 0; u < n; u++) r2 = fmax(r2, fabs(g[u] - mean(G, g, u, p) - s[u]));
          if (r2 < r * (1 - 0.2 * t)) { ok = 1; break; }
        }
        if (ok) { memcpy(F, g, sizeof(double) * n); continue; }
      }
    }
    for (int k = 0; k < 6; k++) for (int u = 0; u < n; u++) { int x = k & 1 ? n - 1 - u : u; F[x] = mean(G, F, x, p) + s[x]; }
  }
  return best < 1e-10;
}
static double th(double p) { return p >= 3 ? 0 : (3 - p) / (p - 1); }

static void t1(int rep) {
  double ps[8] = {2, 2.3, 3, 4.5, INFP, 1.2, 1.5, 1.8};
  int only = getenv("PQ") ? atoi(getenv("PQ")) : -1;
  for (int q = 0; q < 8; q++) {
    if (only >= 0 && q != only) continue;
    double p = ps[q], mx = 0, m9 = 0, m12 = 0, m15 = 0; int bad = 0, cnt = 0;
    for (int r = 0; r < rep; r++) {
      Graph G; double h[MX], F[MX], s[MX] = {0};
      if (r % 6 == 5) { int k = 4 + R(10); gamma1(&G, k, 2 + R(8)); } else randgraph(&G, 13);
      int n = G.n, kind = R(3);
      for (int v = 0; v < G.N; v++) h[v] = v < n ? 0.5 : kind == 0 ? U() : kind == 1 ? (double)R(2) : 0.0;
      if (!solve(&G, h, s, p)) { bad++; continue; }
      double lam = pow(10, -5 * U()), full = U() < 0.6;
      if (p < 2) lam = pow(0.5 / (n * n * G.D), 1 / (p - 1)) * pow(10, 2 * U() / (p - 1));
      for (int u = 0; u < n; u++) s[u] = full ? lam : lam * (U() < 0.3 ? 1 : U() < 0.5 ? 0 : U());
      if (p == INFP) for (int u = 0; u < n; u++) s[u] *= 1 + log(1 + G.di[u]);
      memcpy(F, h, sizeof F); for (int u = 0; u < n; u++) F[u] += lam;
      if (!solve(&G, F, s, p)) { bad++; continue; }
      double g = 0; for (int u = 0; u < n; u++) { g = fmax(g, F[u] - h[u]); if (F[u] < h[u] - 1e-9) printf("  F < h ?? %g\n", F[u] - h[u]); }
      if (p < 2 && g > 1) continue; cnt++;
      double b = p >= 2 ? (double)n * n * pow(G.D, th(p)) * lam : pow(n, p) * G.D * pow(lam, p - 1);
      mx = fmax(mx, g / b);
      if (p > 2 && p < INFP) {        /* the chain of Step 3, 4, 5 */
        static double J[MX][MX], rho[MX][MX]; double io[MX] = {0}, sg[MX]; int ord[MX];
        for (int u = 0; u < G.N; u++) for (int v = 0; v < G.N; v++) J[u][v] = 0;
        for (int u = 0; u < G.N; u++) for (int i = 0; i < G.deg[u]; i++) { int v = G.nb[u][i]; if (F[u] > F[v] + 1e-13) J[u][v] = pow(F[u] - F[v], p - 1); }
        for (int u = 0; u < n; u++) { for (int v = 0; v < G.N; v++) io[u] += J[u][v]; sg[u] = io[u]; for (int v = 0; v < n; v++) sg[u] -= J[v][u]; ord[u] = u; }
        for (int i = 1; i < n; i++) for (int j = i; j > 0 && F[ord[j]] > F[ord[j - 1]]; j--) { int t = ord[j]; ord[j] = ord[j - 1]; ord[j - 1] = t; }
        for (int a = 0; a < n; a++) { int u = ord[a]; for (int y = 0; y < n; y++) rho[u][y] = 0; rho[u][u] = 1;
          for (int b2 = a + 1; b2 < n; b2++) { int y = ord[b2]; for (int x = 0; x < n; x++) if (io[x] > 0 && J[x][y] > 0) rho[u][y] += rho[u][x] * J[x][y] / io[x]; } }
        for (int y = 0; y < n; y++) if (io[y] > 0) {
          double t = 0; for (int u = 0; u < n; u++) if (io[u] > 0) t += sg[u] * rho[u][y]; m12 = fmax(m12, fabs(t / io[y] - 1));
          for (int k = 0; k + 1 < n; k++) { double a1 = F[ord[k]], a2 = F[ord[k + 1]]; if (a1 - a2 < 1e-12) continue; double c = 0.5 * (a1 + a2), z = 0;
            for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) if (J[u][v] > 0 && F[u] > c && F[v] < c) { double e = fmax(rho[u][y], rho[v][y]); z += J[u][v] * e * e; }
            m15 = fmax(m15, z / io[y]); } }
        /* effective resistance in the network a_e, compared with (4.9) */
        static double A[MX][MX + 1]; double tt = (p - 2) / (p - 1);
        for (int x = 0; x < n; x++) if (io[x] > 0 && (n < 9 || x == ord[0])) {
          for (int u = 0; u < n; u++) { for (int v = 0; v <= n; v++) A[u][v] = 0; A[u][n] = u == x; }
          for (int u = 0; u < n; u++) for (int i = 0; i < G.deg[u]; i++) { int v = G.nb[u][i]; double df = F[u] - F[v], dh = h[u] - h[v], a = fabs(df - dh) > 1e-11 ? (phi(df, p) - phi(dh, p)) / (df - dh) : 1 + pow(fabs(df), p - 2);
            A[u][u] += a; if (v < n) A[u][v] -= a; }
          int fine = 1;
          for (int c = 0; c < n; c++) { if (fabs(A[c][c]) < 1e-200) { fine = 0; break; } for (int i = 0; i < n; i++) if (i != c && A[i][c] != 0) { double t = A[i][c] / A[c][c]; for (int k = c; k <= n; k++) A[i][k] -= t * A[c][k]; } }
          if (!fine) continue; double Rx = A[x][n] / A[x][x], b9 = 0; for (int y = 0; y < n; y++) if (io[y] > 0) b9 += 2 * rho[x][y] * rho[x][y] * pow(io[y], -tt);
          m9 = fmax(m9, Rx / b9); }
      }
    }
    printf("stability p=%g: max (F-h)/bound without constant %.3f (%d cases, %d not solved)", p == INFP ? INFINITY : p, mx, cnt, bad);
    if (p > 2 && p < INFP) printf("; (4.9) %.3f<=1, (4.12) error %.1e, (4.15) %.3f<=5", m9, m12, m15);
    printf("\n"); fflush(stdout);
  }
}
static void t2(int rep) {
  double ps[5] = {2.05, 2.5, 3, 4, 8};
  for (int q = 0; q < 5; q++) { double p = ps[q], best = 0, F[40], cur = 0; int N = 0, A[400], B[400], k = 0;
    for (int r = 0; r < rep; r++) {
      double F2[40]; int N2 = N, A2[400], B2[400], k2 = 0;
      if (r % 3 || !N) { N2 = 2 + R(20); double e = pow(10, 1.5 * U() - 0.7), c = U(); int kd = R(4); double x = 0;
        for (int i = 0; i < N2; i++) { x += pow(U(), 8 * e); F2[i] = kd == 0 ? U() : kd == 1 ? x : kd == 2 ? R(1 + N2 / 2) : pow(i, e); }
        for (int i = 0; i < N2; i++) for (int j = 0; j < i; j++) if (U() < c && F2[i] != F2[j]) { A2[k2] = i; B2[k2++] = j; } }
      else { memcpy(F2, F, sizeof F); int z = R(N); F2[z] = U() < 0.3 ? F2[R(N)] : F2[z] + (U() - 0.5) * 0.3 * (fabs(F2[z]) + 0.01); int dr = R(k + 3);
        for (int i = 0; i < k; i++) if (i != dr && F2[A[i]] != F2[B[i]]) { A2[k2] = A[i]; B2[k2++] = B[i]; } }
      if (!k2) continue; double Q = 0, sm = 0;
      for (int a = 0; a < N2; a++) { double nx = 1e300, z = 0;            /* the levels between F2[a] and the next larger value */
        for (int i = 0; i < N2; i++) if (F2[i] > F2[a]) nx = fmin(nx, F2[i]); if (nx > 1e299) continue;
        for (int i = 0; i < k2; i++) { double x = fmin(F2[A2[i]], F2[B2[i]]), y = fmax(F2[A2[i]], F2[B2[i]]); if (x <= F2[a] && y >= nx) z += pow(y - x, p - 1); } Q = fmax(Q, z); }
      if (Q < 1e-250) continue;
      for (int i = 0; i < k2; i++) sm += pow(fabs(F2[A2[i]] - F2[B2[i]]), p - 2);
      double v = sm / (N2 * pow(fmax(1, (double)k2 / N2), th(p)) * pow(Q, (p - 2) / (p - 1)));
      best = fmax(best, v); if (r % 3 == 0 ? v > cur : v > cur * (1 + 0.1 * U())) { memcpy(F, F2, sizeof F); memcpy(A, A2, sizeof A); memcpy(B, B2, sizeof B); N = N2; k = k2; cur = v; } }
    printf("Lemma 3.1 p=%g: largest quotient %.3f (bound 8)\n", p, best); fflush(stdout); }
  double pp[8] = {1.1, 1.25, 1.5, 1.8, 2, 2.5, 4, 8};
  for (int q = 0; q < 8; q++) { double p = pp[q], need = 0;
    for (int r = 0; r < rep; r++) { int d = 1 + R(8), kd = R(3); double a[8], X[8], w[8], W = 0, lo = 1e300, hi = -1e300;
      for (int i = 0; i < d; i++) { a[i] = (2 * U() - 1) * pow(10, 6 * U() - 2); lo = fmin(lo, a[i]); hi = fmax(hi, a[i]); }
      for (int k = 0; k < 80; k++) { double m = 0.5 * (lo + hi), z = 0; for (int i = 0; i < d; i++) z += phi(a[i] - m, p); if (z > 0) lo = m; else hi = m; }
      for (int i = 0; i < d; i++) { a[i] -= 0.5 * (lo + hi); w[i] = pow(1 + fabs(a[i]), p - 2); W += w[i]; }
      for (int i = 0; i < d; i++) X[i] = kd == 0 ? (2 * U() - 1) * pow(10, 3 * U() - 1) : (U() < 0.4 ? pow(10, 6 * U() - 2) : -pow(10, 7 * U() - 2)); if (kd == 2) X[R(d)] = pow(10, 5 * U() - 2);
      lo = 1e300; hi = -1e300; for (int i = 0; i < d; i++) { lo = fmin(lo, X[i] - a[i]); hi = fmax(hi, X[i] - a[i]); }
      for (int k = 0; k < 120; k++) { double m = 0.5 * (lo + hi), z = 0; for (int i = 0; i < d; i++) z += phi(a[i] + m - X[i], p); if (z > 0) hi = m; else lo = m; }
      double Y = 0.5 * (lo + hi), k1 = 0.01; for (; k1 < 1e4; k1 *= 1.1) { double z = 0; for (int i = 0; i < d; i++) z += w[i] / W * exp(fmin(600, k1 * (X[i] - Y + 0.25))); if (z >= 1 - 1e-9) break; }
      need = fmax(need, k1); }
    printf("Lemma 7.1 p=%g: kappa needed in %d configurations: %.2f\n", p, rep, need); fflush(stdout); }
}
/* orders of updates: 0 random, 1 cyclic from B, 2 cyclic towards B, 3 greedy (largest change), 4 clique favoured */
static int pick(const Graph *G, const double *f, double p, int kind, long t, int m) {
  int n = G->n; if (kind == 0) return R(n); if (kind == 1) return n - 1 - t % n; if (kind == 2) return t % n;
  if (kind == 4) return U() < 0.8 ? R(m) : m + R(n - m);
  int b = 0; double d = -1; for (int u = 0; u < n; u++) { double x = fabs(f[u] - mean(G, f, u, p)); if (x > d) { d = x; b = u; } } return b;
}
static void t3(int rep) {
  double ps[5] = {1.3, 1.6, 2, 2.5, 4}; double w1 = 0, w2 = 0;
  for (int q = 0; q < 5; q++) for (int two = 0; two < 2; two++) for (int kind = 0; kind < 5; kind++) {
    double p = ps[q], f[MX]; Graph G; int m = 11 + R(6), L = 2 + R(12); if (two) gamma2(&G, m, L); else gamma1(&G, m, L);
    int n = G.n, m1 = m - 1, b = m1 / 5; for (int v = 0; v < G.N; v++) f[v] = 1; f[n] = two ? 0 : 0; if (two) f[n + 1] = 1;
    static double Y[200000]; int T = rep; if (T > 199999) T = 199999;
    for (int t = 0; t <= T; t++) {
      double y = 1e300, Q = 0; for (int v = 1; v < m; v++) y = fmin(y, f[v]); Y[t] = y;
      for (int i = 0; i < G.deg[0]; i++) if (G.nb[0][i] >= m) Q += phi(f[0] - f[G.nb[0][i]], p);
      double mu = pow(10 * (fmax(Q, 0) + 1e-15) / (m1 * (double)m1), 1 / (p - 1));   /* 1e-15: rounding error of Q */ int c = 0; for (int v = 1; v < m; v++) if (f[v] > y + mu + 1e-13) c++;
      if (Q < -1e-13 || y < f[0] - 1e-12 || c > m1 / 10.0) printf("  Lemma 8.1 violated: p=%g Q=%g c=%d\n", p, Q, c);
      w1 = fmax(w1, c / (m1 / 10.0)); if (t >= b && mu > 0) w2 = fmax(w2, (Y[t - b] - Y[t]) / mu);
      if (t >= b && Y[t - b] > Y[t] + mu + 1e-12) printf("  Lemma 8.2 violated: p=%g\n", p);
      int u = pick(&G, f, p, kind, t, m); f[u] = mean(&G, f, u, p); }
  }
  printf("Lemma 8.1: largest (number of high vertices)/(m'/10) = %.3f <= 1;  Lemma 8.2: largest (Y(t)-Y(t+b))/mu(t+b) = %.3f <= 1\n", w1, w2);
}
static void t4(void) {
  for (int n = 7; n <= 56; n *= 2) for (int kind = 0; kind < 4; kind++) { Graph G; init(&G, n, n + 1); for (int i = 0; i + 1 < n; i++) edge(&G, i, i + 1); edge(&G, 0, n); finish(&G);
    double f[MX], r1 = 0, r2 = 0; for (int v = 0; v < n; v++) f[v] = 1; f[n] = 0; long t = 0; double e = 0.5;
    while (e > 1e-6) { int u = kind == 1 ? (int)(t % n) : kind == 2 ? (int)(n - 1 - t % n) : pick(&G, f, 2, kind, t, n); f[u] = mean(&G, f, u, 2); t++;
      while (f[n - 1] <= e && e > 1e-6) { double z = t / (pow(n, 3) * log(1 / e)); if (r1 == 0) r1 = z; r2 = z; e *= 0.5; } }
    printf("path n=%d order %s: tau/(n^3 log(1/eps)) = %.3f (eps=1/2) ... %.3f (eps~1e-6)\n", n, kind == 0 ? "random" : kind == 1 ? "cyclic from B" : kind == 2 ? "cyclic to B" : "greedy", r1, r2); fflush(stdout); }
}
static void t5(int rep) {
  double ps[7] = {1.4, 1.7, 2, 2.4, 3, 5, INFP};
  for (int q = 0; q < 7; q++) { double p = ps[q], mx = 0; int done = 0;
    for (int r = 0; r < rep; r++) { Graph G; double h[MX], f[MX], s[MX] = {0}; if (r % 4 == 3) { int k = 3 + R(5); gamma1(&G, k, 2 + R(5)); } else randgraph(&G, p < 2 ? 6 : 10);
      int n = G.n; for (int v = 0; v < G.N; v++) h[v] = v < n ? 0.5 : R(2) ? U() : R(2); if (!solve(&G, h, s, p)) continue; memcpy(f, h, sizeof f);
      for (int v = 0; v < n; v++) f[v] = r % 2 ? 1 : 0; double eps = 0.5; long k = 0, lim = 40000;
      while (eps > 1e-3 && k < lim) { double e = 0; for (int v = 0; v < n; v++) e = fmax(e, fabs(f[v] - h[v]));
        while (e <= eps && eps > 1e-3) { double b = p >= 2 ? n * (double)n * pow(G.D, th(p)) * log(1 / eps) : pow(n, p / (p - 1)) * pow(G.D, 1 / (p - 1)) * pow(eps, -(2 - p) / (p - 1)); mx = fmax(mx, k / b); eps *= 0.5; }
        if (k & 1) for (int v = 0; v < n; v++) f[v] = mean(&G, f, v, p); else for (int v = n - 1; v >= 0; v--) f[v] = mean(&G, f, v, p); k++; }
      if (k < lim) done++; else { double b = p >= 2 ? n * (double)n * pow(G.D, th(p)) * log(1 / eps) : pow(n, p / (p - 1)) * pow(G.D, 1 / (p - 1)) * pow(eps, -(2 - p) / (p - 1)); mx = fmax(mx, k / b); } }
    printf("sweeps p=%g: max (number of sweeps)/(bound without constant) = %.3f (%d graphs)\n", p == INFP ? INFINITY : p, mx, done); fflush(stdout); }
}
static void t6(int rep) {
  double up = 0, low = 1e300;
  for (int r = 0; r < rep; r++) { Graph G; if (r % 3 == 2) gamma1(&G, 3 + R(8), 2 + R(8)); else randgraph(&G, 14); int n = G.n; if (n < 2) continue;
    double t[MX], s[MX]; for (int v = 0; v < G.N; v++) t[v] = 0; for (int v = 0; v < n; v++) s[v] = 1; if (!solve(&G, t, s, 2)) continue; double tb = 0; for (int v = 0; v < n; v++) tb = fmax(tb, t[v]);
    double sum[3] = {0}; int K = 60; for (int k = 0; k < K; k++) { double f[MX]; for (int v = 0; v < G.N; v++) f[v] = v < n; long T = 0; int j = 0; double e[3] = {0.5, 0.05, 0.001};
      while (j < 3) { int u = R(n); f[u] = mean(&G, f, u, 2); T++; double m = 0; for (int v = 0; v < n; v++) m = fmax(m, f[v]); while (j < 3 && m <= e[j]) sum[j++] += T; } }
    double e[3] = {0.5, 0.05, 0.001}; for (int j = 0; j < 3; j++) { double E = sum[j] / K; up = fmax(up, E / (n * (tb * log(1 / e[j]) + log(n)))); low = fmin(low, E / (0.25 * n * (tb + log(n)))); } }
  printf("p=2: E tau/(n(t_B log(1/eps)+log n)) <= %.3f;  E tau/(n(t_B+log n)/4) >= %.3f (>= 1 claimed)\n", up, low);
}
static void t7(int rep) {
  double ps[6] = {1.3, 1.6, 2, 2.5, 3, 5};
  for (int q = 0; q < 6; q++) { double p = ps[q], w[4] = {-1e300, -1e300, -1e300, -1e300}, ks[4] = {2, 4, 6, 10};
    for (int r = 0; r < rep; r++) { Graph G; double h[MX], F[MX], s[MX] = {0}, f[MX]; randgraph(&G, 9); int n = G.n; for (int v = 0; v < G.N; v++) h[v] = v < n ? 0.5 : U(); if (!solve(&G, h, s, p)) continue;
      double lam = p >= 2 ? 1 / (4.0 * n * n * pow(G.D, th(p))) : pow(1 / (4 * pow(n, p) * G.D), 1 / (p - 1)); for (int v = 0; v < n; v++) s[v] = lam; memcpy(F, h, sizeof F); if (!solve(&G, F, s, p)) continue;
      memcpy(f, F, sizeof f); for (int v = 0; v < n; v++) f[v] += 1;
      for (int t = 0; t < 40 * n; t++) { int u = R(n); double MFu = F[u] - lam, y = mean(&G, f, u, p), W = 0, a[MX];
        for (int i = 0; i < G.deg[u]; i++) { a[i] = pow(1 + fabs(MFu - F[G.nb[u][i]]) / lam, p - 2); W += a[i]; }
        for (int k = 0; k < 4; k++) { double m = -1e300, z = 0; for (int i = 0; i < G.deg[u]; i++) { int v = G.nb[u][i]; m = fmax(m, (f[v] - F[v]) / lam); }
          for (int i = 0; i < G.deg[u]; i++) { int v = G.nb[u][i]; z += a[i] / W * exp(ks[k] * ((f[v] - F[v]) / lam - m)); }
          w[k] = fmax(w[k], (y - F[u]) / lam - m - log(z) / ks[k]); }     /* should be <= -3/4 for kappa large; -> contraction */
        f[u] = y; } }
    printf("one step p=%g: max of (new value) - (1/k) log(weighted exponential mean), k=2,4,6,10: %.3f %.3f %.3f %.3f (<= -0.75 for k >= kappa(p))\n", p, w[0], w[1], w[2], w[3]); fflush(stdout); }
}
static void t8(int rep) {
  for (int n0 = 8; n0 <= 32; n0 *= 2) { double mx = 0; for (int r = 0; r < rep; r++) { Graph G; int n = n0, w = 1 << R(4), L = n / w; init(&G, n, n + 2); /* layers of width w, complete between neighbouring layers */
      for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (i / w - j / w == 1 || (r % 2 && i / w == j / w)) edge(&G, i, j); for (int j = 0; j < w; j++) { edge(&G, j, n); if (r % 3 == 0) edge(&G, n - 1 - j, n + 1); } if (r % 3) edge(&G, 0, n + 1); if (!finish(&G)) continue; (void)L;
      double E = 0; int K = 10; for (int k = 0; k < K; k++) { double f[MX]; for (int v = 0; v < G.N; v++) f[v] = v < n; long T = 0; f[n] = f[n + 1] = 0; for (;;) { int u = R(n); f[u] = mean(&G, f, u, INFP); T++; double m = 0; for (int v = 0; v < n; v++) m = fmax(m, f[v]); if (m <= 0.5) break; } E += T; }
      mx = fmax(mx, E / K / (pow(n, 3) * log(2))); } printf("p=inf, layered graphs, n=%d: max E tau(1/2)/(n^3 log 2) = %.3f\n", n0, mx); fflush(stdout); }
}
/* path 1..n, every vertex has its own boundary leaf with the harmonic value i/(n+1), one more inner vertex (index 0) joined to all of B.
   g = f - h on the path; new value w: phi(a+w-g_-) - phi(a-w+g_+) + phi(w) = 0, a = 1/(n+1). */
static void t9(int rep) {
  double ps[3] = {2.5, 3, 4};
  for (int q = 0; q < 3; q++) for (int n = 6; n <= 24; n *= 2) { double p = ps[q], a = 1.0 / (n + 1), e0 = 0.5 * a * fmin(1, pow(2 * (p - 1) / (n * (double)n), 1 / (p - 2))), E[3] = {0}, wmin = 1e300;
    for (int k = 0; k < rep; k++) { double g[MX] = {0}; for (int i = 1; i <= n; i++) g[i] = e0; long t = 0; int j = 0; double tol[3] = {1e-1, 1e-3, 1e-6};
      while (j < 3) { int i = R(n + 1); t++; if (i == 0) continue; double lo = 0, hi = fmax(g[i - 1], g[i + 1]), m = 0.5 * (g[i - 1] + g[i + 1]);
        for (int z = 0; z < 60 && hi > 0; z++) { double w = 0.5 * (lo + hi), A = a + w - g[i - 1], B = a - w + g[i + 1], v = pow(B, p - 1) * expm1((p - 1) * log1p((A - B) / B)) + pow(w, p - 1); if (v > 0) hi = w; else lo = w; }
        double w = 0.5 * (lo + hi); if (m > 0) wmin = fmin(wmin, w / m); g[i] = w; double mx = 0; for (int u = 1; u <= n; u++) mx = fmax(mx, g[u]); while (j < 3 && mx <= tol[j] * e0) E[j++] += (double)t / rep; } }
    double I = n + 1, Ed = 3 * n + 3, N = 2 * n + 3; printf("p=%g n=%d: E tau/(n^3 log(eta/eps)) = %.3f %.3f %.3f (claimed >= 1/14); min w/mean = %.4f (claimed >= %.4f); E tau/(|I||E| diam log(N/eps)) = %.3f, limit for eps -> 0 about %.3f\n", p, n,
      E[0] / (pow(n, 3) * log(1e1)), E[1] / (pow(n, 3) * log(1e3)), E[2] / (pow(n, 3) * log(1e6)), wmin, 1 - 1.0 / (n * n), E[2] / (I * Ed * 4 * log(N / (e0 * 1e-6))), (E[2] - E[1]) / log(1e3) / (I * Ed * 4)); fflush(stdout); }
}
static void t10(int rep) {
  double ps[5] = {2, 2.5, 3, 5, 8};
  for (int q = 0; q < 5; q++) { double p = ps[q], mx = 0; int cnt = 0; for (int r = 0; r < rep; r++) { Graph G; double F[MX], s[MX]; if (r % 4 == 3) gamma1(&G, 3 + R(12), 2 + R(8)); else randgraph(&G, 13); int n = G.n;
      double lam = 0.01; for (int v = 0; v < G.N; v++) F[v] = 0; for (int v = 0; v < n; v++) { s[v] = U() < 0.8 ? lam : lam * U(); F[v] = lam; } if (!solve(&G, F, s, p)) continue; cnt++;
      int di[MX], ch = 1; for (int v = 0; v < G.N; v++) di[v] = v < n ? 1 << 20 : 0; while (ch) { ch = 0; for (int v = 0; v < n; v++) for (int i = 0; i < G.deg[v]; i++) if (di[G.nb[v][i]] + 1 < di[v]) { di[v] = di[G.nb[v][i]] + 1; ch = 1; } }
      int rr = 0; double m = 0; for (int v = 0; v < n; v++) { rr = rr > di[v] ? rr : di[v]; m = fmax(m, F[v]); } mx = fmax(mx, m / (lam * rr * G.m)); }
    printf("h=0, p=%g: max F/(r |E| lambda) = %.3f (%d graphs)\n", p, mx, cnt); fflush(stdout); }
}
static void t11(int rep) {
  double mx = 0, mr = 0; int cnt = 0, bad = 0;
  for (int r = 0; r < rep; r++) { Graph G; double h[MX], F[MX], s[MX] = {0}; int n = 6 + R(26), kind = r % 4, nb = 1 + R(4); init(&G, n, n + nb);
    if (kind == 0) { int w = 1 + R(6); for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (i / w - j / w == 1 || (r % 8 && i / w == j / w)) edge(&G, i, j); }
    else if (kind == 1) { int k = n / 2; for (int i = 0; i + 1 < k; i++) edge(&G, i, i + 1); for (int x = k; x < n; x++) for (int i = 0; i < k; i++) if (U() < 0.5) edge(&G, x, i); }   /* a path and vertices that see many of its vertices */
    else if (kind == 2) { for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (i - j <= 1 + (int)(4 * U() * U() * U())) edge(&G, i, j); }
    else { int k = 0; while (k < n) { int w = 1 + R(9), a = k; for (; k < n && k < a + w; k++) { for (int j = a; j < k; j++) if (r & 4) edge(&G, k, j); if (a) for (int j = a - 1; j >= 0 && j >= a - 4; j--) edge(&G, k, j); } } }
    for (int b = 0; b < nb; b++) { edge(&G, b == 0 ? 0 : b == 1 ? n - 1 : R(n), n + b); if (U() < 0.3) edge(&G, R(n), n + b); }
    if (!finish(&G)) continue; for (int v = 0; v < G.N; v++) h[v] = v < n ? 0.5 : v == n ? 0 : v == n + 1 ? 1 : U(); if (!solve(&G, h, s, INFP)) { bad++; continue; }
    double lam = pow(10, -1 - 4 * U()); for (int u = 0; u < n; u++) s[u] = lam * (1 + log(1 + G.di[u])) * (r % 3 ? 1 : U() < 0.5); memcpy(F, h, sizeof F); for (int u = 0; u < n; u++) F[u] += lam; if (!solve(&G, F, s, INFP)) { bad++; continue; }
    double g = 0; for (int u = 0; u < n; u++) g = fmax(g, F[u] - h[u]); mx = fmax(mx, g / (lam * n * n)); cnt++;
    double b1 = 0; for (int u = 0; u < n; u++) for (int i = 0; i < G.deg[u]; i++) b1 = fmax(b1, fabs(h[u] - h[G.nb[u][i]]));      /* claim (i) for I' = I */
    for (int u = 0; u < n; u++) for (int i = 0; i < G.deg[u]; i++) mr = fmax(mr, (F[u] - F[G.nb[u][i]] - b1) / (n * lam)); }
  printf("p=inf, structured graphs: max (F-h)/(n^2 lambda) = %.3f (bound 20); max (increment of F - beta)/(n lambda) = %.3f (bound 20); %d graphs, %d not solved\n", mx, mr, cnt, bad);
}
int main(int c, char **v) {
  int t = atoi(v[1]), seed = c > 2 ? atoi(v[2]) : 1, rep = c > 3 ? atoi(v[3]) : 100; for (int i = 0; i < 20 + seed; i++) U(); S += 7919ULL * seed; for (int i = 0; i < 20; i++) U();
  if (t == 1) t1(rep); if (t == 2) t2(rep); if (t == 3) t3(rep); if (t == 4) t4(); if (t == 5) t5(rep); if (t == 6) t6(rep); if (t == 7) t7(rep); if (t == 8) t8(rep); if (t == 9) t9(rep); if (t == 10) t10(rep); if (t == 11) t11(rep); return 0;
}
