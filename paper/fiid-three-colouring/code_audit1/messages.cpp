// Curated by Paata Ivanisvili
// Paper audit 1: the messages (2.4) sampled on the tree itself.  For one directed edge: P(tau(Z_n)>t) against the recursion
// (2.6) x_n=(1-t)g(x_{n-1}), and r_n = P(Z_n != Z_{n+1}), which must decay exponentially if (1.2) holds (Lemma 2.3, T->1).
// usage: messages d k depth samples seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std; typedef pair<double,int> S; static int d, k, N; static mt19937_64 rng;
static double U() { return uniform_real_distribution<double>(0, 1)(rng); }
static S Psi(double u, const vector<int>& pi, vector<S>& E) { sort(E.begin(), E.end()); unsigned seen = 0, NU = 0; for (auto& e : E) { if (e.first > u) break; seen |= 1u << e.second; NU = seen; if (__builtin_popcount(seen) >= k - 1) { int c = 0; while (seen >> c & 1) c++; return {e.first, c}; } } for (int c : pi) if (!(NU >> c & 1)) return {u, c}; return {u, -1}; }
static vector<S> msg(int depth) { // Z_0..Z_{N-depth}; time 2 stands for the empty message
    int m = N - depth; vector<S> Z(m + 1, S(2, 0)); if (m == 0) return Z; double u = U(); vector<int> pi(k); for (int i = 0; i < k; i++) pi[i] = i; shuffle(pi.begin(), pi.end(), rng);
    vector<vector<S>> ch(d - 1); for (auto& c : ch) c = msg(depth + 1); vector<S> E; for (int n = 1; n <= m; n++) { E.clear(); for (auto& c : ch) if (c[n - 1].first < 2) E.push_back(c[n - 1]); Z[n] = Psi(u, pi, E); } return Z; }
static double g(double x) { vector<double> p(k + 1, 0.0); p[0] = 1; for (int r = 0; r < d - 1; r++) { vector<double> q(k + 1, 0.0); for (int i = 0; i <= k; i++) { q[i] += p[i] * (x + (1 - x) * i / k); if (i < k) q[i + 1] += p[i] * (1 - x) * (k - i) / k; } p = q; } double s = 0; for (int i = 0; i <= k - 2; i++) s += p[i]; return s; }
int main(int c, char** v) { d = atoi(v[1]); k = atoi(v[2]); N = atoi(v[3]); long M = atol(v[4]); rng.seed(atoi(v[5]));
    vector<double> ts = {0.1, 0.2, 0.3, 0.5, 0.8}; vector<vector<long>> cnt(N + 1, vector<long>(5, 0)); vector<long> diff(N + 1, 0); long col[8] = {0};
    for (long s = 0; s < M; s++) { auto Z = msg(0); for (int n = 1; n <= N; n++) { for (int i = 0; i < 5; i++) cnt[n][i] += Z[n].first > ts[i]; if (n < N) diff[n] += Z[n] != Z[n + 1]; } col[Z[N].second]++; }
    double worst = 0; for (int i = 0; i < 5; i++) { double x = 1; for (int n = 1; n <= N; n++) { x = (1 - ts[i]) * g(x); double e = cnt[n][i] / (double)M; worst = max(worst, fabs(e - x) / sqrt(max(x * (1 - x), 1e-6) / M)); } }
    printf("(d,k)=(%d,%d), %ld samples: largest deviation from (2.6) %.1f standard errors (over %d values); P(Z_n!=Z_{n+1}), n=1..%d:", d, k, M, worst, 5 * N, N - 1); for (int n = 1; n < N; n++) printf(" %.4f", diff[n] / (double)M); printf("\n   colour frequencies of Z_%d:", N); for (int i = 0; i < k; i++) printf(" %.4f", col[i] / (double)M); printf("\n"); }
