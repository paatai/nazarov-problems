/* Exact enumeration over all open/closed configurations of the l1-ball
 *   Lambda_n = { x in Z^d : |x|_1 <= n }   (site 0 has index 0).
 * For each configuration (bit i of c = 1 iff site i is open):
 *   T = min over SAW_n from 0 of the number of closed sites on the walk
 *       (Bernoulli case Theta={0,1}: M_n = n+1-T),
 *   D = min over nearest-neighbour paths from 0 to S_n={|x|_1=n} of the
 *       number of closed sites on the path (0-1 BFS inside Lambda_n).
 * Output lines "k T D count", k = number of open sites.
 * Also counts violations of the pointwise inequality T <= D.
 * Usage: ./enum_exact d n
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define MAXS 64
static int d, n, V;
static int coord[MAXS][4];
static int adj[MAXS][8], deg[MAXS];
static int onS[MAXS];
static uint64_t sawmask[200000];
static int nsaw = 0;

static int idx_of(const int *x) {
    for (int i = 0; i < V; i++) {
        int ok = 1;
        for (int j = 0; j < d; j++) if (coord[i][j] != x[j]) { ok = 0; break; }
        if (ok) return i;
    }
    return -1;
}

static void saw_dfs(int u, int depth, uint64_t mask) {
    if (depth == n) { sawmask[nsaw++] = mask; return; }
    for (int a = 0; a < deg[u]; a++) {
        int v = adj[u][a];
        if (mask >> v & 1ULL) continue;
        saw_dfs(v, depth + 1, mask | (1ULL << v));
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s d n\n", argv[0]); return 1; }
    d = atoi(argv[1]); n = atoi(argv[2]);
    /* list points of the l1 ball, origin first */
    V = 1; memset(coord, 0, sizeof coord);
    int x[4];
    int side = 2 * n + 1, tot = 1;
    for (int j = 0; j < d; j++) tot *= side;
    for (int t = 0; t < tot; t++) {
        int r = t, l1 = 0, zero = 1;
        for (int j = 0; j < d; j++) { x[j] = r % side - n; r /= side; l1 += abs(x[j]); if (x[j]) zero = 0; }
        if (l1 > n || zero) continue;
        if (V >= MAXS) { fprintf(stderr, "too many sites\n"); return 1; }
        for (int j = 0; j < d; j++) coord[V][j] = x[j];
        V++;
    }
    if (V > 40) { fprintf(stderr, "V=%d too large for exhaustive enumeration\n", V); return 1; }
    for (int i = 0; i < V; i++) {
        int l1 = 0; for (int j = 0; j < d; j++) l1 += abs(coord[i][j]);
        onS[i] = (l1 == n);
        deg[i] = 0;
        for (int j = 0; j < d; j++) for (int s = -1; s <= 1; s += 2) {
            int y[4]; for (int k = 0; k < d; k++) y[k] = coord[i][k];
            y[j] += s;
            int id = idx_of(y);
            if (id >= 0) adj[i][deg[i]++] = id;
        }
    }
    saw_dfs(0, 0, 1ULL);
    fprintf(stderr, "d=%d n=%d V=%d nsaw=%d\n", d, n, V, nsaw);

    const int K = V + 1, L = n + 3;
    uint64_t *cnt = calloc((size_t)K * L * L, sizeof(uint64_t));
    uint64_t viol = 0;
    const uint64_t full = (V == 64) ? ~0ULL : ((1ULL << V) - 1);
    const uint64_t NC = 1ULL << V;

    #pragma omp parallel
    {
        uint64_t *loc = calloc((size_t)K * L * L, sizeof(uint64_t));
        uint64_t lviol = 0;
        int dist[MAXS];
        int dq[4096];
        #pragma omp for schedule(static)
        for (long long cc = 0; cc < (long long)NC; cc++) {
            uint64_t c = (uint64_t)cc;
            uint64_t closed = (~c) & full;
            int T = n + 2;
            for (int s = 0; s < nsaw; s++) {
                int v = __builtin_popcountll(closed & sawmask[s]);
                if (v < T) { T = v; if (T == 0) break; }
            }
            for (int i = 0; i < V; i++) dist[i] = 1 << 20;
            int head = 2048, tail = 2048;
            dist[0] = (int)(closed & 1ULL);
            dq[tail++] = 0;
            while (head < tail) {
                int u = dq[head++];
                for (int a = 0; a < deg[u]; a++) {
                    int v = adj[u][a];
                    int w = (int)(closed >> v & 1ULL);
                    if (dist[u] + w < dist[v]) {
                        dist[v] = dist[u] + w;
                        if (w == 0) dq[--head] = v; else dq[tail++] = v;
                    }
                }
                if (head < 8 || tail > 4090) { fprintf(stderr, "deque overflow\n"); exit(2); }
            }
            int D = 1 << 20;
            for (int i = 0; i < V; i++) if (onS[i] && dist[i] < D) D = dist[i];
            if (T > D) lviol++;
            int k = __builtin_popcountll(c);
            if (T > n + 1) T = n + 1;
            loc[((size_t)k * L + T) * L + D]++;
        }
        #pragma omp critical
        {
            for (size_t i = 0; i < (size_t)K * L * L; i++) cnt[i] += loc[i];
            viol += lviol;
        }
        free(loc);
    }
    printf("# d=%d n=%d V=%d nsaw=%d violations_T_gt_D=%llu\n", d, n, V, nsaw, (unsigned long long)viol);
    for (int k = 0; k < K; k++) for (int T = 0; T < L; T++) for (int D = 0; D < L; D++) {
        uint64_t v = cnt[((size_t)k * L + T) * L + D];
        if (v) printf("%d %d %d %llu\n", k, T, D, (unsigned long long)v);
    }
    free(cnt);
    return 0;
}
