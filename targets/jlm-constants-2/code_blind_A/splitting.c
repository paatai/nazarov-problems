/* Rare-event Monte Carlo (adaptive multilevel splitting in the radius) for the GEF:
     log P{n(r)>=N} if N>r^2,   log P{n(r)<=N} if N<r^2.       C port of splitting.py.
   usage: splitting r N P steps seed [dumpfile]
   Zeros on |z|<rho are counted by the winding number of F on M equidistant points (FFT);
   an arc whose phase step exceeds 2 rad is bisected (Horner evaluation).
   MCMC: zeta_k -> sqrt(1-s_k^2) zeta_k + s_k xi_k on a random subset of k (preserves the Gaussian law), rejected if the constraint fails. */
#include <complex.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef double complex cd;

static uint64_t s4[4];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t nxt(void) {
    uint64_t r = rotl(s4[0] + s4[3], 23) + s4[0], t = s4[1] << 17;
    s4[2] ^= s4[0]; s4[3] ^= s4[1]; s4[1] ^= s4[2]; s4[0] ^= s4[3]; s4[2] ^= t; s4[3] = rotl(s4[3], 45);
    return r;
}
static inline double unif(void) { return ((nxt() >> 11) + 0.5) * 0x1.0p-53; }
static void seedrng(uint64_t x) {
    for (int i = 0; i < 4; i++) { x += 0x9e3779b97f4a7c15ULL; uint64_t z = x; z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; s4[i] = z ^ (z >> 31); }
}
/* standard complex Gaussian: |xi|^2 ~ Exp(1), uniform phase */
static inline cd cgauss(void) { double a = sqrt(-log(unif())), t = 2 * M_PI * unif(); return a * cos(t) + I * a * sin(t); }

#define MAXLOG 15
static cd *tw[MAXLOG + 1];
static void fft(cd *a, int lg) {
    int n = 1 << lg;
    if (!tw[lg]) { tw[lg] = malloc(sizeof(cd) * (n / 2)); for (int i = 0; i < n / 2; i++) tw[lg][i] = cexp(2 * M_PI * I * i / n); }
    for (int i = 1, j = 0; i < n; i++) { int b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { cd t = a[i]; a[i] = a[j]; a[j] = t; } }
    for (int len = 2; len <= n; len <<= 1) {
        int h = len / 2, st = n / len;
        for (int i = 0; i < n; i += len) for (int k = 0; k < h; k++) {
            double wr = creal(tw[lg][k * st]), wi = cimag(tw[lg][k * st]), br = creal(a[i + k + h]), bi = cimag(a[i + k + h]);
            double vr = br * wr - bi * wi, vi = br * wi + bi * wr, ur = creal(a[i + k]), ui = cimag(a[i + k]);
            a[i + k] = (ur + vr) + I * (ui + vi); a[i + k + h] = (ur - vr) + I * (ui - vi);
        }
    }
}
static int D;
static double lf[4096], wt[4096];
static cd buf[1 << MAXLOG];
static void setrho(double rho) { double mx = -1e300; for (int k = 0; k < D; k++) { wt[k] = k * log(rho) - lf[k]; if (wt[k] > mx) mx = wt[k]; } for (int k = 0; k < D; k++) wt[k] = exp(wt[k] - mx); }
static cd cc[4096];
/* signed crossings of the positive real axis along the arc [th0,th1]; bisect while the phase step exceeds 2 rad */
static int seg(double th0, double th1, double x0, double y0, double x1, double y1, int depth) {
    double dot = x0 * x1 + y0 * y1, cr = x0 * y1 - x1 * y0;
    if (depth && dot < 0 && fabs(cr) < 2.185 * -dot) {
        double t = (th0 + th1) / 2, cs = cos(t), sn = sin(t), hr = 0, hi = 0;
        for (int k = D - 1; k >= 0; k--) { double q = hr * cs - hi * sn + creal(cc[k]); hi = hr * sn + hi * cs + cimag(cc[k]); hr = q; }
        return seg(th0, t, x0, y0, hr, hi, depth - 1) + seg(t, th1, hr, hi, x1, y1, depth - 1);
    }
    if ((y0 < 0) != (y1 < 0) && cr / (y1 - y0) > 0) return y1 > y0 ? 1 : -1;
    return 0;
}
static int count(const cd *z, int lg) {
    int M = 1 << lg, w = 0;
    for (int k = 0; k < D; k++) buf[k] = cc[k] = z[k] * wt[k];
    memset(buf + D, 0, sizeof(cd) * (M - D));
    fft(buf, lg);
    double x0 = creal(buf[M - 1]), y0 = cimag(buf[M - 1]), h = 2 * M_PI / M;
    for (int j = 0; j < M; j++) {
        double x1 = creal(buf[j]), y1 = cimag(buf[j]);
        w += seg((j - 1) * h, j * h, x0, y0, x1, y1, 14);
        x0 = x1; y0 = y1;
    }
    return w;
}
int main(int argc, char **argv) {
    double r = atof(argv[1]); int N = atoi(argv[2]), P = atoi(argv[3]), steps = atoi(argv[4]); seedrng(strtoull(argv[5], 0, 10));
    int over = N > r * r, lg = 8; double top = fmax(r * r, N);
    D = (int)(top + 9 * sqrt(top) + 12);
    while ((1 << lg) < 2 * D) lg++;
    for (int k = 0; k < D; k++) lf[k] = 0.5 * lgamma(k + 1.0);
    cd *z = malloc(sizeof(cd) * P * D), *z2 = malloc(sizeof(cd) * P * D), *pr = malloc(sizeof(cd) * D);
    char *ok = malloc(P); double *s = malloc(sizeof(double) * D);
    for (long i = 0; i < (long)P * D; i++) z[i] = cgauss();
#define OKAY(p) (over ? count(p, lg) >= N : count(p, lg) <= N)
    double rho = over ? 1.5 * sqrt(D) : 1e-3, logp = 0, c = 1, keep = 0.35; int lev = 0;
    while (rho != r) {
        lev++;
        double nw = r; int g = 0;
        setrho(r); for (int i = 0; i < P; i++) g += OKAY(z + (long)i * D);
        if (g < keep * P) {
            double a = rho, b = r;
            int stp = P > 300 ? P / 300 : 1, Q = (P + stp - 1) / stp; /* choose the next level on a subsample */
            for (int it = 0; it < 12; it++) { double mid = (a + b) / 2; setrho(mid); g = 0; for (int i = 0; i < P; i += stp) g += OKAY(z + (long)i * D); if (g >= keep * Q) a = mid; else b = mid; }
            nw = a != rho ? a : b;
        }
        setrho(nw); rho = nw; g = 0;
        int *idx = malloc(sizeof(int) * P);
        for (int i = 0; i < P; i++) if ((ok[i] = OKAY(z + (long)i * D))) idx[g++] = i;
        logp += log((double)g / P);
        for (int i = 0; i < P; i++) memcpy(z2 + (long)i * D, z + (long)idx[i < g ? i : (int)(unif() * g)] * D, sizeof(cd) * D);
        cd *t = z; z = z2; z2 = t; free(idx);
        for (int st = 0; st < steps; st++) {
            for (int k = 0; k < D; k++) { double m = 0; for (int i = 0; i < P; i++) { cd v = z[(long)i * D + k]; m += creal(v) * creal(v) + cimag(v) * cimag(v); } s[k] = fmin(1, c * sqrt(fmin(1, m / P))); }
            int acc = 0;
            for (int i = 0; i < P; i++) {
                cd *q = z + (long)i * D;
                for (int k = 0; k < D; k++) pr[k] = unif() < 0.35 ? sqrt(1 - s[k] * s[k]) * q[k] + s[k] * cgauss() : q[k];
                if (OKAY(pr)) { memcpy(q, pr, sizeof(cd) * D); acc++; }
            }
            c *= exp(0.3 * ((double)acc / P - 0.3)); c = fmin(3, fmax(0.05, c));
        }
    }
    printf("%.6f %d", logp, lev);
    for (int k = 0; k < D; k++) { double m = 0; for (int i = 0; i < P; i++) { cd v = z[(long)i * D + k]; m += creal(v * conj(v)); } printf(" %.4e", m / P); }
    printf("\n");
    if (argc > 6) { FILE *f = fopen(argv[6], "wb"); fwrite(z, sizeof(cd), (size_t)(P < 60 ? P : 60) * D, f); fclose(f); }
    return 0;
}
