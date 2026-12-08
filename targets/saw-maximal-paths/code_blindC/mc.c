/* Monte Carlo (evidence only) for S14'(a) at larger n, general finite Theta.
 * Samples i.i.d. weights on Lambda_n = {|x|_1 <= n} in Z^d with law nu on Theta
 * (dyadic values, so sums are exact in double; the last value must be 1).
 * For each sample:
 *   M  = max over SAW_n of W_pi  (exact, branch and bound DFS),
 *   D  = min over paths 0 -> S_n of #closed sites (0-1 BFS),
 * and reports, for m = 1..mmax:
 *   P(M_n <= n+1-m),  P(D >= m),  (1-theta_n)^m,  (1-theta_n)^(m-1),
 * where 1-theta_n = P(D >= 1) = P(0 not <-> S_n) >= 1 - theta_d(q).
 * Usage: ./mc d n samples seed v1 p1 v2 p2 ... (v_k = 1)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

static int d, n, side, NB;
static int stride[8];
static unsigned char *inball;
static double *w;
static unsigned char *closed, *vis;
static double best;
static long long nodes;

static uint64_t rs;
static inline uint64_t rng(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double unif(void) { return (rng() >> 11) * (1.0 / 9007199254740992.0); }

static int l1_of(int id) {
    int s = 0;
    for (int j = 0; j < d; j++) { int c = id / stride[j] % side - n; s += abs(c); }
    return s;
}

static void dfs(int u, int depth, double cur) {
    nodes++;
    if (depth == n) { if (cur > best) best = cur; return; }
    if (cur + (n - depth) <= best) return;
    int nb[8], k = 0;
    for (int j = 0; j < d; j++) for (int s = -1; s <= 1; s += 2) {
        int c = u / stride[j] % side - n + s;
        if (c < -n || c > n) continue;
        int v = u + s * stride[j];
        if (!inball[v] || vis[v]) continue;
        nb[k++] = v;
    }
    for (int a = 1; a < k; a++) { int t = nb[a], b = a; while (b > 0 && w[nb[b-1]] < w[t]) { nb[b] = nb[b-1]; b--; } nb[b] = t; }
    for (int a = 0; a < k; a++) {
        int v = nb[a];
        vis[v] = 1;
        dfs(v, depth + 1, cur + w[v]);
        vis[v] = 0;
        if (best >= n + 1) return;
    }
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage\n"); return 1; }
    d = atoi(argv[1]); n = atoi(argv[2]);
    long long S = atoll(argv[3]); rs = 88172645463325252ULL ^ (uint64_t)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL;
    int K = (argc - 5) / 2;
    double val[16], cum[16], acc = 0;
    for (int i = 0; i < K; i++) { val[i] = atof(argv[5 + 2*i]); acc += atof(argv[6 + 2*i]); cum[i] = acc; }
    for (int i = 0; i < K; i++) cum[i] /= acc;
    side = 2 * n + 1; NB = 1;
    for (int j = 0; j < d; j++) { stride[j] = NB; NB *= side; }
    inball = calloc(NB, 1); w = calloc(NB, sizeof(double)); closed = calloc(NB, 1); vis = calloc(NB, 1);
    int origin = 0; for (int j = 0; j < d; j++) origin += n * stride[j];
    int *ballidx = malloc(sizeof(int) * NB), nball = 0;
    unsigned char *onS = calloc(NB, 1);
    for (int id = 0; id < NB; id++) { int l = l1_of(id); if (l <= n) { inball[id] = 1; ballidx[nball++] = id; if (l == n) onS[id] = 1; } }
    int *dist = malloc(sizeof(int) * NB);
    int *dq = malloc(sizeof(int) * (16 * NB + 16));
    int mmax = n + 1;
    long long *cntM = calloc(mmax + 2, sizeof(long long)), *cntD = calloc(mmax + 2, sizeof(long long));
    long long totnodes = 0;
    for (long long s = 0; s < S; s++) {
        for (int i = 0; i < nball; i++) {
            int id = ballidx[i]; double u = unif(); int k = 0;
            while (k < K - 1 && u >= cum[k]) k++;
            w[id] = val[k]; closed[id] = (val[k] < 1.0);
        }
        /* 0-1 BFS */
        for (int i = 0; i < nball; i++) dist[ballidx[i]] = 1 << 28;
        int head = 8 * NB, tail = 8 * NB;
        dist[origin] = closed[origin]; dq[tail++] = origin;
        while (head < tail) {
            int u = dq[head++];
            for (int j = 0; j < d; j++) for (int sg = -1; sg <= 1; sg += 2) {
                int c = u / stride[j] % side - n + sg;
                if (c < -n || c > n) continue;
                int v = u + sg * stride[j];
                if (!inball[v]) continue;
                int ww = closed[v];
                if (dist[u] + ww < dist[v]) { dist[v] = dist[u] + ww; if (ww == 0) dq[--head] = v; else dq[tail++] = v; }
            }
        }
        int D = 1 << 28;
        for (int i = 0; i < nball; i++) if (onS[ballidx[i]] && dist[ballidx[i]] < D) D = dist[ballidx[i]];
        /* branch and bound for M_n */
        best = -1.0; nodes = 0;
        memset(vis, 0, NB); vis[origin] = 1;
        dfs(origin, 0, w[origin]);
        totnodes += nodes;
        double deficit = (n + 1) - best;
        if (deficit > D + 1e-9 && K == 2) { fprintf(stderr, "pointwise T<=D violated\n"); return 3; }
        for (int m = 1; m <= mmax; m++) {
            if (deficit >= m - 1e-9) cntM[m]++;
            if (D >= m) cntD[m]++;
        }
    }
    double omt = (double)cntD[1] / S;
    printf("# d=%d n=%d samples=%lld law:", d, n, S);
    for (int i = 0; i < K; i++) printf(" %g:%.4f", val[i], cum[i] - (i ? cum[i-1] : 0));
    printf("  avg_nodes=%.0f\n", (double)totnodes / S);
    printf("# 1-theta_n(hat) = %.5f +- %.5f\n", omt, sqrt(omt * (1 - omt) / S));
    printf("# m   P(M<=n+1-m)        P(D>=m)            (1-th_n)^m   (1-th_n)^(m-1)\n");
    for (int m = 1; m <= mmax; m++) {
        double pm = (double)cntM[m] / S, pd = (double)cntD[m] / S;
        if (cntM[m] == 0 && cntD[m] == 0 && m > 3) break;
        printf("%3d  %.5f+-%.5f  %.5f+-%.5f  %.5f      %.5f\n", m, pm, sqrt(pm*(1-pm)/S), pd, sqrt(pd*(1-pd)/S), pow(omt, m), pow(omt, m - 1));
    }
    return 0;
}
