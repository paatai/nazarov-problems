Curated by Paata Ivanisvili

# Hostile audit A5 of `constructor_A5.md` (N029, question (b), the endpoint p₀ = n/(n−2) for balls, n ≥ 3)

Final version, 06:20 PT, 22 December 2026. Audited: `constructor_A5.md`, md5 517fba90e3e18bc59567064b1558daa2. Of the `blind_*` files only `blind_statements_A5.md` (md5 a0a30f85a8c95f56cdc641a9ac390b88) was opened; its statements agree with the constructor's file.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (flux inequality for every f, 0 ≤ λ ≤ λ₀, cλ ≤ β ≤ Cλ) | **VALID** |
| Lemma 4 | **VALID** |
| Corollary 2 (λ = 0; no fixed point of M₀ in L^{p₀}, quantitative) | **VALID** |
| Theorem 3 (radial non-increasing f: gain ≥ cλ; the order λ is sharp in this class) | **VALID** |
| "Not proved: the order for all f" (Section 5) | stated honestly; Section 5 of the file is a plan, not a proof |

**Required fixes: none.** One cosmetic correction: Section 6, item 4: for n = 3 the number 1−z(a₁) vanishes at λ = 0.0127, not 0.0125 (I computed it again; nothing depends on it).

**Novelty:** new as far as we can tell. The mechanism is classical: the flux of a superharmonic function through spheres is monotone, and this is the usual proof that there is no positive superharmonic function in L^{n/(n−2)}. The new points are the version for the maximal operator with an error term, and the exponent β ≈ λ. This is a partial result: question (b) for p = p₀ and all f stays open, between λ² and λ.

## 2. Line-by-line check

**Theorem 1.**
- The ball with centre (1−λ/4)y and radius |y|/4 is admissible (distance of the centre from y: λ times the radius). Its points have modulus in [|y|/2, 5|y|/4], so u ∈ (−1,1). Averaging over |y| = ϱ: the direction of (1−λ/4)θ+U/4 is uniform and independent of its modulus. Correct for a.e. ϱ.
- (2.1): f is integrable on shells, so ∫hψ < ∞ may be subtracted. Change of variables: correct.
- z(0) = (1−λ/4)^{2−n} (0 is outside the ball), z(n−2) = 1, z convex and not constant; so z(a₁) ≤ 1−c for λ ≤ λ₀(n). β ≤ κa₁/(κ+c) by the chord on [0,a₁], β ≥ κ/|z′(0)| by the tangent at 0, |z′(0)| ≤ e^{n−2}.
- *Attack point 1.* For 0 < t < T−1 no value of ψ is cut off at the upper end (t−u < T), and at the lower end negative values of ψ₁ are replaced by 0. So E[…ψ(t−u)] ≥ E[…ψ₁(t−u)], and 𝖫ψ ≤ −(1−z(a₁))e^{−a₁t}. The sign is right. On [T−1,T): 𝖫ψ ≤ ψ ≤ e^β(r/R)^β. Elsewhere ψ = 0 and 𝖫ψ ≤ 0. T ≥ 2 gives (0,1) ⊂ (0,T−1).
- The three integrals are b(0,er), b(0,R) and the g-term: correct.

**Lemma 4.** b(R) ≤ C‖f 1_{shell}‖_{p₀} → 0 (the powers of R cancel exactly at p₀), and b is continuous; so R exists. *Attack point 2.* (3.1) for r < |y| ≤ e²r uses the shell r < |z| < er ⊂ B(0,3|y|), because e < 3; for e²r < |y| < R it uses b(|y|) > b(er)/(2C₁), the minimality of R. Both cases are complete. (n−2)q = 2 gives |y|^{−2}b(er)^q ≤ CF(y)^q.

**Corollary 2.** F^{p₀}−f^{p₀}−gF^q = f(F^q−f^q) ≥ 0. All norms are finite, since M₀ is bounded on L^{p₀}. The sum over shells converges like e^{−2j}.

**Theorem 3.** Tonelli gives the factor 1/β ≤ C/λ. h(ℓ) ≥ e^{−(n−2)}h(log(er)) uses only that f is non-increasing. ∫h^{p₀}dℓ = |𝕊^{n−1}|^{−1}‖f‖^{p₀}. For λ > λ₀ use monotonicity in λ. Upper bound: Section 6 of the first file, M_λf ≤ (1+λ)ⁿ(1+C_nτ)f for f = min(1,|x|^{−(n−2+τ)}), which is in the class; checked again.

**Degenerate cases.** f = 0 near the centre, b(er) = 0, λ = 0 (β = 0), compact support, f unbounded: no problem. The hypothesis f ∈ L^{p₀} is used only in Lemma 4 (b(R) → 0) and for the finiteness of the norms; f = |x|^{2−n} shows that it is needed.

## 3. Tests (evidence only; `code_audit_A5/`)
1. `dual_function.py`: the three inequalities for 𝖫ψ, n = 3,4,5,6,8,12, four λ, four T: never violated (≤ 3·10⁻¹⁵). β/λ = 39.5 (n = 3) to 109 (n = 12).
2. `radial_tests.py`: M_λ on radial functions as a supremum of convolutions in log|x|, n = 3, 4, 6. Corollary 2: gain/sup b^{p₀} ≥ 0.034, 0.12, 0.29. It stays bounded below when the flux decays over 100 units of log|x|; such functions show that the corollary has the right order. Theorem 3: gain/(λ‖f‖^{p₀}) ≥ 0.77, 2.3, 6.4 for λ = 0.2, 0.05, 0.0125, 0.003 and twelve non-increasing profiles; the smallest values are below ((1+λ)^{np₀}−1)/λ, as they must be.
3. `nonradial_test.py`: sums of 2–6 truncated poles in ℝ³, λ = 0: the smallest gain/sup³ is about 0.02, of the same size as for radial functions.

## 4. Literature
Four web searches (fixed points and critical exponent; lower bounds for centred operators at the endpoint; quantitative Liouville theorems in L^{n/(n−2)}; recent work of the authors of the source), abstracts and texts of the hits. Korry 2001, the source (Section 1.1) and Zbarsky 2019 have only the qualitative statement at p₀. No quantitative version and no result on the order in λ at p₀ was found.

## 5. What the claim means for the sheet
It does not change the head line "for balls and p = n/(n−2) it lies between multiples of λ² and λ". It explains it: no radial non-increasing function can give a smaller order than λ.

## 6. Accepted wording for the sheet
```latex
\item[(xv)] \emph{Question (b), balls, $n\ge3$, the endpoint $p_0=\frac n{n-2}$ (partial).} The constants $c,C>0$ depend only on $n$. \emph{For all $0\le f\in L^{p_0}(\R^n)$}
\[
\sup_{x\in\R^n,\ r>0}\Bigl(\frac{r^{n-2}}{|B(x,r)|}\int_{B(x,r)}f\Bigr)^{p_0}\le C\bigl(\|M_0f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0}\bigr).
\]
\emph{If $f$ is also radial and non-increasing in $|x|$, then $\|M_\lambda f\|_{p_0}^{p_0}\ge(1+c\lambda)\|f\|_{p_0}^{p_0}$ for $0\le\lambda\le1$, and in this class the order $\lambda$ is best possible.} The first inequality is a quantitative form of the fact that $M_0$ has no non-zero fixed point in $L^{p_0}$ \cite{Ko}. For general $f$ the order in $\lambda$ remains open; it lies between $\lambda^2$ and $\lambda$, see (xii). \emph{Idea of the proof.} Let $g=M_\lambda f-f$ and compare $f(y)$ with the average over the ball with centre $(1-\frac\lambda4)y$ and radius $\frac{|y|}4$. For the spherical means this is a convolution inequality in $\log|y|$. The powers $|y|^{2-n}$ and $1$ are critical for $\lambda=0$; for $\lambda>0$ the first exponent moves by $\beta\approx\lambda$. A test function gives
\[
b(er)\le C\Bigl(\frac rR\Bigr)^{\beta}b(R)+C\int_{r<|y|<R}\frac{g(y)}{|y|^2}\Bigl(\frac r{|y|}\Bigr)^{\beta}dy,\qquad b(r)=\int_{r/e<|y|<r}\frac{f(y)}{|y|^2}\,dy,\quad R\ge e^2r .
\]
As $b(R)\to0$, one can take the first $R$ at which $b$ has dropped by a fixed factor; up to this $R$ we have $M_\lambda f(y)\ge c|y|^{2-n}b(er)$. For $\lambda=0$ this gives the first inequality. For the second one integrate over $\frac{dr}r$; this produces the factor $\frac1\beta$.
```
Credits: "(xv) is new as far as we can tell; that the flux of a superharmonic function through spheres is monotone is classical." "Still open": keep the entry on p = n/(n−2) and add "(it is λ on radial non-increasing functions, see (xv))".

## 7. Remarks for further work (mine, not part of the audited claims; one check only)
**(a) The factor λ is no longer the problem.** *Let 0 < λ ≤ λ₀, A ≥ 1, and a ≤ b(x,r) ≤ Aa for all r ∈ [r₁,r₂], a > 0. Then*
a^{p₀} log(r₂/r₁) ≤ (C_A/λ) ∫_{r₁<|y−x|<r₂} gF^q dy + (C_A/λ) a^{p₀}.
*Proof.* Let r₁ ≤ r ≤ r₂e^{−C′/λ}. Theorem 1 with R = r₂ has the first term ≤ CAa e^{−βC′/λ} ≤ a/2 if C′ = C′(n,A) is large. So a ≤ 2C∫_{r<|y−x|<r₂} g|y−x|^{−2}(r/|y−x|)^β dy, and F(y)^q ≥ c|y−x|^{−2}a^q there, as in (3.1). Multiply by a^q and integrate over dr/r. ∎
So a long range of scales with nearly constant flux always pays for itself. The order λ for all f follows if the function can be divided into such ranges, with shells of bounded overlap, and Σa_i^{p₀} ≤ C∫gF^q. This condition does not contain λ. It is a statement about M₀ alone, and fixed constants may be lost in it. The "missing step" of Section 5 is therefore needed only for λ = 0.

**(b) A possible tool.** The proof of Theorem S (second file) gives more if −Δf changes its sign. For smooth f ≥ 0 in L^{p₀} with sufficient decay
∫(−Δf)(y) Λ(y) dy ≤ 0, Λ(y) = ∫|x−y|^{2−n}(f(x)^q−f(y)^q)₊ dx.
(In Green's identity keep the term ∫_{f≤t}N(−Δf), use 1/(1−s) ≥ 1+s, and integrate over t.) This balances sources and sinks at the exponent p₀. Test: `balance_check.py`, 240 radial functions, n = 3,4,5,7. Two difficulties remain: far poles enter Λ, and a sum over scales may cost a logarithm. I have no proof of the missing step.

## 8. Files
`code_audit_A5/`: `dual_function.py`, `radial_tests.py`, `nonradial_test.py`, `balance_check.py`, each with its output (`.txt`).
