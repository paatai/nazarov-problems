/* For A subset of {0,1}^c and a coordinate e splitting A into A0 (bit e = 0) and A1:
   L_e = #{x : k_A(x) > k_{A_side(x)}(x)}.  Question: is there always a coordinate e with
   L_e <= 2 min(a,b) (classical matching bound), or with L_e <= N h(a/N)?
   Also records whether EVERY splitting coordinate satisfies L_e <= N h(a/N).
   usage: h1_split C (exhaustive, c <= 4) | h1_split C RANDOMTRIALS SEED */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static int C, NP;
static int g[64];

static int packing(const int *avail) {
    int full = NP - 1;
    g[0] = 0;
    for (int F = 1; F <= full; F++) {
        int low = F & (-F), best = g[F & ~low], rest = F & ~low;
        for (int s = rest;; s = (s - 1) & rest) {
            int m = s | low;
            if (avail[m] && 1 + g[F & ~m] > best) best = 1 + g[F & ~m];
            if (s == 0) break;
        }
        g[F] = best;
    }
    return g[full];
}

static int kval(const int *pts, int n, int i, int restrictbit, int side) {
    int avail[64]; memset(avail, 0, sizeof(avail));
    for (int j = 0; j < n; j++) if (j != i) {
        if (restrictbit >= 0 && (((pts[j] >> restrictbit) & 1) != side)) continue;
        avail[pts[i] ^ pts[j]] = 1;
    }
    return packing(avail);
}

static double hN(int a, int N) { if (a == 0 || a == N) return 0; double p = (double)a / N; return -N * (p * log2(p) + (1 - p) * log2(1 - p)); }

static long long cnt_total, cnt_no_matching_e, cnt_no_entropy_e, cnt_some_bad_e;

static void analyse(const int *pts, int n) {
    if (n < 2) return;
    cnt_total++;
    int k[64]; for (int i = 0; i < n; i++) k[i] = kval(pts, n, i, -1, 0);
    int okm = 0, oke = 0, allok = 1;
    for (int e = 0; e < C; e++) {
        int a = 0; for (int i = 0; i < n; i++) a += (pts[i] >> e) & 1;
        if (a == 0 || a == n) continue;
        int L = 0;
        for (int i = 0; i < n; i++) { int side = (pts[i] >> e) & 1; if (kval(pts, n, i, e, side) < k[i]) L++; }
        int mn = a < n - a ? a : n - a;
        if (L <= 2 * mn) okm = 1;
        if (L <= hN(a, n) + 1e-9) oke = 1; else allok = 0;
    }
    if (!okm) cnt_no_matching_e++;
    if (!oke) cnt_no_entropy_e++;
    if (!allok) cnt_some_bad_e++;
}

int main(int argc, char **argv) {
    C = atoi(argv[1]); NP = 1 << C;
    if (argc == 2) {
        for (long long A = 1; A < (1LL << NP); A++) {
            int pts[64], n = 0;
            for (int x = 0; x < NP; x++) if (A >> x & 1) pts[n++] = x;
            analyse(pts, n);
        }
    } else {
        long trials = atol(argv[2]); srand(atoi(argv[3]));
        for (long t = 0; t < trials; t++) {
            int pts[64], n = 0; int dens = 1 + rand() % 7;
            for (int x = 0; x < NP; x++) if (rand() % 8 < dens) pts[n++] = x;
            analyse(pts, n);
        }
    }
    printf("c=%d families=%lld  no e with L<=2min: %lld  no e with L<=N h(a/N): %lld  some splitting e with L>N h: %lld\n",
           C, cnt_total, cnt_no_matching_e, cnt_no_entropy_e, cnt_some_bad_e);
    return 0;
}
