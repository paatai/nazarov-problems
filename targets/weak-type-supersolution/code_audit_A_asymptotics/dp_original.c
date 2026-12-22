/* Curated by Paata Ivanisvili

Audit computation for constructor_A_asymptotics.md: dynamic programming for the ORIGINAL problem in the variables (phi, distance to the level, w),
with multipliers eps = +-1 and the minimum m of the weight normalized to 1.  Independent of code_A.

State (x,p,s): x = |phi|/h, p = (1-psi)/h (integers, h = 1/N is the lattice width), w = w_s, s = 0,...,S.
Strategies: finite dyadic martingales on this lattice.  Every strategy has a gain A = <omega 1_{psi>=1}>/Q and a cost B = <|phi| omega>/h.
If x >= p the level is reached at once: A = w_s/Q, B = x (put phi on a small set where omega = 1).  Giving up: A = 0, B = x.
Moves:  (x,p,s) -> (|x+X|, p-eps X, s+D), (|x-X|, p+eps X, s-D), probability 1/2 each, s-D >= 0;
        if s+D <= S both halves have the minimum 1; if s+D > S the first half has w > Q and the minimum w/Q, that is, it is the state
        (|x+X|, p-eps X, S) with A and B multiplied by w_{s+D}/Q > 1.
C(Q)/Q >= k_N := N sup A/B over all strategies that start at x = 0, p = N, s = S (phi has mean 0, psi = 0, level 1, <omega> = Q, min omega = 1).
The ratio is maximized by policy iteration for A - c B with c <- A/B (Dinkelbach).  At every moment A and B belong to an actual strategy, so the
printed numbers are lower bounds of C(Q)/Q (up to rounding).  Letting h -> 0 and S -> infinity one gets C(Q)/Q.
Q = 0 stands for the limit Q -> infinity with fixed h: w_s/Q = s/S; there the lattice width h plays the role of 1/Q.

usage: ./dp_original Q S N J [ratio]     P = ratio*N (default 1.3) is the largest distance to the level that is allowed
       J = largest overshoot s+D-S:  J = S is the dyadic problem, J = 1 allows only small steps over w = Q m, J = 0 none
*/
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static int S, P, OFF, NX, NP;
#define IDX(s,x,p) (((long)(s)*NX+(x))*NP+(p)+OFF)
#define CD(s,x,p) (((long)(s)*P+(x))*P+(p)-1)

int main(int argc, char **argv)
{
    double Q = atof(argv[1]); S = atoi(argv[2]); int N = atoi(argv[3]), J = atoi(argv[4]);
    double ratio = argc > 5 ? atof(argv[5]) : 1.3; P = (int)(ratio * N);
    const int EX = 6;                                            /* |X| <= x+EX; larger steps change nothing (tested) */
    OFF = P + EX; NX = 2 * P + EX + 1; NP = OFF + 2 * P + EX + 1;
    long T = (long)(S + 1) * NX * NP;
    double *v = malloc(T * sizeof(double)), *B = malloc(T * sizeof(double)); float *vf = malloc(T * sizeof(float));
    int *code = calloc((long)(S + 1) * P * P, sizeof(int));
    float *best = malloc((P + 1) * sizeof(float)); int *arg = malloc((P + 1) * sizeof(int));
    double *sig = malloc((2 * S + 1) * sizeof(double));
    if (!v || !B || !vf || !code) { printf("memory\n"); return 1; }
    for (int s = 0; s <= 2 * S; s++) sig[s] = Q > 0 ? (1 + s * (Q - 1) / S) / Q : (double)s / S;
    double lq = Q > 0 ? log(Q) : log(N), c = (Q > 0 ? 1.6 + 0.35 * lq : 1.5 + 0.35 * lq) / N, last = 0; int it;
    for (int s = 0; s <= S; s++) for (int x = 0; x < NX; x++) for (int p = -OFF; p < NP - OFF; p++)
        { long i = IDX(s, x, p); B[i] = x; v[i] = -c * x + (x >= p ? sig[s] : 0); vf[i] = v[i]; }
    for (it = 1; it <= 200; it++) {
        double gain = 0;
        for (int s = (Q > 0 ? 0 : 1); s <= S; s++) for (int x = P - 1; x >= 0; x--) {              /* policy improvement: all moves */
            for (int p = x + 1; p <= P; p++) { best[p] = vf[IDX(s, x, p)]; arg[p] = 0; }
            for (int D = 0; D <= s && s + D <= S + J; D++) {
                float fac = s + D > S ? (float)sig[s + D] : 1.0f; int sp = s + D > S ? S : s + D;
                for (int X = -(x + EX); X <= x + EX; X++) for (int e = -1; e <= 1; e += 2) {
                    if (D == 0 && X <= 0) continue;
                    if (X == 0 && e < 0) continue;
                    const float *a = vf + IDX(sp, abs(x + X), -e * X), *b = vf + IDX(s - D, abs(x - X), e * X);
                    int cd = (D << 16) | (e > 0 ? (1 << 30) : (1 << 29)) | (X + P + EX);
                    for (int p = x + 1; p <= P; p++) { float t = 0.5f * (fac * a[p] + b[p]); arg[p] = t > best[p] ? cd : arg[p]; best[p] = t > best[p] ? t : best[p]; }
                }
            }
            for (int p = x + 1; p <= P; p++) if (arg[p]) {
                int cd = arg[p], e = cd & (1 << 30) ? 1 : -1, D = (cd >> 16) & 0xfff, X = (cd & 0xffff) - P - EX;
                double fac = s + D > S ? sig[s + D] : 1; int sp = s + D > S ? S : s + D;
                long i1 = IDX(sp, abs(x + X), p - e * X), i2 = IDX(s - D, abs(x - X), p + e * X), i = IDX(s, x, p);
                double t = 0.5 * (fac * v[i1] + v[i2]);
                if (t > v[i] + 1e-9) { if (t - v[i] > gain) gain = t - v[i]; code[CD(s, x, p)] = cd; B[i] = 0.5 * (fac * B[i1] + B[i2]); v[i] = t; vf[i] = t; }
            }
        }
        for (int r = 0; r < 300; r++) {                                                            /* evaluation of the stored policy */
            double ch = 0;
            for (int s = 0; s <= S; s++) for (int xx = 0; xx < P; xx++) { int x = r & 1 ? xx : P - 1 - xx;
                for (int pp = x + 1; pp <= P; pp++) { int p = r & 1 ? P + x + 1 - pp : pp, cd = code[CD(s, x, p)]; if (!cd) continue;
                    int e = cd & (1 << 30) ? 1 : -1, D = (cd >> 16) & 0xfff, X = (cd & 0xffff) - P - EX;
                    double fac = s + D > S ? sig[s + D] : 1; int sp = s + D > S ? S : s + D;
                    long i1 = IDX(sp, abs(x + X), p - e * X), i2 = IDX(s - D, abs(x - X), p + e * X), i = IDX(s, x, p);
                    double t = 0.5 * (fac * v[i1] + v[i2]); if (t > v[i]) { if (t - v[i] > ch) ch = t - v[i]; v[i] = t; B[i] = 0.5 * (fac * B[i1] + B[i2]); } } }
            if (ch < 1e-10) break;
        }
        long t0 = IDX(S, 0, N); double c1 = c;
        if (v[t0] > 1e-13 && B[t0] > 0) c1 = (v[t0] + c * B[t0]) / B[t0];
        if (getenv("VERBOSE")) { printf("  it %d gain %.2e alpha(0) %.3e B %.4f k_N %.6f\n", it, gain, v[t0], B[t0], N * c1); fflush(stdout); }
        if (c1 > c) for (int s = 0; s <= S; s++) for (int x = 0; x < NX; x++) for (int p = -OFF; p < NP - OFF; p++) {
            long i = IDX(s, x, p); v[i] -= (c1 - c) * B[i];
            if (x < p && x < P && p <= P && v[i] < -c1 * x) { v[i] = -c1 * x; B[i] = x; code[CD(s, x, p)] = 0; } }
        for (long i = 0; i < T; i++) vf[i] = (float)v[i];
        int stop = gain < 1e-6 && N * fabs(c1 - last) < 1e-5; last = c1; c = c1; if (stop) break;
    }
    printf("Q %g S %d N %d P %d J %d : k_N = %.5f%s   (log N = %.4f, %d iterations)\n", Q, S, N, P, J, N * c, Q > 0 ? " (lower bound of C(Q)/Q)" : "", log(N), it);
    if (getenv("DUMP")) { FILE *f = fopen(getenv("DUMP"), "wb"); int hd[4] = {S, P, EX, N}; fwrite(hd, 4, 4, f);     /* the policy, for explicit_example.py */
        fwrite(code, sizeof(int), (long)(S + 1) * P * P, f); fclose(f); }
    if (getenv("ALPHA")) for (int i = 0; i <= 10; i++) { double p = N * (1 - i / 10.0); int q = (int)p; double t = p - q;
        printf("   alpha(%.1f) = %.4f\n", i / 10.0, (1 - t) * v[IDX(S, 0, q)] + t * v[IDX(S, 0, q + 1)]); }
    return 0;
}
