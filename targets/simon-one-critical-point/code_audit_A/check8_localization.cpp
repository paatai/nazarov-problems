// Curated by Paata Ivanisvili
// Direct test of Step 5 (localization), inequality (5):
//   |H_m(x) - sum H_m(x^nu)| + |N_m(x) - sum N_m(x^nu)| <= (C/K) N_m(x),
// with the partition l^{2kappa-1} int_I X^2 = K^{2kappa}, cuts in the longer neighbour, K/8 blocks of length s = 2 lambda/K,
// best block chosen as in the proof (smallest share of the density of N_m and of X^2 on the block and its neighbours).
// x: random multi-scale sequences, x = eps(n)^kappa g(phase), eps(n) a smooth random function between 0.03 and 0.3.
// also: the quotient in (4), N_m(x^nu)/H_m(x^nu) against K^{2kappa/(2 kappa m-1)}.   usage: check8 line|circle m length seed
#define main main_check4
#include "check4_coercivity.cpp"
#undef main
#include <cmath>
static double sstep(double t) { if (t <= 0) return 0; if (t >= 1) return 1; double a = exp(-1 / t), b = exp(-1 / (1 - t)); return a / (a + b); }
// cut-off that minimizes int |chi^(M)|^2: the polynomial of degree 2M-1 (regularized incomplete beta function I_t(M,M))
static double pstep(double t, int M) {
    if (t <= 0) return 0; if (t >= 1) return 1;
    double s = 0; int n = 2 * M - 1;
    for (int k = M; k <= n; k++) s += exp(lgamma(n + 1.0) - lgamma(k + 1.0) - lgamma(n - k + 1.0)) * pow(t, k) * pow(1 - t, n - k);
    return s;
}
int main(int argc, char** argv) {
    line = std::string(argv[1]) == "line"; m = atoi(argv[2]); NN = 1; int LL = atoi(argv[3]); int seed = atoi(argv[4]);
    if (line) LL += LL % 2;
    L = LL; delta = 1; setup();
    int cd = line ? 1 : 2, kap = line ? 2 : 1, Mdiff = kap * m;
    std::mt19937 R(seed); std::normal_distribution<double> nd; std::uniform_real_distribution<double> U(0, 1);
    // random smooth functions as sums of cosines
    auto rnd = [&](int n) { std::vector<double> v; for (int i = 0; i < n; i++) { v.push_back(nd(R)); v.push_back(6.283 * U(R)); } return v; };
    std::vector<double> se = rnd(8), g1 = rnd(10), g2 = rnd(10), gp = rnd(10);
    V x(cd * L, 0);
    double ph = 0;
    for (int j = 0; j < L; j++) {
        double t = (double)j / L, le = 0;
        for (int i = 0; i < 8; i++) le += 0.5 * se[2 * i] * cos(6.283 * (i + 1) * 0.7 * t + se[2 * i + 1]);
        double e = 0.1 * exp(1.1 * tanh(le)); ph += e;
        double a = 0, b = 0, c = 0;
        for (int i = 0; i < 10; i++) { double w = 0.15 * (i + 1); a += 0.35 * g1[2 * i] * cos(w * ph + g1[2 * i + 1]); b += 0.35 * g2[2 * i] * cos(w * ph + g2[2 * i + 1]); c += 0.35 * gp[2 * i] * cos(w * ph + gp[2 * i + 1]); }
        double end = sstep(e * j / 3) * sstep(e * (L - 1 - j) / 3);
        if (line) x[j] = 0.35 * e * e * (a + ((j & 1) ? -1 : 1) * 0.5 * c) * end;
        else { x[2 * j] = 0.7 * e * a * end; x[2 * j + 1] = 0.7 * e * b * end; }
    }
    auto Hf = [&](const V& y) { return line ? H_line(y, nullptr) : H_circle(y, nullptr); };
    Q H0 = Hf(x), N0 = Nfun(x, nullptr);
    int d = (int)filt.size() - 1;
    std::vector<double> dens(L, 0), X2(L, 0), cD(L + 1, 0), cX(L + 1, 0);
    for (int j = 0; j < L; j++) {
        double s = 0, a2 = 0;
        for (int c = 0; c < cd; c++) { Q v = 0; for (int k = 0; k <= d; k++) if (j + k < L) v += filt[k] * x[cd * (j + k) + c]; s += D(v * v); double u = D(x[cd * j + c]); a2 += u * u; }
        X2[j] = a2; dens[j] = s + pow(a2, m + 1);
    }
    for (int j = 0; j < L; j++) { cD[j + 1] = cD[j] + dens[j]; cX[j + 1] = cX[j] + X2[j]; }
    double mx = 0; for (double v : X2) mx = std::max(mx, sqrt(v));
    printf("%s m=%d length=%d seed=%d |x|_oo=%.3f H/N=%.4f\n", argv[1], m, L, seed, mx, D(H0 / N0));
    for (int K : {32, 64, 128, 256, 512}) {
        std::vector<int> a = {0};
        while (a.back() < L) {
            int s = a.back(), e = s; double target = pow(K, 2 * kap);
            while (e < L && pow(e - s, 2 * kap - 1) * (cX[e] - cX[s]) < target) e++;
            if (e >= L) break;
            a.push_back(e);
        }
        int n = (int)a.size() - 1;               // full intervals; the last interval runs to infinity
        if (n < 2) { printf("   K=%d: fewer than 3 intervals\n", K); continue; }
        std::vector<double> chiL(L, 1);           // multiplicative cuts; piece index
        std::vector<int> cut;
        std::vector<double> chi(L, 1);
        for (int v = 1; v <= n; v++) {
            int c = a[v]; double l1 = a[v] - a[v - 1], l2 = v < n ? a[v + 1] - a[v] : 1e18, lam = std::min(l1, l2);
            int nb = std::max(4, K / 8); double s = lam / 4 / nb;
            int dir = l2 >= l1 ? 1 : -1; double bestv = 1e300; int bi = 1;
            auto seg = [&](const std::vector<double>& C, double p, double q) { if (p > q) std::swap(p, q); int i = std::max(0, std::min(L, (int)p)), k = std::max(0, std::min(L, (int)q)); return C[k] - C[i]; };
            double WD = seg(cD, c, c + dir * lam / 4) + 1e-300, WX = seg(cX, c, c + dir * lam / 4) + 1e-300;
            for (int i = 1; i + 1 < nb; i++) { double p = c + dir * s * (i - 1), q = c + dir * s * (i + 2); double val = seg(cD, p, q) / WD + seg(cX, p, q) / WX; if (val < bestv) { bestv = val; bi = i; } }
            double lo = c + dir * s * bi, hi = c + dir * s * (bi + 1); if (lo > hi) std::swap(lo, hi);
            for (int j = std::max(0, (int)lo - 1); j < std::min(L, (int)hi + 2); j++) { double t = (j - lo) / (hi - lo); chi[j] *= t < 0.5 ? 1 - pstep(3 * t, Mdiff) : pstep(3 * t - 2, Mdiff); }
            cut.push_back((int)((lo + hi) / 2));
        }
        cut.push_back(L);
        Q SH = 0, SN = 0; double worst = 0; int st = 0;
        for (int c : cut) {
            c = std::min(c, L); if (c <= st) continue;
            // the piece on its own window (H and N are invariant under even translations)
            int s0 = st - st % 2, e0 = std::min(c, L), wl = e0 - s0 + 4; wl += wl % 2;
            V y(cd * wl, 0); for (int j = st; j < e0; j++) for (int q = 0; q < cd; q++) y[cd * (j - s0) + q] = x[cd * j + q] * (Q)chi[j];
            int keep = L; L = wl; Q h = Hf(y), nn = Nfun(y, nullptr); L = keep;
            SH += h; SN += nn; if (h > 0) worst = std::max(worst, D(nn / h)); st = c;
        }
        double err = D((fabsq(H0 - SH) + fabsq(N0 - SN)) / N0);
        printf("   K=%3d: %3d intervals, relative error in (5) = %.4f, times K = %.2f ; max N/H on the pieces %.2f, K^{2k/(2km-1)} = %.1f\n", K, n + 1, err, err * K, worst, pow(K, 2.0 * kap / (2 * kap * m - 1)));
        fflush(stdout);
    }
}
