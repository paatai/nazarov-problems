// Curated by Paata Ivanisvili
// Where is H_m/N_m small on the line?  Continuum limit near y=2 (exact band-edge formula, Lemma lem:energy of paper I):
// Hill operator -v'' - u v, u = c + a cos t (wave number 1 by scaling), t = site n, y = 2 - lam.
// mean H_m per site = (1/pi) int_0^oo (4 lam)^{2m} 2 sqrt(lam) gamma dlam + int_{lam<0} F d rho, F(s) = int_0^s (4r)^{2m} 2 sqrt(r) dr.
// x_j = u/2, N_m per site = 2 ( mean |x^{(2m)}|^2 + mean |x|^{2m+2} ), derivatives in n.
// The wave alone has its gap at lam = 1/4; a positive background c moves the gap towards lam = 0, where the weight vanishes.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
using std::vector;
static const double PI = M_PI;
static double disc(double lam, double a, double c) {  // half trace of the period matrix
    const int S = 256; double h = 2 * PI / S, v[2] = {1, 0}, d[2] = {0, 1};
    static double cs[2 * 256 + 1]; static bool init = false;
    if (!init) { for (int i = 0; i <= 2 * S; i++) cs[i] = cos(PI * i / S); init = true; }
    for (int s = 0; s < S; s++) {
        double q0 = -(lam + c + a * cs[2 * s]), qm = -(lam + c + a * cs[2 * s + 1]), q1 = -(lam + c + a * cs[2 * s + 2]);
        for (int w = 0; w < 2; w++) {
            double k1v = d[w], k1d = q0 * v[w], k2v = d[w] + h / 2 * k1d, k2d = qm * (v[w] + h / 2 * k1v);
            double k3v = d[w] + h / 2 * k2d, k3d = qm * (v[w] + h / 2 * k2v), k4v = d[w] + h * k3d, k4d = q1 * (v[w] + h * k3v);
            v[w] += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); d[w] += h / 6 * (k1d + 2 * k2d + 2 * k3d + k4d);
        }
    }
    return (v[0] + d[1]) / 2;
}
static double meanH(int m, double a, double c) {
    const double T = 2 * PI;
    double I = 0; const int G = 1500; double lmax = 1.7 + 2 * fabs(a);
    for (int i = 0; i < G; i++) { double s = (i + 0.5) / G, lam = lmax * s * s, w = lmax * 2 * s / G; double D = fabs(disc(lam, a, c)); if (D > 1) I += w * pow(4 * lam, 2 * m) * 2 * sqrt(lam) * acosh(D) / T; }
    I /= PI;
    double lo = -(fabs(a) + fabs(c)) - 1e-9, J = 0, cur = 0, prev = PI * 0; const int K = 800; bool first = true;
    double pw = pow(4.0, 2 * m) * 2 / (2 * m + 1.5);
    for (int i = 0; i <= K; i++) {   // int F d rho = - int F(lam) d(ids)
        double lam = lo * (1 - (double)i / K); double D = disc(lam, a, c), th = acos(std::max(-1.0, std::min(1.0, D)));
        if (first) { prev = th; first = false; }
        double dn = fabs(th - prev) / (PI * T); prev = th; cur += dn;
        double mid = lam - lo / K / 2 * (-1); if (mid > 0) mid = 0;
        J += dn * pw * pow(fabs(lam) + 0.5 * fabs(lo) / K, 2 * m + 1.5);
    }
    return I + J;
}
static double ratio(int m, double a, double c) {
    double s = 0; for (int i = 0; i < 256; i++) s += pow(fabs((c + a * cos(2 * PI * i / 256)) / 2), 2 * m + 2) / 256;
    return meanH(m, a, c) / (2 * (a * a / 8 + s));
}
int main() {
    puts("Curated by Paata Ivanisvili");
    for (int m = 1; m <= 4; m++) {
        printf("m=%d: linear regime a=0.001, c=0: %.4f (exact value 0.5)\n", m, ratio(m, 1e-3, 0));
        double b = 9, a0 = 0, c0 = 0;
        for (int i = 0; i < 20; i++) for (int j = 0; j < 20; j++) { double a = 0.01 * pow(80, i / 19.0), c = -0.02 + 0.32 * j / 19, r = ratio(m, a, c); if (r < b) { b = r; a0 = a; c0 = c; } }
        for (double st = 0.25; st > 0.004;) { bool imp = false; double tr[4][2] = {{a0 * (1 + st), c0}, {a0 / (1 + st), c0}, {a0, c0 + st * 0.05}, {a0, c0 - st * 0.05}}; for (auto& t : tr) { double r = ratio(m, t[0], t[1]); if (r < b) { b = r; a0 = t[0]; c0 = t[1]; imp = true; } } if (!imp) st /= 2; }
        printf("   minimum of H_m/N_m over u = c + a cos t: %.5f at a = %.4f, c = %.4f\n", b, a0, c0); fflush(stdout);
    }
}
