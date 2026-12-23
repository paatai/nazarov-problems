Curated by Paata Ivanisvili

# Hostile audit A — target `basin-far-area` (complement to N066 and N063)

22 December 2026, Pacific time; final version. Audited: `constructor_A.md`, md5 7f8f379f4f0c817bf736f7080bab99cd, unchanged during the audit. Of the `blind_*` files only `blind_statements_A.md` (md5 6659d2caa0baaf578940460f0406fd58) was opened. [NSV] is Nazarov–Sodin–Volberg, Geom. Funct. Anal. 17 (2007), 887–935; I read arXiv v3.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 3 (deep curves) | **VALID** |
| Theorem 1, upper bound | **VALID** |
| Theorem 1, lower bound | **VALID** |
| Theorem 2, upper bound | **VALID** |
| Theorem 2, lower bound | **VALID**, and no longer conditional: `neighbour-tail-lower` is verified, and I checked the passage from its Section 9 to "Fact 5" |

No mathematical fix is needed. **Two fixes of credit are required** (Section 5): the novelty paragraph and the proposed sheet text leave out the closest known results.

## 2. The points of attack

**(1) Upper bound in Theorem 1, logarithms, both ends of the range of T.**
- *Lower end.* T_1 = (T+2)/2 gives πe^{−2T_1} = 0.43·e^{−T} < e^{−T}, and T_1 ≤ 3T/2 because T ≥ 1. The descent is U(p) ≤ D − R²/(4T_1) ≤ D − R²/(6T) = −D. No logarithm is lost.
- *Upper end.* For T ≤ c_0R²/log R one has D ≥ log R/(12c_0), so D ≥ C_0log(R'+1) with R' ≤ R⁴. This is what Lemma 3 needs. For the last piece, c_0R²/log R ≤ T ≤ R²/log R, [NSV], Theorem 1.3, gives R(log R)^{3/2}, which has the same order as R⁴T^{−3/2} there.
- *Localization.* P{diam B_0 > R'} with R' = R⁴T^{−3/2} costs exactly the target exponent. R' ≥ R holds on the range.
- *Is it circular?* No. Only Theorem 1.3 of [NSV] is used, not Theorems 1.5 and 1.6.

**(2) Lower bound in Theorem 1.** I recomputed E, the two forms of the bracket, |F_1|_♭ ≤ 2(1+d)e^{−d²/4}, ‖F_1‖² ≤ CR, claim (5.2), the constants in (5.3), the times t_1 and t_2, the area ∫½(e^{−2t_1}−e^{−2t_2})dθ, and the point ρ_0 of the basin. The choice κ = 10^{−3}min(g, 1/g), ℓ_1 = 3g+3/g+3 works for small and for large g. Cost: R from the shift and Rϱ³+ϱ⁴ with ϱ² ≈ R²/T from the small ball, in total CR⁴T^{−3/2}. At T = R²/log R this is R(log R)^{3/2}, so the logarithms agree.
*A small point:* for θ = ±π/2 the curve starts with X = 0. X stays positive, because X' ≥ 0.96g + X/ρ² and X = O(ρ²) at the start. These two curves do not matter for the area.

**(3) Lemma 3.** The separation Kb with b² proportional to D makes the row sums of the covariance small already for b = 1. The number of choices (CR)^{2k} is absorbed because kD² ≫ k log R. The case of one point (L close to √D) is covered: k ≥ L/((K+2)b) always holds. P{S > e^{c_1D/4}} is doubly exponentially small in D.

**(4) Many far points in one basin; independence of the sample points.** Given f, the events u_m ∈ B_z are independent with the probabilities |B_z∩Q_m|. At most N/2 of the squares meet D(a_z,R), R = N^{1/2}/4. So at least N/2 hits lie in squares whose intersections with B_z have a total area < e^{−T}, and the union bound (Σp_m)^k/k! holds for every distribution of this area over the squares, also for infinitely many squares. With T = N^{2/5} both terms are e^{−cN^{7/5}}. One point per square is essential, as the constructor says: with Poisson points the number of points in B_z has exactly the Poisson law with mean π.

**(5) Fact 5.** In Proposition 9.1 of `neighbour-tail-lower` the curves γ_θ^f with |θ−θ_v| ≤ 3·2^{−n−3} arrive at the box of the fork v at times ≤ 2E. Before the arrival the speed is ≤ 2g_j for a time ≥ 1/(2g_j), because ℓ_j/g_j ≥ 100g_{j+1}²; so the last pieces lie in D(P_v,2). By Liouville's formula, which holds for f as well, their area is ≥ ¾·2^{−n}(2g_j)^{−1}e^{−4E} ≥ e^{−5E}, because E ≥ n+4T ≥ n+400g_{n+1}². E ≤ C2^{2n/5} ≤ C'N^{2/5}. The points P_v have mutual distances ≥ min(μ/2, p_0), which is ≥ 8 for large μ.

**(6) Uniformity in z, definitions.** U_f(·+z) has the law of U_f; in Theorem 2 only the position of the lattice changes, and no step uses it. a_z is the zero in B_z; it is defined almost surely, all zeros are simple, and all travel times are finite.

**(7) Quoted theorems.** Theorems 1.2, 1.3, 1.5 and 1.6 of [NSV] are quoted correctly. The derivation of Theorem 1.5 from Theorem 1 (Section 7.1) is right: P{|z−a_z| > R} = π^{−1}E|B_z∖D(a_z,R)|, and T+R⁴T^{−3/2} is smallest at T = R^{8/5}.

## 3. Numerical tests (`code_audit_A/`, own code, evidence only)

- `crest_area.py`: 18 pairs (R,T), R = 6, 12, 25, T from 1 to R²/log R, with a random perturbation of the allowed size: t_1 ≤ 0.105T (the proof uses 0.11T), t_2 ≥ 1.96T (1.8T), |Y| ≤ 0.41 (0.8), area always larger than e^{−T}.
- `bracket_check.py`: claim (5.2) and the bound for |F_1|_♭ hold for R = 7, 10, 20, 50 and all T.
- `gram_check.py`: overlaps of the coefficient functionals from the exact formula (Laguerre polynomials, confirmed by quadrature). They are far below 8e^{−ϱ²/16}, and the row sums are below 1/2 for K ≥ 10.

## 4. A complement (one line, mine)

*For all R ≥ 2 and T ≥ 1, −log P{|B_z∖D(a_z,R)| ≥ e^{−T}} is of order R⁴T^{−3/2} + R(log R)^{3/2}* (in the sense of Theorem 1, with constants in front).
Proof. For T ≤ R²/log R this is Theorem 1, as the second term is not larger than the first one. Let T ≥ R²/log R. The event contains the event for R²/log R, and it is contained in {diam B_z ≥ R}; use Theorem 1 and [NSV], Theorem 1.3. ∎

## 5. Literature, credit, novelty

Searches on 22 December 2026: arXiv (six queries) and the works in OpenAlex that cite [NSV] (75; titles read). No result on the area of the far part of a basin for Gaussian zeros, and none on a sampled version of N_z.

**Required fix K1 (source).** Section 10 of `constructor_A.md` calls the estimate e^{−cLD^{3/2}} "implicit" in [NSV]. It is explicit:
- *Theorem 4.3 of [NSV]:* for log²ρ ≤ M ≤ ρ², a curve in D(0,ρ⁴) of diameter ≥ βρ with U < −M exists with probability ≤ e^{−cρM^{3/2}}. Lemma 3 adds only the range C_0log R ≤ D ≤ log²R (needed for T near R²/log R) and a free ratio of L and R.
- *Section 8.2* has the free exponent δ ∈ (0,2]. With T = R^{2−δ} it gives in substance the upper bound of Theorem 1 for these T.
- *Section 9 (Lemmas 9.5, 9.7)* gives for 0 < δ < 1, with probability ≥ e^{−CR^{1+3δ/2}}, an area ≥ e^{−CR^{2−δ}} of points at distance ≥ R/100 from their zeros. This is in substance the lower bound for T = R^{2−δ} between R and R².

**Required fix K2 (precedent).** S. Chatterjee, R. Peled, Y. Peres, D. Romik, *Phase transitions in gravitational allocation*, Geom. Funct. Anal. 20 (2010), no. 4, 870–917 (arXiv:0903.4647), Theorem 1.2: for the gravitational allocation to Poisson points in dimension d ≥ 3, the volume Z_R of the part of the cell at distance ≥ R from its star satisfies P{Z_R > exp(−R^γ)} = exp(−R^{f_d(γ)+o(1)}) with explicit f_d. Their Theorem 1.3 finds the exponent of the distance as the solution of f_d(γ) = γ. Theorem 1 is the analogue for Gaussian zeros, with f(γ) = 4−3γ/2 for 0 ≤ γ < 2, and 8/5 solves f(γ) = γ.

**Novelty verdict.** Theorem 1: new as far as I can tell in this uniform form with sharp order. New in substance are the lower bound for 1 ≤ T ≤ R and the range near R²/log R; the rest is in [NSV] in substance. Theorem 2: new as far as I can tell. Both are modest complements. The status of N066 (partial) and of N063 does not change.

## 6. Required fixes (as errata; the proofs stay as they are)

- **K1, K2** as above, in Sections 1, 4 and 10 and in the sheet text.
- **K3.** Claim ledger: Theorem 2, lower bound, is [proved], since `neighbour-tail-lower` is verified (22 December 2026, 05:01 PT).

## 7. Accepted wording

**N066**, as a remark in "Our progress", in place of Section 12 of `constructor_A.md`:

```latex
\smallskip\noindent\emph{A sampled version of $N_z$ with the exact exponent.} For $m\in\Z^2$ let $u_m$ be uniformly distributed in $m+[0,1)^2$, all $u_m$ and $f$ independent,
and let $X_z$ be the number of $m$ with $u_m\in B_z$. There are absolute constants $C,c>0$ such that $ce^{-CN^{7/5}}\le\P\{X_z\ge N\}\le Ce^{-cN^{7/5}}$ for all $z\in\C$ and $N\ge1$. So for $X_z$ the
exponent $7/5$ of the lower bound above is exact. This proves nothing about $N_z$: given $f$, the events $u_m\in B_z$ are independent, and for the saddles joined to $a_z$, the zero in $B_z$, no such
independence is available. The proof uses the area $|\cdot|$ of the far part of the basin: for $R\ge2$ and $1\le T\le R^2/\log R$
\[
ce^{-CR^4T^{-3/2}}\le\P\bigl\{|B_z\setminus D(a_z,R)|\ge e^{-T}\bigr\}\le Ce^{-cR^4T^{-3/2}} .
\]
This connects three theorems of \cite{NSV07}: $T=1$ gives the exponent of Theorem~1.6, $T=R^2/\log R$ that of Theorem~1.3, and $T=R^{8/5}$ that of Theorem~1.5, because
$\P\{|z-a_z|>R\}=\frac1\pi\E|B_z\setminus D(a_z,R)|$. \emph{Upper bounds:} the flow of $-\nabla U$ expands areas by the factor $e^{2t}$, so the points of $B_z$ whose travel time to $a_z$ is at least $T$ have
total area at most $\pi e^{-2T}$; and a gradient curve of length $R/2$ and duration at most $T$ descends by at least $R^2/(4T)$, so it ends in a long curve on which $U\le-cR^2/T$, which has probability
at most $Ce^{-cR(R^2/T)^{3/2}}$. For $X_z$ take $R\approx N^{1/2}$ and $T=N^{2/5}$; about $N/2$ sample points then have to hit a set of area less than $e^{-T}$. \emph{Lower bounds:} one crest of slope
$10R/T$, respectively the tree above.
\emph{Credit.} The estimate for long curves with small $U$ and this argument, for $T=R^{2-\delta}$, are in \cite[Theorem~4.3, Sections~8.2 and~9]{NSV07}. For the gravitational allocation to Poisson points in
dimension $d\ge3$ the analogous probabilities were found by Chatterjee, Peled, Peres and Romik \cite[Theorem~1.2]{CPPR10}. New as far as we can tell: the bounds in this uniform form, in particular the
lower bound for $T\le R$, and the result on $X_z$.
```

New reference: `\bibitem{CPPR10} S.~Chatterjee, R.~Peled, Y.~Peres and D.~Romik, \emph{Phase transitions in gravitational allocation}, Geom.\ Funct.\ Anal.\ \textbf{20} (2010), no.~4, 870--917; DOI 10.1007/s00039-010-0090-7; arXiv:0903.4647.`

**N063**, one sentence in the item "Gradient transportation", before "So the gradient flow alone cannot give": `More precisely, for $R\ge2$ and $1\le T\le R^2/\log R$ the number $-\log\P\{m_2(B_z\setminus D(a_z,R))\ge e^{-T}\}$ is of order $R^4T^{-3/2}$ (a result of this project, see problem N066).`

The complement of Section 4 may be added to the sheet if the blind reader or a second reader agrees with it.
