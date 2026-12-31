// Curated by Paata Ivanisvili
// gradient flow of U=log|f|-|z|^2/2 for truncated random entire functions, long double
#pragma once
#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdio>
#include <functional>
#include <random>
#include <vector>
typedef long double R;
typedef std::complex<R> C;
using std::vector;
static const C I(0, 1);

struct Fn {
    vector<C> a;
    void ev(C z, C& f, C& f1, C& f2, C& f3) const {
        f = f1 = f2 = f3 = 0;
        for (int k = (int)a.size() - 1; k >= 0; --k) {
            f3 = f3 * z + f2;
            f2 = f2 * z + f1;
            f1 = f1 * z + f;
            f = f * z + a[k];
        }
        f2 *= 2;
        f3 *= 6;
    }
    C X(C z) const {
        C f, f1;
        f = f1 = 0;
        for (int k = (int)a.size() - 1; k >= 0; --k) {
            f1 = f1 * z + f;
            f = f * z + a[k];
        }
        return z - std::conj(f1 / f);
    }
    C F(C z) const {
        C f, f1, f2, f3;
        ev(z, f, f1, f2, f3);
        C q = f1 / f;
        return f2 / f - q * q;
    }
    C F1(C z) const {
        C f, f1, f2, f3;
        ev(z, f, f1, f2, f3);
        C q = f1 / f;
        return f3 / f - (R)3 * q * f2 / f + (R)2 * q * q * q;
    }
    R size(C z) const {
        C f = 0;
        for (int k = (int)a.size() - 1; k >= 0; --k) f = f * z + a[k];
        return std::abs(f) * std::exp(-std::norm(z) / 2);
    }
    C val(C z) const {
        C f = 0;
        for (int k = (int)a.size() - 1; k >= 0; --k) f = f * z + a[k];
        return f;
    }
};

inline Fn gef(std::mt19937_64& g, int N) {
    std::normal_distribution<double> n(0, std::sqrt(0.5));
    Fn f;
    R s = 1;
    for (int k = 0; k <= N; ++k) {
        if (k) s /= std::sqrt((R)k);
        double u = n(g), v = n(g);
        f.a.push_back(C(u, v) * s);
    }
    return f;
}
inline Fn comb(const Fn& f, const Fn& g, R t) {
    Fn h = f;
    for (size_t k = 0; k < h.a.size(); ++k) h.a[k] += t * g.a[k];
    return h;
}

inline bool newton(const Fn& f, C& z) {
    for (int it = 0; it < 60; ++it) {
        C v = f.X(z), F = f.F(z);
        R det = 1 - std::norm(F);
        C eta = (-v - std::conj(F) * std::conj(v)) / det;
        R m = std::abs(eta);
        if (!(m < 1e6)) return false;
        if (m > 0.3L) eta *= 0.3L / m;
        z += eta;
        if (std::abs(z) > 8) return false;
        if (m < 1e-17L) return true;
    }
    return std::abs(f.X(z)) < 1e-14L;
}
inline vector<C> saddles(const Fn& f, R rad, int n) {
    vector<C> o;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) {
            C z(-rad + 2 * rad * (i + 0.5L) / n, -rad + 2 * rad * (j + 0.5L) / n);
            if (!newton(f, z) || std::abs(z) > rad || std::abs(f.F(z)) <= 1) continue;
            bool nw = true;
            for (C w : o)
                if (std::abs(w - z) < 1e-9L) nw = false;
            if (nw) o.push_back(z);
        }
    return o;
}
inline C unst(const Fn& f, C s) {
    C F = f.F(s);
    return std::sqrt(-std::conj(F) / std::abs(F));
}
// one RK step of order 8 replaced by a Taylor-free classical scheme: RKF 7(8)? use Gragg-Bulirsch-Stoer with fixed columns
inline C gbs(const Fn& f, C z, R H, R& err) {
    static const int ns[7] = {2, 4, 6, 8, 10, 12, 14};
    C T[7][7];
    err = 1e30L;
    for (int i = 0; i < 7; ++i) {
        int n = ns[i];
        R h = H / n;
        C a = z, b = z + h * f.X(z);
        for (int k = 1; k < n; ++k) {
            C c = a + 2 * h * f.X(b);
            a = b;
            b = c;
        }
        T[i][0] = (a + b + h * f.X(b)) / (R)2;
        for (int j = 1; j <= i; ++j) {
            R q = (R)ns[i] / ns[i - j];
            T[i][j] = T[i][j - 1] + (T[i][j - 1] - T[i - 1][j - 1]) / (q * q - 1);
        }
    }
    err = std::abs(T[6][6] - T[6][5]);
    return T[6][6];
}
struct Path {
    vector<R> t;
    vector<C> z;
};
// integrate until stop(t,z) is true; relative tolerance with respect to |X|
inline Path run(const Fn& f, C z, R t0, R tmax, std::function<bool(R, C)> stop, R dir = 1, R tol = 1e-16L, R hmax = 0.05L) {
    Path p;
    R t = t0, h = 0.01L;
    p.t.push_back(t);
    p.z.push_back(z);
    while (std::abs(t - t0) < tmax && !stop(t, z)) {
        h = std::min(h, hmax);
        h = std::min(h, tmax - std::abs(t - t0));
        if (h < 1e-15L) break;
        R e;
        C w = gbs(f, z, dir * h, e);
        R sc = tol * std::abs(f.X(z)) + 3e-17L;
        if (e <= sc || h < 2e-4L) {
            t += dir * h;
            z = w;
            p.t.push_back(t);
            p.z.push_back(z);
            h *= std::min((R)2, std::max((R)0.5, 0.8L * std::pow(sc / (e + 1e-30L), 1.0L / 13)));
        } else
            h *= std::max((R)0.2, 0.8L * std::pow(sc / e, 1.0L / 13));
    }
    return p;
}
