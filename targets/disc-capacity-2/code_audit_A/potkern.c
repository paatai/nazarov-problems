/* Kernel for the numerical attack: sum_j q_j * (mean of log|x-.| over element j).
   kind 0: segment with centre p, unit direction t, half length h;  kind 1: ring of radius h;  kind 2: atom.
   gcc -O3 -march=native -ffast-math -shared -fPIC potkern.c -o potkern.so -lmvec -lm */
#include <math.h>
#include <stdlib.h>

static double segval(double a, double b, double h)
{
    double u = a + h, v = a - h, s;
    double lu = u * u + b * b, lv = v * v + b * b;
    s = 0.0;
    if (lu > 0) s += 0.5 * u * log(lu);
    if (lv > 0) s -= 0.5 * v * log(lv);
    s -= 2 * h;
    if (b != 0.0) s += b * (atan(u / b) - atan(v / b));
    return s / (2 * h);
}

void potsum(long nx, const double *x, const double *y, long n, const double *px, const double *py,
            const double *tx, const double *ty, const double *h, const int *kind, const double *q, double *out)
{
    double *r2 = (double *)malloc(n * sizeof(double));
    for (long i = 0; i < nx; i++) {
        double X = x[i], Y = y[i], s = 0.0;
        for (long j = 0; j < n; j++) {
            double dx = X - px[j], dy = Y - py[j];
            r2[j] = dx * dx + dy * dy + 1e-300;
        }
        for (long j = 0; j < n; j++) s += q[j] * 0.5 * log(r2[j]);
        for (long j = 0; j < n; j++) {
            double hh = h[j];
            if (r2[j] < 900.0 * hh * hh) {
                double base = 0.5 * log(r2[j]), val;
                if (kind[j] == 0) {
                    double dx = X - px[j], dy = Y - py[j];
                    val = segval(dx * tx[j] + dy * ty[j], -dx * ty[j] + dy * tx[j], hh);
                } else if (kind[j] == 1) {
                    val = r2[j] > hh * hh ? base : log(hh);
                } else val = base;
                s += q[j] * (val - base);
            }
        }
        out[i] = s;
    }
    free(r2);
}

void potmat(long nx, const double *x, const double *y, long n, const double *px, const double *py,
            const double *tx, const double *ty, const double *h, const int *kind, double *out)
{
    for (long i = 0; i < nx; i++) {
        double X = x[i], Y = y[i];
        double *o = out + i * n;
        for (long j = 0; j < n; j++) {
            double dx = X - px[j], dy = Y - py[j];
            o[j] = 0.5 * log(dx * dx + dy * dy + 1e-300);
        }
        for (long j = 0; j < n; j++) {
            double dx = X - px[j], dy = Y - py[j], hh = h[j], r = dx * dx + dy * dy;
            if (r < 900.0 * hh * hh) {
                if (kind[j] == 0) o[j] = segval(dx * tx[j] + dy * ty[j], -dx * ty[j] + dy * tx[j], hh);
                else if (kind[j] == 1 && r < hh * hh) o[j] = log(hh);
            }
        }
    }
}
