/* H1 check: for A subset of {0,1}^c (points = bitmasks), k_A(x) = max number of
   y in A\{x} whose differences x^y have pairwise disjoint supports.
   Checks (i) 2^{min_x k(x)} <= |A| (uniform H1) and
          (ii) sum_x k(x) <= |A| log2 |A| (averaged version), reporting the worst ratio.
   Mode 1: exhaustive over all nonempty A for c <= 4.
   Mode 2: random hill climbing for c = 5, 6 maximising sum k - N log2 N.
   usage: h1_check exhaustive C | h1_check climb C ITER SEED */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static int C, NP;
static int g[64];

static int packing(const int *avail) { /* avail[m]=1 if mask m is a difference */
    int full = NP - 1;
    for (int F = 0; F <= full; F++) {
        if (F == 0) { g[0] = 0; continue; }
        int low = F & (-F);
        int best = g[F & ~low];
        /* masks m with low in m, m subset F */
        int rest = F & ~low;
        for (int s = rest;; s = (s - 1) & rest) {
            int m = s | low;
            if (avail[m] && 1 + g[F & ~m] > best) best = 1 + g[F & ~m];
            if (s == 0) break;
        }
        g[F] = best;
    }
    return g[full];
}

static void kvals(const int *pts, int n, int *k) {
    int avail[64];
    for (int i = 0; i < n; i++) {
        memset(avail, 0, sizeof(avail));
        for (int j = 0; j < n; j++) if (j != i) avail[pts[i] ^ pts[j]] = 1;
        k[i] = packing(avail);
    }
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    C = atoi(argv[2]); NP = 1 << C;
    if (!strcmp(argv[1], "exhaustive")) {
        long long total = 1LL << NP;
        double worst = -1e9, worstratio = 0; long long worstA = 0, wr = 0;
        long long uniformfail = 0;
        for (long long A = 1; A < total; A++) {
            int pts[64], n = 0, k[64];
            for (int x = 0; x < NP; x++) if (A >> x & 1) pts[n++] = x;
            kvals(pts, n, k);
            int mn = 1000, sum = 0;
            for (int i = 0; i < n; i++) { if (k[i] < mn) mn = k[i]; sum += k[i]; }
            if ((1 << mn) > n) uniformfail++;
            double slack = sum - n * log2((double)n);
            if (slack > worst) { worst = slack; worstA = A; }
            if (n > 1) { double r = sum / (n * log2((double)n)); if (r > worstratio) { worstratio = r; wr = A; } }
        }
        printf("c=%d: subsets=%lld uniform_failures=%lld max(sum k - N log2 N)=%.6f at A=%llx; max ratio=%.6f at A=%llx\n",
               C, total - 1, uniformfail, worst, worstA, worstratio, wr);
    } else {
        long iters = atol(argv[3]); srand(atoi(argv[4]));
        int in[64]; double best = -1e9; int bestset[64];
        for (int restart = 0; restart < 200; restart++) {
            for (int x = 0; x < NP; x++) in[x] = rand() % 2;
            double cur = -1e9;
            for (long it = 0; it < iters; it++) {
                int x = rand() % NP; in[x] ^= 1;
                int pts[64], n = 0, k[64];
                for (int y = 0; y < NP; y++) if (in[y]) pts[n++] = y;
                double val;
                if (n < 2) val = -1e9; else {
                    kvals(pts, n, k); int sum = 0;
                    for (int i = 0; i < n; i++) sum += k[i];
                    val = sum - n * log2((double)n);
                }
                if (val >= cur || (rand() % 1000) < 5) cur = val; else in[x] ^= 1;
                if (cur > best) { best = cur; memcpy(bestset, in, sizeof(in)); }
            }
        }
        int n = 0; for (int y = 0; y < NP; y++) n += bestset[y];
        printf("c=%d climb: best (sum k - N log2 N) = %.6f with N=%d; points:", C, best, n);
        for (int y = 0; y < NP; y++) if (bestset[y]) printf(" %d", y);
        printf("\n");
    }
    return 0;
}
