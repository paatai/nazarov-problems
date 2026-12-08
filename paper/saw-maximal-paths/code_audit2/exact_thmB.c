/* Auditor 2: exact check of Theorem 4.1 (Theorem B(a)) in d = 2 for n = 1, 2, 3.
   Enumerates all open/closed configurations of Lambda_n = {|x|+|y| <= n}, computes
   T_n = min over SAW_n of #closed sites, D_n = min over paths in Lambda_n from 0 to S_n of #closed sites,
   and tabulates counts by number of open sites, so that P(T_n >= m), P(D_n >= m), theta_n are exact polynomials in q.
   Output: lines "k T D count". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n, NS;
static int sx[64], sy[64];
static int idx(int x, int y) {
  for (int i = 0; i < NS; i++) if (sx[i] == x && sy[i] == y) return i;
  return -1;
}
static unsigned long long pathmask[200000];
static int npaths = 0;
static int cur[16][2];
static void dfs(int len) {
  if (len == n + 1) {
    unsigned long long m = 0;
    for (int i = 0; i <= n; i++) m |= 1ULL << idx(cur[i][0], cur[i][1]);
    pathmask[npaths++] = m;
    return;
  }
  static const int D[4][2] = {{1,0},{-1,0},{0,1},{0,-1}};
  for (int d = 0; d < 4; d++) {
    int x = cur[len-1][0] + D[d][0], y = cur[len-1][1] + D[d][1];
    int bad = 0;
    for (int i = 0; i < len; i++) if (cur[i][0] == x && cur[i][1] == y) bad = 1;
    if (bad) continue;
    cur[len][0] = x; cur[len][1] = y;
    dfs(len + 1);
  }
}
int main(int argc, char **argv) {
  n = atoi(argv[1]);
  NS = 0;
  for (int x = -n; x <= n; x++) for (int y = -n; y <= n; y++)
    if (abs(x) + abs(y) <= n) { sx[NS] = x; sy[NS] = y; NS++; }
  int nb[64][4], nnb[64];
  for (int i = 0; i < NS; i++) {
    nnb[i] = 0;
    static const int D[4][2] = {{1,0},{-1,0},{0,1},{0,-1}};
    for (int d = 0; d < 4; d++) { int j = idx(sx[i]+D[d][0], sy[i]+D[d][1]); if (j >= 0) nb[i][nnb[i]++] = j; }
  }
  cur[0][0] = 0; cur[0][1] = 0;
  dfs(1);
  fprintf(stderr, "n=%d sites=%d saws=%d\n", n, NS, npaths);
  int o = idx(0, 0);
  /* counts[k][T][D] */
  static long long counts[64][16][16];
  memset(counts, 0, sizeof counts);
  unsigned long long full = (NS == 64) ? ~0ULL : ((1ULL << NS) - 1);
  for (unsigned long long cfg = 0; cfg <= full; cfg++) { /* bit = 1 : open */
    unsigned long long closed = full & ~cfg;
    int T = 99;
    for (int p = 0; p < npaths; p++) { int c = __builtin_popcountll(closed & pathmask[p]); if (c < T) T = c; }
    /* D(x): Bellman-Ford with vertex costs */
    int Dv[64];
    for (int i = 0; i < NS; i++) Dv[i] = 1000;
    Dv[o] = (closed >> o) & 1;
    int changed = 1;
    while (changed) {
      changed = 0;
      for (int i = 0; i < NS; i++) if (Dv[i] < 1000)
        for (int t = 0; t < nnb[i]; t++) { int j = nb[i][t]; int c = Dv[i] + (int)((closed >> j) & 1); if (c < Dv[j]) { Dv[j] = c; changed = 1; } }
    }
    int Dn = 1000;
    for (int i = 0; i < NS; i++) if (abs(sx[i]) + abs(sy[i]) == n && Dv[i] < Dn) Dn = Dv[i];
    int k = __builtin_popcountll(cfg);
    counts[k][T][Dn]++;
    if (cfg == full) break;
  }
  printf("%d %d\n", n, NS);
  for (int k = 0; k <= NS; k++) for (int T = 0; T <= n + 1; T++) for (int D = 0; D <= n + 1; D++)
    if (counts[k][T][D]) printf("%d %d %d %lld\n", k, T, D, counts[k][T][D]);
  return 0;
}
