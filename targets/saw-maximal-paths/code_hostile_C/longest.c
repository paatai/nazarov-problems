/* Longest open SAW from site 0 inside a finite set of open sites, and exact counts.
   Input (stdin): N, then N lines "x y" (open sites; site 0 is the source).
   Output: L, N_L, N_{L-1}, N_{L-2} (numbers of SAWs from 0 with exactly that many steps), and |S_n| = number of
   distinct n-prefixes of longest paths for n = L, L-1, L-2.  Exact: branch and bound with the necessary condition
   (steps so far) + (unvisited sites reachable from the current end) >= target.  Hostile audit C. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 400
static int N, nb[MAXN][4], deg[MAXN], vis[MAXN], path[MAXN];
static int qb[MAXN], mk[MAXN], st = 0, best = -1, target;
static long long cnt[3];
static uint64_t *pre[3]; static long long npre[3], cap = 2000000;

static int reach(int cur) {
    st++; int h = 0, t = 0;
    for (int k = 0; k < deg[cur]; k++) { int w = nb[cur][k]; if (!vis[w] && mk[w] != st) { mk[w] = st; qb[t++] = w; } }
    while (h < t) { int v = qb[h++];
        for (int k = 0; k < deg[v]; k++) { int w = nb[v][k]; if (!vis[w] && mk[w] != st) { mk[w] = st; qb[t++] = w; } } }
    return t;
}
static void dfs1(int cur, int len) {           /* len = number of steps so far */
    if (len > best) best = len;
    if (len + reach(cur) <= best) return;
    for (int k = 0; k < deg[cur]; k++) { int w = nb[cur][k]; if (vis[w]) continue;
        vis[w] = 1; dfs1(w, len + 1); vis[w] = 0; }
}
static uint64_t hashpre(int steps) { uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i <= steps; i++) { h ^= (uint64_t)(path[i] + 1); h *= 1099511628211ULL; } return h; }
static void dfs2(int cur, int len) {
    if (len >= target) cnt[best - len]++;
    if (len == best) { for (int j = 0; j < 3; j++) if (best - j >= 0 && npre[j] < cap) pre[j][npre[j]++] = hashpre(best - j); return; }
    if (len + reach(cur) < target) return;
    for (int k = 0; k < deg[cur]; k++) { int w = nb[cur][k]; if (vis[w]) continue;
        vis[w] = 1; path[len + 1] = w; dfs2(w, len + 1); vis[w] = 0; }
}
static int cmpu(const void *a, const void *b) { uint64_t x = *(uint64_t*)a, y = *(uint64_t*)b; return x < y ? -1 : x > y; }
static long long distinct(int j) { qsort(pre[j], npre[j], sizeof(uint64_t), cmpu); long long d = 0;
    for (long long i = 0; i < npre[j]; i++) if (i == 0 || pre[j][i] != pre[j][i-1]) d++; return d; }

int main(void) {
    static int X[MAXN], Y[MAXN];
    if (scanf("%d", &N) != 1 || N > MAXN) return 1;
    for (int i = 0; i < N; i++) if (scanf("%d %d", &X[i], &Y[i]) != 2) return 1;
    for (int i = 0; i < N; i++) { deg[i] = 0;
        for (int j = 0; j < N; j++) if (abs(X[i]-X[j]) + abs(Y[i]-Y[j]) == 1) nb[i][deg[i]++] = j; }
    for (int j = 0; j < 3; j++) pre[j] = malloc(sizeof(uint64_t) * cap);
    vis[0] = 1; path[0] = 0; dfs1(0, 0);
    target = best - 2 < 0 ? 0 : best - 2;
    dfs2(0, 0);
    printf("N=%d L=%d N_L=%lld N_L-1=%lld N_L-2=%lld |S_L|=%lld |S_L-1|=%lld |S_L-2|=%lld%s\n", N, best, cnt[0], cnt[1], cnt[2],
           distinct(0), distinct(1), distinct(2), npre[0] >= cap ? " (prefix cap hit)" : "");
    return 0;
}
