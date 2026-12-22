// Curated by Paata Ivanisvili : like cf.cpp, prints for every saddle its position and the two end points of the descending separatrices.
#define REAL long double
#include "skelL.hpp"
#include <iostream>
int main() { int K; while (std::cin >> K) { std::vector<V3> A; std::vector<R> w; for (int i = 0; i < K; i++) { std::string s; R im, ww; std::cin >> s >> im >> ww; if (s == "inf") A.push_back({0,0,1}); else A.push_back(lift(C(std::stold(s), im))); w.push_back(ww); }
    std::vector<V3> ex; for (int i = 0; i < K; i++) for (R rad : {.1L, .03L, .01L, .003L, .001L, .0003L, .0001L, .00003L}) for (int j = 0; j < 8; j++) { V3 e1, e2; Skel::frame(A[i], e1, e2); ex.push_back(unit(A[i]+(rad*std::cos(j*M_PIl/4+.2L))*e1+(rad*std::sin(j*M_PIl/4+.2L))*e2)); }
    Skel S; S.set(A, w); Result r = S.classify(ex, 1500, 1e-14L); printf("%d %d %d %d", r.ok ? 1 : 0, r.M, r.S, (int)r.down.size()); int i = 0; if (r.ok) for (auto& c : r.c) if (c.type == 1) { C z = C(c.p.x, c.p.y)/(1-c.p.z); printf("  %.12Lf %.12Lf %d %d", z.real(), z.imag(), r.down[i][0], r.down[i][1]); i++; } printf("\n"); fflush(stdout); } }
