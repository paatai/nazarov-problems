// Curated by Paata Ivanisvili
// Audit program: classify configurations read from stdin. Format: K, then K lines "re im w" (re=inf for the point at infinity). Long double.
#define REAL long double
#include "skelL.hpp"
#include <iostream>
int main() { int K; while (std::cin >> K) { std::vector<V3> A; std::vector<R> w; for (int i = 0; i < K; i++) { std::string s; R im, ww; std::cin >> s >> im >> ww; if (s == "inf") A.push_back({0,0,1}); else A.push_back(lift(C(std::stold(s), im))); w.push_back(ww); }
    std::vector<V3> ex; for (int i = 0; i < K; i++) for (R rad : {.3L, .1L, .03L, .01L, .003L, .001L, .0003L}) for (int j = 0; j < 8; j++) { V3 e1, e2; Skel::frame(A[i], e1, e2); ex.push_back(unit(A[i]+(rad*std::cos(j*M_PIl/4+.2L))*e1+(rad*std::sin(j*M_PIl/4+.2L))*e2)); }
    ex.push_back(lift(C(-1, 0))); Skel S; S.set(A, w); Result r = S.classify(ex, 5000, 1e-16L); if (!r.ok) { printf("FAILED %s M=%d S=%d (S-M=%d, K-2=%d)\n", r.why.c_str(), r.M, r.S, r.S-r.M, K-2); continue; }
    printf("%s\n", Skel::describe(r, K).c_str()); int i = 0; for (auto& c : r.c) if (c.type == 1) { if (r.down[i][0] == r.down[i][1]) { C z = C(c.p.x, c.p.y)/(1-c.p.z); int a = r.down[i][0]; printf("   LOOP saddle at %.6Lf%+.6Lfi, both ends at point %d; ascending ends: maxima #%d #%d\n", z.real(), z.imag(), a, r.asc[i][0], r.asc[i][1]); } i++; } fflush(stdout); } }
