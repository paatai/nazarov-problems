Curated by Paata Ivanisvili

# Statements, second part (target reflectionless-growth-3, constructor A; problem N060)

Statements only. Prove or refute each of them. Not to be read before the reconstruction is finished: the constructor's reports `constructor_A.md`, `constructor_A2.md` and the hints files. You may use the statements of `blind_statements_A.md` (definitions, Theorem 1, Theorem 2) as known.

## Further facts that may be used without proof

Let nu, nu_n be k-reflectionless.
- (V) If nu_n -> nu_* vaguely and sup_n int_{|t|>A} |t|^{-1-beta} dnu_n -> 0 as A -> infinity, then nu_* is k-reflectionless.
- (S) If supp nu = R, then nu = b m_1 for some b > 0 (m_1 is Lebesgue measure). If supp nu = [0,infinity), then nu = b t_+^{beta/2} dt for some b > 0.
- (L) The measures sum_{j in Z} delta_{a+jh}, h > 0, are k-reflectionless.
- Translations, dilations, reflections and multiplication by positive constants preserve k-reflectionlessness.

## Definition

A sequence w_0, w_1, w_2, ... of positive numbers with infinite sum is light if w_n/(w_0+...+w_n) -> 0 as n -> infinity. A sequence (w_j), j in Z, is light if both (w_j)_{j>=0} and (w_{-j})_{j>=0} are light.

## Theorem 1 (blow-down)

Let J = {0,1,2,...} or J = Z, let (w_j), j in J, be light, and let nu = sum_{j in J} w_j delta_{p_j} be k-reflectionless, with p_j increasing in j, p_j -> infinity as j -> infinity and, if J = Z, p_j -> -infinity as j -> -infinity. For R > 0 let c(R) = int (1+|t|/R)^{-1-beta} dnu(t) and nu_R(E) = nu(RE)/c(R). As R -> infinity, nu_R converges vaguely to a positive multiple of m_1 if J = Z, and of t_+^{beta/2} dt if J = {0,1,2,...}. In particular, for every s > 0, as R -> infinity:
nu([0,sR])/nu([0,R]) -> s^{1+beta/2} if J = {0,1,2,...}; nu([0,sR])/nu([-R,0]) -> s if J = Z.

## Theorem 2 (uniqueness on the whole line)

Let (w_j), j in Z, be light. If sum_j w_j delta_{p_j} and sum_j w_j delta_{q_j} are k-reflectionless, with p_j and q_j increasing in j and tending to +-infinity as j -> +-infinity, then there are a in R and b > 0 with q_j = a + b p_j for all j.

## Corollary 3

Let n >= 1 and w_{j+n} = w_j > 0 for all j in Z. If sum_j w_j delta_{p_j} is k-reflectionless, p_j increasing in j with limits +-infinity, then there is P > 0 with p_{j+n} = p_j + P for all j. If all w_j are equal, the p_j form an arithmetic progression.

## Corollary 4

Let d >= 2, s in (d-1,d), beta = s-d+1. Consider a nonempty family of distinct parallel hyperplanes in R^d such that every ball meets only finitely many of them. The sum of the surface measures H^{d-1} of these hyperplanes is reflectionless for the s-Riesz transform if and only if there are a hyperplane L with unit normal v and h > 0 such that the family is {L}, or {L + jhv : j in Z}, or {L + h P_j v : j = 0,1,2,...}, where 0 = P_0 < P_1 = 1 < P_2 < ... are the points P(1,1,1,...) of Theorem 1 of `blind_statements_A.md`.
