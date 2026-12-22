// Curated by Paata Ivanisvili
// Dual graphs of dissections into n pieces with at least K sides (Claim 4, control).  A 3-connected plane graph with n+3 vertices and a marked
// triangular face (the sides of the triangle), all other degrees >= K, arises from a triangulation with the same property by deleting
// E = 3n+3-(number of edges) edges, and Lemma 1.1 gives E <= (n(6-K)-3)/2.
// usage: plantri -a N | ./tri_del K | ./enum K      (enum = ../code_audit_A/enum.cpp; it marks the faces and removes isomorphic copies)
#include <bits/stdc++.h>
using namespace std;
int N, K, Emax; vector<vector<int>> nb; long long nIn = 0, nCand = 0, nOut = 0;
static bool conn3() { vector<unsigned> m(N, 0); for (int v = 0; v < N; v++) for (int w : nb[v]) m[v] |= 1u << w; unsigned all = (1u << N) - 1;
  for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) { unsigned rest = all & ~(1u << a) & ~(1u << b), s = rest & -rest, f = s; while (f) { unsigned g = 0; for (unsigned t = f; t; t &= t - 1) g |= m[__builtin_ctz(t)]; f = g & rest & ~s; s |= f; } if (s != rest) return false; } return true; }
static void out() { if (!conn3()) return; nOut++; string s = to_string(N) + " "; for (int v = 0; v < N; v++) { if (v) s += ','; for (int w : nb[v]) s += char('a' + w); } puts(s.c_str()); }
static void del(vector<array<int, 2>>& e, size_t i, int left, const int* o) {
  out(); if (!left) return;
  for (size_t j = i; j < e.size(); j++) { int a = e[j][0], b = e[j][1]; auto isO = [&](int v) { return v == o[0] || v == o[1] || v == o[2]; }; if ((int)nb[a].size() - 1 < (isO(a) ? 3 : K) || (int)nb[b].size() - 1 < (isO(b) ? 3 : K)) continue;
    auto A = nb[a], B = nb[b]; nb[a].erase(find(nb[a].begin(), nb[a].end(), b)); nb[b].erase(find(nb[b].begin(), nb[b].end(), a)); del(e, j + 1, left - 1, o); nb[a] = A; nb[b] = B; }
}
int main(int argc, char** argv) { K = atoi(argv[1]); string line; while (getline(cin, line)) { if (line.empty() || !isdigit(line[0])) continue; size_t sp = line.find(' '); N = stoi(line.substr(0, sp)); nIn++; nb.assign(N, {}); int v = 0; for (size_t i = sp + 1; i < line.size(); i++) { char c = line[i]; if (c == ',') v++; else if (c >= 'a') nb[v].push_back(c - 'a'); }
    int lowc = 0; for (int i = 0; i < N; i++) lowc += (int)nb[i].size() < K; if (lowc > 3) continue; int n = N - 3; Emax = (n * (6 - K) - 3) / 2; if (n * (6 - K) - 3 < 0) continue;
    for (int a = 0; a < N; a++) for (size_t i = 0; i < nb[a].size(); i++) { int b = nb[a][i], c = nb[a][(i + 1) % nb[a].size()]; if (a > b || a > c) continue; int o[3] = {a, b, c}, inn = 0; for (int q : o) inn += (int)nb[q].size() < K; if (inn != lowc) continue; nCand++; vector<array<int, 2>> e; for (int x = 0; x < N; x++) for (int y : nb[x]) if (x < y) { bool f0 = (x == a || x == b || x == c) && (y == a || y == b || y == c); if (!f0) e.push_back({x, y}); } del(e, 0, Emax, o); } }
  fprintf(stderr, "K=%d N=%d: triangulations read %lld, with a marked face %lld, graphs written (with repetitions) %lld\n", K, N, nIn, nCand, nOut); }
