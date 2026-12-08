/* Count Hamiltonian paths of a finite induced subgraph of Z^2 that start at a given site.
   Input (stdin): N, then N lines "x y" (site 0 is the start), then an optional target index T (-1 = any end).
   Output: total count, and count ending at T. Optionally dumps up to DUMP paths (as index sequences) to stdout.
   DFS with dead-end pruning (an unvisited site with <=1 available neighbours must be the last site) and a
   connectivity check of the unvisited sites. Hostile audit C, saw-maximal-paths. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 400
static int N, nb[MAXN][4], deg[MAXN], vis[MAXN], path[MAXN], T = -1, dump = 0, dumped = 0;
static long long total = 0, toT = 0;
static int qbuf[MAXN], mark[MAXN], stamp = 0;

static int connected_ok(int cur, int remaining) {
    /* all unvisited sites must be reachable from cur through unvisited sites */
    if (remaining == 0) return 1;
    stamp++;
    int h = 0, t = 0, cnt = 0;
    for (int k = 0; k < deg[cur]; k++) { int w = nb[cur][k]; if (!vis[w] && mark[w] != stamp) { mark[w] = stamp; qbuf[t++] = w; } }
    while (h < t) { int v = qbuf[h++]; cnt++;
        for (int k = 0; k < deg[v]; k++) { int w = nb[v][k]; if (!vis[w] && mark[w] != stamp) { mark[w] = stamp; qbuf[t++] = w; } } }
    return cnt == remaining;
}

static int deadends_ok(int cur) {
    int dead = 0;
    for (int v = 0; v < N; v++) if (!vis[v]) {
        int a = 0;
        for (int k = 0; k < deg[v]; k++) { int w = nb[v][k]; if (!vis[w] || w == cur) a++; }
        if (a == 0) return 0;
        if (a == 1) { dead++; if (dead >= 2) return 0; }
    }
    return 1;
}

static void dfs(int cur, int len) {
    int remaining = N - len;
    if (remaining == 0) {
        total++; if (cur == T) toT++;
        if (dumped < dump) { for (int i = 0; i < N; i++) printf("%d ", path[i]); printf("\n"); dumped++; }
        return;
    }
    if (!connected_ok(cur, remaining) || !deadends_ok(cur)) return;
    for (int k = 0; k < deg[cur]; k++) { int w = nb[cur][k]; if (vis[w]) continue;
        vis[w] = 1; path[len] = w; dfs(w, len + 1); vis[w] = 0; }
}

int main(int argc, char **argv) {
    if (argc > 1) dump = atoi(argv[1]);
    static int X[MAXN], Y[MAXN];
    if (scanf("%d", &N) != 1 || N > MAXN) return 1;
    for (int i = 0; i < N; i++) if (scanf("%d %d", &X[i], &Y[i]) != 2) return 1;
    if (scanf("%d", &T) != 1) T = -1;
    for (int i = 0; i < N; i++) { deg[i] = 0;
        for (int j = 0; j < N; j++) if (abs(X[i]-X[j]) + abs(Y[i]-Y[j]) == 1) nb[i][deg[i]++] = j; }
    memset(vis, 0, sizeof vis); vis[0] = 1; path[0] = 0;
    dfs(0, 1);
    fprintf(stderr, "N=%d total=%lld ending_at_T=%lld\n", N, total, toT);
    printf("N=%d total=%lld ending_at_T=%lld\n", N, total, toT);
    return 0;
}
