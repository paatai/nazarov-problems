// Blind reconstruction A, tests of Theorems 2 and 3.   g++ -O2 -std=c++17 check_thm2_3.cpp && ./a.out
//
// (1) Theorem 2, n=2, f = point masses c_i (limit of small discs), t=1: U = union of all discs B with mu(B) > |B|. For a centre a
//     the largest admissible radius is max{ sqrt(m_k/pi) : |a-p_(k)| < sqrt(m_k/pi) }, m_k = mass of the k nearest points. Centres
//     and points on a grid, so |U| is slightly underestimated. Claim: mu(U) <= |U|.
// (2) Theorem 3, n=1: exact values of M 1_E on a grid for the iterated sets E_N = (0,1) cap P_1 cap ... cap P_N, P_j periodic with
//     density theta and rapidly decreasing periods: |{M1_E >= theta^k}| theta^k/|E|, and ||M1_E||_p^p/|E| against p/(p-1).
// (3) Theorem 3(b), n=2: E = unit square cap strips of density t; area of {M1_E > t} for discs, on a pixel grid.
#include <bits/stdc++.h>
using namespace std;
typedef double D; mt19937_64 rng(3);
D uni() { return uniform_real_distribution<D>(0, 1)(rng); }

D quot(vector<array<D, 2>> p, vector<D> c, int G) {
    D tot = accumulate(c.begin(), c.end(), 0.), R = sqrt(tot / M_PI), lo[2] = {1e9, 1e9}, hi[2] = {-1e9, -1e9};
    for (auto &q : p) for (int k : {0, 1}) lo[k] = min(lo[k], q[k]), hi[k] = max(hi[k], q[k]);
    D h = max(hi[0] - lo[0], hi[1] - lo[1]) / G + 4 * R / G; int n0 = (hi[0] - lo[0] + 4 * R) / h + 2, n1 = (hi[1] - lo[1] + 4 * R) / h + 2;
    vector<char> in(n0 * n1, 0); vector<pair<D, D>> o(p.size());
    for (int i = 0; i < n0; i++) for (int j = 0; j < n1; j++) {
        D x = lo[0] - 2 * R + i * h, y = lo[1] - 2 * R + j * h, m = 0, best = 0;
        for (size_t k = 0; k < p.size(); k++) o[k] = {hypot(p[k][0] - x, p[k][1] - y), c[k]};
        sort(o.begin(), o.end());
        for (auto &q : o) { m += q.second; D r = sqrt(m / M_PI); if (q.first < r) best = r; }
        if (best == 0) continue;
        int w = best / h;
        for (int a = max(0, i - w); a <= min(n0 - 1, i + w); a++) {
            int v = sqrt(max(0., best * best / h / h - D(a - i) * (a - i)));
            memset(&in[a * n1 + max(0, j - v)], 1, min(n1 - 1, j + v) - max(0, j - v) + 1);
        }
    }
    return tot / (accumulate(in.begin(), in.end(), 0L) * h * h);
}

struct Set1 { vector<D> l, r, cum; };                                   // disjoint intervals, cum[i] = measure of the first i
Set1 make(D th, int N, D per) {
    Set1 E; E.l = {0}; E.r = {1}; D dl = 1;
    for (int j = 0; j < N; j++) {
        dl /= per * (1 + .013 * j); Set1 H;
        for (size_t i = 0; i < E.l.size(); i++) for (long k = E.l[i] / dl - 1; k * dl < E.r[i]; k++) {
            D a = max(E.l[i], k * dl), b = min(E.r[i], (k + th) * dl); if (b > a) H.l.push_back(a), H.r.push_back(b);
        }
        E = H;
    }
    E.cum = {0}; for (size_t i = 0; i < E.l.size(); i++) E.cum.push_back(E.cum.back() + E.r[i] - E.l[i]);
    return E;
}
vector<D> Mplus(const Set1 &E, const vector<D> &X) {                      // sup over b>x of |E cap [x,b]|/(b-x), X increasing; upper hull of (r_i, F(r_i))
    int J = E.l.size(), k = J; vector<D> out(X.size(), 0); vector<int> H;
    for (int i = (int)X.size() - 1; i >= 0; i--) {
        while (k > 0 && E.r[k - 1] > X[i]) {
            k--; D x = E.r[k], y = E.cum[k + 1];
            while (H.size() >= 2) { int a = H[H.size() - 1], b = H[H.size() - 2]; if ((E.cum[a + 1] - y) * (E.r[b] - x) <= (E.cum[b + 1] - y) * (E.r[a] - x)) H.pop_back(); else break; }
            H.push_back(k);
        }
        if (H.empty()) continue;
        D Fx = E.cum[k] + max(0., X[i] - E.l[k]); auto s = [&](int q) { return (E.cum[H[q] + 1] - Fx) / (E.r[H[q]] - X[i]); };
        int lo = 0, hi = H.size() - 1; while (lo < hi) { int m = (lo + hi) / 2; if (s(m) < s(m + 1)) lo = m + 1; else hi = m; }
        out[i] = s(lo);
    }
    return out;
}

int main() {
    printf("(1) mu(U)/|U| for point masses in the plane, t=1 (claim: <= 1)\n"); D worst = 0;
    for (int N : {1, 2, 3, 5, 8, 15}) {
        D v = 0;
        for (int tr = 0; tr < 25; tr++) {
            D s = sqrt(N) * (.3 + 1.3 * uni()); vector<array<D, 2>> p(N); vector<D> c(N); bool e = tr % 2;
            for (int i = 0; i < N; i++) p[i] = {s * uni(), s * uni()}, c[i] = e ? -log(uni()) : 1;
            v = max(v, quot(p, c, 220));
        }
        worst = max(worst, v); printf("  %d masses, 25 random configurations: largest ratio %.4f\n", N, v);
    }
    for (int m : {1, 2, 3, 5, 8}) {
        vector<array<D, 2>> p; D q = sqrt(sqrt(3.) / 2);
        for (int i = -2 * m; i <= 2 * m; i++) for (int j = -2 * m; j <= 2 * m; j++) { D x = (i + j / 2.) / q, y = j * sqrt(3.) / 2 / q; if (hypot(x, y) <= m * 1.08 + .1) p.push_back({x, y}); }
        D v = quot(p, vector<D>(p.size(), 1.), 300); worst = max(worst, v); printf("  %zu unit masses, triangular lattice, cells of area 1: ratio %.4f\n", p.size(), v);
    }
    printf("  %s\n", worst <= 1 ? "no violation" : "VIOLATION"); fflush(stdout);

    printf("(2) n=1, iterated sets\n");
    struct P { D th; int N; D per; };
    for (P q : {P{.5, 1, 200}, P{.5, 2, 100}, P{.5, 3, 60}, P{.7, 3, 60}, P{.8, 3, 60}, P{.8, 4, 30}, P{.9, 4, 30}}) {
        Set1 E = make(q.th, q.N, q.per), F; D mE = E.cum.back(); for (int i = E.l.size() - 1; i >= 0; i--) F.l.push_back(-E.r[i]), F.r.push_back(-E.l[i]);
        F.cum = {0}; for (size_t i = 0; i < F.l.size(); i++) F.cum.push_back(F.cum.back() + F.r[i] - F.l[i]);
        vector<D> X, W; long n = 4000000;                                   // stratified points in (0,1), geometric grid outside
        for (long i = 0; i < n; i++) X.push_back((i + uni()) / n), W.push_back(1. / n);
        int o = 20000; D g = pow(1e7 / 1e-6, 1. / o); D s = 1e-6; for (int i = 0; i < o; i++, s *= g) X.push_back(1 + s * sqrt(g)), W.push_back(2 * s * (g - 1));
        vector<D> a = Mplus(E, X), Y(X.size()); for (size_t i = 0; i < X.size(); i++) Y[X.size() - 1 - i] = -X[i];
        vector<D> b = Mplus(F, Y); D L[9] = {0}, S[3] = {0}; D pp[3] = {1.5, 2, 4};
        for (size_t i = 0; i < X.size(); i++) {
            D m = max(a[i], b[X.size() - 1 - i]); for (int k = 1; k <= q.N; k++) if (m >= pow(q.th, k) * (1 - 1e-9)) L[k] += W[i];
            for (int k = 0; k < 3; k++) S[k] += W[i] * pow(m, pp[k]);
        }
        printf("  theta=%.1f N=%d, %zu intervals: |{M1_E>=theta^k}| theta^k/|E|, k=1..N:", q.th, q.N, E.l.size()); for (int k = 1; k <= q.N; k++) printf(" %.4f", L[k] / mE * pow(q.th, k)); printf("\n");
        for (int k = 0; k < 3; k++) {
            D gp = 0, p = pp[k], th = q.th; for (int i = 0; i < 20000; i++) gp += pow(th / (th + (i + .5) / 20000 * (1 - th) / 2), p) / 20000;
            D lim = 1 + pow(th, q.N * (p - 1)) * 2 / (p - 1); for (int i = 1; i <= q.N; i++) lim += pow(th, -i) * (1 - th) * pow(th, (i - 1) * p) * gp;
            printf("    p=%.1f: ||M1_E||^p/|E| = %.4f, limit of fine periods %.4f, then N->oo %.4f, p/(p-1) = %.4f\n", p, S[k] / mE, lim, 1 + (1 - th) * gp / th / (1 - pow(th, p - 1)), p / (p - 1));
        }
        fflush(stdout);
    }
}
