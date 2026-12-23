// Curated by Paata Ivanisvili
// Second check of the cactus theorem: classify configurations read from stdin, with additional starting points for Newton's method. Long double.
// Format: K, K lines "re im w" (re=inf for the point at infinity), then E, E lines "re im".
#define REAL long double
#include "skelF.hpp"
#include <iostream>
int main() { int K; while (std::cin >> K) { std::vector<V3> A; std::vector<R> w; for (int i = 0; i < K; i++) { std::string s; R im, ww; std::cin >> s >> im >> ww; if (s == "inf") A.push_back({0,0,1}); else A.push_back(lift(C(std::stold(s), im))); w.push_back(ww); }
    int E; std::cin >> E; std::vector<V3> ex; for (int i = 0; i < E; i++) { R a, b; std::cin >> a >> b; ex.push_back(lift(C(a, b))); }
    Skel S; S.set(A, w); Result r = S.classify(ex, 3000, 1e-14L); if (!r.ok) { printf("FAILED %s M=%d S=%d (S-M=%d, K-2=%d)\n", r.why.c_str(), r.M, r.S, r.S-r.M, K-2); fflush(stdout); continue; }
    printf("%s\n", Skel::describe(r, K).c_str()); int i = 0; printf("   edges:"); for (auto& c : r.c) if (c.type == 1) { printf(" %d-%d", r.down[i][0], r.down[i][1]); i++; } printf("\n"); fflush(stdout); } }
