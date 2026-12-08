/* Independent unpruned DFS: counts open SAWs by length from a source in an m x m box with holes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int M, holes[64], vis[64];
static long long cnt[70];
static int ok(int x, int y) { return x >= 0 && y >= 0 && x < M && y < M && !holes[y * M + x]; }
static void dfs(int x, int y, int len) {
  cnt[len]++;
  static const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
  for (int d = 0; d < 4; d++) {
    int u = x + dx[d], v = y + dy[d];
    if (ok(u, v) && !vis[v * M + u]) { vis[v * M + u] = 1; dfs(u, v, len + 1); vis[v * M + u] = 0; }
  }
}
int main(int argc, char **argv) {
  /* usage: m sx sy [hx hy]... */
  M = atoi(argv[1]); int sx = atoi(argv[2]), sy = atoi(argv[3]);
  memset(holes, 0, sizeof holes); memset(vis, 0, sizeof vis); memset(cnt, 0, sizeof cnt);
  for (int i = 4; i + 1 < argc; i += 2) holes[atoi(argv[i + 1]) * M + atoi(argv[i])] = 1;
  vis[sy * M + sx] = 1; dfs(sx, sy, 0);
  int L = 0; for (int k = 0; k < 70; k++) if (cnt[k]) L = k;
  printf("m=%d src=(%d,%d) holes=%d: Lmax=%d N_Lmax=%lld N_Lmax-1=%lld N_Lmax-2=%lld\n", M, sx, sy, (argc - 4) / 2, L, cnt[L], cnt[L - 1], cnt[L - 2]);
  return 0;
}
