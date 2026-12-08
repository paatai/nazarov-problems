/* Paper audit 1: independent recheck of Table 1 and the examples of Section 9.2.
   For a W x H grid, a source s and a set of holes, compute L_max (largest number of steps of a
   self-avoiding path from s avoiding the holes) and N_{L_max}, N_{L_max-1}, N_{L_max-2}.
   DFS over all self-avoiding paths from s, pruned only when the current length plus the number of
   unvisited cells reachable from the head is smaller than (best - 2), which cannot lose any path of
   length >= best - 2.  Usage:
     longest W H sx sy                -> h = 0
     longest W H sx sy h1x h1y ...    -> given holes
     longest W H sx sy -min h         -> minimum of N_{L_max} over all hole sets of size h (L_max >= 8) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
static int W, H, NC;
static u64 ALL, NOTL, NOTR;
static int best;
static long long cnt[3];

static inline u64 nb(u64 m) {
    return (((m << 1) & NOTL) | ((m >> 1) & NOTR) | (m << W) | (m >> W)) & ALL;
}
static int reach(u64 head, u64 free_) {
    u64 r = head, prev = 0;
    while (r != prev) { prev = r; r |= nb(r) & free_; }
    return __builtin_popcountll(r & ~head);
}
static void dfs(int cell, u64 free_, int len) {
    /* record */
    if (len > best) {
        int sh = len - best;
        long long c0 = cnt[0], c1 = cnt[1];
        if (sh == 1) { cnt[2] = c1; cnt[1] = c0; cnt[0] = 0; }
        else if (sh == 2) { cnt[2] = c0; cnt[1] = 0; cnt[0] = 0; }
        else { cnt[0] = cnt[1] = cnt[2] = 0; }
        best = len;
    }
    if (len >= best - 2) cnt[best - len]++;
    u64 h = 1ULL << cell;
    if (len + reach(h, free_) < best - 2) return;
    int x = cell % W, y = cell / W;
    if (x > 0 && (free_ >> (cell - 1) & 1)) dfs(cell - 1, free_ & ~(1ULL << (cell - 1)), len + 1);
    if (x < W - 1 && (free_ >> (cell + 1) & 1)) dfs(cell + 1, free_ & ~(1ULL << (cell + 1)), len + 1);
    if (y > 0 && (free_ >> (cell - W) & 1)) dfs(cell - W, free_ & ~(1ULL << (cell - W)), len + 1);
    if (y < H - 1 && (free_ >> (cell + W) & 1)) dfs(cell + W, free_ & ~(1ULL << (cell + W)), len + 1);
}
/* cnt[j] counts paths with exactly best - j steps: every prefix of length best-j is counted once. */
static void run(int s, u64 holes) {
    best = 0; cnt[0] = cnt[1] = cnt[2] = 0;
    u64 free_ = ALL & ~holes & ~(1ULL << s);
    dfs(s, free_, 0);
}
int main(int argc, char **argv) {
    W = atoi(argv[1]); H = atoi(argv[2]); NC = W * H;
    ALL = (NC == 64) ? ~0ULL : ((1ULL << NC) - 1);
    NOTL = 0; NOTR = 0;
    for (int c = 0; c < NC; c++) { if (c % W != 0) NOTL |= 1ULL << c; if (c % W != W - 1) NOTR |= 1ULL << c; }
    int s = atoi(argv[3]) + W * atoi(argv[4]);
    if (argc > 5 && strcmp(argv[5], "-min") == 0) {
        int h = atoi(argv[6]);
        long long mn = -1; int arg[3] = {-1, -1, -1}; int Lm = -1;
        int c[3];
        int cells[64], k = 0;
        for (int i = 0; i < NC; i++) if (i != s) cells[k++] = i;
        if (h == 1) {
            for (c[0] = 0; c[0] < k; c[0]++) {
                run(s, 1ULL << cells[c[0]]);
                if (best >= 8 && (mn < 0 || cnt[0] < mn)) { mn = cnt[0]; arg[0] = cells[c[0]]; Lm = best; }
            }
        } else if (h == 2) {
            for (c[0] = 0; c[0] < k; c[0]++) for (c[1] = c[0] + 1; c[1] < k; c[1]++) {
                run(s, (1ULL << cells[c[0]]) | (1ULL << cells[c[1]]));
                if (best >= 8 && (mn < 0 || cnt[0] < mn)) { mn = cnt[0]; arg[0] = cells[c[0]]; arg[1] = cells[c[1]]; Lm = best; }
            }
        } else if (h == 3) { /* stops at the first hole set with N_Lmax = 1 (the minimum possible) */
            for (c[0] = 0; c[0] < k && mn != 1; c[0]++) for (c[1] = c[0] + 1; c[1] < k && mn != 1; c[1]++)
                for (c[2] = c[1] + 1; c[2] < k && mn != 1; c[2]++) {
                    run(s, (1ULL << cells[c[0]]) | (1ULL << cells[c[1]]) | (1ULL << cells[c[2]]));
                    if (best >= 8 && (mn < 0 || cnt[0] < mn)) {
                        mn = cnt[0]; arg[0] = cells[c[0]]; arg[1] = cells[c[1]]; arg[2] = cells[c[2]]; Lm = best; }
                }
        }
        printf("box %dx%d source (%d,%d) h=%d: min N_Lmax = %lld (L_max=%d) at holes", W, H, s % W, s / W, h, mn, Lm);
        for (int i = 0; i < h; i++) printf(" (%d,%d)", arg[i] % W, arg[i] / W);
        printf("\n");
        return 0;
    }
    u64 holes = 0;
    for (int i = 5; i + 1 < argc; i += 2) holes |= 1ULL << (atoi(argv[i]) + W * atoi(argv[i + 1]));
    run(s, holes);
    printf("box %dx%d source (%d,%d) holes=%d: L_max=%d N_Lmax=%lld N_Lmax-1=%lld N_Lmax-2=%lld\n",
           W, H, s % W, s / W, __builtin_popcountll(holes), best, cnt[0], cnt[1], cnt[2]);
    return 0;
}
