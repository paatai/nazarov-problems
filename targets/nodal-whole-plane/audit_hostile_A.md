Curated by Paata Ivanisvili

# Hostile audit A — target `nodal-whole-plane` (problem N093, part (a), m = 2)

22 December 2026, 03:31–04:10 PT. Audited: `constructor_A.md`, md5 67094f3b37c8f67e9898ba9b07babc99 (saved at 03:31 PT). The task named the version 7c839a9de0c825fe5cdfd8041a90212b; I compared the two line by line: one sentence in the proof of Lemma 3.1 was made precise, Corollary 7.4 and two or three remarks were added; nothing else changed. Statements: `blind_statements_A.md`, md5 83321d99e38f9f08578966a95f9d269c. No other `blind_*` file was opened. Programs: `code_audit_A/` (evidence, not proof).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A (circuits with probability bounded below along one sequence of scales are equivalent to (a)) | **VALID**; the main implication is known (F1) |
| Theorem B (p(R,(2K+1)R) ≥ (1−m·a₄)/(1+m)), Corollary 5.2 | **VALID** |
| Theorem C (weak association) | **VALID**; the credit must be corrected (F2) |
| Theorem D (what happens if (a) fails) | **VALID** |
| Theorem E (slit annuli, uniformly in t ≥ 1), Corollaries 7.3 and 7.4 | **VALID** |
| Proposition F | **VALID**; (i) is known (F3); a remark after it is false as worded (F5) |
| Section 9 (test model) | right in substance; "mixing" is wrong (F6), one reference is wrong (F7) |

**Part (a) for the random plane wave stays open.** None of the statements answers it, and the hypotheses of B and C are not known for it. No gap was found in a proof. All fixes concern credit and wording.

## 2. Required fixes

- **F1 (credit, Theorem A).** (iii) ⇒ (i) is the *box lemma* of A. Gandolfi, M. Keane, L. Russo, Ann. Probab. 16 (1988), no. 3, 1147–1157. Muirhead–Rivera–Vanneuville use it in the same way (proof of their Theorem 1.3, Section 2.5: circuits with probability at least ½ along a sequence of scales, then ergodicity). It is not "the observation made in the task".
- **F2 (credit, Theorem C).** Section 6 says: "New is only the observation that infinitely many good scales are enough, so that neither mixing nor uniqueness is used." The first half is not new. Tassion's paper says it himself: Remark 3 and the comment at the end of Section 2 ("limsup P[A_s] ≥ c₂ … to prove this result we used only the positive association, and the invariance of the measure under symmetries"). Proposition 2.16 of Muirhead–Rivera–Vanneuville (proof in Appendix C by Köhler-Schindler) isolates the deterministic geometry: along a sequence of scales a long crossing is implied by N crossing events of probability ≥ 1/8, N fixed. On all scales, without independence: L. Köhler-Schindler, V. Tassion, Duke Math. J. 172 (2023), no. 4, 809–838. With F1, boundedness without mixing and without uniqueness follows at once for positively associated fields with the symmetries of the square. New in Theorem C is that the qualitative property (WA) can replace positive association. Its consequence for the class of `nodal-domain-bounded` (six moments, no condition near 0) is a real improvement of Theorem 1 there for fields with the symmetries of the square.
- **F3 (credit, Proposition F (i)).** Known: A. Eremenko, D. Jakobson, N. Nadirashvili, Ann. Inst. Fourier 57 (2007), no. 7, 2345–2360, Section 1. For odd n exactly one component of the nodal set is invariant under x ↦ −x; for even n there is "exactly one complementary region … which is mapped by the antipodal map onto itself", and it contains an invariant closed curve. They note that this holds for all homogeneous polynomials in three variables with non-singular zero set. (ii) is already on the sheet N093 in other words ("Without the cut this statement is equivalent to a positive answer to (a)").
- **F4 (Section 3, "Alternation").** "If q ≥ 1 components of {F>0} ∩ A cross the annulus A, then exactly q components of {F<0} ∩ A cross it and exactly 2q components of Z ∩ A" is false for q = 1: if {F>0} ∩ A contains a circuit and crosses, then {F<0} does not cross and no nodal arc crosses. (In the program `alternation.py` this happens in 13 of 554 samples.) Correct: *for q ≥ 2, and for q = 1 if {F<0} also crosses.* Only q ≥ 2 is used (definition of a₄, its symmetry in the sign, "at least four nodal arcs"). In a topological rectangle (used in Section 7) the statement on alternating signs is right as it stands.
- **F5 (Section 8, last remark).** "each of {f_n>0} and {f_n<0} has with probability exactly ½ a closed curve that separates p from −p" is false: a small circuit around p also separates p from −p. Already for n = 2: if f₂ is positive on two caps ±C only, then Ω₂ is negative, and for p ∈ C the set {f₂>0} contains such a curve. Correct: "with probability exactly ½ a closed curve γ = −γ", or "with probability at least ½".
- **F6 (Section 9, SKETCH, sheet text).** The thickened spanning tree with a uniform random shift is stationary and ergodic under all translations, but not mixing: the shift modulo ℤ² can be read off from the colouring, and exp(2πi·shift) is an eigenfunction. Replace "mixing" by "ergodic" (under ℤ² it is mixing). The random plane wave is weakly mixing, so mixing cannot be listed among the properties shared by the model.
- **F7 (Section 9, item 2).** The exponent (k²−1)/4 for k disjoint branches in annuli is not in Kenyon's Acta paper but in R. Kenyon, *Long-range properties of spanning trees*, J. Math. Phys. 41 (2000), no. 3, 1338–1363, Theorems 5.8 and 5.10 (annuli with one boundary wired; predicted by Duplantier). For k = 2 it agrees with the exponent −¾ in the Acta paper for the probability that the branch passes through a given point.
- **F8 (Section 11, Theorem B).** "gluing of arms by uniqueness is a standard device where positive association is available": it is standard without positive association too, namely in static renormalization, where neighbouring good blocks have connected crossing clusters (Á. Pisztora, Probab. Theory Related Fields 104 (1996), 427–466; P. Antal, Á. Pisztora, Ann. Probab. 24 (1996), 1036–1048). The point of Theorem B is what this gives at the self-dual level.
- *Cosmetic.* Last statement of Theorem E: the proof uses κ ≥ 2; for 1 < κ < 2 replace κ by 2 (a₄(R,·) is non-increasing in the outer radius).

## 3. Answers to the points of attack

**(1) Theorem A.** A stationary Gaussian field is ergodic under translations if and only if its spectral measure has no atoms; that is all that is used. (iii) ⇒ (i): P(limsup E_j) ≥ limsup P(E_j) ≥ c needs no independence. On limsup E_j a component of {F<0} meets the open disc |x| < r_j for all large j. The circuit has winding number ±1 about 0, hence about every point of this open disc, which it does not meet; so the component lies in a bounded component of its complement. "All components of {F<0} are bounded" is translation-invariant, so it has probability 1, and the law of −F gives {F>0}. Measurability: E_j is open in the uniform topology; "some component is unbounded" is a countable union (rational starting points) of countable intersections of open events.

**(2) Theorem B.** Recomputed: |z_{i+1}−z_i| = 2(K+1)R sin(π/m) ≤ R. γ_i crosses {R ≤ |x−z_i| ≤ KR}; γ_{i+1} starts in B(z_i,2R) and ends outside the open disc of radius (K−1)R about z_i; so both cross A_i′ = {2R ≤ |x−z_i| ≤ (K−1)R}, which is an annulus because K > 3. Each of the two crossing sub-paths lies in a component of {F>0} ∩ A_i′ that crosses, and by H_i there is only one. The components are relatively open in A_i′, hence path-connected. The closed curve is a concatenation of pieces Γ_i ⊂ D_i = B(z_i,KR) from a_i to a_{i+1}; both end points lie in D_i, D_i is convex and does not contain the interior points of B(0,R). The homotopy to the polygon z_1…z_m stays in the D_i because a_{i+1}, z_{i+1} ∈ D_i; its distance from 0 is (K+1)R cos(π/m) > R. So the winding number is 1. *Non-crossing by either sign:* P(G_i^c) is the probability that {F>0} does not cross; by Lemma 3.1 for −F this is exactly p(R,KR), including the case that neither sign crosses. *Discs B(0,R) inside:* D_i touches B(0,R) in one boundary point only. *Constants:* 1−p ≤ m·p(R,KR)+m·a₄, p(R,KR) ≤ p. Right. Only stationarity, F ~ −F and regularity of Z are used. A cleaner form: (a) holds if for some τ > 1 there are arbitrarily large r with a₄(r,τr) ≤ 1/(30τ) (put τ = (K−1)/2; then m ≤ 4π(τ+1)+1 < 27τ).

**(3) a₄ for F and −F.** If q ≥ 2 components of {F>0} ∩ A cross, there is no circuit of either sign. Let σ_1,…,σ_N be the crossing nodal arcs in cyclic order. Between σ_i and σ_{i+1} there is exactly one crossing component of {F≠0}, because two would be separated by a further crossing arc. So the signs alternate, N = 2q, and q components of {F<0} cross. For N = 0 at most one component crosses in total. Hence a₄ is the same for both signs, and {a₄-event} = {N ≥ 4}. See F4 for q = 1.

**(4) Theorem C.** Every intersection that is estimated from below is an intersection of connection events in rectangles with sides in [s/2,4s] inside [−4s,4s]², and (WA) is applied to 5, 7 and 68 events. No FKG inequality for general events is hidden. Checked in detail: Lemma 6.1 (φ is continuous because F ≠ 0 at a given point; the reflection in the x₁-axis belongs to the group generated by the two symmetries); case 1 of Lemma 6.3 (interlaced end points on the line x₁ = 0, paths in the closed half-plane, heights from s/4 to 9s/4); case 2 (𝓡 = [−2s/3,s/3]×[−a−s/2,s/2−a], 𝓡′ its mirror image; B_{s/3} ⊂ 𝓡 ∩ 𝓡′ because a ≤ s/6; the target of E has relative heights [0,2a] and 2a ≥ α_s, so (P2) applies; the union has size (4s/3)×s); Lemma 6.2 (5 or 17 events for a 4s×s rectangle, four rectangles); existence of arbitrarily large s with α_s ≤ 2α_{2s/3}; B_{2s} ⊂ B(0,3s). It is Tassion's Section 2 with (WA) in place of positive association; comparison with `nodal-domain-bounded`, Section 7: the same text up to the good scales, without the mixing part. (WA) holds under comparability with a nonnegative covariance: Lemma 4 there assumes only (C) and a finite second moment.

**(5) Theorem E.** *Ramsey argument.* The order of the choices is δ, M, ψ, κ₁, N, then t₀ and K; N does not depend on t, although the colouring does. For fixed k′ the colour is a non-increasing integer in l with values in [0,1/δ]; so at most k₀/δ < M indices l are bad, and one l is good for all k′ ≤ k₀. *Zero–one law.* X(v), Y(v) contain the event for (T_1,T_8) and have the same probability up to δ; Y(v) ≤ V needs T_4+β ≤ T_5 and T_6 ≤ T_7−β, true for κ₁ ≥ 2. Total 2+1+1+2 = 6δ. The weight χ has mass δ outside |v| ≤ β. 2P(1−P) ≤ 9δ gives min(P,1−P) ≤ 9δ. *(7.2)*: arcsin(ψ/2) ≤ ψ; circles about 0 are graphs over the angle about v, because |v| < t. *Decorrelation lemma.* I derived Lemmas 4.1 and 4.2 of `nodal-large-components` again: for fixed ω_2,…,ω_q the kernel is a trigonometric polynomial of degree ≤ N in the angle of ω_1; the set of angles with ω_1+…+ω_q in a disc of radius r < a is an arc of length ≤ πr/a; Nikolskii's inequality gives the factor (r/a)(N+½), uniformly in q. With N ≍ ℓ and r ≍ 1/b₀ the variance of the average is ≤ Cℓ/b₀ for *every* square-integrable observable of the truncated field, in particular for an indicator. *Truncation* (Lemma 7.2): the exceptional probability is at most Cℓ²e^{−4ℓ}+Cℓe^{−4ℓ}; the length t′ ≥ 1 of the inner circle keeps the curvature bounded. *Induction*: ½−9δ > 9δ because δ < 1/40. *Uniformity in t ≥ 1*: for t < t₀ a crossing between t and t₀K₀t contains one between t₀ and t₀K₀. Right. *Scope*: isotropic fields with spectral measure in {a ≤ |ω| ≤ b}, a > 0; not all isotropic fields. The theorem is an alternative for each t; it is unconditional, but it does not say which alternative holds for the random plane wave.

**(6) Proposition F (ii).** Local limit in C² on discs of fixed radius; the event 𝒟_R is stable under small C¹ perturbations at almost every F (regular value 0, simple zeros on |x| = R, F(0) ≠ 0). The inclusions {diam ≥ 4R/n} ⊂ 𝒟_R(g_n) ⊂ {diam ≥ R/2n} hold (the exponential map is a radial isometry; diam ≤ 2·max distance from p). First n → ∞, then R → ∞; the limits are P(G_0 unbounded). Right. No semi-continuity beyond this is needed.

**(7) Novelty.** See Section 6.

## 4. Line-by-line notes

*Lemma 3.1.* W is a finite union of compact connected sets that meet the inner circle; it stays away from the outer circle by transversality. Along ∂W the outside is in {F>0}. The curve near the filled set W exists by the Riemann map of the unbounded component. Right. *Theorem D.* All ratios K > 1 are possible in the first statement. More is true: if (a) fails, then P(∩G_i) → 1 and P(circuit) → 0, so with probability tending to 1 at least one disc of the chain has four arms. Densities: the mean area and length in a unit square are positive and finite; the unbounded line exists by Lemma 3.1 of `nodal-slit-plane` (a separating component that is a loop would enclose one of the two domains). *Corollary 7.4.* Monotonicity of 𝒩(v;t,n) is reversed compared with crossings; 𝒩(v;T_1,T_2), 𝒩(v;T_5,T_6) ⊂ 𝒩(v;T_1,T_8) and 𝒩(v;T_5,T_6) ⊂ 𝒩(0;T_4,T_7); again 6δ. P ≥ c_1 because T_2 ≥ (2K+1)T_1. The application to N091 uses Proposition 4 of `nodal-large-components` with r = t/n, r′ = K_εt/n. Right. The proof gives more: for these fields circuits with probability ≥ c_1 at one fixed ratio and all large scales imply probability → 1 as the ratio grows, uniformly in the scale, without independence. *Section 9*, items 3 and 4: right (Euler's formula V−E+F = 1 gives F dual edges on F dual vertices; connected because T contains no cycle; the cycle is one-sided because T is connected). *Section 10*: "reduced to" means "implied by".

## 5. Independent computations (evidence only)

- `chain_lemma.py`: Lemma 5.1 on random plane waves, shifted by levels between 0 and 0.8 so that the hypotheses occur, with a discretization for which duality is exact. In all samples in which all G_i, H_i hold there is a circuit (two runs, no violation).
- `alternation.py`: numbers (q₊,q₋) of crossing components in annuli: equal whenever one of them is ≥ 2; (1,0) and (0,1) occur (F4). In slit annuli the signs always alternate.
- `ust_fourarms.c`: the spanning-tree model, where p = 0 and Theorem B therefore requires m·a₄ ≥ 1. Found: m·a₄ between 29 (K = 3.5) and 97 (K = 25). So the inequality is consistent, and its constant is far from sharp.

## 6. Novelty and literature (own search, 22 December 2026)

*Searched:* arXiv (24 queries: without FKG, four arms, positive association, box-crossing, finite-size criterion, coexistence, nodal lines and percolation, random plane wave, no percolation at criticality, dependent planar percolation, …), the works citing Köhler-Schindler–Tassion 2023 and Alexander 1996 (the list for Muirhead–Rivera–Vanneuville 2023, 36 works, could not be loaded; the audit of `nodal-domain-bounded` went through 34 of them), four web searches. *Read:* Muirhead–Rivera–Vanneuville (Sections 1.4, 1.5, 2.1–2.5, 4.1, Appendix C), Tassion (Sections 1–3), Köhler-Schindler–Tassion (introduction), Klausen–Kravitz, Eremenko–Jakobson–Nadirashvili (Section 1), van den Berg–Nolin (introduction), abstract and hypotheses of R. Baldasso, arXiv:2607.13308.

- *Is "four arms small implies circuits without FKG" known?* I found no such statement. For models with positive association and RSW bounds the exponent is known to exceed 1 (five proofs are discussed by van den Berg and Nolin, arXiv:2008.01606), but there the four-arm bound is a consequence of RSW theory and not a substitute. Muirhead–Rivera–Vanneuville bound four-arm *saddle points* (all levels together) by c/R with a Burton–Keane argument, which is the borderline and does not give the hypothesis of Theorem B. Beffara–Gayet and Baldasso need decay of correlations; Baldasso also positive association. The gluing step is standard (F8).
- *Theorem E and Corollary 7.4:* nothing similar found. The zero–one law at finite scales by Ramsey's theorem and the decorrelation lemma is new as far as I can tell.
- *Theorems A, C, D, Proposition F:* see F1–F3; D is a direct consequence of A and B.

**Verdict: Theorems B, D (second part), E and Corollary 7.4 new as far as I can tell; Theorem C new only in the weakening of positive association; Theorem A and Proposition F (i) known.**

## 7. Bearing on the question

N093 stays **partial**; literature status unchanged. For the random plane wave part (a) is open; the target gives sufficient conditions and a description of what must happen if the answer is negative. The kill test (spanning tree) is convincing: with ergodicity in place of mixing it shows that stationarity, ergodicity, all symmetries of the square, the exchange of signs, planarity and the slit-plane theorem do not suffice.

## 8. Accepted wording for the sheet

To be inserted before "What remains open" (test-compiled in a copy of the sheet with md5 f721c124961b19a881782bb32ebf3b31: 0 overfull, 0 undefined, 14 pages). The numbers (4)–(7) continue (1)–(3) of the sheet.

```latex
\subsection{In the whole plane: conditions that would suffice for the random plane wave}\label{sec:cond}
\begin{quote}
\textbf{Conditional results} (December 2026). They do not answer (a) for the random plane wave.

Let $F$ be a centred stationary Gaussian field on $\R^2$ whose spectral measure $\rho$ has no atoms, is not carried by a line through $0$ and satisfies $\int|\lambda|^6d\rho<\infty$; for
instance the random plane wave. For $0<r<R$ let $a_4(r,R)$ be the probability that at least two different components of $\{F>0\}\cap\{r\le|x|\le R\}$ meet both boundary circles; up to a null set
this means that at least four nodal arcs cross the annulus.
\begin{itemize}
\item[(4)] \emph{A criterion.} If for some $K>3$ there are $\epsilon>0$ and arbitrarily large $R$ with $a_4(2R,(K-1)R)\le(1-\epsilon)/\lceil2\pi(K+1)\rceil$, then almost surely all nodal domains and all level
lines of $F$ are bounded. For this it is enough that for some $\tau>1$ there are arbitrarily large $r$ with $a_4(r,\tau r)\le1/(30\tau)$.
\item[(5)] \emph{If the answer to (a) is negative for $F$,} then for every $K>1$ the annulus $\{R\le|x|\le KR\}$ is crossed by $\{F>0\}$ and by $\{F<0\}$ with probability tending to $1$ as $R\to\infty$, and
$\liminf_{R\to\infty}a_4(2R,(K-1)R)\ge1/\lceil2\pi(K+1)\rceil$ for every $K>3$.
\item[(6)] \emph{Sectors, uniformly in the scale.} Let $F$ be isotropic with spectral measure in $\{a\le|\lambda|\le b\}$, $0<a\le b<\infty$, and let $S$ be a closed sector with vertex $0$ and angle less than $2\pi$.
Then at least one of the following holds: the probability that a component of $\{x\in S:t\le|x|\le Kt,\ F(x)\ne0\}$ meets both circles $|x|=t$ and $|x|=Kt$ tends to $0$ as $K\to\infty$, uniformly in $t\ge1$; or for all
$k$, $\kappa$ and $\epsilon>0$ there are $t\ge1$ and $\kappa'\ge\kappa$ such that with probability at least $1-\epsilon$ at least $k$ nodal arcs cross $\{t\le|x|\le\kappa't\}$. If $\limsup_{R\to\infty}a_4(R,\kappa R)<1$ for some
$\kappa>1$, the first alternative holds for every $S$.
\item[(7)] \emph{Weak association.} Let the law of $F$ be invariant under the symmetries of the square. Consider for $s>0$ the events that $\{F>0\}$ joins two given segments of the boundary of a rectangle inside this
rectangle, where the rectangle lies in $[-4s,4s]^2$ and has sides parallel to the axes, of lengths between $\frac s2$ and $4s$. If for all $j$ and $q>0$ there are $\eta,s_0>0$ such that for $s\ge s_0$ any $j$ of these events that have
probability at least $q$ occur together with probability at least $\eta$, then the answer to (a) is yes for $F$. By (3) this applies to the fields with $(*)$: if they have the symmetries of the square, then in (1) the eighth
moment can be replaced by the sixth, and the condition on the density near $0$ can be dropped.
\end{itemize}
\end{quote}

\noindent For the random plane wave neither the hypothesis of (4) nor that of (7) is known, and we know no bound for $a_4(R,KR)$ that is uniform in $R$, not even $\limsup_Ra_4(R,KR)<1$. In critical site percolation on the triangular lattice the
probability that corresponds to $a_4(r,\tau r)$ is $\tau^{-5/4+o(1)}$ (Smirnov and Werner \cite{SW01}), much smaller than required in (4).

\medskip
\noindent\emph{Proof of (4) and (5).} \emph{Step 1.} A \emph{circuit} in an annulus is a closed curve in it that winds once around the inner disc. Let $p(r,R)$ be the probability that $\{F>0\}\cap\{r\le|x|\le R\}$ contains a circuit. By planar duality this happens,
up to a null set, if and only if $\{F<0\}$ does not cross the annulus. As $-F$ has the law of $F$, $p(r,R)$ is also the probability that $\{F>0\}$ does not cross it.

\emph{Step 2.} Suppose that $p(r_j,R_j)\ge c>0$ for some $r_j\to\infty$ and $R_j>r_j$. Then with probability at least $c$ infinitely many of these circuits exist. Every component of $\{F<0\}$ meets $\{|x|<r_j\}$ for all large $j$. So with
probability at least $c$ all components of $\{F<0\}$ are bounded. As $F$ is ergodic, this holds almost surely, and by symmetry also for $\{F>0\}$. (This is the box lemma of Gandolfi, Keane and Russo \cite{GKR88}.) So if the answer to (a) is
negative, then $\sup_{R>r}p(r,R)\to0$ as $r\to\infty$. With Step~1 this is the first part of (5).

\emph{Step 3.} Let $z_1,\dots,z_m$, $m=\lceil2\pi(K+1)\rceil$, be the vertices of a regular polygon inscribed in $|x|=(K+1)R$. Neighbouring vertices have distance at most $R$. Suppose that for every $i$ there is a path $\gamma_i$ in $\{F>0\}$ that crosses
$\{R\le|x-z_i|\le KR\}$, and that at most one component of $\{F>0\}\cap\{2R\le|x-z_i|\le(K-1)R\}$ crosses this second annulus. Both $\gamma_i$ and $\gamma_{i+1}$ cross the second annulus about $z_i$. So they are joined by a path in $\{F>0\}$ inside it. This gives
a closed curve in $\{F>0\}$ that runs through the discs $\{|x-z_i|\le KR\}$ one after the other. These discs are convex, do not contain $0$ and lie in $\{R\le|x|\le(2K+1)R\}$. So the curve can be deformed without meeting $\{|x|<R\}$ into the polygon
$z_1\dots z_m$, and it is a circuit. Hence, by Step~1, $1-p(R,(2K+1)R)\le m\,p(R,KR)+m\,a_4(2R,(K-1)R)$, and since $p(R,KR)\le p(R,(2K+1)R)$,
\[
p\bigl(R,(2K+1)R\bigr)\ge\frac{1-m\,a_4\bigl(2R,(K-1)R\bigr)}{1+m}\qquad(R>0).
\]
With Step~2 this gives (4) and the second part of (5). For the last sentence of (4) take $\tau=\frac{K-1}2$; then $m\le4\pi(\tau+1)+1<27\tau$. $\square$

\medskip
\noindent\emph{Idea of the proof of (6).} By Ramsey's theorem there are, between $t$ and $Kt$, scales $T_1<\dots<T_8$ with large ratios $T_{i+1}/T_i$ such that the probability of $j$ disjoint crossings of $S\cap\{T_i\le|x|\le T_l\}$ on which the signs of $F$ alternate is
almost the same for all pairs $i<l$, for each $j\le k+1$ and also for a slightly larger sector. Then the crossing events for the pairs $(1,2)$, $(4,7)$ and $(5,6)$ almost coincide. The event for $(4,7)$ changes little when the vertex of $S$ moves by a small multiple of $T_4$, so
the same is true for $(1,2)$. But this event depends only on $F$ in a disc of radius $T_2\ll T_4$, and averages of such an observable over translations of size $\beta$ have variance $O(T_2/\beta)$, by a decorrelation lemma that is proved under problem N091 of this collection. So its
probability is close to $0$ or to $1$. In the second case crossings that begin with either sign exist with probability close to $1$; as the signs alternate, there is then one more crossing. Iterating this we get $k+1$ crossings.

\emph{Idea of the proof of (7).} Tassion's argument \cite[Section~2]{Tas16} gives without any independence arbitrarily large scales at which a circuit is implied by boundedly many events of the kind described in (7) with probabilities bounded below; see also
\cite[Proposition~2.16]{MRV23}. So circuits have probability bounded below along a sequence of scales, and Step~2 applies.

\medskip
\noindent\emph{Credit and novelty.} (4)--(6) are new as far as we can tell (searches of Dec.~22, 2026). Joining neighbouring crossings by the uniqueness of the crossing component is a standard device of static renormalization (Pisztora \cite{Pis96}, Antal and
Pisztora \cite{AP96}); the point of (4) is that at level $0$, where positive association is not available, it leads to a condition on four arms only. Muirhead, Rivera and Vanneuville \cite[Section~1.5]{MRV23} explain that the boundedness of the nodal lines is
difficult because there is no finite-size criterion for percolation. (4) needs infinitely many scales, so it is not a criterion on one scale. In (7) only the weakening of positive association is new. If $F$ is positively associated and has the symmetries of the square, much more is known: K\"ohler-Schindler and
Tassion \cite{KT23} have crossing estimates on all scales without independence.
```

New references:

```latex
\bibitem{GKR88} A.~Gandolfi, M.~Keane, L.~Russo, \emph{On the uniqueness of the infinite occupied cluster in dependent two-dimensional site percolation}, Ann.\ Probab.\ \textbf{16} (1988), no.~3, 1147--1157;
DOI 10.1214/aop/1176991681.
\bibitem{SW01} S.~Smirnov, W.~Werner, \emph{Critical exponents for two-dimensional percolation}, Math.\ Res.\ Lett.\ \textbf{8} (2001), no.~6, 729--744; DOI 10.4310/MRL.2001.v8.n6.a4.
\bibitem{Pis96} \'A.~Pisztora, \emph{Surface order large deviations for Ising, Potts and percolation models}, Probab.\ Theory Related Fields \textbf{104} (1996), no.~4, 427--466; DOI 10.1007/BF01198161.
\bibitem{AP96} P.~Antal, \'A.~Pisztora, \emph{On the chemical distance for supercritical Bernoulli percolation}, Ann.\ Probab.\ \textbf{24} (1996), no.~2, 1036--1048; DOI 10.1214/aop/1039639377.
\bibitem{KT23} L.~K\"ohler-Schindler, V.~Tassion, \emph{Crossing probabilities for planar percolation}, Duke Math.\ J.\ \textbf{172} (2023), no.~4, 809--838; DOI 10.1215/00127094-2022-0015; arXiv:2011.04618.
```

First item of "What remains open", at the end: *"By (4) it would be enough to show $a_4(r,\tau r)\le1/(30\tau)$ for one $\tau>1$ and a sequence $r\to\infty$."*

*Wording to avoid:* "(a) is reduced to" (one direction only is proved); "for all isotropic fields" (the spectral measure must lie in an annulus); "mixing" for the spanning-tree model; "new" for Theorem A, for the use of infinitely many scales in Theorem C and for Proposition F (i).

## 9. Files

`code_audit_A/`: `chain_lemma.py`/`.out`, `alternation.py`/`.out`, `ust_fourarms.c`/`.out`.
