/* Audit of leja-smooth-curves: (tau-)Leja sequences on explicit sets with smooth outer boundary.
   usage: leja set n G rule tau start outprefix
   set: 0 circle, 1 ellipse w+a/w (a=0.6), 2 arc {e^{i phi}: |phi|<=alpha} (alpha=2.4), 3 segment+circle, 4 thin ellipse (a=0.95),
        5 segment [-2,2], 6 curve w+0.25/w+0.15/w^2+0.05i/w^3, 7 two discs of different size, 8 parabola arc t+0.4it^2
   rule: 0 Leja (maximum); tau-Leja choices inside {|w_m|>=tau max}: 1 leftmost parameter on the first component, 2 random,
         3 nearest to the previous point, 4 nearest to a fixed point of the first component, 5 alternate 1 and 0
   start: 0 parameter 0 of component 1, 1 interior point (for sets with a curve), 2 random boundary point
   writes outprefix.nodes: comp theta re im logmax (logmax = log||w_m|| on the fine grid, refined)
   gcc -O3 -march=native -ffast-math leja.c -o leja -lmvec -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static int SET;
static int ncomp(void) { return (SET == 3 || SET == 7) ? 2 : 1; }
static int isarc(int c) { return SET == 2 || SET == 5 || SET == 8 || (SET == 3 && c == 0); }
static cd zf(int c, double t)
{
    cd w = cexp(I * t);
    switch (SET) {
    case 0: return w;
    case 1: return w + 0.6 / w;
    case 2: { double s = sin(1.2); return cexp(2.0 * I * asin(s * cos(t))); }
    case 3: return c == 0 ? -2.0 + cos(t) + 0.0 * I : 1.5 + w;
    case 4: return w + 0.95 / w;
    case 5: return 2.0 * cos(t) + 0.0 * I;
    case 6: return w + 0.25 / w + 0.15 / (w * w) + 0.05 * I / (w * w * w);
    case 7: return c == 0 ? w : 3.0 + 1.0 * I + 0.4 * w;
    case 8: { double x = cos(t); return x + 0.4 * I * x * x; }
    }
    return w;
}
static double *px, *py; static int npt;
static double eval(int c, double t)
{
    cd z = zf(c, t); double X = creal(z), Y = cimag(z), s = 0;
    for (int j = 0; j < npt; j++) { double dx = X - px[j], dy = Y - py[j]; s += log(dx * dx + dy * dy + 1e-300); }
    return 0.5 * s;
}
int main(int ac, char **av)
{
    SET = atoi(av[1]); int n = atoi(av[2]); long G = atol(av[3]); int rule = atoi(av[4]); double tau = atof(av[5]); int start = atoi(av[6]);
    srand48(12345 + SET * 7 + rule);
    int nc = ncomp(); long N = G * nc;
    double *X = malloc(N * 8), *Y = malloc(N * 8), *U = calloc(N, 8), *T = malloc(N * 8);
    px = malloc(n * 8); py = malloc(n * 8);
    for (int c = 0; c < nc; c++) for (long i = 0; i < G; i++) {
        double t = isarc(c) ? M_PI * i / (G - 1) : 2 * M_PI * i / G; T[c * G + i] = t; cd z = zf(c, t); X[c * G + i] = creal(z); Y[c * G + i] = cimag(z); }
    char fn[512]; snprintf(fn, 512, "%s.nodes", av[7]); FILE *f = fopen(fn, "w");
    double lt = log(1 / tau); double tprev = 0; int cprev = 0; cd fixedpt = zf(0, 0.7);
    for (int m = 0; m < n; m++) {
        int c = 0; double t = 0, best = 0; cd z;
        if (m == 0) {
            if (start == 1) { z = SET == 3 ? 1.5 + 0.93 * cexp(0.4 * I) : SET == 7 ? 0.99 * I : 0.9 * zf(0, 0.3); c = -1; }
            else { if (start == 2) { c = lrand48() % nc; t = (isarc(c) ? M_PI : 2 * M_PI) * drand48(); } z = zf(c, t); }
        } else {
            long ib = 0; for (long i = 1; i < N; i++) if (U[i] > U[ib]) ib = i;
            /* refine the maximum by golden section on the neighbouring grid cells */
            int cb = ib / G; double h = isarc(cb) ? M_PI / (G - 1) : 2 * M_PI / G, a = T[ib] - h, b = T[ib] + h;
            if (isarc(cb)) { if (a < 0) a = 0; if (b > M_PI) b = M_PI; }
            double g = 0.6180339887498949, u = b - g * (b - a), v = a + g * (b - a), fu = eval(cb, u), fv = eval(cb, v);
            for (int k = 0; k < 36; k++) { if (fu > fv) { b = v; v = u; fv = fu; u = b - g * (b - a); fu = eval(cb, u); } else { a = u; u = v; fu = fv; v = a + g * (b - a); fv = eval(cb, v); } }
            double tb = 0.5 * (a + b), fb = eval(cb, tb); if (fb < U[ib]) { fb = eval(cb, T[ib]); tb = T[ib]; }
            best = fb; c = cb; t = tb;
            int r = rule; if (r == 5) r = (m & 1) ? 1 : 0;
            if (r) {
                double thr = best - lt; long sel = -1; double dmin = 1e300; long cnt = 0;
                cd ref = r == 3 ? zf(cprev, tprev) : fixedpt;
                for (long i = 0; i < N; i++) if (U[i] >= thr) {
                    if (r == 1) { sel = i; break; }
                    if (r == 2) { cnt++; if (drand48() * cnt < 1) sel = i; }
                    else { double dx = X[i] - creal(ref), dy = Y[i] - cimag(ref), d = dx * dx + dy * dy; if (d < dmin) { dmin = d; sel = i; } }
                }
                if (sel >= 0) { c = sel / G; t = T[sel]; }
            }
            z = zf(c, t); tprev = t; cprev = c;
        }
        fprintf(f, "%d %.17g %.17g %.17g %.17g\n", c, t, creal(z), cimag(z), best);
        px[m] = creal(z); py[m] = cimag(z); npt = m + 1;
        double zx = px[m], zy = py[m];
        for (long i = 0; i < N; i++) { double dx = X[i] - zx, dy = Y[i] - zy; U[i] += 0.5 * log(dx * dx + dy * dy + 1e-300); }
    }
    fclose(f); return 0;
}
