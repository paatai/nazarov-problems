/* Curated by Paata Ivanisvili
   Reading B of Z. He, "Pinned p-mean relaxation on finite graphs" (problem N218): numerical test, evidence only.
   Quotients of the two sides of the inequalities (2)-(8) of the text along trajectories from f = 1 on graphs
   with n inner vertices and up to 150 - n boundary vertices (random graphs, clique with a path, layers).
   gcc -O2 -o ratios ratios.c -lm ;  ./ratios <seed> <repetitions> <first p> <last p + 1> <largest n>
   p runs through 2, 2.4, 3, 4.5, 1.25, 1.5, 1.8 (numbers 0 to 6).
   Printed: maxima over all runs, for Z and in the case p < 2 minima; bounded in n = consistent. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MX 200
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
static double mean(const Graph *G, const double *f, int u, double p) {
  double lo = 1e300, hi = -1e300, s = 0; int d = G->deg[u];
  for (int i = 0; i < d; i++) { double x = f[G->nb[u][i]]; s += x; if (x < lo) lo = x; if (x > hi) hi = x; }
  if (p == 2) return s / d;
  if (d <= 2) return 0.5 * (lo + hi);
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
    int newton = it % 4 != 3;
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

/* graphs with many boundary neighbours */
static void bgraph(Graph *G, int n, int kind) {
  do { int nb = kind == 3 ? 1 : 1 + R(150 - n); init(G, n, n + nb);
    if (kind == 0) { double pi = pow(U(), 2); for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (U() < pi) edge(G, i, j); for (int i = 0; i + 1 < n; i++) if (U() < 0.9) edge(G, i, i + 1); }
    else if (kind == 1) { int m = n / 2; for (int i = 0; i < m; i++) for (int j = 0; j < i; j++) edge(G, i, j); edge(G, 0, m); for (int i = m; i + 1 < n; i++) edge(G, i, i + 1); }
    else if (kind == 2) { int w = 1 + R(6); for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (i / w - j / w == 1) edge(G, i, j); }
    else { int m = n / 2; for (int i = 0; i < m; i++) for (int j = 0; j < i; j++) edge(G, i, j); int a = 0; for (int k = m; k < n; k++) { edge(G, a, k); a = k; } edge(G, a, n); }
    if (kind < 3) for (int b = n; b < n + nb; b++) { int c = 1 + R(3); for (int q = 0; q < c; q++) edge(G, U() < 0.5 ? n - 1 - R(1 + n / 8) : R(n), b); }
  } while (!finish(G));
}
int main(int c, char **v) {
  int seed = atoi(v[1]), rep = atoi(v[2]); for (int i = 0; i < 20 + seed; i++) U(); S += 7919ULL * seed; for (int i = 0; i < 20; i++) U();
  double ps[7] = {2, 2.4, 3, 4.5, 1.25, 1.5, 1.8};
  int qa = c > 3 ? atoi(v[3]) : 0, qb = c > 4 ? atoi(v[4]) : 7, nm = c > 5 ? atoi(v[5]) : 48;
  if (qa < 4) printf("p >= 2, columns: max(H/Y, Y/H); min Z/(sum r^2 w + sum d r^p); max H/(right side of (3)); (4); (5)/n^a F^alpha;\n(6)/n^(1+a) Y; (7)/(Y + n^a Y^alpha); (8)/min{...}; max H/n^2 after the first sweep\n   p   n\n");
  else printf("p < 2, columns: min (sum d' r^q) n^q / M; min (mean decrease of A) n^2 / M^(1/q)\n   p   n\n");
  for (int q0 = qa; q0 < qb; q0++) for (int n = 6; n <= nm; n *= 2) { double p = ps[q0], q = p - 1, al = (p - 2) / (p - 1), a = fmax(1, 2 / q);
    double m5 = 0, m6 = 0, m7 = 0, m8 = 0, m3a = 0, m3b = 1e300, m3c = 0, m4 = 0, mH = 0, lo2 = 1e300, loA = 1e300; int bad = 0;
    for (int r = 0; r < rep; r++) { Graph G; double h[MX], f[MX], z0[MX] = {0}; bgraph(&G, n, r % 4); int kd = R(3); for (int x = 0; x < G.N; x++) h[x] = x < n ? 0.5 : kd == 0 ? U() : kd == 1 ? R(2) : 0; if (r % 4 == 3) h[n] = 0; if (!solve(&G, h, z0, p)) { bad++; continue; }
      memcpy(f, h, sizeof f); for (int i = 0; i < n; i++) f[i] = 1; int upd[MX] = {0}, all = 0;
      for (int t = 0; t < 400; t++) {
        double rr[MX], g[MX] = {0}, M = 0; for (int i = 0; i < n; i++) { rr[i] = f[i] - mean(&G, f, i, p); g[i] = f[i] - h[i]; M = fmax(M, g[i]); if (rr[i] < -1e-12 || g[i] < -1e-11) printf("sign?? %g %g\n", rr[i], g[i]); }
        if (M < 1e-7) break;
        if (p >= 2) { double Y = 0, W = 0, H = 0, Z = 0, sr = 0, sg = 0; 
          for (int i = 0; i < n; i++) { double w1 = 0, dr = 0; for (int k = 0; k < G.deg[i]; k++) { int j = G.nb[i][k]; double df = f[i] - f[j], dh = h[i] - h[j], dg = df - dh, w = p == 2 ? 1 : pow(fabs(df), p - 2); w1 += w; dr += pow(fabs(df), p) - pow(fabs(df - rr[i]), p);
                if (j > i) { Y += w * dg * dg + pow(fabs(dg), p); double e = pow(fabs(df), p) - pow(fabs(dh), p) - p * phi(dh, p) * dg; H += e; } } W += g[i] * g[i] * w1; Z += dr; sr += rr[i] * rr[i] * w1 + G.deg[i] * pow(rr[i], p); sg += G.deg[i] * pow(g[i], p); }
          if (Y < 1e-12) break; m3a = fmax(m3a, fmax(H / Y, Y / H)); m3b = fmin(m3b, Z / sr); m3c = fmax(m3c, H / (sqrt(Z * W) + pow(Z, q / p) * pow(sg, 1 / p))); m4 = fmax(m4, sg / (Y + n * (double)n * fmin(1, pow(n, p - 1) * Y)));
          m6 = fmax(m6, W / (pow(n, 1 + a) * Y)); m7 = fmax(m7, W / (Y + pow(n, a) * pow(Y, al))); m8 = fmax(m8, H / Z / fmin(pow(n, 1 + a), 1 + pow(n, a) * pow(H, -1 / q))); if (all) mH = fmax(mH, H / (n * (double)n));
          for (int z = 0; z < 6; z++) { int in[MX] = {0}; double lev = U() * M; for (int i = 0; i < n; i++) in[i] = z < 2 ? g[i] > lev : z < 4 ? U() < 0.5 : 1; double F = 0, sw = 0; int any = 0; for (int i = 0; i < n; i++) if (in[i]) { any = 1; for (int k = 0; k < G.deg[i]; k++) { int j = G.nb[i][k]; double b = fabs(f[i] - f[j]); if (j < n && in[j]) { if (j > i) sw += p == 2 ? 1 : pow(b, p - 2); } else F += pow(b, p - 1); } }
            if (any && F > 1e-200) m5 = fmax(m5, sw / (pow(n, a) * (p == 2 ? 1 : pow(F, al)))); } }
        else { double A = 0, s1 = 0, dec = 0; int dd[MX]; for (int i = 0; i < n; i++) { dd[i] = G.di[i] + (G.deg[i] > G.di[i]); A += dd[i] * pow(g[i], q); s1 += dd[i] * pow(fmax(rr[i], 0), q); } 
          for (int i = 0; i < n; i++) dec += pow(A, 1 / q) - pow(fmax(0, A - dd[i] * (pow(g[i], q) - pow(fmax(0, g[i] - rr[i]), q))), 1 / q); lo2 = fmin(lo2, s1 * pow(n, q) / M); loA = fmin(loA, dec / n * n * n / pow(M, 1 / q)); }
        int st = 1 + R(1 + n); for (int k = 0; k < st; k++) { int i = R(n); f[i] = mean(&G, f, i, p); upd[i] = 1; } all = 1; for (int i = 0; i < n; i++) all &= upd[i]; }
    }
    if (p >= 2) printf("%4g %3d  %5.2f %6.3f %6.2f %6.2f %7.3f %7.3f %6.2f %6.2f %7.3f\n", p, n, m3a, m3b, m3c, m4, m5, m6, m7, m8, mH);
    else printf("%4g %3d  %8.3f %12.3f\n", p, n, lo2, loA);
    if (bad) printf("          (%d boundary value problems not solved, skipped)\n", bad); fflush(stdout); }
  return 0; }
