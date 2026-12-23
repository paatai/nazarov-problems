// Curated by Paata Ivanisvili
// Floating point test of Theorem 2' (evidence only).  K = { |<x,n_i>| <= h_i } origin-symmetric polytope with N pairs of facets, K_1 = B.
// Exact perimeters of the central sections (polygons, through the convex hull of the dual points), spherical harmonic analysis on a
// Gauss-Legendre x uniform grid up to degree L.  Output: sup|f|, |f|_{L^2}, |E|_{H^{1/2}}, ratio |f|/|E|.
// g++ -O2 -o polytope_sections polytope_sections.cpp ; ./polytope_sections
#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
typedef double D;
typedef complex<double> Cx;
const D PI = acos(-1.0);
struct P2 { D x, y; };

static D perimeter(const vector<P2>& c) {            // polygon {y : <y,c_j> <= 1 for all j}, c symmetric set
    vector<P2> p = c;
    sort(p.begin(), p.end(), [](const P2& a, const P2& b) { return a.x < b.x || (a.x == b.x && a.y < b.y); });
    int n = p.size(), k = 0;
    vector<P2> h(2 * n + 2);
    auto cr = [](const P2& o, const P2& a, const P2& b) { return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x); };
    for (int i = 0; i < n; i++) { while (k >= 2 && cr(h[k - 2], h[k - 1], p[i]) <= 0) k--; h[k++] = p[i]; }
    for (int i = n - 2, t = k + 1; i >= 0; i--) { while (k >= t && cr(h[k - 2], h[k - 1], p[i]) <= 0) k--; h[k++] = p[i]; }
    k--;
    vector<P2> v(k);                                   // vertex of the polygon = intersection of two consecutive dual lines
    for (int i = 0; i < k; i++) {
        P2 a = h[i], b = h[(i + 1) % k];
        D d = a.x * b.y - a.y * b.x;
        v[i] = {(b.y - a.y) / d, (a.x - b.x) / d};
    }
    D s = 0;
    for (int i = 0; i < k; i++) s += hypot(v[i].x - v[(i + 1) % k].x, v[i].y - v[(i + 1) % k].y);
    return s;
}

int main() {
    mt19937_64 rng(5);
    normal_distribution<D> N01;
    uniform_real_distribution<D> U01;
    const int L = 200, nt = L + 24, np = 2 * L + 48;
    vector<D> t(nt), w(nt);
    for (int i = 0; i < nt; i++) {                     // Gauss-Legendre nodes
        D x = cos(PI * (i + 0.75) / (nt + 0.5)), dp = 1;
        for (int it = 0; it < 60; it++) {
            D p0 = 1, p1 = x;
            for (int l = 1; l < nt; l++) { D p2 = ((2 * l + 1) * x * p1 - l * p0) / (l + 1); p0 = p1; p1 = p2; }
            dp = nt * (x * p1 - p0) / (x * x - 1);
            D dx = p1 / dp; x -= dx;
            if (fabs(dx) < 1e-15) break;
        }
        t[i] = x; w[i] = 2 / ((1 - x * x) * dp * dp);
    }
    vector<Cx> ex(np);
    for (int j = 0; j < np; j++) ex[j] = polar(1.0, -2 * PI * j / np);
    struct Case { const char* name; int N; D jitter; };
    vector<Case> cases = {{"spiral", 40, 0}, {"spiral", 100, 0}, {"spiral", 300, 0}, {"spiral", 1000, 0}, {"random", 100, 0}, {"random", 300, 0},
                          {"random", 1000, 0}, {"random+heights", 300, 1}, {"random+heights", 1000, 1}, {"ball with 6 facets", -3, 0}, {"ball with 60 facets", -30, 0}, {"ball with 300 facets", -150, 0},
                          {"hull(ball,12 points)", 6, 7}, {"hull(ball,60 points)", 30, 7}, {"hull(ball,300 points)", 150, 7}};
    for (auto& cs : cases) {
        bool cut = cs.N < 0, hullb = cs.jitter == 7;
        int N = abs(cs.N);
        vector<vector<D>> n(N, vector<D>(3));
        vector<D> h(N, 1.0);
        D capeps = cut ? min(0.02, 0.6 / N) : 0;
        for (int i = 0; i < N; i++) {
            if (string(cs.name) == "spiral" || cut || hullb) {
                D z = (i + 0.5) / N, ph = PI * (1 + sqrt(5.0)) * (i + 0.5), r = sqrt(1 - z * z);
                n[i] = {r * cos(ph), r * sin(ph), z};
            } else {
                D a = N01(rng), b = N01(rng), c = N01(rng), r = sqrt(a * a + b * b + c * c);
                n[i] = {a / r, b / r, c / r};
            }
            if (cs.jitter == 1) h[i] = 1 + U01(rng) * 2.0 / N;
            if (cut) h[i] = 1 - capeps;
        }
        D apex = hullb ? 1 + min(0.02, 0.6 / N) : 0;    // vertices at distance apex
        auto rhof = [&](const D* x) {
            if (hullb) {                                // hull of the ball and the points +-apex n_i: support cones
                D r = 1;
                for (int i = 0; i < N; i++) {
                    D c = fabs(x[0] * n[i][0] + x[1] * n[i][1] + x[2] * n[i][2]);
                    if (c > 1 / apex) { D al = acos(min(1.0, c)), be = acos(1 / apex);   // tangent segment from the apex touches the sphere at angle be
                        r = max(r, 1 / cos(be - al)); }
                }
                return r;
            }
            D m = cut ? 1 : 0;
            for (int i = 0; i < N; i++) m = max(m, fabs(x[0] * n[i][0] + x[1] * n[i][1] + x[2] * n[i][2]) / h[i]);
            return 1 / m;
        };
        vector<vector<D>> E(nt, vector<D>(np)), f(nt, vector<D>(np));
        D mean = 0;
        for (int i = 0; i < nt; i++) for (int j = 0; j < np; j++) {
            D r = sqrt(1 - t[i] * t[i]), x[3] = {r * cos(2 * PI * j / np), r * sin(2 * PI * j / np), t[i]};
            f[i][j] = rhof(x) - 1; mean += w[i] * 2 * PI / np * f[i][j] / (4 * PI);
        }
        if (cut || hullb) mean = 0;
        for (int i = 0; i < nt; i++) for (int j = 0; j < np; j++) {
            if (t[i] < 0) continue;                     // E is even
            D r = sqrt(1 - t[i] * t[i]), u[3] = {r * cos(2 * PI * j / np), r * sin(2 * PI * j / np), t[i]};
            D a[3], b[3];
            if (fabs(u[2]) < 0.9) { D q = hypot(u[0], u[1]); a[0] = u[1] / q; a[1] = -u[0] / q; a[2] = 0; }
            else { D q = hypot(u[1], u[2]); a[0] = 0; a[1] = u[2] / q; a[2] = -u[1] / q; }
            b[0] = u[1] * a[2] - u[2] * a[1]; b[1] = u[2] * a[0] - u[0] * a[2]; b[2] = u[0] * a[1] - u[1] * a[0];
            D per;
            if (cut || hullb) {                         // disc with disjoint chords cut off, resp. disc with disjoint tangent caps added
                per = 2 * PI;
                for (int k = 0; k < N; k++) {
                    D A = a[0] * n[k][0] + a[1] * n[k][1] + a[2] * n[k][2], B = b[0] * n[k][0] + b[1] * n[k][1] + b[2] * n[k][2], R = hypot(A, B);
                    if (cut && R > h[k]) { D al = acos(h[k] / R); per += 2 * (2 * sin(al) - 2 * al); }
                    if (hullb && R * apex > 1) {        // section of the tangent cone: integrate the length element numerically
                        D be = acos(1 / apex); int M = 400; D c0 = acos(min(1.0, 1 / (apex * R))), s = 0;
                        for (int q = 0; q < M; q++) {   // angle psi in the plane from the projection of n_k, |psi| <= c0
                            auto rh = [&](D psi) { D c = R * cos(psi); D al = acos(min(1.0, c)); return 1 / cos(be - al); };
                            D p0 = -c0 + 2 * c0 * q / M, p1 = -c0 + 2 * c0 * (q + 1) / M, r0 = rh(p0), r1 = rh(p1);
                            s += sqrt(max(0.0, r0 * r0 + r1 * r1 - 2 * r0 * r1 * cos(p1 - p0)));
                        }
                        per += 2 * (s - 2 * c0);
                    }
                }
            } else {
                vector<P2> c(2 * N);
                for (int k = 0; k < N; k++) {
                    D A = (a[0] * n[k][0] + a[1] * n[k][1] + a[2] * n[k][2]) / h[k], B = (b[0] * n[k][0] + b[1] * n[k][1] + b[2] * n[k][2]) / h[k];
                    c[2 * k] = {A, B}; c[2 * k + 1] = {-A, -B};
                }
                per = perimeter(c);
            }
            D val = per / (1 + mean) - 2 * PI;
            E[i][j] = val;
            E[nt - 1 - i][(j + np / 2) % np] = val;
        }
        D sup = 0, l2 = 0;
        for (int i = 0; i < nt; i++) for (int j = 0; j < np; j++) {
            D v = (1 + f[i][j]) / (1 + mean) - 1; sup = max(sup, fabs(v)); l2 += w[i] * 2 * PI / np * v * v;
        }
        vector<D> en(L + 1, 0.0);
        for (int m = 0; m <= L; m += 1) {
            vector<Cx> c(nt);
            for (int i = 0; i < nt; i++) { Cx s = 0; for (int j = 0; j < np; j++) s += E[i][j] * ex[(long)j * m % np]; c[i] = s / (D)np; }
            vector<D> p0(nt, 0.0), p1(nt);
            for (int i = 0; i < nt; i++) p1[i] = exp(0.5 * (log((2 * m + 1) / 2.0) + lgamma(2 * m + 1.0)) - lgamma(m + 1.0) - m * log(2.0) + 0.5 * m * log1p(-t[i] * t[i]));
            for (int l = m; l <= L; l++) {
                Cx s = 0; for (int i = 0; i < nt; i++) s += w[i] * p1[i] * c[i];
                en[l] += (m ? 2 : 1) * norm(s) * 2 * PI;
                D A = sqrt((2.0 * l + 1) * (2 * l + 3) / ((l + 1.0 - m) * (l + 1.0 + m)));
                D B = l > m ? sqrt((2.0 * l + 3) * (l - m) * (l + m) / ((2.0 * l - 1) * (l + 1.0 - m) * (l + 1.0 + m))) : 0;
                for (int i = 0; i < nt; i++) { D p2 = A * t[i] * p1[i] - B * p0[i]; p0[i] = p1[i]; p1[i] = p2; }
            }
        }
        D H = 0, tail = 0;
        for (int l = 0; l <= L; l++) { H += (1 + l) * en[l]; if (l > L / 2) tail += (1 + l) * en[l]; }
        printf("%-22s N=%4d pairs: sup|f| %.5f  |f|_2 %.6f  |E|_{H1/2} %.6f  (degrees > %d: %.1f%% of the square)  ratio %.4f\n", cs.name, N, sup, sqrt(l2), sqrt(H), L / 2, 100 * tail / H, sqrt(l2 / H));
        fflush(stdout);
    }
}
