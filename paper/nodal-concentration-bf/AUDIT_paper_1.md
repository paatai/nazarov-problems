# Paper audit 1 — paper/nodal-concentration-bf

- Paper: `paper/nodal-concentration-bf/main.tex` / `main.pdf`, "The lower tail of the number of nodal components of planar
  Gaussian fields at the optimal speed" (problem N095), committed in 66f34a7; 15 pages.
- md5 checked at the start and again at the end of the audit: `main.tex` 2386e815ca4bb25d8eefd7e793c85f60, `main.pdf`
  691c5282280bad2b0f6436494ba4b394. Both match the values in the task and in `STATUS.md`; neither file was modified.
- This audit is independent of paper audit 2 (`AUDIT_paper_2.md` not read).
- Scratch: no `code_audit1/` directory was needed. The build was done in the fresh directory `/tmp/pa1_fresh_udN1r6`.
  Third-party sources were downloaded to `/tmp/pa1_lit/` only: arXiv TeX of RV19, BMR20, BDFZ20, NS09 and McA26, plus
  bibliographic metadata.
- Status: COMPLETE.
  - 18:27 UTC: md5 values checked. Fresh build done; after masking dates and IDs it is identical to the committed PDF.
    Author line, acknowledgment and naming rule checked.
  - 18:40 UTC: line-by-line pass through §§1–7, re-deriving all constants.
  - 18:50 UTC: credits checked against the sources; own literature search; bibliography and pinpoint citations checked.
  - 18:55 UTC: report complete.

## Verdict: PASS WITH FIXES

All results are correct as stated, and I found no gap in any proof:
- Theorem 1.1, the lower tail at speed R² for q∗W with (W1)–(W3);
- Proposition 1.2, optimality of the speed for the Bargmann–Fock field;
- Proposition 1.3, the necessary one-box condition;
- Theorem 1.5, the upper tail, which is conditional on Lemma U.

I re-derived every constant, including the Morrey constant, all exponents in §5, and all of §7.2: (P1)–(P4), displays
(7.1)–(7.4) and the seven exceptional events. The quote is verbatim and correctly located. The scope statements are honest,
the build is clean, and the author line, acknowledgment and naming rule are as required.

There are four required fixes, all of wording or citation:
1. In §1.4, a quoted remark of Rivera–Vanneuville is attributed to the Bargmann–Fock field, but in the source it concerns the
   Kostlan polynomials.
2. §8(2) says the lower tail for Kostlan's ensemble is open, but Beliaev–Muirhead–Rivera prove a weaker-rate lower-tail bound.
3. Two mentions of Theorem 1.5 (the Organization paragraph and the §7.2 heading) lack the "conditional on Lemma U" label.
4. In Lemma 2.1, the cited form of Kolmogorov's theorem (NS16 App. A.9) has a different hypothesis from the moment bound
   actually verified there.

My literature search found no earlier speed-R² lower-tail result, so the novelty claim stands.

## Required fixes

**R1. §1.4 ("Known results and credit"), `main.tex` line 155.** The quote is misattributed.
- Old:
  `They note that for the Bargmann--Fock field the concentration inequality ``is not known (neither from below nor from above)''.`
- New:
  `They note that for the Kostlan polynomials, whose local limit is the Bargmann--Fock field, the analogue of the concentration inequality of \cite{NS09} ``is not known (neither from below nor from above)''.`
- Reason: in RV19 (arXiv v3, paragraph after Theorem 1.4) the sentence reads: "In some sense, this field is the local limit of
  the Kostlan polynomials … The analogue of Theorem [NS16 Thm 1] is known for these polynomials …, but the concentration
  inequality (1.1) is not known (neither from below nor from above)."
  - "These polynomials" are the Kostlan polynomials.
  - (1.1) is the Nazarov–Sodin concentration inequality for spherical harmonics.
  - For the Bargmann–Fock field itself, RV19 Theorem 1.4(1) does give a lower bound, as the paper's own preceding sentence
    says. The current wording therefore contradicts that sentence and misreports the source.

**R2. §8, item (2), `main.tex` line 546.** "Even the lower tail is open" is inaccurate.
- Old: `is not addressed here; even the lower tail is open.`
- New:
  `is not addressed here; even the lower tail at this rate is open (for Kostlan's ensemble, Beliaev, Muirhead and Rivera \cite{BMR20} prove the lower-tail bound $c_1e^{-c_2n^{m/(m+2)}}$ for super-additive topological counts, among them the number of nodal components).`
- Reason: BMR20 (arXiv v3; Corollary 2.18 in that numbering, "Lower concentration for topological counts of the Kostlan
  ensemble") proves P[N_n(B)/(n^{d/2} Vol B) ≤ c_N − ε] ≤ c_1 e^{−c_2 n^{d/(d+2)}}. The paper states right after the corollary
  that this applies to the number of components of {f_n = 0} on S^d.
  - So a lower-tail bound is known for Kostlan's ensemble. What is open is the lower tail at the natural rate e^{−cn^{m/2}}.
  - The new text cites BMR20 without a corollary number, so it does not depend on which numbering (arXiv or published) is
    used.

**R3. Theorem 1.5 is not labelled conditional in two places.** STATUS.md says the qualifier is kept wherever Theorem 1.5 is
mentioned, and the task asks for it everywhere.
- (a) §1.6 ("Organization"), `main.tex` line 165.
  - Old: `Section~\ref{sec:upper} proves Proposition~\ref{prop:necessary} and Theorem~\ref{thm:upper} and discusses Lemma~U.`
  - New:
    `Section~\ref{sec:upper} proves Proposition~\ref{prop:necessary} and Theorem~\ref{thm:upper} (conditional on Lemma~U) and discusses Lemma~U.`
- (b) §7.2 heading, `main.tex` line 472.
  - Old: `\subsection{Proof of Theorem~\ref{thm:upper}}`
  - New: `\subsection{Proof of Theorem~\ref{thm:upper} (conditional on Lemma~U)}`
- The remaining mentions (lines 146, 151, 162, 243, 535, 545) are either labelled or sit inside text that assumes Lemma U
  explicitly.

**R4. Proof of Lemma 2.1, `main.tex` line 184.** The citation does not match the step it supports.
- Old: `and Kolmogorov's theorem \cite[Appendix~A.9]{NS16} gives continuous versions of the $Z_\alpha$.`
- New: `and the Kolmogorov--Chentsov continuity theorem gives continuous versions of the $Z_\alpha$.`
- Reason: the sentence derives E|Z_α(x) − Z_α(y)|⁴ ≤ 3|x−y|⁴‖∇∂^αk‖₂⁴ in the plane. That is the hypothesis of the classical
  Kolmogorov–Chentsov criterion (exponent 4 = d + 2 with d = 2), which gives continuous, even Hölder, modifications on the
  same probability space.
  - NS16 App. A.9 is a different statement. Its hypothesis is a C^{k,k} covariance kernel with bounded derivatives, and its
    conclusion is the existence of a C^{k−1} Gaussian function with that covariance.
  - The mathematics is unaffected. A.9 with k = 1 would also apply, since the covariance of Z_α is
    ∫∂^αk(x−w)∂^αk(y−w)dw, which is C^{1,1} with bounded derivatives because ∂^βk ∈ L² for |β| ≤ 3. One would then add the
    standard step from equality of laws to a continuous version.
  - If the authors prefer to keep the NS16 citation, an equivalent fix is to append
    `(alternatively, the covariance of $Z_\alpha$ is of class $C^{1,1}$ with bounded derivatives, so that \cite[Appendix~A.9]{NS16} applies)`.

## Optional suggestions

None of these is needed for correctness.

- **O1. §1.4, line 155: hypotheses of the cited results.**
  - RV19: replace
    `Rivera and Vanneuville \cite[Theorem~1.4]{RV19} proved, for normalized non-degenerate planar fields with $|\kappa(x)|\le Ce^{-c|x|^2}$`
    by
    `Rivera and Vanneuville \cite[Theorem~1.4]{RV19} proved, for normalized non-degenerate planar fields with $\kappa\in C^8$ that satisfy the spectral conditions of \cite{NS16} and $|\kappa(x)|\le Ce^{-c|x|^2}$`.
    RV19 Theorem 1.4 assumes their Conditions 1.10 and 1.11 (arXiv v3): κ ∈ C⁸ with ∂^βκ → 0 for |β| ≤ 2, and the NS16
    spectral conditions.
    The Bargmann–Fock field satisfies all of them, so the comparison is unaffected.
  - BMR20: replace `proved, for super-additive topological counts in $\R^d$, the bound` by
    `proved, for super-additive topological counts in $\R^d$ that satisfy a law of large numbers, the bound`.
  - McAuley: replace `McAuley \cite{McA26} proved two-sided bounds` by
    `McAuley \cite{McA26} proved, for covariances decaying faster than every power, two-sided bounds`. His Corollary
    "Superpolynomial concentration" assumes the polynomial decay assumption for every β > d.
- **O2. Lemma 2.6(a), line 279: make the coarea sketch explicit.** Replace
  `since the perimeter of a convex set does not exceed that of a convex set containing it.` by
  `since $d$ is concave on $K$, so that $\{d=u\}$ is contained in the boundary of the convex set $\{d\ge u\}$, and the perimeter of a convex set does not exceed that of a convex set containing it.`
- **O3. Lemma 2.6(a), line 279: Steiner locator.** Consider `\cite[\S4.2]{Sch14}` instead of `\cite[\S4.1]{Sch14}`. In the
  2nd edition, §4.1 is "Local parallel sets" (p. 208) and §4.2 is "Steiner formula and support measures" (p. 211). In the 1st
  edition the formula is displayed at the start of §4.1 and proved in §4.2. This is a locator nuance, not an error.
- **O4. Paragraph after Corollary 3.2, line 326.** Corollary 3.2(d) as stated needs non-degeneracy almost surely. For F_r the
  paper uses non-degeneracy on the indicator event instead, which is correct but is the proof of (d) rather than its
  statement. Replace `the events that involve them are measurable by Corollary~\ref{cor:count}(d), because` by
  `the events that involve them are measurable by the proof of Corollary~\ref{cor:count}(d), with $\Omega'$ replaced by the event below, because`.
- **O5. §7.3, last sentence, line 540.** Replace
  `For fields that are only finitely smooth, Lemma~U may fail, and with it the upper tail at speed $R^2$.` by
  `For fields that are only finitely smooth, Lemma~U may fail; for finite-range fields whose one-box count has no exponential moment, Proposition~\ref{prop:necessary} shows that the upper tail at speed $R^2$ fails as well.`
  The current wording suggests that failure of Lemma U implies failure of the upper tail, which is shown only in the
  finite-range, one-box case.
- **O6. Quote, line 70.** After `… and Theorem~1 is the law of large numbers quoted above.`, consider adding
  `References in the quotation are given in our numbering; for Rozenshein the source cites his Master's thesis of the same title (Tel Aviv University, 2015), whose results are published in \cite{Roz17}.`
  NS16 v1's reference [YR] is the 2015 thesis, which the arXiv v1 of July 2015 could not have cited as the 2017 article.
- **O7. Bibliography, RV19 and BMR20.** I checked the cited numbers (RV19 Theorem 1.4, BMR20 Corollary 1.6) against arXiv v3
  of each. As is already done for NS09 and NS16, consider adding "Theorems and corollaries are cited with the numbering of the
  arXiv version", or confirm the numbering against the published versions.

## 1. Statements and proofs

Every statement and proof in §§1–7 was read line by line. Constants were re-derived; the main checks follow.

**Setting (§1.2).** The Bargmann–Fock covariance (2/π)∫e^{−|x−z|²−|y−z|²}dz = e^{−|x−y|²/2} is correct, since
∫e^{−2|w|²}dw = π/2. The spectral measure is |q̂|²dλ.

**Lemma 2.1.** The L² bound via Minkowski is correct, and the Gaussian fourth moment gives the factor 3. The rest of the proof
is correct:
- differentiability through L²-valued Riemann sums;
- the simultaneous statement for rational x, t, extended by continuity;
- locality: F(x) is F(B̄(x,a))-measurable, and a continuous function is determined on a countable dense set.

The only issue is the citation (R4). The truncation display (2.1) and the claims that follow are correct: Leibniz with
|∂^γχ_r| ≤ ‖∂^γχ‖_∞ for r ≥ 1, F = F_r + G_r everywhere, and independence at distance > 4r from supp q_r ⊂ B̄(0,2r).

**Lemma 2.2.**
- (ρ1) identity: ∫|λ|⁴|q̂|² = (2π)^{−4}Σ_{i,j}‖∂_i∂_jq‖₂². Correct for the convention q̂(λ) = ∫q e^{−2πix·λ}.
- (ρ4) via NS16 App. C.1. The support of a measure failing (ρ4) lies in {Aλ·λ = b} with (A,b) ≠ 0. That set is the zero set
  of a nonzero quadratic polynomial (Lebesgue-null) or empty, while spt ρ has positive measure. The argument is correct; the
  "b ∈ ℝ^m" in NS16 is a typo for a scalar.
- Σ is positive definite: a·∇q ≡ 0 together with (W2) forces q ≡ 0.
- NS16 Lemma 6 (Bulinskaya, §5.3 of arXiv v1) applies: the covariance has bounded continuous derivatives up to order 4 because
  ∂^αK = ∂^βq ∗ ∂^γq̃ with |β|, |γ| ≤ 2.
- P{Crit_μ ≠ ∅} → 0 follows by monotone intersection.

**Lemma 2.3 (Morrey; flagged item 5).**
- GT01 Lemma 7.16 with S = Ω = U, n = 2 and d = √2 gives the constant d^n/(n|S|) = 1, as used.
- ∫_{|z|≤√2}|z|^{−4/3}dz = 2π·(3/2)·2^{1/3} = 3·2^{1/3}π ≈ 11.8745, as stated.
- |φ_U| ≤ ‖φ‖_{L⁴(U)} because vol U = 1.
- (a+b)⁴ ≤ 8(a⁴+b⁴) and |∇φ|⁴ ≤ 2(|∂₁φ|⁴+|∂₂φ|⁴).
- Hence C_M = 8 max{1, 2(3·2^{1/3}π)³} ≈ 2.68·10⁴. Correct.

**Lemma 2.4.** Covering by ⌈s⌉² ≤ (s+1)² unit squares inside Q, the pathwise Morrey bound, Fubini, and
E|∂^αG_r(x)|⁴ = 3‖∂^αk_r‖₂⁴ (orders ≤ 2) give both displays. Markov gives the constants μ^{−4} and 4μ^{−4} (threshold μ/√2
per component). Correct.

**Borell–TIS, Hoeffding's lemma and Lemma 2.5.**
- The BTIS statement matches AT07 Theorem 2.1.1.
- In Lemma 2.5, Markov, Hölder with P exponents, independence within each class, and Hoeffding with λ = −θP give
  exp(−θt|J| + θ²PM²|J|/8).
- θ = 4t/(PM²) gives exp(−2t²|J|/(PM²)). Correct; the upper bound is symmetric.

**Lemma 2.6 (flagged item 4).**
- (a) The Steiner identity in the plane is vol(K̄ + B̄(0,t)) = vol K + t per K + πt², since V₁ = per/2. The coarea sketch is
  correct, details below.
- (b) is correct: B̄(x,√2s) ⊂ K when d(x) > √2s; the squares meeting K̄ lie in K̄ + B̄(0,√2s), giving the term 2πs².

The details of the coarea sketch in (a):
- d = dist(·, ℝ²∖K) is 1-Lipschitz with |∇d| = 1 a.e. in K.
- Coarea gives vol{d ≤ t} = ∫₀ᵗ H¹({d = u})du.
- Since d is concave on K, {d = u} ⊂ ∂{d ≥ u}, the boundary of a convex subset of K̄. Its H¹-measure is at most per K by
  monotonicity of perimeter. O2 makes this step explicit.

**Lemma 3.1 (stability).** All three steps are correct.
- Step 1: X = ∇u/|∇u|² gives u(φ_p(s)) = s and length < |s|/λ. The escape argument gives s_± beyond ±μ. Ψ is injective with
  invertible differential.
- Step 2: A is relatively closed in {|u| < μ}, so A = A_Γ, and distinct Γ give disjoint A_Γ.
- Step 3: s + g(Ψ(p,s)) changes sign on (−μ, −μ′) and (μ′, μ), so the components meeting A_Γ lie in the compact set
  Ψ(Γ × [−μ′, μ′]).

The citations (NS09 Claim 4.2 in the arXiv numbering, NS16 Lemmas 2–3, Iva26 Lemma 3.1) are correct; see §5.

**Corollary 3.2.**
- (a) Correct: the clopen-set argument in the compact set Z(u) ∩ Ū.
- (b) Correct.
- (c) Correct, with τ = κℓ, ℓ = min(1, ℓ₀/2) and λ = κ. Then W_Γ ⊂ U; Lemma 3.1(a) holds because max(|u|,|∇u|) ≥ 2κ > κℓ;
  and (b) holds when sup|v−u| < τ.
- (d) Correct: on Ω′, L_k coincides with its interior, an open subset of the separable space C(Ū).

**Lemma 4.1.**
- Φ is a countable Gaussian supremum.
- The Schur test bounds the variance by the maximal row sum, ≤ σ_H².
- EΦ ≤ √|J|·m_H ≤ ½μ√(δ|J|).
- On the event, Φ − EΦ ≥ ½μ√(δ|J|), and BTIS gives exp(−μ²δ|J|/(8σ_H²)).
- No independence is used.

**Lemma 4.2.**
- c_β = 2π/((β−1)(β−2)) (Beta integral).
- The split at |w| = |y|/2 gives |K_{G_r}(y)| ≤ 2^{β+1}c_βA²(1+|y|)^{−β}.
- For |j−k|_∞ = t ≥ 6, |y| ≥ st − s − 4 ≥ t − 5 ≥ t/6.
- There are 121 indices with |j−k|_∞ ≤ 5 and 8t at distance t.
- For ∂_iG_r, |∂_ik_r| ≤ |∂_iq| + ‖∇χ‖_∞|q|.
- For the Bargmann–Fock field, β = 3 works for q and ∂_iq.

All correct.

**Proposition 5.1.**
- The choices s → M → μ → r₀ are legitimate, and P(B^c) ≤ ηs²/M.
- (i) |F| > 2μ ⇒ |F_r| > μ, and |∇F| > 2μ ⇒ |∇F_r| > μ.
- (ii) Lemma 3.1 with thresholds 2μ, 2μ and ℓ = 1 gives W_Γ ⊂ Λ°(0,s−2) = Q⁻.
- EX ≥ E min(N₀,M) − M·P(B^c) ≥ (ν−3η)s².

**Theorem 1.1 (the chain).**
- Parameters: η = ε/8 ≤ ν/8 and δ = ηs²/M ∈ (0,1]. r is chosen with m_r(s) ≤ μ√δ/2, which is allowed because Proposition 5.1
  holds for every r ≥ r₀.
- Independence: p = ⌈4r/s⌉ + 2 gives dist(Q_j,Q_k) ≥ (p−1)s ≥ 4r + s > 4r.
- Deterministic step (5.3): W_Γ ⊂ int Q_j, the tiles have disjoint interiors, and N ≥ ΣX_j − MD.
- Hoeffding exponent: 2η²s⁴|J|/(p²M²). BTIS exponent: μ²δ|J|/(8σ_W²).
- Conclusion: |J|s²(ν−5η) ≥ (ν−5η)vol S(R) − ν√2sR per S, which is ≥ (ν−ε)vol S(R) for R ≥ R₂ = √2νs per S/(3η vol S).
  For R ≥ R₁ = 2√2 s per S/vol S, |J| ≥ vol S(R)/(2s²).
- These give exactly c = min(η²s²/(p²M²), μ²η/(16Mσ_W²)). c depends only on (ε, q); R₀ depends also on S.
- Measurability comes from Corollary 3.2 and the indicator (see O4). Theorem 1.1 uses nothing from §§6–7.

**Proposition 1.2 (§6).**
- Step 1: E F(x)W(e) = (q∗e)(x), and F⊥ is independent of ξ. Then F + tg = (ξ + t‖h‖₂)(q∗e) + F⊥, so the laws are mutually
  absolutely continuous and p₀ > 0. Also p₀ ≤ P{F(0) > 0} = ½.
- Step 2: Pitt plus association (EPW67) on dyadic grids, then L → ∞ and η ↓ 0.
- Step 3: n ≤ vol(S̄(R) + B̄(0,√2)) = vol S(R) + √2R per S + 2π by Steiner with t = √2. Since p₀ < 1, the bound with the
  non-integer exponent follows.
- The constant C = log(1/p₀)(vol S + √2 per S + 2π) for R ≥ 1 is correct, and so is the liminf/limsup display in §1.3.

**Remark 6.1 (flagged item 6).** Correct.
- K = q∗q̃.
- With h = Σ_l q̃(·−y_l) one has q∗h = Σ_l K(·−y_l). Since K ≥ 0 and K(0) = ‖q‖₂² > 0, K > 0 on some ball B(0,ρ), and a grid
  of mesh < ρ makes the sum positive on Q₀.
- Step 1 never uses symmetry of q (E F(x)W(e) = (q∗e)(x) in general). Step 2 needs only K ≥ 0, Step 3 nothing more, and ν > 0
  comes from Lemma 2.2(a).

**Proposition 1.3 (§7.1; flagged item 2).** Correct, and independent of Theorem 1.1.
- D = 2a + 2, so dist(Λ(Dz,1), Λ(Dz′,1)) ≥ D − 1 > 2a. The enlarged sets are disjoint, the X_z are independent, and each is a
  function of F on the closed box by Corollary 3.2(a).
- |I_R| ≥ vol S(R)/(2D²) for large R by Lemma 2.6(b).
- k₀ = 4(ν+ε)D² gives m_R ≤ vol S(R)/(4D²) + 1 ≤ |I_R|.
- p_k^{m_R} ≤ C₁e^{−c₁R²} gives c′ = c₁/((ν+ε)vol S) and C′ = e^{c′k₀}.
- The statement for the open unit square matches the proof.

**Theorem 1.5 (§7.2; flagged item 1), checked in full.** The proof is correct as a conditional proof.

*Measurability of T_i:* via unions over disjoint rational segments.

*(7.1):* components either lie in one int U_i or contain a boundary zero, injectively.

*(7.2):* both bounds on |J⁺| hold, the upper one from Lemma 2.6(b) with per S(R) = R per S.

*(7.3):* the edges of the boundary boxes cover ∪∂Q_j. The Q_j have integer corners because s is even.

*Grid term:* Markov and Lemma U on the finite set I_grid (|I_grid| ≤ 4s|J⁺|) give exp(−θ₀ηs²|J⁺| + 4s|J⁺| log C_U). (P1)
(s ≥ 8 log C_U/(θ₀η)) gives exponent θ₀ηs²|J⁺|/2.

*Tile term:*
- The two applications of Lemma 3.1 (thresholds 2μ and μ, ℓ = 1, Q_j ⊂ Q_j^{+1} ⊂ Q_j^{+2}) give
  N(F; int Q_j) ≤ Ỹ_j ≤ N(F; int Q_j^{+2}) ≤ S_j on the respective events.
- (7.4) holds in each of the three cases.
- (a): E X̃_j ≤ (ν+η)s² + M·P{sup|G_r| ≥ μ} ≤ (ν+2η)s² by (P1) and (P4). With p = ⌈(4r+4)/s⌉ + 2,
  dist(Q_j^{+2}, Q_k^{+2}) ≥ (p−1)s − 4 ≥ 4r + s. The Hoeffding exponent is 2η²s⁴|J⁺|/(p²M²); the common mean holds by
  stationarity.
- (b): a unit box lies in at most four Q_j^{+2}, since s + 4 < 2s.
  - The expansion gives Σ_B e^{−θ₁M|B|} E e^{4θ₁Σ_{I_B}T_i}.
  - 4θ₁ = θ₀/2 ≤ θ₀ and T_i ≥ 0 allow Lemma U with |I_B| ≤ (s+4)²|B| and C_U ≥ 1.
  - The bound (1 + e^{−θ₁M}C_U^{(s+4)²})^{|J⁺|} ≤ e^{θ₁ηs²|J⁺|/2} follows from (P2) and 1 + x ≤ eˣ.
  - Markov gives exponent θ₁ηs²|J⁺|/2.
- (c): Crit_{2μ}(F) ⊂ Crit_{3μ}(F_r) where |G_r|, |∇G_r| < μ, and Crit_{3μ}(F_r) ⊂ Crit_{6μ}(F) where they are < 3μ.
  - Hence E b_j ≤ ηs²/(2M) by (P3) and (P4), and Hoeffding on [0,1] with t = ηs²/(2M) gives exponent η²s⁴|J⁺|/(2p²M²).
  - For D⁺, Lemma 4.1 is admissible with thresholds μ, μ/√2, μ/√2, since (P4) gives m_H ≤ μ√δ/(2√2). The squares Q_j^{+2}
    have side s + 4.
  - The exponents are μ²δ|J⁺|/(8σ²) and μ²δ|J⁺|/(16σ²), and 3δ = ηs²/M.

*Conclusion:*
- Outside the events, N ≤ (ν+3η)s²|J⁺| + ηs²|J⁺| + M(ηs²/M + ηs²/M)|J⁺| + ηs²|J⁺| = (ν+7η)s²|J⁺|. With 7η = 7ε/16 < ε, (7.2)
  gives ≤ (ν+ε)vol S(R) for large R.
- The seven exceptional events are: the grid term, ΣX̃_j, the truncation tails, Σb_j, and three for D⁺. This gives
  7e^{−c₁|J⁺|} ≤ 7e^{−c₁vol S(R)/s²}, matching the constant 7 in the statement.
- Lemma U enters only through finite index sets and only as an assumption. Theorem 1.5 is correctly stated as conditional
  (theorem title, "assume that Lemma U holds", Scope, abstract). R3 fixes the two unlabelled mentions.

**§7.3 (flagged item 7).** Not used anywhere. No proof refers to §7.3 or to its two proposed ingredients, and the paragraph
says "nothing in this paper depends on them". The last sentence is hedged; see O5.

**Remark 5.2(c).** The heuristic comparison is consistent. With an additive error (R/r)⁴e^{−r²/2} and (R/r)² independent
tiles, the best rate is e^{−cR}, at r² ≍ R.

## 2. Completeness and upstream fixes

Every statement has a complete proof, or a precise citation for standard facts. Lemma U is consistently presented as an open
problem (Problem 1.4).

The upstream fixes (`targets/nodal-concentration-bf/audit_hostile.md`, `AUDIT.md`) are all applied:

| Upstream item | Where it is applied | Check |
|---|---|---|
| Lemma 1 (gradient bound) fix | Lemmas 2.3–2.4 (Morrey W^{1,4} plus fourth moments); used in Prop. 5.1 step (4) and in (P4) | applied, correct |
| Measurability (item M) | Cor. 3.2(c)–(d), the paragraph after it, and the measurability of T_i in §7.2 | applied, correct (O4 is a wording refinement) |
| Prop. 6 locality set | §7.1: open boxes Λ°(Dz,1); closed boxes for measurability; D = 2a+2 | applied, correct |
| Wording: kernel vs covariance decay | §1.4 "this class overlaps those of [RV19, BMR20]" | applied |
| Wording: optimality only for Bargmann–Fock | abstract, Prop. 1.2 title, §1.3 | applied |
| Wording: ν > 0 automatic | §1.2, Lemma 2.2(a) | applied |
| Wording: "conditional on Lemma U" | abstract, §1.3, §1.5, §8 | applied, except the Organization paragraph and the §7.2 heading (R3) |
| BDFZ attribution | abstract, §1.4, with the three steps named | applied; matches BDFZ, see §4 |

## 3. The quote, its location and scope

The NS16 Theorem 1 conclusion quoted in §1.1 matches the source.

**Location.** The block quote (lines 61–69) is verbatim, word for word, against `data/src/P100/main.tex` lines 864–881 and
`data/pdf/P100.txt` lines 664–681. It is NS16 arXiv v1 §1.6.3, inside §1.6 "Pertinent works". It spans pp. 14–15: the page
break falls inside "the question / about the exponential concentration".
- Citation keys are rendered in the paper's numbering: [NS] → NS09, [YR] → Roz17, [Tsirelson] → Tsi10.
- "Theorem 1" is the source's `\ref{thm:Euclid-version}`, which renders as "Theorem 1" in the arXiv PDF.
- [YR] in NS16 is Rozenshein's 2015 Master's thesis of the same title as Roz17; see O6.

**Reading of the question.** Question (a)/(b) is a faithful reading. The split into (L) and (U) is natural. The speed R^m
claim is backed by Proposition 1.2, for the Bargmann–Fock field only, and the paper says so.

**Scope statements.** The abstract, §1.5 and §8 consistently say three things:
- only (L) is proved;
- (U) is open for every planar non-eigenfunction field, and Theorem 1.5 is conditional;
- part (b) is not addressed, and m ≥ 3, other levels, long-range fields and explicit c(ε) are not treated.

There is no overclaim. The only inaccuracy about the state of the art (§8(2)) is R2.

## 4. Credits and novelty

**BDFZ20.**
- Theorem 1.1 is two-sided under compact spectral support, or finite exponential moments plus integrable modified
  covariance.
- Proposition 1.3 is the lower tail under weaker conditions: absolutely continuous paths, a bounded continuous spectral
  density, and ∫λ²p < ∞. "Lower tail under weaker conditions" is accurate.
- The three named steps match their proof of Theorem 1.4, which gives Proposition 1.3:
  - an (m−1)-dependent moving average from Fejér-truncated Fourier coefficients of √p_Y;
  - Hoeffding for the i.i.d. variables I_{jm} in each residue class;
  - an exponential bound on #{k : |Z_k| ≥ δ}.

**NZ24, NS09, Roz17, LP26.** The descriptions match the abstracts. LP26 covers the random wave on growing Euclidean balls in
ℝ², and RSH/ARW on geodesic balls slightly above the wavelength scale. Iva26's title matches the companion paper in this
repository.

**RV19 Theorem 1.4.** Items 1 and 2 are paraphrased correctly: exponent e^{−c₀s} under Gaussian decay, and s^{4−α+δ} for
α > 4. Two problems:
- The hypotheses are abridged (O1).
- The "not known (neither from below nor from above)" quote is misattributed (R1).

**BMR20 Corollary 1.6.** Correct (arXiv v3). It gives c₄s^{2d−α+δ}, and c₄exp(−γs^{dα/(d+α)}) for every γ, so e^{−γs} when
d = α = 2. The Kostlan corollary is not mentioned in §8 (R2).

**McA26.** The title is correct. The paper proves centred moment bounds and the corollary "Superpolynomial concentration",
P(|Φ̄(Λ_R)| > εR^d) = O(R^{−N}), which is two-sided and holds under rapid covariance decay (O1). His introduction says that
"for general Gaussian fields, somewhat weaker lower concentration bounds were proven [RV19, BMR20]". "Restates … as the state
of the art" is a fair paraphrase.

**MV20, Pitt and the Cramér-type obstruction.** These credits are appropriate. "We claim no novelty" for Propositions 1.2 and
1.3 is appropriate.

**Own literature search.**
- OpenAlex citing works: RV19 (34 retrieved), BMR20 (23), BDFZ20 (14) and LP26 (4). I scanned all titles and keyword-filtered
  for concentration, tail and large deviation.
- arXiv API searches: "nodal" and "exponential concentration"; "Bargmann-Fock" and "concentration"; "component count" and
  "concentration"; "nodal components" and "concentration"; "excursion set" and "exponential concentration"; "number of nodal"
  and "large deviation"; "nodal domains" and "lower tail".
- Two general web searches.

No earlier exponential lower tail at speed R² for the nodal component count of the Bargmann–Fock field, or of a general
planar field, was found. The related recent works give no such bound:
- Beliaev–McAuley–Muirhead, a CLT for the component count with variance of order R²;
- the same authors' fluctuation lower bounds for planar excursion-set counts;
- their covariance formula for component counts;
- McA26. **"As far
as we can tell, Theorem 1.1 is new" is justified.**

## 5. Bibliography

All 20 entries were checked: authors, title, journal, volume, issue, pages, year and arXiv number.

| Entry | Check |
|---|---|
| AT07 | DOI 10.1007/978-0-387-48116-6 (Springer Monographs in Math., 2007) ✓ |
| BDFZ20 | Crossref 10.1093/imrn/rny277: IMRN 2020, no. 23, 9769–9796 ✓; arXiv 1709.06760 ✓ |
| BMR20 | 10.1214/20-AOP1438: Ann. Probab. 48(6), 2845–2893 ✓; arXiv 1811.08169 ✓ |
| Bor75 | doi.org 10.1007/BF01425510: Invent. Math. 30, 207–216 (1975) ✓ |
| EPW67 | doi.org 10.1214/aoms/1177698701: Ann. Math. Statist. 38(5), 1466–1474 ✓ |
| GT01 | standard reprint data (Classics in Mathematics, 2001) ✓ |
| Hoe63 | Crossref 10.1080/01621459.1963.10500830: JASA 58(301), 13–30 ✓ |
| Iva26 | companion preprint; title matches `paper/nodal-concentration/main.tex` ✓ |
| LP26 | doi.org 10.1214/25-aihp1574: "Concentration for the nodal component count of Gaussian Laplace eigenfunctions", AIHP 62(3), 1926–1968 (2026) ✓; arXiv 2012.10302 ✓ |
| McA26 | arXiv 2601.04002, title ✓ |
| MV20 | 10.1214/19-aihp1006: AIHP 56(2), 1358–1390 ✓; arXiv 1806.11545 ✓ |
| NS09 | doi.org 10.1353/ajm.0.0070: Amer. J. Math. 131(5), 1337–1357 ✓; arXiv 0706.2409 ✓ |
| NS16 | 10.15407/mag12.03.205: J. Math. Phys. Anal. Geom. 12(3), 205–278 ✓; arXiv 1507.02017 ✓ |
| NZ24 | 10.1214/23-aihp1366: AIHP 60(2), 1077–1089 ✓; arXiv 1912.12051 ✓ |
| Pit82 | Crossref 10.1214/aop/1176993872: Ann. Probab. 10(2), 496–499 ✓ |
| Roz17 | zbMATH 1405.58014 (DOI 10.1093/imrn/rnw226): IMRN 2017, no. 22, 6990–7027 ✓; arXiv 1604.00638 ✓ |
| RV19 | 10.1214/18-aihp931: AIHP 55(3), 1679–1711 ✓; arXiv 1711.05009 ✓ |
| Sch14 | 2nd expanded ed., CUP 2014 (front matter) ✓ |
| TIS76 | doi.org 10.1007/BFb0077482: LNM 550, 20–41 ✓ |
| Tsi10 | as cited by NS16 ✓ |

Pinpoint citations:
- NS16 Theorem 1 is `thm:Euclid-version` ✓.
- NS16 Lemmas 2 and 3 are its versions of NS09 Claim 4.2 and Corollary 4.3 ✓.
- NS16 Lemma 6 is Bulinskaya, §5.3 ✓.
- NS16 App. A.9 is "Kolmogorov's theorem" for C^{k,k} kernels ✓ as a locator, but it does not match its use (R4).
- NS16 App. C.1 is the quadratic hypersurface criterion ✓.
- NS09 Claim 4.2 (arXiv numbering) is the annulus claim ✓.
- Iva26 Lemma 3.1 is the local stability lemma ✓.
- GT01 Lemma 7.16 is the potential estimate ✓.
- AT07 Theorem 2.1.1 is Borell–TIS ✓.
- Sch14 §4.1: see O3.
- RV19 Theorem 1.4 ✓ and BMR20 Corollary 1.6 ✓, both in arXiv v3 numbering (O7).

## 6. Author line, acknowledgment, writing rule

- `main.tex` line 43: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` ✓. Line 7: `pdfauthor={Curated by Paata Ivanisvili}` ✓.
- In the PDF, "Curated by Paata Ivanisvili" appears under the title and in the even-page running heads, in mixed case ✓.
- The only mention of software agents is the acknowledgment, `main.tex` line 552 and the last line before the bibliography:
  "This work was done with Grok Bot and Cursor agents." ✓
- A case-insensitive scan of `main.tex`, the PDF text and `STATUS.md` for names of technology companies, labs, products and
  e-mail addresses finds no other occurrence ✓.
- No findings.

## 7. Compilation, PDF and metadata

- Fresh build in `/tmp/pa1_fresh_udN1r6`: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023), pdflatex run four times.
- The final log is clean: no errors, warnings, overfull or underfull boxes, or undefined references; `rerunfilecheck` reports
  no change.
- The rebuilt `main.pdf` is byte-identical to the committed one after masking /CreationDate, /ModDate and /ID (both 429914
  bytes).
- pdfinfo:
  - Title: "The lower tail of the number of nodal components of planar Gaussian fields at the optimal speed";
  - Author: "Curated by Paata Ivanisvili";
  - Creator, Producer, Subject and Keywords: empty;
  - 15 pages, letter size, PDF 1.5.
- All fonts are embedded Type 1 subsets.
- No findings.

## Re-review of revision 1

### Verdict: PASS

No required fix remains.
- The required fixes of both audits are applied correctly.
- The applied optional suggestions are accurate.
- Nothing else in `main.tex` changed.
- The build is clean and reproduces the committed PDF.
- The md5 values in `STATUS.md` are correct.

- Revision checked: commit 0a3e59a, `main.tex` md5 9ede8b96cc6fcb7e975ad9abe65bcd42, `main.pdf` md5
  d4c7d2e15d676fcd7b5b940cf0d77aaa, 15 pages. The working-tree files equal the 0a3e59a blobs.
- Baseline: the audited draft in commit 66f34a7 (`main.tex` 2386e815ca4bb25d8eefd7e793c85f60).
- `REVISIONS.md` was read; `AUDIT_paper_2.md` was not. No paper file was modified. Scratch files and the build are in /tmp.
- Status: COMPLETE (19:10 UTC).

### R.1 Only the passages listed in `REVISIONS.md` changed

- `git diff 66f34a7 -- main.tex`: 13 lines replaced, none added or removed (618 lines in both versions).
  - The changed lines are 48, 70, 155, 162, 165, 184, 279, 326, 472, 540, 546, 563 and 605, as listed.
- Word diff (`--word-diff=porcelain --word-diff-regex='[^[:space:]]+'`): 13 removed and 23 inserted word runs, each inside
  one of items 1–15.
- Stronger check:
  - each "Old" text of items 1–15 occurs exactly once in the 66f34a7 `main.tex`;
  - applying the 15 replacements to that file gives a file byte-identical to the revision.
  - Hence nothing outside the listed passages changed.

### R.2 My required fixes R1–R4

| Fix | Line | Result |
|---|---|---|
| R1: quote attributed to the Kostlan polynomials | 155 | my text, verbatim |
| R2: §8(2), lower tail open only at the natural rate | 546 | my text, verbatim, used instead of audit 2's fix 4 |
| R3(a): "(conditional on Lemma~U)" in the Organization paragraph | 165 | my text, verbatim |
| R3(b): §7.2 heading | 472 | my text, verbatim |
| R4: Kolmogorov–Chentsov theorem in Lemma 2.1 | 184 | primary text, verbatim; alternative text not used |

- Each new text occurs exactly once in the revision, and each old text is gone.
- In the PDF, the §7.2 heading and its bookmark read "7.2. Proof of Theorem 1.5 (conditional on Lemma U)".
- Every mention of Theorem 1.5 is now labelled conditional or sits in text that assumes Lemma U (lines 162, 165, 243, 472,
  535, 545).
- R2 makes the same correction as audit 2's fix 4: BMR20 is credited, and the lower tail is said to be open only at the
  natural rate e^{−cn^{m/2}}. It needs no corollary number, so using it instead is fine.

### R.3 The other audit's required fixes

- **Abstract, line 48: correct.**
  - Problem 1.4 (Lemma U) is stated for the Bargmann–Fock field.
  - It bounds joint exponential moments of T_i = N(F; int U_i) + #(Z(F) ∩ ∂U_i) (line 134). These are the components in the
    open unit boxes together with the zeros on their edges.
  - Theorem 1.5 is likewise stated for the Bargmann–Fock field.
  - The new sentence says exactly this.
- **§1.5, line 162: correct.**
  - Theorem 1.1 gives speed R² for all q∗W with (W1)–(W3), and Proposition 1.2 proves optimality for the Bargmann–Fock
    field only. The new sentence claims exactly these two facts.
  - It agrees with the abstract, with §1.3 ("cannot be improved in general", line 80) and with the title of
    Proposition 1.2.
- Audit 2's fix 2 is identical to my R1 and is applied once.

### R.4 Optional suggestions applied (items 8–15)

None of them introduces an error, and none changes a statement, proof or constant. Items 12 and 13 touch proofs, but only a
locator and a cross-reference; no step or constant changes.

- **Item 8 (my O1, RV19): accurate.**
  - RV19 Theorem 1.4 assumes their Condition 1.10 (κ ∈ C⁸, ∂^βκ → 0 for |β| ≤ 2) and Condition 1.11 (the NS16 spectral
    conditions).
  - The new text omits the derivative decay, but the stated hypotheses imply it:
    - since κ is integrable, the spectral measure has a density p;
    - condition (i) of 1.11 gives ∫|λ|⁴p(λ)dλ < ∞;
    - hence each ∂^βκ with |β| ≤ 2 is the Fourier transform of an integrable function, and tends to 0 by Riemann–Lebesgue.
  - This answers item 3 of the confirmation list in `STATUS.md`: the omission is harmless.
- **Item 9 (my O1, BMR20): accurate.** Their Corollary 1.6 assumes a law of large numbers with c_N > 0.
- **Item 10 (my O1, McAuley): accurate as a summary.** His superpolynomial corollary assumes CovDecay-Pol(β) for every
  β > d. That assumption requires the covariance and its first derivatives to be O(|x|^{−β}).
- **Item 11 (my O6): accurate.** Reference [YR] in NS16 arXiv v1 is Rozenshein's Tel Aviv Master's thesis of May 2015, which
  has the same title as Roz17.
- **Item 12 (my O3, also audit 2's optional 3): accurate.** In the 2nd edition of Sch14, §4.2 is "Steiner formula and support
  measures".
- **Item 13 (my O4): accurate.**
  - "The event below" is the event named later in the same sentence, on which |F_r| + |∇F_r| > 0 on the closed square.
  - The measurability argument is unchanged; only its reference is made precise.
- **Item 14 (audit 2's optional 4): accurate.** It removes the implication I flagged in O5 and only says that the question is
  open. This is consistent with Proposition 1.3 and makes no new claim.
- **Item 15 (my O7, applied in adapted wording): accurate.**
  - The paper cites only Theorem 1.4 from RV19 and only Corollary 1.6 from BMR20; my R2 text cites BMR20 without a number.
  - Both numbers are the arXiv numbers I checked.
  - So the adapted wording is correct: "Theorems are cited …" for RV19 and "Corollaries are cited …" for BMR20.
- Declining my O2, my O5 and R4's alternative text is fine; none of them was needed for correctness.
- The title still reads "at the optimal speed". This is acceptable:
  - §1.3 says that the speed R² cannot be improved in general;
  - the abstract, Proposition 1.2 and §1.5 state that optimality is proved for the Bargmann–Fock field.

### R.5 Build, PDF and metadata

- Build: a fresh `mktemp` directory under /tmp, with `main.tex` taken from 0a3e59a. pdflatex (TeX Live 2023) was run four
  times, each with exit code 0.
- The final log has no errors, warnings, overfull or underfull boxes, or undefined references. `rerunfilecheck` reports
  `main.out` unchanged.
- The PDF has 15 pages, the same as before.
- pdfinfo:
  - Title as before;
  - Author "Curated by Paata Ivanisvili";
  - Creator, Producer, Subject and Keywords empty.
- The built PDF has 431606 bytes, like the committed one. After masking /CreationDate, /ModDate and /ID, it is
  byte-identical to the committed `main.pdf`.

### R.6 `STATUS.md` and the naming rule

- `STATUS.md` line 27 gives `main.tex` 9ede8b96cc6fcb7e975ad9abe65bcd42, `main.pdf` d4c7d2e15d676fcd7b5b940cf0d77aaa and
  15 pages. Both values match `md5sum` of the files.
- Lines 28–29 give the audited draft's values, which match my first audit.
- The author line and `pdfauthor` are unchanged.
- The acknowledgment, line 552, is unchanged and is still the only mention of software agents in `main.tex` and in the PDF
  text.
- `STATUS.md` and `REVISIONS.md` contain no company or product names.

### R.7 Note on the log files (not a fix to the paper)

- `REVISIONS.md` item 8 (lines 62–64) and `STATUS.md` line 125 swap RV19's condition numbers.
  - In arXiv v3, conditions share the theorem counter: Theorem 1.4, Remarks 1.5–1.6, Conditions 1.7–1.11.
  - So Condition 1.10 is "κ ∈ C⁸ and ∂^βκ → 0", and Condition 1.11 is the NS16 spectral conditions.
- `main.tex` cites no condition number and is unaffected.
- If the log files are edited again, make these replacements:
  - in `REVISIONS.md`, replace `(their Condition 1.10)` by `(their Condition 1.11)`;
  - in `REVISIONS.md`, replace `Condition 1.11 (κ ∈ C⁸` by `Condition 1.10 (κ ∈ C⁸`;
  - in `REVISIONS.md`, replace `derivative-decay part of Condition 1.11` by `derivative-decay part of Condition 1.10`;
  - in `STATUS.md`, replace `derivative-decay part of RV19's Condition 1.11` by
    `derivative-decay part of RV19's Condition 1.10`.
