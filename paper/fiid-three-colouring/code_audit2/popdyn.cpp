// Lemma 2.3 numerically: the law of the pair (Z_n(u,v), Z_{n+1}(u,v)) obeys the recursion (2.3) with d-1 independent
// pairs and the same (U_v, pi_v).  A population of N pairs is iterated (population dynamics; evidence, not proof).
// Printed: rho_n(T) = P(time of Z_n <= T, Z_n != Z_{n+1}) + P(time of Z_{n+1} <= T, Z_n != Z_{n+1}).
//   popdyn d k N steps seed
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
struct M { double t; int c; };                       // c = -1: no message
int main(int, char **a) {
    int d = atoi(a[1]), k = atoi(a[2]), N = atoi(a[3]), S = atoi(a[4]); mt19937_64 r(atoll(a[5]));
    uniform_real_distribution<double> u01(0, 1); vector<M> A(N, {2, -1}), B(N), A2(N), B2(N);
    vector<int> pi(k); iota(pi.begin(), pi.end(), 0);
    auto Psi = [&](double U, vector<M> &E) {
        sort(E.begin(), E.end(), [](const M &x, const M &y) { return x.t < y.t; }); int s = 0;
        for (auto &m : E) { if (m.t > U) break; s |= 1 << m.c; if (__builtin_popcount(s) >= k - 1) { for (int c = 0; c < k; c++) if (!(s >> c & 1)) return M{m.t, c}; return M{m.t, -2}; } }
        for (int c : pi) if (!(s >> c & 1)) return M{U, c};
        return M{U, -2};
    };
    for (auto &m : B) m = {u01(r), (int)(r() % k)};   // (Z_0, Z_1)
    vector<M> Ea, Eb; printf("d=%d k=%d N=%d\n  n: rho_n(0.5) rho_n(0.9) rho_n(0.99) P(time Z_n>1/2)\n", d, k, N);
    for (int n = 1; n <= S; n++) {
        for (int i = 0; i < N; i++) {
            double U = u01(r); shuffle(pi.begin(), pi.end(), r); Ea.clear(); Eb.clear();
            for (int j = 0; j < d - 1; j++) { int q = r() % N; if (A[q].c >= 0) Ea.push_back(A[q]); if (B[q].c >= 0) Eb.push_back(B[q]); }
            A2[i] = Psi(U, Ea); B2[i] = Psi(U, Eb);
        }
        A.swap(A2); B.swap(B2);
        if (n <= 5 || n % 20 == 0) {
            double T[3] = {.5, .9, .99}, s[3] = {0, 0, 0}, l = 0;
            for (int i = 0; i < N; i++) { bool df = A[i].t != B[i].t || A[i].c != B[i].c; l += A[i].t > .5; for (int h = 0; h < 3; h++) s[h] += df && A[i].t <= T[h], s[h] += df && B[i].t <= T[h]; }
            printf("  %d: %.5f %.5f %.5f %.4f\n", n, s[0] / N, s[1] / N, s[2] / N, l / N);
        }
    }
}
