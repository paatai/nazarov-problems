/* Auditor 2: independent unpruned enumeration for Table 1 and the examples of Section 9.2.
   Usage:
     table1 box W H sx sy h          -> min over all hole sets of size h (h <= 2) of N_{Lmax}, with Lmax >= 8
     table1 one W H sx sy x1 y1 ...  -> Lmax, N_Lmax, N_{Lmax-1}, N_{Lmax-2} for the given holes
   Region: {0..W-1} x {0..H-1} minus holes; paths start at (sx,sy). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int W, H, NS;
static int blocked[128];
static long long cnt[130];
static int visited[128];
static int nb[128][4], nnb[128];

static void dfs(int v, int len) {
  cnt[len]++;
  for (int t = 0; t < nnb[v]; t++) {
    int u = nb[v][t];
    if (!visited[u] && !blocked[u]) { visited[u] = 1; dfs(u, len + 1); visited[u] = 0; }
  }
}
static void count_from(int s) {
  memset(cnt, 0, sizeof cnt);
  memset(visited, 0, sizeof visited);
  visited[s] = 1;
  dfs(s, 0);
}
static int lmax(void) { int L = 0; for (int i = 0; i < 130; i++) if (cnt[i]) L = i; return L; }

int main(int argc, char **argv) {
  W = atoi(argv[2]); H = atoi(argv[3]); NS = W * H;
  int sx = atoi(argv[4]), sy = atoi(argv[5]);
  int s = sy * W + sx;
  for (int i = 0; i < NS; i++) {
    int x = i % W, y = i / W; nnb[i] = 0;
    if (x > 0) nb[i][nnb[i]++] = i - 1;
    if (x < W - 1) nb[i][nnb[i]++] = i + 1;
    if (y > 0) nb[i][nnb[i]++] = i - W;
    if (y < H - 1) nb[i][nnb[i]++] = i + W;
  }
  memset(blocked, 0, sizeof blocked);
  if (!strcmp(argv[1], "one")) {
    for (int a = 6; a + 1 < argc; a += 2) blocked[atoi(argv[a + 1]) * W + atoi(argv[a])] = 1;
    count_from(s);
    int L = lmax();
    printf("Lmax=%d N_Lmax=%lld N_Lmax-1=%lld N_Lmax-2=%lld\n", L, cnt[L], cnt[L - 1], cnt[L - 2]);
    return 0;
  }
  int h = atoi(argv[6]);
  long long best = -1; int bh[3] = {-1, -1, -1}; int bL = -1;
  if (h == 0) {
    count_from(s); int L = lmax(); best = cnt[L]; bL = L;
  } else if (h == 1) {
    for (int a = 0; a < NS; a++) if (a != s) {
      blocked[a] = 1; count_from(s); int L = lmax();
      if (L >= 8 && (best < 0 || cnt[L] < best)) { best = cnt[L]; bh[0] = a; bL = L; }
      blocked[a] = 0;
    }
  } else if (h == 2) {
    for (int a = 0; a < NS; a++) if (a != s) for (int b = a + 1; b < NS; b++) if (b != s) {
      blocked[a] = blocked[b] = 1; count_from(s); int L = lmax();
      if (L >= 8 && (best < 0 || cnt[L] < best)) { best = cnt[L]; bh[0] = a; bh[1] = b; bL = L; }
      blocked[a] = blocked[b] = 0;
    }
  } else if (h == 3) {
    for (int a = 0; a < NS; a++) if (a != s) for (int b = a + 1; b < NS; b++) if (b != s)
      for (int c = b + 1; c < NS; c++) if (c != s) {
        blocked[a] = blocked[b] = blocked[c] = 1; count_from(s); int L = lmax();
        if (L >= 8 && (best < 0 || cnt[L] < best)) { best = cnt[L]; bh[0] = a; bh[1] = b; bh[2] = c; bL = L; }
        blocked[a] = blocked[b] = blocked[c] = 0;
      }
  }
  printf("box %dx%d source (%d,%d) h=%d: min N_Lmax = %lld (Lmax=%d", W, H, sx, sy, h, best, bL);
  for (int i = 0; i < h; i++) printf(", hole (%d,%d)", bh[i] % W, bh[i] / W);
  printf(")\n");
  return 0;
}
