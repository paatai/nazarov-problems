Curated by Paata Ivanisvili

# N131: folding the line modulo L (statements only, level 1)

**Setting.** f^(l) = int f(x)e^{-2 pi i l x}dx. A finite union is a finite union of disjoint bounded closed intervals. For finite unions S, T and t >= 1 let PW_{tT} be the space of all F in L^2(R) with F^ = 0 outside tT, and delta(S,tT) = min{int_{R\S}|F|^2 : F in PW_{tT}, ||F||_2 = 1}. A(S,T) = limsup_{t->oo}(1/(2 pi t))log(1/delta(S,tT)). A(S,T) = A(T,S). For x in S we say that A_x(S,T) <= B if for every eps > 0 there is C with |F(x)|^2 <= Ce^{2 pi t(B+eps)}int_{R\S}|F|^2 for all t >= 1, F in PW_{tT}. X is the Cauchy process on R (generator -(-d^2/dx^2)^{1/2}).

**You may use:** Nazarov's inequality delta(S,tT) >= c e^{-Ct|S||T|}, also in the periodic form (trigonometric polynomials on a circle, small sets, numbers of frequencies); classical potential theory; rearrangement inequalities (Riesz; Brascamp, Lieb, Luttinger).

**Statement 1.** Let L > 0, 0 < b < L, q = b/L, I an interval of length b, and S a finite union with S contained in I+LZ. Then for EVERY finite union T
 A(S,T) <= |T|·(L/pi)·log tan(pi/4+pi q/4).
Numbers of components, gaps and hulls of S and T do not enter.

**Statement 2 (sharper, and with a remainder).** For a finite union T and 0 < q < 1 let H_T^q(x) = sup over stopping times tau (E tau < oo) of E_x int_0^tau(1_T(X_s)-(1-q))ds. Let S be contained in (I+LZ) u R, and let c_R >= 0 be such that A_y(S,T) <= c_R uniformly for y in S n R (c_R = 0 if S is contained in I+LZ). Then
 A(S,T) <= c_R+L·max_x H_T^q(x), and max H_T^q <= (|T|/pi)·log tan(pi/4+pi q/4).

**Statement 3.** For an interval J: max H_J^q = (|J|/pi)·log tan(pi/4+pi q/4).

**Corollary.** With G(q) = log tan(pi/4+pi q/4): if S is contained in I+LZ and (2L/pi)G(b/L) <= |S|, then A(S,T) <= (1/2)|S||T| for every finite union T. Examples: three equal intervals of length a with equal gaps >= .012a; two equal intervals with a gap >= .073a.

*Please also check:* are the numerical examples right, and is there an example in which Statement 1 contradicts a known lower bound (intervals, T = S, L close to b, L -> oo)?
