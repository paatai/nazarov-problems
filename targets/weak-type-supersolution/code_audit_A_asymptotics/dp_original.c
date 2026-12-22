/* Curated by Paata Ivanisvili

Audit computation for constructor_A_asymptotics.md: dynamic programming for the ORIGINAL problem in the variables (phi, distance to the level, w),
with multipliers eps = +-1 and the minimum m of the weight normalized to 1.  Independent of code_A.

State (x,p,s): x = |phi|/h, p = (1-psi)/h (integers, h = lattice width), w = w_s, s = 0,...,S.  Value v = V/Q, V = sup [ w{psi>=1} - K <|phi| w> ].
Known values: v = w_s/Q - c x if x >= p (c = K h/Q).  Start: v = -c x.
Moves (every dyadic step of the problem with these positions):
   v(x,p,s) >= 1/2 [ v(|x+X|, p-eps X, s+D) + v(|x-X|, p+eps X, s-D) ],         s+D <= S   (both halves have the minimum 1)
   v(x,p,s) >= 1/2 [ (w_{s+D}/Q) v(|x+X|, p-eps X, S) + v(|x-X|, p+eps X, s-D) ], s+D > S   (the half with w > Q has the minimum w/Q)
Every value is attained by a strategy, so v is a lower bound of the exact function, and the numbers k below are lower bounds of C(Q)/Q
(up to the interpolation of p*).

By homogeneity the level can be varied instead of K: if v(0,p,S) > 0 exactly for p < p*, then K is the critical constant for the level p* h = 1,
so C(Q)/Q >= k = c p*, with the lattice width h = 1/p*.

usage: ./dp_original Q S P c J [maxit]          Q = 0 means Q = infinity: w_s = s Q/S, the lattice width h plays the role of 1/Q
       J = largest overshoot s+D-S allowed in the second move: J = S (or more) is the dyadic problem, J = 1 allows only small steps over w = Qm
output: p* (mean of the values for even and odd p), k, and the number of iterations
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int S, P, OFF, NX, NP;
static double *v; static float *vf; static int *code;
#define IDX(s,x,p) (((long)(s)*NX+(x))*NP+(p)+OFF)

int main(int argc, char **argv)
{
    double Q = atof(argv[1]); S = atoi(argv[2]); P = atoi(argv[3]); double c = atof(argv[4]); int jumps = atoi(argv[5]);
    int maxit = argc > 6 ? atoi(argv[6]) : 200;
    const int EX = 12;                                           /* |X| <= x+EX */
    OFF = P + EX; NX = 2 * P + EX + 1; NP = OFF + 2 * P + EX + 1;
    long N = (long)(S + 1) * NX * NP;
    v = malloc(N * sizeof(double)); vf = malloc(N * sizeof(float)); code = malloc((long)(S + 1) * P * P * sizeof(int));
    if (!v || !vf || !code) { printf("memory\n"); return 1; }
    double *sig = malloc((2 * S + 1) * sizeof(double));
    for (int s = 0; s <= 2 * S; s++) sig[s] = Q > 0 ? (1 + s * (Q - 1) / S) / Q : (double)s / S;
    for (int s = 0; s <= S; s++) for (int x = 0; x < NX; x++) for (int p = -OFF; p < NP - OFF; p++)
        { double t = -c * x; if (x >= p) t += sig[s]; v[IDX(s, x, p)] = t; vf[IDX(s, x, p)] = t; }
    for (long i = 0; i < (long)(S + 1) * P * P; i++) code[i] = 0;
    float *best = malloc((P + 1) * sizeof(float)); int *arg = malloc((P + 1) * sizeof(int));
    int it; double lastp = 0;
    for (it = 1; it <= maxit; it++) {
        /* policy improvement: scan all moves */
        double gain = 0;
        for (int s = (Q > 0 ? 0 : 1); s <= S; s++) for (int x = P - 1; x >= 0; x--) {
            for (int p = x + 1; p <= P; p++) { best[p] = vf[IDX(s, x, p)]; arg[p] = 0; }
            for (int D = 0; D <= s; D++) {
                if (s + D > S + jumps) break;
                float fac = s + D > S ? (float)sig[s + D] : 1.0f; int sp = s + D > S ? S : s + D;
                for (int X = -(x + EX); X <= x + EX; X++) {
                    if (D == 0 && X <= 0) continue;
                    if (X == 0) {                                 /* a step in w only */
                        const float *a = vf + IDX(sp, x, 0), *b = vf + IDX(s - D, x, 0); int cd = (D << 16) | (1 << 30) | (P + EX);
                        for (int p = x + 1; p <= P; p++) { float t = 0.5f * (fac * a[p] + b[p]); arg[p] = t > best[p] ? cd : arg[p]; best[p] = t > best[p] ? t : best[p]; }
                        continue;
                    }
                    for (int e = -1; e <= 1; e += 2) {
                        const float *a = vf + IDX(sp, abs(x + X), -e * X), *b = vf + IDX(s - D, abs(x - X), e * X);
                        int cd = (D << 16) | (e > 0 ? (1 << 30) : (1 << 29)) | (X + P + EX);
                        for (int p = x + 1; p <= P; p++) { float t = 0.5f * (fac * a[p] + b[p]); arg[p] = t > best[p] ? cd : arg[p]; best[p] = t > best[p] ? t : best[p]; }
                    }
                }
            }
            for (int p = x + 1; p <= P; p++) {
                double g = best[p] - vf[IDX(s, x, p)]; if (g > gain) gain = g;
                if (arg[p] && g > 1e-7) { code[((long)s * P + x) * P + p - 1] = arg[p]; v[IDX(s, x, p)] = best[p]; vf[IDX(s, x, p)] = best[p]; }
            }
        }
        /* evaluation: cheap sweeps with the stored moves */
        for (int r = 0; r < 400; r++) {
            double ch = 0;
            for (int s = 0; s <= S; s++) for (int xx = 0; xx < P; xx++) { int x = r & 1 ? xx : P - 1 - xx;
                for (int pp = x + 1; pp <= P; pp++) { int p = r & 1 ? P + x + 1 - pp : pp;
                    int cd = code[((long)s * P + x) * P + p - 1]; if (!cd) continue;
                    int e = cd & (1 << 30) ? 1 : -1, D = (cd >> 16) & 0xfff, X = (cd & 0xffff) - P - EX;
                    double fac = s + D > S ? sig[s + D] : 1; int sp = s + D > S ? S : s + D;
                    double t = 0.5 * (fac * v[IDX(sp, abs(x + X), p - e * X)] + v[IDX(s - D, abs(x - X), p + e * X)]);
                    double *u = v + IDX(s, x, p); if (t > *u) { if (t - *u > ch) ch = t - *u; *u = t; } } }
            if (ch < 1e-9) break;
        }
        for (long i = 0; i < N; i++) vf[i] = (float)v[i];
        /* phi + psi changes by multiples of 2h, so even and odd p are two separate problems: extrapolate alpha linearly to 0 in each class */
        double q[2] = {0, 0};
        for (int par = 0; par < 2; par++) {
            int pl = 0; for (int p = 4 + par; p <= P; p += 2) if (v[IDX(S, 0, p)] > 1e-5) pl = p;
            if (!pl) continue;
            double a1 = v[IDX(S, 0, pl)], a0 = v[IDX(S, 0, pl - 2)];
            q[par] = pl + (a0 > a1 + 1e-9 ? 2 * a1 / (a0 - a1) : 0);
            if (q[par] > pl + 2) q[par] = pl + 2;
        }
        double ps = 0.5 * (q[0] + q[1]);
        if (getenv("VERBOSE")) { printf("  it %d gain %.2e p* %.4f (even %.4f, odd %.4f) k %.5f\n", it, gain, ps, q[0], q[1], c * ps); fflush(stdout); }
        if (gain < 2e-6 && fabs(ps - lastp) < 1e-3) { lastp = ps; break; }
        lastp = ps;
    }
    printf("Q %g S %d P %d c %.6f J %d : p* = %.3f  k = %.5f  (log p* = %.4f, %d iterations%s)\n", Q, S, P, c, jumps, lastp, c * lastp, log(lastp), it,
           lastp > 0.85 * P ? ", P TOO SMALL" : "");
    if (getenv("ALPHA")) for (int i = 0; i <= 10; i++) { double y = i / 10.0, p = lastp * (1 - y); int q = (int)p; double t = p - q;
        printf("   alpha(%.1f) = %.4f\n", y, q < 0 ? 1.0 : (1 - t) * v[IDX(S, 0, q)] + t * v[IDX(S, 0, q + 1)]); }
    return 0;
}
