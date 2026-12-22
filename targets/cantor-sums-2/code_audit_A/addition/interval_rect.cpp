// Curated by Paata Ivanisvili
// Slab method (the method of blind_reconstruction_A.md, here for ALL pairs (a,b) of a rectangle [A1,A2]/N x [B1,B2]/N at once).
//
// K_a = C_a-1/2, K_b = C_b-1/2, alpha=(1-a)/2, beta=(1-b)/2.  Maps on pairs (mu,c):
//     A_s(mu,c) = (mu/a, (c-s*alpha)/a),     B_t(mu,c) = (b*mu, c-t*beta*mu),     s,t = +1,-1.
// Lemma: if R is a bounded set with mu in [mu_0,mu_1], mu_0>0, and every point of R is sent into R by one of the four maps,
// then c lies in K_a+mu*K_b for every (mu,c) in R.
//
// Unit of length 1/D, D=2^40.  Slabs [M_k,M_{k+1}], k<K; R = union of [M_k,M_{k+1}] x R_k, R_k a finite union of closed intervals
// with integer endpoints.  Property (P), checked at the end in integer arithmetic: for every k and every c in R_k there is one
// map that sends (mu,c) into R for all mu in [M_k,M_{k+1}] and ALL (a,b) in the rectangle.
//
// usage: interval_rect A1 A2 B1 B2 N Q mu0 mu1       (Q: M_{k+1}=M_k+M_k/Q; mu0, mu1: range of mu)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long i64;
typedef __int128 i128;
typedef vector<pair<i64,i64>> Set;                 // sorted disjoint closed intervals

static const i64 D = 1LL << 40;
static i64 A1, A2, B1, B2, N;
static vector<i64> M;
static int K;

static i64 fl(i128 p, i128 q) { i128 z = p / q; if (p % q != 0 && p < 0) z--; return (i64)z; }      // floor(p/q), q>0
static i64 ce(i128 p, i128 q) { return -fl(-p, q); }                                              // ceiling

// first and last slab that meet [lo,hi]; false if [lo,hi] is not inside [M_0,M_K]
static bool slabs(i64 lo, i64 hi, int &f, int &l) {
  if (lo < M[0] || hi > M[K]) return false;
  f = max((int)(lower_bound(M.begin(), M.end(), lo) - M.begin()) - 1, 0);                          // least j with M_{j+1} >= lo
  l = min((int)(upper_bound(M.begin(), M.end(), hi) - M.begin()) - 1, K - 1);                      // largest j with M_j <= hi
  return true;
}
static Set meet(const Set &x, const Set &y) {
  Set o; size_t i = 0, j = 0;
  while (i < x.size() && j < y.size()) {
    i64 l = max(x[i].first, y[j].first), r = min(x[i].second, y[j].second);
    if (l <= r) o.push_back({l, r});
    if (x[i].second < y[j].second) i++; else j++;
  }
  return o;
}
static Set join(Set v) {
  sort(v.begin(), v.end()); Set o;
  for (auto &z : v) {
    if (z.first > z.second) continue;
    if (!o.empty() && z.first <= o.back().second) o.back().second = max(o.back().second, z.second); else o.push_back(z);
  }
  return o;
}
// a subset of {c : one fixed map sends (mu,c) into R for all mu in slab k and all (a,b) in the rectangle}
static Set preimage(const vector<Set> &R, int k) {
  Set J; int f, l;
  if (slabs(fl((i128)M[k] * N, A2), ce((i128)M[k + 1] * N, A1), f, l)) {                          // mu/a
    Set S = R[f]; for (int j = f + 1; j <= l && !S.empty(); j++) S = meet(S, R[j]);
    for (auto &z : S) for (int s = -1; s <= 1; s += 2) {
      // c must lie in [s*alpha+a*l, s*alpha+a*r] for all a; both ends are affine in a, so a=A1/N and a=A2/N suffice
      i64 u = INT64_MIN, v = INT64_MAX;
      for (i64 A : {A1, A2}) {
        u = max(u, ce((i128)s * (N - A) * D + (i128)2 * A * z.first, (i128)2 * N));
        v = min(v, fl((i128)s * (N - A) * D + (i128)2 * A * z.second, (i128)2 * N));
      }
      J.push_back({u, v});
    }
  }
  if (slabs(fl((i128)M[k] * B1, N), ce((i128)M[k + 1] * B2, N), f, l)) {                          // b*mu
    Set S = R[f]; for (int j = f + 1; j <= l && !S.empty(); j++) S = meet(S, R[j]);
    i64 bl = fl((i128)M[k] * (N - B2), (i128)2 * N), bh = ce((i128)M[k + 1] * (N - B1), (i128)2 * N);   // beta*mu in [bl,bh]
    for (auto &z : S) { J.push_back({z.first + bh, z.second + bl}); J.push_back({z.first - bl, z.second - bh}); }
  }
  return join(J);
}
int main(int argc, char **v) {
  if (argc != 9) return 1;
  A1 = atoll(v[1]); A2 = atoll(v[2]); B1 = atoll(v[3]); B2 = atoll(v[4]); N = atoll(v[5]);
  i64 Q = atoll(v[6]); i64 lo = (i64)(atof(v[7]) * D), hi = (i64)(atof(v[8]) * D);
  if (!(0 < A1 && A1 <= A2 && 2 * A2 < N && 0 < B1 && B1 <= B2 && 2 * B2 < N && 0 < lo && lo < hi)) return 1;
  M.push_back(lo); while (M.back() < hi) M.push_back(M.back() + M.back() / Q);
  K = (int)M.size() - 1;
  // search for R: start with the whole strip, remove what is not covered, until nothing changes
  vector<Set> R(K); for (int k = 0; k < K; k++) { i64 h = (D + M[k]) / 2; R[k] = {{-h, h}}; }
  vector<char> dirty(K, 1); int rounds = 0; bool any = true;
  while (any) {
    vector<char> chg(K, 0); any = false; rounds++;
    for (int k = 0; k < K; k++) {
      bool need = dirty[k]; int f, l;
      if (!need && slabs(fl((i128)M[k] * N, A2), ce((i128)M[k + 1] * N, A1), f, l)) for (int j = f; j <= l; j++) need |= chg[j];
      if (!need && slabs(fl((i128)M[k] * B1, N), ce((i128)M[k + 1] * B2, N), f, l)) for (int j = f; j <= l; j++) need |= chg[j];
      if (!need) continue;
      Set n = meet(R[k], preimage(R, k)); if (n != R[k]) { R[k] = n; chg[k] = 1; any = true; }
    }
    for (int k = 0; k < K; k++) {
      dirty[k] = 0; int f, l;
      if (slabs(fl((i128)M[k] * N, A2), ce((i128)M[k + 1] * N, A1), f, l)) for (int j = f; j <= l; j++) dirty[k] |= chg[j];
      if (slabs(fl((i128)M[k] * B1, N), ce((i128)M[k + 1] * B2, N), f, l)) for (int j = f; j <= l; j++) dirty[k] |= chg[j];
    }
    size_t empty = 0; for (auto &z : R) empty += z.empty(); if (empty) break;                      // an empty slab: give up
  }
  // the proof: independent of how R was found
  bool P = true, row = true; size_t ni = 0; i64 shortest = INT64_MAX, one = INT64_MAX;
  for (int k = 0; k < K; k++) {
    P &= meet(R[k], preimage(R, k)) == R[k]; i64 w = 0; for (auto &z : R[k]) w = max(w, z.second - z.first);
    row &= w > 0; shortest = min(shortest, w); ni += R[k].size();
    if (M[k] <= D && D <= M[k + 1]) { i64 h = -1; for (auto &z : R[k]) if (z.first <= 0 && z.second >= 0) h = min(-z.first, z.second); one = min(one, h); }
  }
  bool range = (i128)M[K] * A1 >= (i128)M[0] * N || (i128)M[K] * B1 >= (i128)M[0] * N;            // mu_1/mu_0 >= 1/a or 1/b
  bool ok = P && row && range && one > 0;
  printf("[%lld,%lld]x[%lld,%lld]/%lld: slabs %d, rounds %d, intervals %zu, (P) %s, every slab has an interval: %s, range of mu [%.5f,%.5f] covers a factor 1/a or 1/b: %s, shortest %.5f, C_a+C_b contains [1-h,1+h], h=%.8f: %s\n",
         A1, A2, B1, B2, N, K, rounds, ni, P ? "true" : "FALSE", row ? "yes" : "NO", M[0] / (double)D, M[K] / (double)D, range ? "yes" : "NO", shortest / (double)D, one == INT64_MAX ? -1.0 : one / (double)D, ok ? "VERIFIED" : "NOT VERIFIED");
  return ok ? 0 : 2;
}
