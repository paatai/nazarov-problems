Curated by Paata Ivanisvili

# N131: two classes of measurable sets with the exponent pi (statements only, level 1)

**Setting.** f^(l) = int f(x)e^{-2 pi i l x}dx. For measurable S, Sigma in R of finite positive measure let P_S be the multiplication by 1_S, Q_Sigma the Fourier multiplier by 1_Sigma, delta(S,Sigma) = 1-||P_SQ_Sigma||^2, E(S,Sigma) = log(1/delta), T = |S||Sigma|. E(S,Sigma) = E(Sigma,-S); E increases with both sets and is invariant under translations of S and of Sigma and under (S,Sigma) -> (rS,Sigma/r). C(S,Sigma) = 1/(1-||P_SQ_Sigma||), so E <= log C <= E+log 2. A finite union is a finite union of disjoint bounded closed intervals (its components); hull = smallest interval that contains the set. For finite unions A(S,T) = limsup_{t->oo}(1/(2 pi t))E(S,tT).

**You may use (all proved elsewhere):**
- (N) E(S,Sigma) <= C_0T+C_0 for all measurable S, Sigma of finite measure.
- (R) *Reduction to dense cells.* Let S, E be measurable of finite measure, and let one of the two sets be contained in at most q intervals of length <= b; let E be the other one. For eta > 0, kappa' in (0,1/2) and all sufficiently small c <= c_0(q,b·|E|,eta,kappa'), and for every partition of R into cells of length c|E|, let E* be the union of the cells I with |E n I| > (1-kappa')|I|. Then |E*| <= |E|/(1-kappa'), and E(S,E) <= E(S,E*)+eta b|E|+C(q,eta,kappa').
- (L) *Far components.* If Sigma has at most M components and eps' in (0,1), then there are L(M,eps') and a union Sigma_1 of components of Sigma with |hull Sigma_1| <= L(M,eps')|Sigma| and E(S,Sigma) <= E(S+[0,eps'|S|],Sigma_1)+eps'T+C(M,eps').
- (H) A(S,T) <= (1/2)|S||T| for finite unions S, T with |hull S| <= 1.2|S| and |hull T| <= 1.2|T|.
- (P) Let S be a finite union with a component K, and let S reach at most alpha beyond K on one side and at most beta on the other side, 2alpha+beta <= |K|, alpha+2beta <= |K|. Then A(S,T) <= (1/2)|S||T| for every finite union T.

**Statement 1 (no hypothesis).** For every eps in (0,1] there is C(eps) such that C(S,Sigma) <= C(eps)e^{(pi+eps)|S||Sigma|} for all measurable S, Sigma of finite positive measure
 (a) if S lies in an interval of length 1.2|S| and Sigma in an interval of length 1.2|Sigma|;
 (b) if S contains an interval K = [a,b] and lies in [a-beta,b+alpha] with 2alpha+beta <= |K|, alpha+2beta <= |K|, and Sigma is ANY measurable set of finite measure.
C(eps) does not depend on S, Sigma, K, alpha, beta.

**Statement 2.** For every H >= 1 and eps there is C(eps,H) such that the following holds: if A(S,T) <= (kappa/(2 pi))|S||T| for all finite unions with |hull S| <= H|S|, |hull T| <= H|T|, then C(S,Sigma) <= C(eps,H)e^{(kappa+eps)|S||Sigma|} for all MEASURABLE S, Sigma that lie in intervals of length H|S| and H|Sigma|. (C(eps,H) may depend on kappa.)

**Statement 3 (if time permits).** In (b) S may be replaced by S u S_2, where S_2 is an arbitrary measurable set with |S_2| <= theta(eps)|S|, theta(eps) > 0.

*Not claimed:* the exponent pi for all measurable sets.
