/* Curated by Paata Ivanisvili
   Descending separatrix of the saddle at infinity for U = log|w^3-3gw+d| - (3/2)log(1+|w|^2).
   Dormand-Prince 5(4), step control with the complex modulus. Returns the index of the end point
   in w[0..2], or -1. sign = +1: along +R, -1: along -R; dir = +1 descending. */
#include <complex.h>
#include <math.h>
typedef double complex C;

static double chord(C a, C b) {
    double x = cabs(a), y = cabs(b);
    return 2 * cabs(a - b) / sqrt((1 + x * x) * (1 + y * y));
}
static C rhs(C w, double g, C d, const C *r) {
    double m = creal(w) * creal(w) + cimag(w) * cimag(w);
    C N = w * w - g + 2 * g * m - d * conj(w), P = (w - r[0]) * (w - r[1]) * (w - r[2]);
    C V = -P * conj(N);
    double s = 0;
    for (int i = 0; i < 3; i++) s += 1 / chord(w, r[i]);
    return V / cabs(V) * 0.5 * (1 + m) / s;
}
int endpoint(double g, double d1, double d2, const double *rr, int sign, double rtol, long *steps) {
    C d = d1 + I * d2, r[3];
    for (int i = 0; i < 3; i++) r[i] = rr[2 * i] + I * rr[2 * i + 1];
    double dmin = 9, sep = 1e300, rmax = 0;
    for (int i = 0; i < 3; i++) {
        rmax = fmax(rmax, cabs(r[i]));
        for (int j = 0; j < i; j++) { dmin = fmin(dmin, chord(r[i], r[j])); sep = fmin(sep, cabs(r[i] - r[j])); }
    }
    double xi = 1e-4 * fmin(1 / (1 + cabs(d)), 1 / (1 + rmax)), c = d2 / (6 * g + 1);
    C w = 1 / (sign * xi + I * c * xi * xi), k1 = rhs(w, g, d, r);
    double h = 1e-3, atol = 1e-2 * rtol * sep;
    for (long n = 0; n < 2000000; n++) {
        C k2 = rhs(w + h * (k1 / 5), g, d, r);
        C k3 = rhs(w + h * (3 * k1 / 40 + 9 * k2 / 40), g, d, r);
        C k4 = rhs(w + h * (44 * k1 / 45 - 56 * k2 / 15 + 32 * k3 / 9), g, d, r);
        C k5 = rhs(w + h * (19372 * k1 / 6561 - 25360 * k2 / 2187 + 64448 * k3 / 6561 - 212 * k4 / 729), g, d, r);
        C k6 = rhs(w + h * (9017 * k1 / 3168 - 355 * k2 / 33 + 46732 * k3 / 5247 + 49 * k4 / 176 - 5103 * k5 / 18656), g, d, r);
        C w1 = w + h * (35 * k1 / 384 + 500 * k3 / 1113 + 125 * k4 / 192 - 2187 * k5 / 6784 + 11 * k6 / 84);
        C k7 = rhs(w1, g, d, r);
        C e = h * (71 * k1 / 57600 - 71 * k3 / 16695 + 71 * k4 / 1920 - 17253 * k5 / 339200 + 22 * k6 / 525 - k7 / 40);
        double err = cabs(e) / (atol + rtol * cabs(w1));
        if (!(err <= 1)) { h *= isfinite(err) ? fmax(0.2, 0.9 * pow(err, -0.2)) : 0.2; if (h < 1e-14) break; continue; }
        w = w1; k1 = k7;
        for (int i = 0; i < 3; i++) if (chord(w, r[i]) < 1e-3 * dmin) { *steps = n; return i; }
        h *= fmin(4, 0.9 * pow(err + 1e-10, -0.2));
        if (h > 0.5) h = 0.5;
    }
    return -1;
}
