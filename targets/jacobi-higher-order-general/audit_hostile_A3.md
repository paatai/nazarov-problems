Curated by Paata Ivanisvili

# Hostile audit of `constructor_A3.md` (target `jacobi-higher-order-general`, problem N149)

Audited file: `constructor_A3.md`, md5 d68995861563d503de4b7ddbcae9e5c9 (the same at the start and at the end). Tuesday 22 December 2026, 11:57 PT to 12:20 PT (final). Own code: `code_audit_A3/`.

Read: the audited file; `blind_statements_A3.md` (named in the task as the statement file); `constructor_A2.md` (audited by me this morning, used here as a black box); the sheet. Not opened: `blind_hints_A3.md`, the other `blind_*` files, `constructor_A.md`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem E (circle, α ∈ ℓ⁶, any critical points, arbitrary multiplicities, complex α): (i) ⟺ (ii) ⟺ (iii) | **VALID** |
| Sharpness: ℓ⁶ cannot be replaced by ⋂_{p>6}ℓ^p in Theorem E | **VALID**, given Theorem 10(a) of the sheet; credit needed (F3) |
| Theorem F (line, A(±2) ≠ 0, dj ∈ ℓ⁶, arbitrary multiplicities, eigenvalues allowed): (i) ⟺ (ii) ⟺ (iii) | **VALID** |
| Lemmas 1, 2, 3, Propositions 1, 2 | **VALID**, no proof step needs repair |
| Lemma 4 (coercivity of H_6; not used in the theorems) | **VALID** |

Novelty: the ℓ⁶ statements are **new as far as I can tell** (Section 6), but the credits of Section 9 are incomplete. Required fixes: six, all credits or wording (Section 5).

## 2. The proof, step by step

I derived every step again by hand.

**Which terms are bounded by ℓ⁶ (Lemma 1, Proposition 1).** The form of degree 6 and the remainder are ≤ C‖α‖_6^6; this is trivial. The quartic form is *not* bounded by ‖α‖_6 alone; it is bounded by ε𝒩(α)+C_εF(‖α‖_6), except for D_k∫|z_k|⁴ at the points with m_k = 1.
- *Lemma 1.* With q = 6, r = 2 the Gagliardo–Nirenberg relation is 1/p = β+1/6−θ(m−1/3). The condition θ ≥ β/m is 1/p ≤ 1/6+β/(3m); θ < 1 holds because 1/p > 0 > β−m+½. The upper bounds add up to 4/3−2/(3m) ≥ 1 for m ≥ 2, with equality for m = 2; so exponents with Σ1/p_i = 1 exist exactly because Σβ_i = 2m−2 is large enough. Θ = 2−5/(3m−1) < 2 and the exponent (12m+6)/5 are right.
- *The three cases of T_4(X)* are complete: ω_1 different from ω_2 and ω_4; ω_1 = ω_2 ≠ ω_3 = ω_4 (and the exchange); all equal. In case (a) every term has a factor a(φ_i) = O(ξ_i^{2m_i}). In case (b) both differences are divisible by d and leave monomials of degree ≥ 2m_k−1 in two variables, so one exponent is ≥ m_k. In case (c) τ_4 = O(|ξ|^{2m_k−2}), and for m_k = 1 the constant is D_k.
- *The mixed term* Q(α)−Q(X)−Q(v) lies between 0 and Q(X)+Q(v), since 0 ≤ 2xy ≤ x²+y². The order of the choices (κ, then ε, then δ) is consistent.

**Equivalence with the decomposition.** (iii) ⇒ (ii) does not use α ∈ ℓ⁶. (ii) ⇒ (iii): in the Bezout decomposition P_{≥2} divides P/(z−w_k) if m_k = 1, so β^{(k)} ∈ ℓ⁴; for m_k ≥ 2, ℓ⁶ ⊂ ℓ^{2m_k+2}. (i) ⇒ (iii): the slow waves of α1_{[n_0,∞)} are in ℓ⁶ by Young's inequality, and Fatou gives the other norms. (ii) ⇒ (i): the truncations change (S−w_k)^{m_k}β^{(k)} by at most 2m_k bounded terms. The parts of A2 that are quoted (Section 3, (4.1)–(4.3), Section 7, (9.3), (9.5), Lemmas 6, 7) do not use m_k ≤ 2; I went through these parts of A2 again with this question.

**Lemma 3 (Geronimus relations, quadratic part of the gradient).** (5.1) is the part of degree 2 of the differentiated identity H_A∘Γ = ½H; H has no part of degree 3. The coefficient argument is correct for m_1 ≠ m_2: from g_{i−1,j}+g_{i,j−1} = 0 one gets g_{ij} = 0 for i ≤ 2m_1−1, i+j ≤ 2m_2−2, and the symmetric statement; if i < m_1, j < m_2, then i+j ≤ 2max(m_1,m_2)−2, so one of the two applies.

**Proposition 2.** ⟨𝒢_1(α),r⟩ = (1/2π)∫A(2cos φ)ψ(1−ψ)|ŷ|² ≥ 0. The terms of degree ≥ 3 of 𝒢 are only bounded (≤ C‖α‖_6³ in ℓ²), and this is enough, because F(‖x‖_6) is allowed. Constants are chosen in the right order.

**Eigenvalues outside [−2,2].** They need no separate treatment: TR is an equivalence for all J with p_n → 1, q_n → 0, H_A contains the eigenvalue terms, and Proposition 2 holds for all small x. If (ii) holds, the frequencies of dj near 0 and π are in ℓ² up to the quadratic term, since b_A ≠ 0 there.

**Theorem F.** The splitting is a contraction in ℓ⁶ as well (Γ_{≥2} is Lipschitz there with the small constant C(‖α‖_∞+‖α'‖_∞)). (F1), (F2) are right. (iii) ⇒ (i): e_n is a commutator with a cut-off, so its ℓ² norm is bounded uniformly in n; its sup norm is small because α is small for k ≥ n_0 and the indices k < n_0 are at distance ≥ n_0 from I. The components at 0 and π vanish for α ∈ 𝓛 because κ ≤ κ_1/8 < κ_1/4.
The correction to order M−1: Q uses R(S)dj, and R·s−1 vanishes to order M at Ω; so R(S)dj = α+ℓ³, and errors ℓ⁶·ℓ³ are in ℓ². This is where the pointwise correction of A2 fails for m ≥ 3 (Remark 2 is right; see Section 3).

**Sharpness.** For α of Theorem 10(a) of the sheet with s = 1/6 the decomposition exists (β ∈ ℓ⁸, third differences in ℓ²) and Σr_n⁶ = Σ1/(n+1) = ∞. (iii) ⇒ (ii) holds without ℓ⁶, so (ii) ⇒ (i) fails too. The sequence α' of the same theorem shows that the other direction fails as well.

**Lemma 4.** I checked K_1, K_2, the combination −10.8K_1−1.6K_2+R_0, the two discriminants (3.2 > 1.21, 1.6 > 1.21) and the constants 12.4²/70 = 2.1966, 9.2²/30 = 2.8214. Correct.

## 3. Numerical attacks

Own code, from the definitions. Evidence, not proof.

| Attack | Result | File |
|---|---|---|
| Lemma 3: Taylor coefficients g_{ij} of the symbols of 𝒢_2, from the gradient of H_A itself (exact kernels), for (m_1,m_2) = (3,1), (1,3), (3,2), (2,3), (1,4), (4,1), (3,3), (4,4), (2,2), (1,1), resonant and not, σ = 0, π | all g_{ij}, i < m_1, j < m_2, are 0 up to 10^{−10}; the first nonzero ones have size 20–1000 | `gradient_symbol.py` |
| One critical point, m = 3, complex chirped wave εf(εn): H/(ε⁷D·H_6) | 0.987, 0.9967, 0.9992 for ε = 0.08, 0.04, 0.02 | `circle_l6.py` (a) |
| Points 0, π/2, m = 3, 3: H of slow waves against the sextic term ¼Σa(σ)\|n_σ\|² | ratio 1.28, 1.06, 1.02 for amplitudes 0.2, 0.1, 0.05 | (b) |
| Sharpness example: energy per site of 2c cos(πn/4) | c^{−6}E → 512 as predicted; for the corrected wave E = O(c⁸) | (c) |
| Theorem F, multiplicity 6, amplitude L^{−4/3}, length L (then \|z\|⁴/L dominates): H_A(x)/(quadratic part+‖α‖_6^6) for L = 16, …, 128 | Γ(α): 0.85 … 0.54; y+Q(y): 0.87 … 0.66; pointwise correction of A2: 8.6 … 82; no correction: 532 … 4·10⁵ | `correction_line.py` |
| Consistency of E and F: E allows a slow part in ℓ⁴∖ℓ² at the critical points 0, π; its product with the wave is of size n^{−1/2} in dj | the term is there (0.197·n^{−1/2} at frequency ω), and b_A(S) removes it; no contradiction | `consistency_EF.py` |
| The four scripts of the author | reproduced, identical output | – |

*False alarms, for later readers.* (i) In the first version of `consistency_EF.py` the block sums decreased very slowly; the reason was the harmless term z_0² ~ n^{−0.52}, not a surviving term. (ii) In the first version of `line_sharp.py` R had too few coefficients for order 4.

## 4. Consistency with recorded results

- *Theorem 1 of the sheet* (ℓ⁴): Q(dj) ∈ ℓ², so (ii) becomes (r2). *Theorem 3(a)*: dj ~ j^{−1/4} is in ℓ⁶, (r2) holds, but Q(dj) ~ j^{−1/2} has frequencies with b_A ≠ 0, so (ii) fails, as it must. *Theorems 12, 13*: multiplicities ≤ 4, contained when dj ∈ ℓ⁶.
- *Theorem 10(b)*: 2s_0+4s_1 ≤ 1 and s_1 > 1/6 force s_0 < 1/6, so these α are not in ℓ⁶. *Theorem 11*: for β^{(k)} ∈ ℓ⁶ the term 𝒩_3(β) is in ℓ², so its condition is the one of Theorem E.

## 5. Required fixes (credits and wording; no mathematics)

- **F1** (Section 9). "Du …, several theorems for *special points*" is not accurate. Du, arXiv:2312.01323, **Theorem 5.9** is for every even weight P ≥ 0 with P(0) = 0 and P''(0) = 0 (this is his condition (5.40); for even degree the printed formula must have l(l−1) in place of l(l+1), otherwise it fails for his own Theorems 4.60 and 4.68), so for all symmetric sets of critical points that contain 0 with multiplicity ≥ 2: if α ∈ ℓ⁶ and (S−1)α ∈ ℓ³, the integral is finite iff ∏(S−e^{−iθ_k})^{m_k}α ∈ ℓ². Theorem 5.12 is the case 1−cos nθ. Both are contained in Theorem E (the second condition in (ii) is then automatic, respectively α ∈ ℓ⁴).
- **F2** (Section 1 or 9). The equivalence (ii) ⟺ (iii) is in substance known: Lukic, Constr. Approx. 38 (2013), Theorem 2.1 (one exponent for all components), and Breuer–Simon–Zeitouni, Theorems 2.1 and 2.4 (Lukic's exponents). For α ∈ ℓ⁶ their conditions reduce to (ii).
- **F3** (sharpness). The mechanism and the threshold are in Yan, arXiv:2607.26419: after his Remark 1.3 he writes that the surviving sextic term must fail to be summable, "which requires an exponent at most 1/6" (his example has the exponent 3/20). New is only the explicit end point s = 1/6 and the conclusion that ℓ⁶ is the right a priori class.
- **F4** ("Known before"). Add one critical point: Simon–Zlatoš 2005, Theorem 1.4 (m = 2, no assumption); Yan 2018, Theorem 4 ((iii) ⇒ (i) for every m); the converse for every m is claimed by Piao, arXiv:2605.06722 (unrefereed).
- **F5** (Remark 1 after Theorem F). "so (ii) is then a characterization" should be "so ‘dj ∈ ℓ⁶ and (ii)’ is then a characterization".
- **F6** ("Method"). "bounded" for the quartic terms should be "bounded by a small multiple of the quadratic part plus a function of ‖α‖_6".

*Optional; these are mine and not part of A3, so one more person should read them before they are used.*
- **O1.** The last condition in (ii) of Theorem F can be written b_{≥2}(S)dj ∈ ℓ⁴: dj ∈ ℓ⁶ gives Q(dj) ∈ ℓ³ ⊂ ℓ⁴. The same holds in Theorem D′ (Theorem 13 of the sheet) for b_2(S).
- **O2.** It is enough that R(e^{i(ω+ξ)})s(ω+ξ) = 1+O(|ξ|^{q_ω}) with q_ω ≥ m_ω/2. *Proof.* R is used only in R(S)Γ_1α = α+ℓ³ and R(S)y = ℛy+ℓ³. The error is a multiplier O(|ξ|^{q_ω}) on the wave z_ω, plus a term in ℓ². If q_ω < m_ω, then z_ω^{(q_ω)} ∈ L^p with 1/p = 1/6+q_ω/(3m_ω) ≥ 1/3; if q_ω ≥ m_ω, it is in L². Band-limited functions in L^p, p ≤ 3, are in L³. ∎ So for multiplicities ≤ 4 only the values at Ω matter (this is Theorem D′), and for multiplicity 6 one derivative is needed. In `correction_line.py` order 1 gives bounded ratios (0.72, 0.70) and order 0 does not (1.8, 3.9).
- **O3** (explicit case, from Theorem F and O2). Let 0 be the only zero of A in [−2,2], of multiplicity 6, for example A = x⁶, and dj ∈ ℓ⁶. With R(z) = ¼(z−z³), Rs = sin²φ. So Λ_A(J) < ∞ iff y_j+3y_{j+2}+3y_{j+4}+y_{j+6} ∈ ℓ², where
 y_{2n} = 2(p_n−1)+\frac1{16}[(q_n−q_{n−1})²+(p_{n+1}−p_{n−1})²], y_{2n+1} = q_n+⅛(p_{n+1}−p_n)(q_{n+1}−q_{n−1}).
 For multiplicity 4 this agrees with Theorem 8 (there q_n+q_{n−1} ∈ ℓ³). Checked in `explicit_x6.py`: ratios 0.64 … 0.52, and growth if the product term in y_{2n+1} is dropped.
- **O4** (Section 8). The 29% in the second example of `check_scaling6.py` disappear if the cubic correction at 3ω gets its first derivative term −(i/2)(cos ω/sin³ω)Z²Z': the ratio to 2D·H_6 is then 0.565, 0.757, 0.872, 0.934 for ε = 0.04, …, 0.005, and two extrapolation steps give 1.000 (`circle_l6.py` (d)). So the guess of Section 7 is right in this example too.
- **O5.** The exponent 6 seems to be sharp for Theorem F as well: for α' of Theorem 10(a), s = 1/6, Λ_A is finite, but x−Q(x) contains a wave c·n^{−1/2}cos(3πn/4+…), c ≠ 0, for all R that I tried (`line_sharp.py`; numerical, and c depends on R outside Ω).

## 6. Literature: is the ℓ⁶ statement new?

- *α ∈ ℓ⁴:* Golinskii–Zlatoš 2007, Theorem 1.4 (all multiplicities).
- *α ∈ ℓ⁶ with a further assumption on differences:* Lukic 2013, Theorem 1.3 (points 0, π, multiplicities 2, 1, (S²−1)α ∈ ℓ²); Du 2023, Theorems 4.19 (the same with ℓ³), 4.45, 4.49, 4.52, 4.60, 4.68, 5.9, 5.12.
- *No a priori assumption:* Σm_k ≤ 2 (Simon; Simon–Zlatoš); (iii) ⇒ (i) for one point (Yan 2018) and for the multiplicities 2, 1 at 0, π and real α (Breuer–Simon–Zeitouni, Theorem 9.1). Lukic 2016 assumes (S−1)α ∈ ℓ² for one point.
- *Line:* dj ∈ ℓ³ (Safronov 2004); dj ∈ ℓ⁴ (Theorem 1 of the sheet). I found nothing with ℓ⁶.
- *Searches today:* twelve arXiv queries; the lists of works that cite seven of these papers (OpenAlex); two web searches; full-text search for ℓ⁶ in twelve sources. Du's preprint has one version only, and I found no later paper by him on this subject. The preprint arXiv:2601.12332 (all multiplicities) is withdrawn and has no ℓ⁶ theorem.

**Verdict:** Theorem E without a condition on differences and for arbitrary points, and Theorem F for multiplicities ≥ 6, are new as far as I can tell. Given the closed quartic symbol of A2 the proof is short; the sheet should present the result as a consequence of that method.

## 7. Wording that I would accept on the sheet

```latex
\medskip\noindent\textbf{Theorem 15} (a priori $\ell^6$, all multiplicities). \emph{\textup{(a)} Let $\theta_1,\dots,\theta_K\in\R/2\pi\Z$ be distinct, let $m_k\ge1$ be arbitrary integers, and let $w$, $\alpha$ be as in Theorem~12. If $\alpha\in\ell^6$, then
\[
\int\prod_{k=1}^K\bigl(1-\cos(\theta-\theta_k)\bigr)^{m_k}\log w\,\frac{d\theta}{2\pi}>-\infty
\]
if and only if $\prod_k(S-e^{-i\theta_k})^{m_k}\alpha\in\ell^2$ and $\prod_{m_k\ge2}(S-e^{-i\theta_k})^{m_k}\alpha\in\ell^4$. An equivalent condition is that $\alpha$ has the decomposition of Lukic's modified conjecture. In general $\ell^6$ cannot be replaced by $\bigcap_{p>6}\ell^p$.}

\emph{\textup{(b)} Let $A\ge0$ be a polynomial with $A(\pm2)\ne0$ whose zeros in $[-2,2]$ are $2\cos\theta_k$, $0<\theta_k<\pi$, $1\le k\le K$, $K\ge1$, with arbitrary multiplicities $2m_k$. Let $\Omega$, $m_\omega$, $b_A$ be as in Theorem~13,
$b_{\ge2}(z)=\prod_{m_\omega\ge2}(z-e^{i\omega})^{m_\omega}$, $M=\max m_\omega$ and $s(\varphi)=e^{-i\varphi}-e^{-3i\varphi}$. Choose a Laurent polynomial $R(z)=\sum_k\rho_kz^k$ with real coefficients and
$R(e^{i(\omega+\xi)})\,s(\omega+\xi)=1+O(|\xi|^M)$ for all $\omega\in\Omega$. For a real sequence $x$ put $u_j=\sum_k\rho_kx_{j+k}$ and
\[
Q(x)_j=-u_{j-2}^2-\tfrac14(u_{j-1}+u_{j-3})^2\ \text{ for even }j,\qquad Q(x)_j=-u_{j-2}(u_{j-1}+u_{j-3})\ \text{ for odd }j .
\]
If $dj\in\ell^6$, then $\Lambda_A(J)<\infty$ if and only if $b_A(S)(dj-Q(dj))\in\ell^2$ and $b_{\ge2}(S)(dj-Q(dj))\in\ell^4$.}

For multiplicities at most $4$ the assumption $dj\in\ell^6$ is necessary for $\Lambda_A(J)<\infty$ (Theorem~13). For $\alpha\in\ell^4$ part (a) is the theorem of Golinskii and Zlato\v{s} \cite[Theorem~1.4]{GZ}. For $\alpha\in\ell^6$ it was known under additional
assumptions on differences: \cite[Theorem~1.3]{Lu13}, \cite[Theorems~4.19, 4.52, 5.9, 5.12]{Du}. The equivalence of the two conditions on $\alpha$ in (a) is contained in \cite[Theorem~2.1]{Lu13} and \cite[Theorems~2.1, 2.4]{BSZ}. That the decomposition is not sufficient for some $\alpha\notin\ell^6$ is due to
Yan \cite{Yan26}; Theorem~10(a) with $s=\frac16$ is the end point. We have not found in print part (a) without such assumptions, or part (b) for multiplicities at least $6$.
```

*Changes elsewhere on the sheet when this is recorded.* "What remains" (i): the open case is dj ∉ ℓ⁶ (zeros of multiplicity ≥ 6). "For these weights the condition is known if …": add dj ∈ ℓ⁶ with A(±2) ≠ 0. "On the circle it remains to decide …": for α ∉ ℓ⁶. The introduction of "Our progress", the credits and the openness line.
