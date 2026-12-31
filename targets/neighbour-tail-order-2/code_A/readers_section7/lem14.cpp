// Curated by Paata Ivanisvili
// Lemma 14 on separatrices of random truncated GEFs.
// (i)  mu = 1-|F| > 0  =>  mu^2 <= 8 K3 x,  K3 = sup |F'| on D(z, mu/(2 K3))   (K3 computed self-consistently from samples)
// (ii) at stops with small x: c_R' = -2 c_I^2 + O(|F'| x)
// (iii) int (1+c_R)^+ after a stop, as long as x stays below a threshold
#include "sep.h"
int main(int argc, char** argv) {
    int nf = argc > 1 ? atoi(argv[1]) : 100;
    std::mt19937_64 g(argc > 2 ? atoi(argv[2]) : 7);
    long npts = 0, nmu = 0, nst = 0, nsep = 0;
    R wi = 0, wI = 0, wIp = 0, w2 = -10, minx = 1;
    double hist[6] = {0};
    for (int it = 0; it < nf; ++it) {
        Fn f = gef(g, 50);
        auto ss = saddles(f, 2, 12);
        for (C s : ss)
            for (int sg = -1; sg <= 1; sg += 2) {
                C e = unst(f, s) * (R)sg;
                // second order correction is not needed: start very close
                Path p = run(f, s + (R)1e-6L * e, 0, 40, [&](R, C z) { return f.size(z) < 0.02L || std::abs(z) > 3.8L; }, 1, 1e-14L, 0.01L);
                ++nsep;
                size_t n = p.t.size();
                size_t i0 = 0;
                while (i0 < n && std::abs(p.z[i0] - s) < 0.02L) ++i0;
                R cRold = 0;
                bool have = false;
                bool after = false;
                R I1 = 0, I2 = 0;
                for (size_t i = i0; i < n; ++i) {
                    C z = p.z[i], X = f.X(z), F = f.F(z);
                    R x = std::abs(X);
                    C c = F * X * X / (x * x);
                    if (std::abs(z - s) > 0.1L) minx = std::min(minx, x);
                    ++npts;
                    R mu = 1 - std::abs(F);
                    if (mu > 0 && x < 0.5L) {
                        ++nmu;
                        R K3 = std::abs(f.F1(z));
                        for (int rep = 0; rep < 4; ++rep) {
                            R r = mu / (2 * K3), K = K3;
                            for (int a = 0; a < 12; ++a)
                                for (int b = 1; b <= 3; ++b) K = std::max(K, std::abs(f.F1(z + r * (R)b / (R)3 * std::polar((R)1, (R)a * 3.14159265358979L / 6))));
                            K3 = K;
                        }
                        wi = std::max(wi, mu * mu / (8 * K3 * x));
                    }
                    R lim = 0.05L;
                    if (have && cRold > 0 && c.real() <= 0 && x < lim) {
                        ++nst;
                        after = true;
                        I1 = I2 = 0;
                        R d = -2 * c.imag() * c.imag() + (f.F1(z) * X * X * X / (x * x)).real();
                        w2 = std::max(w2, d);
                    }
                    if (after && i + 1 < n) {
                        R h = p.t[i + 1] - p.t[i];
                        I1 += h * (1 + c.real());
                        I2 += h * std::max((R)0, 1 + c.real());
                        if (x > 0.1L) {
                            after = false;
                            wI = std::max(wI, I1);
                            wIp = std::max(wIp, I2);
                        }
                    }
                    cRold = c.real();
                    have = true;
                }
            }
    }
    printf("functions %d, separatrices %ld, points %ld, points with |F|<1 and x<.5: %ld\n", nf, nsep, npts, nmu);
    printf("(i)   max mu^2/(8 K3 x) = %.4Lf   (must be <= 1)\n", wi);
    printf("(ii)  stops with x<0.05: %ld, largest c_R' at a stop = %.3Lf\n", nst, w2);
    printf("(iii) max int(1+c_R) after the stop until x=0.1: %.3Lf, of the positive part: %.3Lf\n", wI, wIp);
    printf("smallest x (away from s): %.2Le\n", minx);
}
