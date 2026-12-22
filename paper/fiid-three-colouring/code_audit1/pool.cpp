// Curated by Paata Ivanisvili
// Paper audit 1: numerical check of Lemma 2.3.  The law of the pair (Z_n,Z_{n+1}) of successive messages (2.4) is a function of the law
// of (Z_{n-1},Z_n), because the d-1 messages that enter are independent.  We iterate this map on a pool of samples.
// Output: the largest deviation of P(tau(Z_n)>t) from the recursion (2.6), the quantities r_n=P(Z_n!=Z_{n+1}) and their mean ratios.
// The inequality of Lemma 2.3 has the form rho_n <= M rho_{n-1} + K int rho_{n-1} + ..., M near max x g'/g; its solutions behave like
// M^n exp(O(sqrt n)).  So under (1.2) the ratio should fall slowly towards max x g'/g, and without (1.2) r_n should not tend to 0.
// usage: pool d k poolsize steps seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdint>
using namespace std; struct S { double t; int c; }; static int d, k; static uint64_t s0, s1;
static inline uint64_t nx() { uint64_t a = s0, b = s1; s0 = b; a ^= a << 23; s1 = a ^ b ^ (a >> 17) ^ (b >> 26); return s1 + b; }
static inline double U() { return (nx() >> 11) * 0x1.0p-53; }
static S Psi(double u, const int* pi, S* E, int m) { for (int i = 1; i < m; i++) { S e = E[i]; int j = i; while (j > 0 && E[j - 1].t > e.t) { E[j] = E[j - 1]; j--; } E[j] = e; }
    unsigned seen = 0; int cnt = 0; for (int i = 0; i < m; i++) { if (E[i].t > u) break; if (!(seen >> E[i].c & 1)) { seen |= 1u << E[i].c; if (++cnt == k - 1) { int c = 0; while (seen >> c & 1) c++; return {E[i].t, c}; } } }
    for (int i = 0; i < k; i++) if (!(seen >> pi[i] & 1)) return {u, pi[i]}; return {u, -1}; }
static double g(double x) { vector<double> p(k + 1, 0.0); p[0] = 1; for (int r = 0; r < d - 1; r++) { vector<double> q(k + 1, 0.0); for (int i = 0; i <= k; i++) { q[i] += p[i] * (x + (1 - x) * i / k); if (i < k) q[i + 1] += p[i] * (1 - x) * (k - i) / k; } p = q; } double s = 0; for (int i = 0; i <= k - 2; i++) s += p[i]; return s; }
int main(int, char** v) { d = atoi(v[1]); k = atoi(v[2]); long P = atol(v[3]); int N = atoi(v[4]); s0 = 0x9E3779B97F4A7C15ULL * (atoi(v[5]) + 1); s1 = s0 ^ 0xD1B54A32D192ED03ULL; for (int i = 0; i < 50; i++) nx();
    vector<S> A(P), B(P), A2(P), B2(P); for (long i = 0; i < P; i++) { A[i] = {2, 0}; B[i] = {U(), (int)(nx() % k)}; }
    vector<double> ts = {0.05, 0.1, 0.2, 0.3, 0.5, 0.8}, x(6, 1.0); double worst = 0; vector<double> r; S E[64], G[64]; int pi[16];
    for (int n = 0; n <= N; n++) { long df = 0; vector<long> c(6, 0); for (long i = 0; i < P; i++) { df += A[i].t != B[i].t || A[i].c != B[i].c; for (int j = 0; j < 6; j++) c[j] += A[i].t > ts[j]; }
        r.push_back(df / (double)P); if (n) for (int j = 0; j < 6; j++) { x[j] = (1 - ts[j]) * g(x[j]); worst = max(worst, fabs(c[j] / (double)P - x[j])); }
        for (long i = 0; i < P; i++) { double u = U(); for (int j = 0; j < k; j++) pi[j] = j; for (int j = k - 1; j > 0; j--) swap(pi[j], pi[nx() % (j + 1)]); int a = 0, b = 0; for (int j = 0; j < d - 1; j++) { long q = nx() % P; if (A[q].t < 2) E[a++] = A[q]; if (B[q].t < 2) G[b++] = B[q]; } A2[i] = Psi(u, pi, E, a); B2[i] = Psi(u, pi, G, b); }
        A.swap(A2); B.swap(B2); }
    double best = 0; for (int i = 1; i <= 4000; i++) { double y = i / 4000.0, h = 1e-5, gp = (g(min(1.0, y + h)) - g(y - h)) / (min(1.0, y + h) - (y - h)); best = max(best, y * gp / g(y)); }
    printf("(d,k)=(%d,%d), pool %ld, max x g'/g = %.4f: |P(tau(Z_n)>t)-x_n(t)| <= %.4f for n<=%d\n   r_n:", d, k, P, best, worst, N); int st = N / 8; for (int n = st; n <= N; n += st) printf(" %d: %.5f", n, r[n]);
    printf("\n   mean ratio r_{n+1}/r_n on these intervals:"); for (int n = 2 * st; n <= N; n += st) if (r[n] * P >= 100) printf(" %.4f", pow(r[n] / r[n - st], 1.0 / st)); printf("\n"); fflush(stdout); }
