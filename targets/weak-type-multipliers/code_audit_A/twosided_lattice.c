/* Curated by Paata Ivanisvili
   Audit A of N026, second part (level sets {|psi|>=1}): independent numerical test of Proposition 10.

   Coordinates p=(1-psi-phi)/2, q=(1-psi+phi)/2; |phi|+|psi|<1 is the square 0<p,q<1.  For a random step weight on a dyadic tree and a
   random set T of leaves (on which |psi|>=1 is required) the minimal cost <|phi|w>_J is computed on the lattice (1/N)Z^2:
     G^pm : +-1 splits and +-1 waiting steps (axis-parallel moves),
     G^eps: splits and waiting steps with |eps|<=1 (moves with dp*dq<=0).
   In contrast to code_A/twosided_checks.py the two end points of a split may lie outside the square (up to distance 1), where the cost is
   m_J|q-p| exactly.  Lattice strategies are true strategies, so G^pm is an upper bound of the true minimal +-1 cost; the theorem says that
   max (G^pm - G^eps) tends to 0 when N grows.
   Control: with moves dp*dq>0 allowed as well (|eps|>1) the gain must stay positive.

   usage: ./twosided_lattice depth trees seed N1 N2 ...      (trees = -k: only the k-th random tree, k = 0, 1, ...; k = 0 is -1000)     */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

typedef struct { double w, m; double *g; int hasT; } F;      /* g: values on the closed square, (N+1)^2 */
static int N;
static unsigned long long rs;
static double rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (double)(rs >> 11) / 9007199254740992.0; }

static inline double val(const F *f, int i, int j) {         /* lattice point (i,j), possibly outside the square */
    if (i <= 0 || j <= 0 || i >= N || j >= N) return f->m * abs(j - i) / (double)N;
    return f->g[i * (N + 1) + j];
}

static void env(double *y, int st, int n) {                  /* lower convex envelope of y[0],y[st],...,y[n*st] */
    static int h[4096]; int k = 0;
    for (int i = 0; i <= n; i++) {
        while (k >= 2 && (y[h[k-1]*st] - y[h[k-2]*st]) * (i - h[k-2]) >= (y[i*st] - y[h[k-2]*st]) * (h[k-1] - h[k-2])) k--;
        h[k++] = i;
    }
    for (int a = 0; a + 1 < k; a++) for (int i = h[a] + 1; i < h[a+1]; i++)
        y[i*st] = y[h[a]*st] + (y[h[a+1]*st] - y[h[a]*st]) * (i - h[a]) / (double)(h[a+1] - h[a]);
}

static void sepconv(double *g) {
    int M = N + 1; double *o = malloc(sizeof(double) * M * M);
    for (;;) {
        memcpy(o, g, sizeof(double) * M * M);
        for (int i = 1; i < N; i++) env(g + i * M, 1, N);
        for (int j = 1; j < N; j++) env(g + j, M, N);
        double d = 0; for (int i = 0; i < M * M; i++) d = fmax(d, fabs(o[i] - g[i]));
        if (d < 1e-14) break;
    }
    free(o);
}

/* r(P) = min(r(P), (A(P+D)+B(P-D))/2) over |D_1|,|D_2| <= N, mode 0: D_1 D_2 = 0; 1: D_1 D_2 <= 0; 2: all D */
static void split(double *r, const F *A, const F *B, int mode) {
    int M = N + 1;
    for (int i = 1; i < N; i++) for (int j = 1; j < N; j++) {
        double b = r[i * M + j];
        for (int a = -N; a <= N; a++) {
            int c0 = -N, c1 = N;
            if (mode == 0) { if (a) c0 = c1 = 0; }
            else if (mode == 1) { if (a > 0) c1 = 0; else if (a < 0) c0 = 0; }
            for (int c = c0; c <= c1; c++) { double v = .5 * (val(A, i + a, j + c) + val(B, i - a, j - c)); if (v < b) b = v; }
        }
        r[i * M + j] = b;
    }
}

static void bd(F *f) {                                       /* boundary values of the square, large values inside */
    int M = N + 1; f->g = malloc(sizeof(double) * M * M);
    for (int i = 0; i <= N; i++) for (int j = 0; j <= N; j++)
        f->g[i * M + j] = (i == 0 || j == 0 || i == N || j == N || !f->hasT) ? f->m * abs(i - j) / (double)N : 1e9;
}

static void node(F *J, const F *A, const F *B, int mode) {
    int M = N + 1;
    J->w = .5 * (A->w + B->w); J->m = fmin(A->m, B->m); J->hasT = A->hasT || B->hasT; bd(J);
    if (!J->hasT) return;
    split(J->g, A, B, mode); sepconv(J->g);
    if (mode == 0) return;
    for (int it = 0; it < 50; it++) {
        double *o = malloc(sizeof(double) * M * M); memcpy(o, J->g, sizeof(double) * M * M);
        F K = *J; K.g = o; split(J->g, &K, &K, mode); sepconv(J->g);
        double d = 0; for (int i = 0; i < M * M; i++) d = fmax(d, o[i] - J->g[i]);
        free(o); if (d < 1e-13) break;
    }
}

static F leaf(double w, int t) {
    F f; f.w = f.m = w; f.hasT = t; bd(&f);
    if (t) sepconv(f.g);                                     /* gives w(p+q-2pq) */
    return f;
}

static F build(int depth, const double *W, const int *T, int k, int mode) {
    if (!depth) return leaf(W[k], T[k]);
    F A = build(depth - 1, W, T, 2 * k, mode), B = build(depth - 1, W, T, 2 * k + 1, mode), J;
    node(&J, &A, &B, mode); free(A.g); free(B.g); return J;
}

int main(int c, char **v) {
    int depth = atoi(v[1]), trees = atoi(v[2]), only = -1; int L = 1 << depth;
    if (trees < 0) { only = trees == -1000 ? 0 : -trees; trees = only + 1; }
    printf("depth %d, %s %d, seed %s: max over the lattice of G^pm - G^eps, relative to the mean of w\n", depth, only < 0 ? "number of random trees" : "only tree", only < 0 ? trees : only, v[3]);
    for (int a = 4; a < c; a++) {
        N = atoi(v[a]); rs = 88172645463325252ULL + 7919ULL * strtoull(v[3], 0, 10); for (int i = 0; i < 20; i++) rnd();
        double worst = 0, ctrl = 1e9, chk = 0; int wt = -1;
        for (int t = 0; t < trees; t++) {
            double W[64]; int T[64], any = 0;
            for (int i = 0; i < L; i++) { W[i] = exp(3 * rnd() - 1.5); T[i] = rnd() < .65; any |= T[i]; }
            if (!any) T[0] = 1;
            if (only >= 0 && t != only) continue;
            if (only >= 0 && a == 4) { printf("  weights and T:"); for (int i = 0; i < L; i++) printf(" %.6f%s", W[i], T[i] ? "*" : ""); printf("\n"); }
            F P = build(depth, W, T, 0, 0), E = build(depth, W, T, 0, 1);
            double d = 0; for (int i = 0; i < (N + 1) * (N + 1); i++) { d = fmax(d, P.g[i] - E.g[i]); chk = fmin(chk, P.g[i] - E.g[i]); }
            d /= P.w; if (d > worst) { worst = d; wt = t; }
            if (N <= 24) { F X = build(depth, W, T, 0, 2); double e = 0; for (int i = 0; i < (N + 1) * (N + 1); i++) e = fmax(e, P.g[i] - X.g[i]); ctrl = fmin(ctrl, e / P.w); free(X.g); }
            free(P.g); free(E.g);
        }
        printf("  N %4d: %.3e (tree %d), N*max = %.4f, min of the difference %.1e", N, worst, wt, N * worst, chk);
        if (N <= 24) printf("; control with |eps|>1 allowed: smallest gain %.3e", ctrl);
        printf("\n"); fflush(stdout);
    }
    return 0;
}
