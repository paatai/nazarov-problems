// Curated by Paata Ivanisvili : as cf3, prints for every saddle its position, end points and arrival angles.
#define REAL long double
#include "skelF.hpp"
#include <iostream>
int main(int argc, char** argv) { R tol = argc > 1 ? std::stold(argv[1]) : 1e-14L; int K; while (std::cin >> K) { std::vector<V3> A; std::vector<R> w; for (int i = 0; i < K; i++) { std::string s; R im, ww; std::cin >> s >> im >> ww; if (s == "inf") A.push_back({0,0,1}); else A.push_back(lift(C(std::stold(s), im))); w.push_back(ww); }
    int E; std::cin >> E; std::vector<V3> ex; for (int i = 0; i < E; i++) { R a, b; std::cin >> a >> b; ex.push_back(lift(C(a, b))); }
    Skel S; S.set(A, w); Result r = S.classify(ex, 3000, tol); if (!r.ok) { printf("FAILED %s M=%d S=%d\n", r.why.c_str(), r.M, r.S); continue; }
    printf("%s\n", Skel::describe(r, K).c_str()); int i = 0; for (auto& c : r.c) if (c.type == 1) { C z = C(c.p.x, c.p.y)/(1-c.p.z); printf("  saddle %.9Lf %.9Lf : end %d angle %.12Lf ; end %d angle %.12Lf ; asc %d %d\n", z.real(), z.imag(), r.down[i][0], r.ang[i][0], r.down[i][1], r.ang[i][1], r.asc[i][0], r.asc[i][1]); i++; } fflush(stdout); } }
