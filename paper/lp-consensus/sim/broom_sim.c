/*
 * broom_sim.c -- simulation of the asynchronous l^p-energy minimization dynamics on the broom Br_n
 * (numerical evidence only).
 *
 * Graph: hub o, bristles u_1..u_n (leaves at o), handle o - z_1 - ... - z_L with L = ceil(sqrt n),
 * N = n + L + 1.  Initial profile: u_1..u_k at 1 with k = ceil(0.22 n), hub at hub0 (default 0),
 * all other vertices at 0.  At each step a uniformly random vertex v moves to the p-mean of its
 * neighbours' values; tau_p(eps) = min{t >= 0 : max f_t - min f_t <= eps}, t = number of steps.
 *
 * Bristles are tracked individually, but each bristle stores the index of a "value class":
 * class 0 = initial zeros, class 1 = initial ones, class 2 = the initial hub value, and one new
 * class for every hub update (a chosen bristle copies the hub, i.e. joins the hub's current
 * class).  A hub update therefore computes the p-mean of the multiset
 * {val[c] with multiplicity cnt[c] : cnt[c] > 0} together with f(z_1), which is exactly the
 * p-mean of its n+1 neighbour values.  The maximum and minimum of the profile are recomputed
 * whenever the last holder of the current maximum or minimum changes (by the maximum principle no
 * update can create a new extreme value).  Option "naive" instead stores one value per vertex,
 * takes the p-mean over all n+1 hub neighbours and rescans all N values after every step; it is
 * used to validate the class-based code on identical random streams.
 *
 * Random numbers: xoshiro256** seeded through splitmix64 with  seed = base + 1000003*n + run,
 * uniform vertices by Lemire's unbiased bounded-integer method.  The p = 2 and p = 3 runs with the
 * same (n, run) use the same stream, hence the same vertex sequence (paired runs).
 *
 * usage: broom_sim n run_first run_count base hub0 [naive | p2only | trunc]
 * (p2only: skip the p = 3 run; trunc: stop the p = 3 run at time T, reporting tau3 = -1 if tau3 > T)
 * output, one line per run:
 *   run tau2 tau3 hubmax2 t2_le_T1 s1 A tau3_gt_T zL_T hub_T
 * where hubmax2 is the largest hub value during [0, tau2] for p = 2, t2_le_T1 = [tau2 <= T_1]
 * (T_1 = time at which the last bristle is first chosen after the first hub update s1),
 * A = [s1 <= floor(0.1N) and X' <= 0.15k] (X' = number of steps t <= floor(0.1N) choosing one of
 * u_1..u_k), T = floor(0.05 N sqrt n), and zL_T, hub_T are f_T(z_L), f_T(o) for p = 3 if tau3 > T
 * (else -1).
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t S[4];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnext(void) {
    uint64_t r = rotl(S[1] * 5, 7) * 9, t = S[1] << 17;
    S[2] ^= S[0]; S[3] ^= S[1]; S[1] ^= S[2]; S[0] ^= S[3]; S[2] ^= t; S[3] = rotl(S[3], 45);
    return r;
}
static void rseed(uint64_t seed) {
    uint64_t z = seed;
    for (int i = 0; i < 4; i++) {
        z += 0x9E3779B97F4A7C15ULL;
        uint64_t x = z;
        x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL;
        x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
        S[i] = x ^ (x >> 31);
    }
}
static inline uint64_t below(uint64_t range) {
    uint64_t x = rnext();
    __uint128_t m = (__uint128_t)x * range;
    uint64_t l = (uint64_t)m;
    if (l < range) {
        uint64_t thr = (0 - range) % range;
        while (l < thr) { x = rnext(); m = (__uint128_t)x * range; l = (uint64_t)m; }
    }
    return (uint64_t)(m >> 64);
}

/* weighted p-mean (p >= 2): the zero of F(y) = sum w_i psi_p(y - x_i), psi_p(s) = sgn(s)|s|^(p-1) */
static double pmean(const double *x, const double *w, int m, double p) {
    double lo = x[0], hi = x[0], sw = 0, sx = 0;
    for (int i = 0; i < m; i++) {
        if (x[i] < lo) lo = x[i];
        if (x[i] > hi) hi = x[i];
        sw += w[i]; sx += w[i] * x[i];
    }
    if (hi <= lo) return lo;
    double y = sx / sw;
    if (p == 2.0) return y < lo ? lo : (y > hi ? hi : y);
    double a = lo, b = hi;
    if (!(y > a && y < b)) y = 0.5 * (a + b);
    for (int it = 0; it < 300; it++) {
        double F = 0, D = 0;
        if (p == 3.0) {
            for (int i = 0; i < m; i++) { double d = y - x[i], ad = fabs(d); F += w[i] * d * ad; D += w[i] * ad; }
            D *= 2.0;
        } else {
            for (int i = 0; i < m; i++) {
                double d = y - x[i], ad = fabs(d), t = pow(ad, p - 2.0);
                F += w[i] * (d >= 0 ? t * ad : -t * ad); D += w[i] * t;
            }
            D *= (p - 1.0);
        }
        if (F > 0) b = y; else if (F < 0) a = y; else break;
        double yn = (D > 0) ? y - F / D : 0.5 * (a + b);
        if (!(yn > a && yn < b)) yn = 0.5 * (a + b);
        int done = fabs(yn - y) <= 1e-16 * (1.0 + fabs(y)) || b - a <= 1e-15;
        y = yn;
        if (done) break;
    }
    return y < lo ? lo : (y > hi ? hi : y);
}

/* ---------------------------------------------------------------------------------------- */
static int n, L, N, k;
static long long t0A, Tth;          /* floor(0.1 N), floor(0.05 N sqrt n) */
static double hub0, epsE;           /* epsE = 0.25 (1 + 1e-10) */

static int *cls, *cnt, *pos, *act, nact, ncls, cap;
static double *val, *z, h, Mx, Mn, *xb, *wb;
static int hubcls;
static int *cov, covstamp;

typedef struct { long long tau, s1, T1; double hubmax, zL_T, hub_T; int A; } res_t;

static void grow(void) {
    cap *= 2;
    cnt = realloc(cnt, cap * sizeof(int)); pos = realloc(pos, cap * sizeof(int));
    act = realloc(act, cap * sizeof(int)); val = realloc(val, cap * sizeof(double));
    xb = realloc(xb, (cap + 1) * sizeof(double)); wb = realloc(wb, (cap + 1) * sizeof(double));
    if (!cnt || !pos || !act || !val || !xb || !wb) { fprintf(stderr, "out of memory\n"); exit(1); }
}
static inline void act_add(int c) { pos[c] = nact; act[nact++] = c; }
static inline void act_del(int c) { int i = pos[c], last = act[--nact]; act[i] = last; pos[last] = i; pos[c] = -1; }
static void recompute(void) {
    double M = h, m = h;
    for (int i = 1; i <= L; i++) { double v = z[i]; if (v > M) M = v; if (v < m) m = v; }
    for (int j = 0; j < nact; j++) { double v = val[act[j]]; if (v > M) M = v; if (v < m) m = v; }
    Mx = M; Mn = m;
}

static void run_classes(double p, uint64_t seed, res_t *R, long long tstop) {
    rseed(seed);
    ncls = 3; nact = 0;
    val[0] = 0.0; val[1] = 1.0; val[2] = hub0;
    cnt[0] = n - k; cnt[1] = k; cnt[2] = 0; pos[0] = pos[1] = pos[2] = -1;
    if (cnt[0] > 0) act_add(0);
    if (cnt[1] > 0) act_add(1);
    for (int u = 0; u < n; u++) cls[u] = u < k ? 1 : 0;
    hubcls = 2; h = hub0;
    for (int i = 1; i <= L; i++) z[i] = 0.0;
    recompute();
    covstamp++;
    long long s1 = -1, T1 = -1, Xp = 0, ncov = 0, t = 0;
    double hubmax = h;
    R->zL_T = -1; R->hub_T = -1;
    if (Mx - Mn > epsE) {
        for (t = 1;; t++) {
            uint64_t r = below((uint64_t)N);
            if (r < (uint64_t)n) {
                int u = (int)r;
                if (t <= t0A && u < k) Xp++;
                if (s1 >= 0 && cov[u] != covstamp) { cov[u] = covstamp; if (++ncov == n) T1 = t; }
                int old = cls[u];
                if (old != hubcls) {
                    cls[u] = hubcls;
                    if (cnt[hubcls]++ == 0) act_add(hubcls);
                    if (--cnt[old] == 0) {
                        act_del(old);
                        double v = val[old];
                        if (v == Mx || v == Mn) recompute();
                    }
                }
            } else if (r == (uint64_t)n) {
                if (s1 < 0) s1 = t;
                int m = 0;
                for (int j = 0; j < nact; j++) { int c = act[j]; xb[m] = val[c]; wb[m] = (double)cnt[c]; m++; }
                xb[m] = z[1]; wb[m] = 1.0; m++;
                double y = pmean(xb, wb, m, p), old = h;
                h = y;
                if (y > hubmax) hubmax = y;
                if (ncls == cap) grow();
                int c = ncls++;
                val[c] = y; cnt[c] = 0; pos[c] = -1; hubcls = c;
                if ((old == Mx && y < old) || (old == Mn && y > old)) recompute();
            } else {
                int i = (int)(r - (uint64_t)n);
                double left = (i == 1) ? h : z[i - 1];
                double nv = (i < L) ? 0.5 * (left + z[i + 1]) : left, ov = z[i];
                z[i] = nv;
                if ((ov == Mx && nv < ov) || (ov == Mn && nv > ov)) recompute();
            }
            if (t == Tth) { R->zL_T = z[L]; R->hub_T = h; }
            if (Mx - Mn <= epsE) break;
            if (tstop > 0 && t >= tstop) { t = -1; break; }
        }
    }
    R->tau = t; R->s1 = s1; R->T1 = T1; R->hubmax = hubmax;
    R->A = (s1 >= 1 && s1 <= t0A && (t < 0 || t >= t0A) && (double)Xp <= 0.15 * k) ? 1 : 0;
    if (t >= 0 && t < t0A) R->A = -1; /* undetermined (cannot happen for these parameters) */
}

/* reference implementation: one value per vertex, full p-mean and full rescan every step */
static double *fv, *ones;
static void run_naive(double p, uint64_t seed, res_t *R) {
    rseed(seed);
    for (int u = 0; u < n; u++) fv[u] = u < k ? 1.0 : 0.0;
    fv[n] = hub0;
    for (int i = 1; i <= L; i++) fv[n + i] = 0.0;
    long long s1 = -1, t = 0;
    double hubmax = hub0;
    double M = 1.0, m = 0.0;
    for (int v = 0; v < N; v++) { if (fv[v] > M) M = fv[v]; if (fv[v] < m) m = fv[v]; }
    R->zL_T = -1; R->hub_T = -1;
    if (M - m > epsE) {
        for (t = 1;; t++) {
            uint64_t r = below((uint64_t)N);
            if (r < (uint64_t)n) fv[r] = fv[n];
            else if (r == (uint64_t)n) {
                if (s1 < 0) s1 = t;
                for (int u = 0; u < n; u++) xb[u] = fv[u];
                xb[n] = fv[n + 1];
                fv[n] = pmean(xb, ones, n + 1, p);
                if (fv[n] > hubmax) hubmax = fv[n];
            } else {
                int i = (int)(r - (uint64_t)n);
                double left = (i == 1) ? fv[n] : fv[n + i - 1];
                fv[n + i] = (i < L) ? 0.5 * (left + fv[n + i + 1]) : left;
            }
            M = fv[0]; m = fv[0];
            for (int v = 1; v < N; v++) { if (fv[v] > M) M = fv[v]; if (fv[v] < m) m = fv[v]; }
            if (t == Tth) { R->zL_T = fv[n + L]; R->hub_T = fv[n]; }
            if (M - m <= epsE) break;
        }
    }
    R->tau = t; R->s1 = s1; R->T1 = -1; R->hubmax = hubmax; R->A = -1;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: %s n run_first run_count base hub0 [naive|p2only|trunc]\n", argv[0]); return 1; }
    n = atoi(argv[1]);
    long long rf = atoll(argv[2]), rc = atoll(argv[3]);
    uint64_t base = strtoull(argv[4], NULL, 10);
    hub0 = atof(argv[5]);
    const char *mode = argc > 6 ? argv[6] : "full";
    int naive = strcmp(mode, "naive") == 0, p2only = strcmp(mode, "p2only") == 0, trunc = strcmp(mode, "trunc") == 0;
    L = 1; while ((long long)L * L < n) L++;
    k = (22 * n + 99) / 100;
    N = n + L + 1;
    t0A = (long long)floor(0.1 * N);
    Tth = (long long)floor(0.05 * N * sqrt((double)n));
    epsE = 0.25 * (1.0 + 1e-10);
    cap = 1 << 12;
    cnt = malloc(cap * sizeof(int)); pos = malloc(cap * sizeof(int)); act = malloc(cap * sizeof(int));
    val = malloc(cap * sizeof(double));
    xb = malloc((size_t)(cap + n + 2) * sizeof(double)); wb = malloc((cap + 1) * sizeof(double));
    cls = malloc(n * sizeof(int)); cov = calloc(n, sizeof(int)); z = malloc((L + 2) * sizeof(double));
    if (naive) {
        fv = malloc(N * sizeof(double)); ones = malloc((n + 1) * sizeof(double));
        for (int i = 0; i <= n; i++) ones[i] = 1.0;
    }
    covstamp = 0;
    printf("# n=%d L=%d N=%d k=%d hub0=%g base=%llu T=%lld t0A=%lld mode=%s\n", n, L, N, k, hub0,
           (unsigned long long)base, Tth, t0A, mode);
    for (long long r = rf; r < rf + rc; r++) {
        uint64_t seed = base + 1000003ULL * (uint64_t)n + (uint64_t)r;
        res_t a, b;
        if (naive) { run_naive(2.0, seed, &a); run_naive(3.0, seed, &b); }
        else {
            run_classes(2.0, seed, &a, -1);
            if (p2only) { b = a; b.tau = -1; b.zL_T = -1; b.hub_T = -1; }
            else run_classes(3.0, seed, &b, trunc ? Tth : -1);
        }
        int le = (a.T1 < 0 || a.tau <= a.T1) ? 1 : 0;
        printf("%lld %lld %lld %.6f %d %lld %d %d %.6g %.6f\n", r, a.tau, b.tau, a.hubmax, le, b.s1, b.A,
               (b.tau < 0 && !p2only) || b.tau > Tth ? 1 : 0, b.zL_T, b.hub_T);
        fflush(stdout);
    }
    return 0;
}
