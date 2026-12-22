/* Curated by Paata Ivanisvili
   Audit A of N026: with PRESCRIBED signs the two classes of multipliers have different minimal costs.
   Tree of depth 1, weights a on J_+, b on J_-; psi>=1 is required on J_+ and psi<=-1 on J_-.
   Costs of the leaves: a*u(p,q) and b*u(1-q,1-p), u(p,q) = |q-p| if min(p,q)<=0, p+q if p,q>=0.
   Lattice (1/N)Z^2 in the box [-L,1+L]^2 (both classes are restricted to the box); minimal costs for +-1 moves (axis-parallel) and for
   |eps|<=1 moves (dp*dq<=0), waiting steps allowed.   usage: ./prescribed_signs a b L N1 N2 ...                                       */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int M;
static double u(double p, double q) { return (p <= 0 || q <= 0) ? fabs(q - p) : p + q; }
static void env(double *y, int st, int n) {
    static int h[4096]; int k = 0;
    for (int i = 0; i <= n; i++) { while (k >= 2 && (y[h[k-1]*st]-y[h[k-2]*st])*(i-h[k-2]) >= (y[i*st]-y[h[k-2]*st])*(h[k-1]-h[k-2])) k--; h[k++] = i; }
    for (int a = 0; a + 1 < k; a++) for (int i = h[a]+1; i < h[a+1]; i++) y[i*st] = y[h[a]*st] + (y[h[a+1]*st]-y[h[a]*st])*(i-h[a])/(double)(h[a+1]-h[a]);
}
static void sep(double *g) {
    double *o = malloc(sizeof(double)*M*M), d = 1;
    while (d > 1e-14) { memcpy(o, g, sizeof(double)*M*M); for (int i = 0; i < M; i++) env(g+i*M, 1, M-1); for (int j = 0; j < M; j++) env(g+j, M, M-1);
        d = 0; for (int i = 0; i < M*M; i++) d = fmax(d, o[i]-g[i]); }
    free(o);
}
static void split(double *r, const double *A, const double *B, int eps) {
    for (int i = 0; i < M; i++) for (int j = 0; j < M; j++) {
        int di = i < M-1-i ? i : M-1-i, dj = j < M-1-j ? j : M-1-j; double b = r[i*M+j];
        for (int a = -di; a <= di; a++) { int c0 = -dj, c1 = dj; if (!eps) { if (a) c0 = c1 = 0; } else { if (a > 0) c1 = 0; else if (a < 0) c0 = 0; }
            for (int c = c0; c <= c1; c++) { double v = .5*(A[(i+a)*M+j+c] + B[(i-a)*M+j-c]); if (v < b) b = v; } }
        r[i*M+j] = b; }
}
int main(int c, char **v) {
    double a = atof(v[1]), b = atof(v[2]), L = atof(v[3]);
    for (int k = 4; k < c; k++) {
        int N = atoi(v[k]), l = (int)(L*N + .5); M = N + 2*l + 1;
        double *A = malloc(sizeof(double)*M*M), *B = malloc(sizeof(double)*M*M), *P = malloc(sizeof(double)*M*M), *E = malloc(sizeof(double)*M*M), *o = malloc(sizeof(double)*M*M);
        for (int i = 0; i < M; i++) for (int j = 0; j < M; j++) { double p = (i-l)/(double)N, q = (j-l)/(double)N; A[i*M+j] = a*u(p,q); B[i*M+j] = b*u(1-q,1-p); P[i*M+j] = E[i*M+j] = 1e9; }
        split(P, A, B, 0); sep(P);
        split(E, A, B, 1); sep(E);
        for (int it = 0; it < 60; it++) { memcpy(o, E, sizeof(double)*M*M); split(E, o, o, 1); sep(E); double d = 0; for (int i = 0; i < M*M; i++) d = fmax(d, o[i]-E[i]); if (d < 1e-12) break; }
        double d = 0; int I = 0, J = 0; for (int i = l; i <= l+N; i++) for (int j = l; j <= l+N; j++) if (P[i*M+j]-E[i*M+j] > d) { d = P[i*M+j]-E[i*M+j]; I = i; J = j; }
        printf("a=%g b=%g L=%g N=%3d: max over the square of (cost +-1) - (cost |eps|<=1) = %.5f at p=%.3f q=%.3f (costs %.5f, %.5f)\n", a, b, L, N, d, (I-l)/(double)N, (J-l)/(double)N, P[I*M+J], E[I*M+J]);
        fflush(stdout); free(A); free(B); free(P); free(E); free(o);
    }
}
