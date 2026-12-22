// Curated by Paata Ivanisvili
// Hostile audit A, N116: comparison with the table in Section 10, item 3 of the claim (delta = 0.15, windows 4 apart,
// bhat' on [X+2.1, X+3.9]).  After every correction all orbits are restarted on the leaving curve of (pi/2,0).
#include "dyn.hpp"
int main() {
  stepw = 0.4Q; init(0.15Q); R zX = 4.672e-2Q; int gap = 4;
  for (R D : { (R)2, 1.5Q }) for (int s : { 1, -1 }) {
    off = 2.5Q - D; printf(D == 2 ? "translation D=2   " : "translation D=1.5 (wrong on purpose) ");
    R X = -logq(zX) / kap; int n0 = (int)ceilq(X + 3 - xibase()); Side A; A.s = s;
    Track T; T.start(s, X - n0, 3, 40, 30); T.advance(A, n0); T.measure(s);
    printf("type %+d: %s", s, S(T.supEp, 3).c_str());
    for (int j = 0; j < 4; j++) { Bump b; b.make(s, T.X, D, T.Ex); A.B.push_back(b); T.start(s, X - n0, 3, 40, 30); T.advance(A, n0 + gap * (j + 1)); T.measure(s); printf("  ->  %s", S(T.supEp, 3).c_str()); fflush(stdout); }
    printf("\n");
  }
  printf("table of the claim, type +: 7.6e-12  7.6e-13  3.0e-14  4.3e-16  4.2e-18\ntable of the claim, type -: 2.1e-14  2.1e-15  8.4e-17  1.1e-18  1.4e-20\n");
}
