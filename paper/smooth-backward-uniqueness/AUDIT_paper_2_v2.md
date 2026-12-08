# Paper audit 2, version 2 — paper/smooth-backward-uniqueness

- Paper: "Analyticity in time and backward uniqueness for a degenerate evolution equation" (problem N181), **version 2**, commit c4d1b191, 26 pp.
- md5 checked at the start and again at the end: `main.tex` c6982b9c697db2234a233a57862efd14, `main.pdf` c382699ebc7bb7ba7da59c8a4b88d631 (both match).
- Independent of paper audit 1 v2 (not read; its scratch directory was not opened either).
- Status: **COMPLETE**
- **Verdict: PASS.** Required fixes: **0**. Optional suggestions: 6 (Section H).

## Summary

I re-derived the whole new core (§1.3 and Section 7) without relying on the upstream files: Lemmas 7.1 and 7.2, Theorem A_M with the stated constant Q_M, the time classes and the Gevrey remark, the half-line identity theorem via t = e^s, Corollaries B_M, 7.8 (B′_M), 7.9 (C_M), Proposition 7.10 (P_M), all examples (including Bang's construction and M♯) and Lemma 7.19. Everything is correct as stated. For Lemma 7.2(b) I found a different proof (Section C.1), which also shows that the exponent (l−1)/2 is sharp. A fresh build reproduces the committed PDF up to dates and /ID. `code/check_v2.py` reproduces its output exactly, and my own independent script (98 checks) passes. The five new references, their DOIs, Denjoy's pages and the Rudin locators check out; Theorem 19.11 and the definition by flatness at 0 were confirmed in a scan of the book. The abstract, §1.3, §1.6 and §8 do not overclaim. The general C^∞ case and the general log-convex quasi-analytic case are stated as open, and the one heuristic statement is labelled as such. The only mention of software agents is the mandated acknowledgment line. The optional suggestions concern two missing classical citations and four wordings.

## A. Build, metadata, author line, acknowledgment

- Fresh build: `main.tex` alone copied to `/tmp/audit2v2/build`; four passes of `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode main.tex`. Final log: 0 warnings, 0 overfull or underfull boxes, no undefined references or citations, 0 errors, no rerun request (the only "Rerun" string is the banner of the `rerunfilecheck` package, which reports that `main.out` has not changed).
- 26 pages. The fresh PDF has the same size as the committed one (554854 bytes). It differs in 68 bytes, all inside `/CreationDate`, `/ModDate` and `/ID`, and it is byte-identical after removing these three fields.
- `pdfinfo`: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty (set at l. 5).
- Author line l. 39: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The same string occurs in the companion entry [Iv] (l. 1018), as in version 1.
- Acknowledgment: l. 985–986 contain the mandated one-line acknowledgment, the last line before the bibliography. It is the only mention of software agents (Section F).
- No auxiliary files in the paper directory.
- `code/check_v2.py` (md5 4647cdf8936deddf8cfe53c85fec56d4) was copied to /tmp and rerun at nice 10. It finishes in about 2 s with 62 `[OK]` lines, no failure and "All checks passed."; its output is byte-identical to `code/check_v2_output.txt` (md5 0de0ab2c9a3833367ccfc51d7d8dea4e). `code/check_constants.py` was also rerun from /tmp, and its output is identical to `code/check_constants_output.txt`.

## B. Literature, credit, bibliography

1. **Denjoy–Carleman theorem [Ru, Theorem 19.11].** A scanned excerpt of pp. 379–380 of the 3rd edition shows Theorem 19.11 with the hypotheses M_0 = 1 and M_n² ≤ M_{n−1}M_{n+1}, and five equivalent conditions, including (a) "C{M_n} is not quasi-analytic" and (e) Σ M_{n−1}/M_n < ∞. A secondary source confirms that Σ M_n^{−1/n} < ∞ is among them. The paper uses the theorem only under these hypotheses (§1.3, §7.1, Lemma 7.6, Proposition 7.14, Remark 7.15(a), Lemma 7.19). In the same excerpt, the proof of Theorem 19.10 works with a function flat at the point 0. This is consistent with the paper's statement (l. 635) that §19.8 defines quasi-analyticity by flatness at 0; translation invariance gives the equivalence with the paper's definition. I did not see §19.6 (the definition of C{M_n} with constants β_f B_f^n) itself. Its number fits the numbering around it (19.7, 19.9 and 19.10 occur or are referred to on these pages), so the residual risk is low.
2. **Conventions.** In the arXiv source (v2) of [Ra], Definition 2.2 defines a weight sequence (positive, log-convex, M_0 = 1 ≤ M_1, M_k^{1/k} → ∞), and "strongly log-convex" is introduced in the paragraph right after it. This is as §1.3 and §7.1 say. In [RS1, §2.1] and [RS2, §1.1], weights omit the factorial, and the dictionary in §7.1 is correct: "log-convex" there corresponds to strongly log-convex here when m_0 = 1, and "weakly log-convex" there corresponds to M log-convex here. The standing assumptions of [RS2] (1 = M_0 ≤ M_1, weakly log-convex), the hypotheses of [RS2, Theorem 1] (liminf M_k^{1/k} > 0 and derivation-closedness) and its six equivalences are reproduced correctly in Remark 7.15(b). The same hypotheses are checked correctly for M♯ in Remark 7.18. The comments after [RS2, Theorem 1] credit Komatsu for ODEs and inversion, Yamanaka for Banach spaces, and Roumieu's composition theorem; this supports the A = I sentence in §1.6.
3. **[RS1, Lemma 2.2(1)].** The statement asserts the (FdB)-property with some constant, and the proof gives max{m_1, 1}^j. So the paper rightly credits the proof, not the statement (§1.5, §1.6, after Lemma 7.2).
4. **Bang's construction.** Example 7.11(e) follows [Ra, Lemma 2.4]: frequencies 2ϱ_{k+1}, amplitudes M_k(2ϱ_{k+1})^{−k}, uniform convergence of all derivatives, and the sign argument at 0 for even n. I re-derived each step (Section C.6), and the credit is adequate.
5. **Gevrey classes.** (l!)^s with s > 1 is the standard non-quasi-analytic example; Remark 7.5(b) is correct (Section C.3).
6. **Denjoy's sequences and [De].** The identification with [Ra, Example 3.10(2)] (l^l in place of l!, δ = 1) is correct. The pages 1329–1331 of [De] agree with zbMATH (JFM 48.0295.01) and with the table of contents of C. R. t. 173, where the note starts on p. 1329. The bibliography of [Ra] gives 1320–1322, so the paper's pages are the correct ones. Like the authors, I did not read Denjoy's note; the attribution follows [Ra].
7. **[Ra, Theorem 3.6 and Remark 3.1]** (Remark 7.7(b)) and **[Ra, Lemma 2.3]** (Lemma 7.1) were confirmed in the arXiv source. Remark 3.1 allows an arbitrary point and an arbitrary open connected neighbourhood, as the paper needs.
8. **Five new references.** Metadata checked against Crossref and the arXiv API:
   - [Ra]: doi:10.1016/j.exmath.2021.12.001, Expo. Math. 40 (2022), no. 3, 679–757, arXiv:2107.01061.
   - [RS1]: doi:10.4064/sm224-2-1, Studia Math. 224 (2014), no. 2, 97–131, arXiv:1210.5102.
   - [RS2]: doi:10.1007/s13398-014-0216-0, RACSAM 110 (2016), no. 1, 17–32, arXiv:1407.6673.
   - [Ru]: ISBN 0-07-054234-1, 3rd ed., 1987, checked on Open Library.
   - [De]: no DOI; checked on zbMATH.

   All five bibliography entries (l. 1002–1004, 1050–1060) match. DOIs are not printed, as in version 1.
9. **Own literature search** (backward uniqueness or time regularity in Denjoy–Carleman classes):
   - Crossref and OpenAlex both list 0 works citing [NZ] (doi:10.3934/krm.2022012). This supports "A citation search found no works citing [NZ]".
   - Searches for time regularity in Denjoy–Carleman classes and for uniqueness via quasi-analyticity in time found four relevant works:
     - H. Tanabe, J. Math. Soc. Japan 19 (1967), 521–542 (doi:10.2969/jmsj/01940521): linear abstract parabolic equations in Banach spaces, with time regularity in classes {M_k}, quasi-analytic cases included.
     - Y. Kannai and R. C. Raimondo, J. Anal. Math. 119 (2013), 115–145 (doi:10.1007/s11854-013-0004-3): linear parabolic equations with quasi-analytic coefficients have solutions that are quasi-analytic in all variables, and hence unique.
     - H. Komatsu, Proc. Japan Acad. Ser. A 56 (1980), 137–142 (doi:10.3792/pjaa.56.137): ODEs; already credited through [RS2].
     - A 2009 note on Carleman ultradifferentiability of weak solutions of y′ = Ay with A normal.

     I read only the abstracts and metadata of these works. None treats (1.1), a nonlinear 𝒢, or an indefinite or degenerate A. The novelty statements, which are hedged ("as far as we can tell"), stand. The sentence "Deriving backward uniqueness from analyticity, or quasi-analyticity, in time is classical" (l. 188) has no citation for the quasi-analytic part (optional suggestion O1).

## C. Independent re-derivation

All items were worked through by hand. Line references are to version 2 of `main.tex`.

### C.1 Weight sequences

- **Lemma 7.1.** (a) M_l = l! m_l, a product of two log-convex sequences, is log-convex, and M^c_l = c^l M_l preserves strong log-convexity. (b) For M_1 = 1, λ_0 = m_1 = 1 and λ is nondecreasing, so λ_k ≥ 1. Hence m_k ≥ 1, M_k ≥ k!, M_2 = 2λ_1 ≥ 2 and M_{k+1} = (k+1)λ_k M_k. (c) N_k = (M_kM_{k+1})^{1/2} is log-convex because M_kM_{k+1} ≤ M_{k−1}M_{k+2}. N_k/k! is nondecreasing because M_{k+2} = (k+2)(k+1)λ_{k+1}λ_k M_k ≥ (k+1)²M_k. Finally N_{k−1}/N_k = (M_{k−1}/M_{k+1})^{1/2} ≥ M_k/M_{k+1}. So C{N} is quasi-analytic when C{M} is.
- **Lemma 7.2 (W), own proof.** Put φ_k = log m_k and d_t = φ_{t+1} − φ_t. The hypotheses mean 0 = d_0 ≤ d_1 ≤ ⋯, so φ_k = Σ_{s≥1} c_s (k−s)_+ with c_s = d_s − d_{s−1} ≥ 0.
  - Linearity. For fixed a, the logarithms of both sides of (a) and (b) are linear in φ (log λ_a = φ_{a+1} − φ_a, log m_2 = φ_2), and i* depends only on a. So it suffices to check both inequalities for each hinge h_s(k) = (k−s)_+.
  - s = 1. Then h_1(k) = k − 1 for k ≥ 1, and (b) becomes (l−1) + (j−l) + (l−1)/2 = (j−1) + (l−1)/2, an equality for every composition.
  - s ≥ 2. The right side of (b) is (j−s)_+, because h_s(2) = 0. Let p be the number of parts ≥ s. If p = 0, the left side is (l−s)_+ ≤ (j−s)_+. If p ≥ 1, the parts below s are at least 1 each, so Σ_{a_i≥s}(a_i − s) ≤ j − l + p − ps. The left side is therefore at most (l−s)_+ + j − l + p − ps + (p−1)/2. This is < j − s when l ≤ s, since (1−p)(s−½) + (p−l) < 0, and also when l > s, since p(1−s) + (p−1)/2 < 0.
  - (a) is the same computation without the λ-terms.

  So (a) and (b) hold, with equality at a = (1,…,1) for every m. The exponent (l−1)/2 therefore cannot be lowered when m_2 > 1, and the constructor's m_2^{l−1} is weaker. The argument does not use that i* indexes a largest part: with any omitted index, the same count gives a strict inequality for s ≥ 2. The paper's choice of a largest part is needed only for Lemma S. The paper's own proof (block decomposition, average of two bounds) was also checked and is complete.

### C.2 Theorem A_M (§7.2)

- **Pointwise bound (7.1).** By Lemma 2.6 and M_{a+1} = (a+1)λ_aM_a, ‖z_a‖²/M_a² ≤ 2(a+1)λ_a ι̃_aι̃_{a+1}. This gives ‖z_a(σ)‖/M_a ≤ λ_a^{1/2}p_a(σ−t_0)^{−a}, with p_a² = 2ε²K²Q_M^{2a−1}/(a²(a+1)) ≤ 2ε²K²Q_M^{2a−1}a^{−3}.
- **Lemma 7.3.** The weights come from c_a = m_a z_a/M_a and ‖D^l𝒢‖/l! ≤ C m_l ρ^{−l}. By Lemma 7.2(b), with m_2 = M_2/2, the weight times Π_{i≠i*}λ_{a_i}^{1/2} is at most (M_2/2)^{(l−1)/2}. Moreover b_{a*}Π_{i≠i*}p_{a_i} ≤ b_j j²(√2εK/√Q_M)^{l−1}a_{*}^{−2}Π a_i^{−3/2}. With Lemma S, each term of the sum over l becomes (C/ρ)θ_M^{l−1}l³, where θ_M = √M_2ζεK/(ρ√Q_M). Finally Σ_{l≥2} l³θ^{l−1} ≤ 9.9717θ ≤ 10θ for θ ≤ 1/16. Correct.
- **Lemma 7.4.** (Q2) is equivalent to Q_M ≥ 256M_2ζ²K²ε²/ρ², and (Q3) to Q_M ≥ 6400M_2ζ²K²ε²C²/ρ⁴; both follow from (1.8). (Q4) follows since 6400ζ² = 43676.8 > 43000 > 128·16/9.
- **k = 2.** Dividing by M_2² ≥ 4 gives (3.4) with tildes. Then r̃_2(τ) ≤ Cρ^{−2}(2M_2)^{1/2}b_1^{3/2}Y^{1/2}u^{−3/2}. With α = 16M_2C²ρ^{−4}b_1³ and β = 2(1+γ)²b_1², we get Y ≤ α/(1−γ)² + β^{1/2}/(1−γ) ≤ εKQ_M/8 + εKQ_M/8 = b_2, by (Q4) and 8√2K ≤ 18.86 < 19 < Q_M. Correct.
- **k ≥ 3.** Dividing the energy inequality by M_k² and using kM_{k−1}/M_k = 1/λ_{k−1} ≤ 1 gives (3.5) with tildes. From there the argument of §3.4 applies verbatim (b_{k−1}/b_k ≤ 4/Q_M; factors 2e² and e²). The bracket is e²[2η² + 32((1+γ)² + η²)/Q²] = 0.464125 < 9/16 at the extreme values.
- **Conclusion.** M_kλ_k^{1/2}p_k = (2M_kM_{k+1}b_kb_{k+1})^{1/2} = √2εKQ_M^{k−1/2}(M_kM_{k+1})^{1/2}/(k(k+1)). Both bounds of (1.9) follow by letting t_0 ↓ 0.
- **Scope.** No quasi-analyticity is used, A enters only through self-adjointness and the qualitative theorem of [NZ], and Q_M depends on M only through M_2. For M = l!: θ_M = θ, η_M = η, Q_M = Q, and Lemma 7.4 is Lemma 3.4.

### C.3 Time classes and the Gevrey remark

- **(7.3).** It holds since √2/(k(k+1)Q_M^{1/2}) ≤ √2/(2√40) = 0.112. For k = 0 it is ‖x‖ ≤ ε ≤ εK = εKN_0.
- **Remark 7.5(a).** N_k ≤ C_1^{1/2}H^{k/2}M_k, so x satisfies the bounds of C{M} on every half-line.
- **Remark 7.5(b).** (l!)^{s−1} is log-convex, M_1 = 1, M_2 = 2^s, and (k+1)^s ≤ 2^{sk}. This gives ‖x^{(k)}‖ ≤ εK(2^{s/2}Q_M/t)^k(k!)^s.
- **Remark 7.5(c).** Remark 3.6 names exactly three uses of γ ≤ ¼: (1−γ)^{−2} ≤ 16/9, K ≤ 5/3, and the final inequality of §3.4. The proof of A_M uses the same three: l. 741, l. 754, and l. 756 by reference. Correct.

### C.4 Half-line identity theorem (Lemma 7.6, flagged)

- l!S(n,l) and the number of surjections satisfy the same recursion, T(n+1,l) = lT(n,l) + lT(n,l−1), so l!S(n,l) ≤ l^n.
- The formula g^{(n)}(s) = Σ_l S(n,l)e^{ls}f^{(l)}(e^s) holds by induction.
- With N_l ≤ l!N_n/n! and Σ_l l!S(n,l) ≤ n^{n+1} ≤ n·e^n n!, we get |g^{(n)}| ≤ C‖h‖(2eB_1)^nN_n uniformly on ℝ. The substitution t = e^s is exactly what makes the scale-invariant bounds uniform on ℝ.
- The Denjoy–Carleman theorem on ℝ applies (N log-convex, N_0 = 1, divergent series), and vanishing on log J forces g = 0. Correct.
- Remark 7.7: (a) is accurate (only the half-line case of Lemma 4.1). (b) is accurate: N is a weight sequence in the sense of [Ra, Def. 2.2], since N_0 = 1 ≤ N_1 and N_k ≥ k!.

### C.5 Backward uniqueness

- **Corollary B_M.** Normalization by M_1^l and ρ/M_1 keeps (1.7), strong log-convexity and divergence. Then (7.3) for both solutions gives t^k‖y^{(k)}‖ ≤ (ε_1+ε_2)K max{Q_1,Q_2}^kN_k, and Lemma 7.6 with Lemma 7.1(c) gives y = 0. The statement correctly exempts the normalization.
- **Corollary 7.8.** The shifted solutions take values in the ball and vanish together on (max{t′−t_0, 0}, ∞). Correct.
- **Corollary 7.9.** (2/r_1)·½CM_2ρ^{−2}(2r_1)² + CM_2ρ^{−2}(2r_1) = 6CM_2ρ^{−2}r_1 ≤ ¼ − ℓ_0, and 6M_2 = 12 for l!. Correct.
- **Proposition 7.10.** Both directions of "equivalently" are proved: the second via C := max{1, max_{2≤l<l_0} 𝒟_l(r)ρ^l/M_l}.

### C.6 Examples (§7.4)

- **Example 7.11.**
  - F″ = ((y+2e)log(y+e) − y)/((y+e)log(y+e))² > 0 was re-derived.
  - (b): F′(l) ≤ log log(l+e) + 1 gives M_{l−1}/M_l ≥ 1/(e(l+e)log(l+e)), and the series diverges like log log l.
  - (c): derivation-closed.
  - (d): M_1 = log(1+e) = 1.3132617… and M̂_2 = 2.7912585…
  - (e): ϱ is nondecreasing, so ϱ_{k+1}^{n−k} ≤ M_n/M_k for all n, k. The n-th derivative of the k-th term has modulus at most 2^{n−k}M_n, so |g^{(n)}| ≤ 2^{n+1}M_n. For even n all terms at 0 have the same sign, so |g^{(n)}(0)| ≥ M_n. 𝒢(z) = δ(g(⟨z,e_1⟩) − g(0))e_1 satisfies (1.2) and (1.7) with C = 2δ and ρ = ½, and fails (1.4) on every ball containing 0. Bounded solutions tend to 0 (Lemma 2.2(c)), so every closed ball containing their values contains 0. Correct (flagged item 3).
- **Example 7.12.** F_i″ = (y²u_i)′/y, and (y²u_i)′/(y²u_i) = 2/y − L_0^{−1}Σ_{r≤i}Π_{q=1}^{r}L_q^{−1}. The sum is ≤ 2 for i = 1. For i ≥ 2 it is at most Σ_{r<i}e^{−r} + e^{−(i−1)} ≤ 1/(1−e^{−1}) + e^{−1} = 1.94986 < 1.951; the constant is a bound uniform in i, and the actual maximum is 1 + 2/e at i = 2. The remaining claims are correct: the bounds for M_{l±1}/M_l; the antiderivative log_{p+1}(y+c_p) of Φ_p, with log_{p+1}(c_p) = 0; and, for β > 1, convexity giving M_{l−1}/M_l ≤ 1/(l(log(l−1+e))^β), which is summable.
- **Remark 7.13.** (l+e)^a ≥ c + l for a = log c ≥ 1, via the monotone function a ↦ (l+e)^a − e^a − l. Domination for l ≥ 1 and for l ≥ 2 are equivalent after enlarging C_0. Correct.
- **Proposition 7.14.**
  - m̃ has nondecreasing ratios G_k, so it is log-convex, and M̃_{k−1}/M̃_k = 1/(kG_k).
  - For q with 2^q i ≤ k < 2^{q+1}i, G_k ≤ D^{q+1}G_i.
  - Σ_{i≤k} log(k/i) = k log k − log k! ≤ k.
  - Hence M_k ≤ D^{3k}M̃_k, since 1 + 1/log 2 = 2.443 ≤ 3.
- **Remark 7.15.** (a): M_k^{1/k} ≥ (k/e)m_k^{1/k}, and both cases are handled. (b): the paraphrase of [RS2] and the normalization c^k are correct (Section B.2).

### C.7 Limitation (§7.5)

- **Proposition 7.16.** (m′_k)^{1/k} is nondecreasing and m′_{k−1}/m′_k ≤ (m′_k)^{−1/k}. Also G_k ≤ C_3(m′_k)^{1/k}, using 1 ≤ (m′_k)^{1/k}/m′_1. The chain of inequalities is correct.
- **Example 7.17.** All of (a)–(g) were re-derived:
  - (b): the blocks contribute (k_{n+1} − k_n)/k_{n+1} → 1 each, so the series diverges.
  - (e): M♯_{2k_n} ≥ k_n!·k_n^{2k_n}, together with (2k_n)! ≤ (2k_n)^{2k_n}.
  - (f): the block sums are ≤ 1 + log k_n, against G_k ≥ (k_n/(4e))^{1/2}.
  - (g): M♯_{k_{n+1}} ≤ k_{n+1}^{k_{n+1}}.

  The conclusion "not dominated, so our results do not apply even after domination" follows from (f) and Proposition 7.16. M♯ itself is not strongly log-convex, since m_k/m_{k−1} = 4/k for k ≤ 4.
- **Remark 7.18.** 1 = m_0 ≤ m_1 = 4, liminf m_k^{1/k} ≥ 1, and m_{k+1}/m_k ≤ max{4, k+1}. Together with (g), [RS2, Theorem 1] gives the stated failures. Correct.
- **Lemma 7.19.**
  - μ_j ≥ β^jm_j, and iterating (B) gives μ_k ≥ (β/κ)^km_a^q.
  - q/k ≥ 1/(2a), hence μ_k^{1/k} ≥ (β/κ)m_a^{1/(2a)}.
  - ξ is nondecreasing with Σ 1/(kξ_k) < ∞.
  - v_i = iξ_{⌊i/2⌋} gives V log-convex, Σ V_{k−1}/V_k ≤ 1/ξ_0 + Σ 1/(jξ_j), and V_k ≤ k!μ_k.
  - The Denjoy–Carleman theorem then gives a flat f_0. Truncating it at 0 and rescaling preserves the bounds, since f has the form β_0^{−1}f_1(·/B_0).

  Correct.
- **Remark 7.20** is labelled "Interpretation; heuristic", says it is not used elsewhere, and is referred to as heuristic in §1.3 and §8.

## D. Own numerical spot checks

The script `code_audit2_v2/spot_checks.py` was written from the statements in `main.tex` and does not reuse `code/check_v2.py`; its output is `code_audit2_v2/spot_checks_output.txt` (md5s: script 8300ad21b2a2025d7c9711f12dfce319, output 7a786be2ba15aa21984111d128353feb). It uses the standard library and mpmath, single-threaded at nice 10, and runs in 12 s. **98 checks, 0 failures.** Main results:

- **Lemma 7.2, exhaustive.** All compositions with j ≤ 15, for ten log-convex sequences with m_0 = m_1 = 1. Nine use exact rational arithmetic: l!, Gevrey s = 2, a geometric tail (equality for every composition, as predicted by C.1), λ_k = 2^k, two kinked sequences and three random ones. The tenth is Example 7.11 normalized, at 40 digits. The maximal ratio in (a) and in (b) is exactly 1, attained at (1,…,1). (b) also held with the omitted index at a smallest part, in line with C.1.
- **Lemma S.** For j ≤ 16 the maximal ratio is 0.2618.
- **Lemma 7.3.** The remainder sum was computed with the actual b_a, p_a, λ_a and weights for j ≤ 13: for l!, λ_k = 2^k and Example 7.11, with ε/ρ ∈ {0.1, 1, 10} and C/ρ ∈ {0.01, 1, 100}. Its maximal ratio to η_M b_j is 0.2086. At θ_M = 1/16 exactly (minimal Q), the ratio is 0.1797 for l!.
- **Constants.**
  - 6400ζ² = 43676.8 and 12800ζ² = 87353.7.
  - 8√2·5/3 = 18.856 and √2/(2√40) = 0.1118.
  - Σ l³16^{−(l−2)} = 9.971674 (closed form equals the direct sum).
  - The bracket is 0.464125. With the exact factors (k/(k−1))^{2k−1} and (k/(k−1))^{2k−3} and b_{k−1}/b_k = k²/((k−1)²Q), the k ≥ 3 step gives at most 0.1524 < 0.5625 for k ≤ 10^5.
  - The monotonicity of both sequences holds for k ≤ 20000 (at 40 digits).
  - (Q1)–(Q3) and the two terms of the k = 2 step hold on a grid over γ ∈ [0, ¼], M_2, ε/ρ and C/ρ.
- **Lemma 7.1** holds in squared form for 20 random strongly log-convex sequences, k ≤ 40 (exact).
- **Lemma 7.6.**
  - l!S(n,l) ≤ l^n and Σ l!S(n,l) ≤ n^{n+1} for n ≤ 80 (exact).
  - n^{n+1}/n! ≤ (2e)^n for n ≤ 2000.
  - The formula for g^{(n)}, compared with numerical differentiation for f = 1/(1+t) and n ≤ 10, has relative error 4·10^{−37}.
- **Example 7.11.**
  - F″ agrees with numerical differentiation and is positive on [0, 500].
  - (b) and (c) hold for l ≤ 20000.
  - M_1 = 1.3132617 and M̂_2 = 2.7912585.
  - ϱ_{k+1}^{n−k} ≤ M_n/M_k for n, k < 100.
  - Bang's g: |g^{(n)}(0)| ≥ M_n for even n ≤ 20, and |g^{(n)}(y)| ≤ 2^{n+1}M_n at random y for n ≤ 12. On [−3, 3], max |g′| = 3.713, below the bound 4M_1 = 5.253.
- **Example 7.12** (i ≤ 3, p = 2, 3).
  - F_i″ in closed form agrees with numerics and is positive on [0, 1000].
  - The maximum of the sum is 2 for i = 1, 1.7358 for i = 2 and 1.1145 for i = 3, all ≤ 1.951.
  - The bounds for M_{l±1}/M_l hold for l ≤ 1500, and the antiderivative is correct.
  - For β > 1 the bound holds for l ≤ 5000.
- **Remark 7.13** holds for l ≤ 3000 and eight values of c. **Proposition 7.14**, applied to l!(log l)^l: D = 1.6309, and M_k ≤ D^{3k}M̃_k for k ≤ 4096. **Remark 7.5(b)** holds.
- **Example 7.17 and Remark 7.18**, for k ≤ 2^17:
  - (a), (c) and (d) hold.
  - (b): the block sums give 3.6836 up to k_4.
  - (e) holds for n ≤ 4.
  - (f): the partial sum of 1/(kG_k) is 1.6619, below the proof's bound 11.143.
  - (g): both claims hold, with ratios 1.28, 1.91 and 7.36 for n = 1, 2, 3.
  - Remark 7.18's hypotheses hold.
- **Lemma 7.19**, on the *smallest* weight with (A) and (B) for κ = μ_1 = 4 (κ ≥ m_1 = 4 is forced by (A) at j = 1), for k ≤ 4096:
  - (A) and (B) hold, and μ_k^{1/k} ≥ (β/κ)m_a^{1/(2a)} for all 1 ≤ a ≤ k.
  - ξ_k ≤ μ_k^{1/k} and V_k ≤ k!μ_k.
  - The partial sums of V_{k−1}/V_k stay bounded (31.5 at 4096).

A first run of my script failed three of its own checks. One was a float overflow, one a float-resolution artefact in a monotonicity test, and one a wrong reference value on my side for M̂_2. After correcting them, all checks pass; none of the three concerned the paper.

## E. Consistency with version 1

- **Diff.** I compared version 1 (`git show 724d6d11:…/main.tex`, md5 a6f359eb24860987ac830007664327d7, read-only) with version 2. The changes are exactly those listed in STATUS ("what changed and where"). Inside Sections 2–6, only Remark 6.5(d) changed. No theorem, lemma, proposition, corollary or proof of version 1 changed.
- **Numbering.** I compared the label lists of the two builds' `.aux` files. Every version-1 label keeps its number, except `s:open` (Section 7 → 8). The new subsection 1.3 shifts old 1.3–1.5 to 1.4–1.6, and equations (1.1)–(1.6) are unchanged. The bibliography map is [5] = [De], old [5]–[19] → [6]–[20], [21]–[24] = [Ra], [RS1], [RS2], [Ru], old [20] → [25] and old [21] → [26]. All of this is confirmed.
- **Cross-references.** There are no undefined references. The targets used by the new text were spot-checked and are the intended ones: Lemma 2.2(a),(c), Lemma 2.6, Lemma 3.1, §§3.3–3.4, Remark 3.6, Lemma 4.1, the definition of T_* in Corollary B′, and Proposition 6.1(b).
- **Abstract, introduction, credits and open problems.** Each claim was matched to a proved statement: the abstract's M-sentence, the normalization behind its C′Q^k, the example l!(log(l+e))^l, the extended exclusion of counterexamples (Proposition 7.10), §1.1, §1.3, §1.4, §1.5, the §1.6 credits and the novelty statement. The general C^∞ case is stated as open in the abstract, in §1.4 ("the Question remains open") and in §8. The general log-convex quasi-analytic case is stated as open in the abstract, §1.3 and §8. The heuristic is labelled in §1.3, in Remark 7.20 and in §8. I found no overclaiming. Two wordings could be tightened, in the abstract and in §8 (O2 and O3).

## F. Name scan

I scanned `main.tex`, the PDF text of the fresh build, the PDF metadata, `STATUS.md`, all files in `code/`, my scratch files and this report. The scan covered names of technology companies, laboratories and products, words for software agents, and e-mail addresses. The only hit in the paper is the mandated acknowledgment line (l. 986; the last line of the acknowledgments in the PDF). `STATUS.md` uses only generic words for it. No e-mail address occurs. Publisher names occur only in bibliography entries. The one other match was a false positive (a surname in the bibliography). The third-party arXiv sources consulted for B were kept in /tmp only and deleted at the end.

## G. STATUS.md, "Version 2", item by item

| STATUS item | Check |
|---|---|
| Files: md5s, 1070 lines, 26 pp. | Confirmed (`wc -l` 1070; md5s at start and end). |
| Build: four passes, no warnings, no auxiliary files, `pdfinfo`, author and acknowledgment lines unchanged, name grep | Confirmed (A, F). |
| Sources: AUDIT.md parts and md5s of `constructor_B.md` a45e60b8…, `audit_hostile_B.md` f594a2a6…, `blind_reconstruction_B.md` bdf610c3… | md5s confirmed. The coordinator's verdict (verified list, hostile-only list, fixes) is rendered correctly. |
| Answer: PARTIAL, Question open | Consistent with the paper and the coordinator. |
| What changed and where (l. 17, 41, 42, 45, 81, 147–173, 176, 181, 188–192, 197, 628, 631–974, 976–983; five new references; Sections 2–6 untouched except Remark 6.5(d)) | Each line reference confirmed; the diff confirms the last claim. |
| Numbering map | Confirmed against both `.aux` files (E). |
| New-results table, all rows | Statements match the paper. Statuses agree with the coordinator. Every row, BEYOND items included, was re-derived in C. The Theorem A_M row's comparison holds: 6400M_2 ≤ 3200M_2² = 12800Λ², since M_2 ≥ 2. |
| Credits | Confirmed (B). The [RS1] credit is to the proof and not the statement, which is correct. |
| Flagged 1 (Q_M constant; exponent (l−1)/2) | Correct; own proof of Lemma 7.2(b) and sharpness (C.1); numerics (D). |
| Flagged 2 (t = e^s) | Correct (C.4). |
| Flagged 3 (Bang's construction; 𝒢 = δ(g(⟨z,e_1⟩) − g(0))e_1) | Correct, and the stronger conclusion holds (C.6). |
| Flagged 4 ([Ra, Thm 3.6, Rem 3.1]) | Locators confirmed; Remark 7.7(b) is correct. |
| Flagged 5 (A = I sentence) | Supported by [RS2, Theorem 1] and the comments after it. |
| Flagged 6 (Remark 7.5(c), "same three places") | Confirmed against Remark 3.6 (C.3). |
| Flagged 7 (hostile-only items) | All re-derived independently (C.5–C.7). |
| Flagged 8 (limitation phrasing) | Two proved statements plus one labelled heuristic. Abstract, §1.3 and §8 do not overclaim; optional wordings O2, O3. |
| Flagged 9 (§8 formulations) | Accurate, including "even for A = I" and the sufficiency question for (ii). |
| Flagged 10 ([De] pages) | 1329–1331 confirmed; [Ra]'s 1320–1322 is the error. |
| Flagged 11 ([Ru] locators) | Theorem 19.11 confirmed from a scan of p. 380, and §19.8 (flatness at 0) is consistent with Theorem 19.10's proof on p. 379. §19.6 was not seen directly (low risk). |
| Flagged 12 (dictionary to [RS1, RS2]) | Confirmed (B.2). |
| Hostile fixes F1–F5 | All applied at the stated places: §1.3/§7.1; Remarks 7.15(b) and 7.18; Remark 7.7(a); Corollary B_M; Remark 7.13 and Proposition 7.10. |
| References: 26 items; DOIs, arXiv numbers, ISBN | Confirmed (B.8). |
| Reproducibility: `check_v2.py` md5, output md5, 62 checks, about 2 s, standard library and mpmath; `check_constants.py` unchanged | Confirmed by rerun. The code was not reviewed line by line; my independent script covers the same claims (D). |
| Status: version 1 = 724d6d11 (md5s a6f359eb…, 0c1ed1fd…, 16 pp.); version-1 audit files unchanged | md5s confirmed with `git show`. No diff in `AUDIT_paper_1.md`, `AUDIT_paper_2.md` or `REVISIONS.md` since 724d6d11. |

## H. Required fixes and optional suggestions

**Required fixes: none.**

**Optional suggestions** (at the authors' discretion; none affects correctness):

- **O1 (credits, §1.6, l. 188).** Add a citation for the quasi-analytic part of the "classical" claim.
  - Old: `Deriving backward uniqueness from analyticity, or quasi-analyticity, in time is classical; the point here is Theorems~\ref{thm:A} and~\ref{thm:AM}.`
  - New: `Deriving backward uniqueness from analyticity, or quasi-analyticity, in time is classical (for regularity in quasi-analytic classes in time for linear parabolic equations, see, for instance, \cite{Ta,KR}); the point here is Theorems~\ref{thm:A} and~\ref{thm:AM}.`
  - New bibliography entries:
    - `\bibitem{KR} Y.~Kannai and R.~C.~Raimondo, \emph{Quasi-analytic solutions of linear parabolic equations}, J. Anal. Math. \textbf{119} (2013), 115--145.`
    - `\bibitem{Ta} H.~Tanabe, \emph{On regularity of solutions of abstract differential equations of parabolic type in Banach space}, J. Math. Soc. Japan \textbf{19} (1967), 521--542.`
  - I know these works only from their abstracts and metadata (B.9), so the authors should check them before citing. Adding them changes the bibliography numbering and the STATUS map.
- **O2 (§8, l. 981; heuristic status).**
  - Old: `By Lemma~\ref{lem:noweight} and the heuristic Remark~\ref{rem:heuristic}, a proof for $M^\sharp$ would need cancellations in the Fa\`a di Bruno sum or a mechanism other than quasi-analyticity in time.`
  - New: `Lemma~\ref{lem:noweight} and the heuristic Remark~\ref{rem:heuristic} suggest that a proof for $M^\sharp$ would need cancellations in the Fa\`a di Bruno sum or a mechanism other than quasi-analyticity in time.`
- **O3 (abstract, l. 45; match Example 7.17 and §1.3).**
  - Old: `we give such a sequence to which our results do not extend.`
  - New: `we give such a sequence to which our results do not apply.`
- **O4 (§1.6, l. 190; precision for sequences that are not derivation-closed).**
  - Old: `The point of Theorem~\ref{thm:AM} is that regularity in time in the class of the nonlinearity persists for degenerate and indefinite $A$, with constants that do not depend on $A$.`
  - New: `The point of Theorem~\ref{thm:AM} is that regularity in time in the class of the nonlinearity persists for degenerate and indefinite $A$ (on half-lines, for derivation-closed $M$; Remark~\ref{rem:timeclass}(a)), with constants that do not depend on $A$.`
- **O5 (Remark 7.7(a), l. 802; the clause reads as if the theorem were an extra ingredient).**
  - Old: `For $N_k=k!$, Lemma~\ref{lem:identityM}, combined with the Denjoy--Carleman theorem, gives only`
  - New: `For $N_k=k!$, Lemma~\ref{lem:identityM}, whose proof uses the Denjoy--Carleman theorem, gives only`
- **O6 (Novelty, l. 192; cosmetic).**
  - Old: `and for Lemma~\ref{lem:noweight} on the limits of our method.`
  - New: `and for Lemma~\ref{lem:noweight}, which concerns the limits of our method (Remark~\ref{rem:heuristic}).`

**Observation (no change needed).** Lemma 7.2(b) holds for every choice of the omitted index (C.1); the choice of a largest part matters only for Lemma S. The paper's statement and use are correct as they stand.

**Notes for STATUS.md** (no change to the paper): item 11 could record the partial confirmation of the Rudin locators (C.4, G). If O1 is adopted, the numbering map and the item count (26) need updating.

## Verdict

**PASS.** All new results of version 2 (Theorem A_M, Corollaries B_M, 7.8, 7.9, Proposition 7.10, Lemmas 7.1, 7.2, 7.6, 7.19, Examples 7.11, 7.12, 7.17 and the remarks) are correct as stated, by independent re-derivation and independent numerics. The build is reproducible; the bibliography and credits are accurate; the open cases are stated as open. Required fixes: 0. Optional suggestions: 6.

## Confirmation round (version 2, revision 1)

**Version checked.** Commit aa57b48e. `main.tex` md5 `357506b7dde78f040d73054646a4f2bc` (1070 lines) and `main.pdf` md5 `13b6e42ebec0232179fd6956002371d5` (26 pages); both agree with the files in that commit and with `REVISIONS.md`. I read `REVISIONS.md`, section "Version 2, revision 1", and `git diff c4d1b191 aa57b48e` of `main.tex` only. The diff changes exactly lines 45, 173, 181, 190, 192, 802, 945 and 981, each inside a single-line paragraph. No statement of a theorem, lemma, proposition or corollary changes, and no proof changes. I did not read the other audit beyond the quotations in `REVISIONS.md`.

**Correction to my first round.** In round 1 I accepted two passages that the other audit rightly corrected:

- the open question "Do Theorem A_M and Corollary B_M hold for every log-convex \(M\) with \(M_0=1\) and \(C\{M\}\) quasi-analytic?". For Theorem A_M the answer is trivially negative, by Remark 3.4 with \(\mathcal G=0\) and \(M_l=(l!)^{1/2}\);
- "our results do not apply" to \(M^\sharp\) (abstract, §1.3, Example 7.17). This is false for Theorem A_M, which applies after domination by \((l!)^2\).

So the abstract text of my optional suggestion O3 ("our results do not apply") would have been inaccurate too.

### (1) Mathematical check of the changes

- **R1, the restricted open question (§1.3, l. 173; §8, l. 981): correct.**
  - Remark 3.4 has \(\mathcal G=0\), which satisfies (1.7) for every \(M\), and gives \(\sup_{\|x_0\|\le1}\|x^{(k)}(t)\|=(k/(et))^k\ge k!\,t^{-k}/(e\sqrt k)\). Since the equation is linear, \(\varepsilon\) can be normalized to 1.
  - \(M_l=(l!)^{1/2}\) is log-convex with \(M_0=M_1=1\), and \(\sum M_{l-1}/M_l=\sum l^{-1/2}=\infty\), so \(C\{M\}\) is quasi-analytic. For this \(M\), the right-hand side of (1.9) is at most \(Q^k(k!)^{1/2}\) times polynomial factors times \(t^{-k}\). So (1.9) fails for large \(k\), whatever the constant in place of \(Q_M\).
  - My own computation with \(Q_M=40\) and \(t=1\) finds the first failure at \(k=4322\), as stated in `REVISIONS.md`.
  - Under the new hypothesis \(M_l\ge c^l\,l!\), analytic nonlinearities give no trivial counterexample: Theorem A gives \(t^k\|x^{(k)}\|\lesssim Q^kk!\le(Q/c)^kM_k\).
  - The normalized sequence \((M^\sharp_l/4^l)\) lies in the restricted class: it is log-convex with quasi-analytic class, its first two terms are 1, and \(M^\sharp_l/4^l\ge4^{-l}l!\) by Example 7.17(d).
  - No strongly log-convex sequence is equivalent to \(M^\sharp\). Such a sequence would have a quasi-analytic class and would dominate \(M^\sharp\), which contradicts (f) and Proposition 7.16. So the restricted question about Theorem A_M is not answered by the paper.
  - "Some lower bound of this kind is needed" is stated with the right strength.
- **R2, the wording on \(M^\sharp\) (§1.3, l. 173; Example 7.17, l. 945): correct.**
  - \(\varrho_i\le\max\{4,i^2\}\le4i^2\) gives \(M^\sharp_l\le4^l(l!)^2\).
  - \((l!)^2\) is strongly log-convex with \(M_1=1\). So (1.7) with \(M^\sharp\) implies (1.7) with \((l!)^2\) and \(\rho/4\), and Theorem A_M, which uses no quasi-analyticity, gives Gevrey-2 bounds in time (Remark 7.5(b) with \(s=2\)).
  - By (f), Proposition 7.16 and Remark 7.13 (domination for \(l\ge2\) is equivalent to domination for \(l\ge1\)), every strongly log-convex sequence that dominates \(M^\sharp\) has a class that is not quasi-analytic. Corollaries B_M, 7.8 and 7.9 need such a class, so they do not apply.
- **R3, how strong log-convexity is used (§1.3, l. 173): correct.**
  - The proofs of Theorem A_M and Corollaries B_M, 7.8 and 7.9 use exactly:
    - Lemma 7.1(a): the normalization;
    - Lemma 7.1(b): \(\lambda_k\ge1\), \(M_{k+1}=(k+1)\lambda_kM_k\) and \(M_2\ge2\);
    - Lemma 7.1(c): the properties of the sequence \(N\);
    - Lemma 7.2(b).
  - A note that asks for no change: Proposition 7.16 also uses the hypothesis on the dominating sequence, through the monotonicity of \((m'_k)^{1/k}\), which it proves in place. The sentence in §1.3 concerns the positive results.
- **Audit 1 O1 (§1.5, l. 181): correct.** Removing the factors \(\lambda_{a_i}^{1/2}\) and \(m_2^{(l-1)/2}\) from Lemma 7.2(b) leaves Lemma 7.2(a), the inequality from the proof of [RS1, Lemma 2.2(1)].
- **Audit 1 O3 (Remark 7.7(a), l. 802): correct.** After the deletion the statement still holds: \(N_k=k!\) satisfies the hypotheses of Lemma 7.6, and the bounds (1.6) imply those of the lemma. This also settles my O5.
- **Consistency.** The abstract, §1.3, Example 7.17 and §8 now say the same thing, and no new overclaim is introduced.

### (2) My optional suggestions and the abstract

- O2 (§8, l. 981), O4 (§1.6, l. 190) and O6 (§1.6, l. 192) are applied with my exact texts.
- The merged abstract wording (l. 45), "we give such a sequence to which our uniqueness results do not apply.", is acceptable. It is better than my O3: it is accurate, it matches §1.3 ("our backward uniqueness results do not apply to it") and Example 7.17, and it avoids the contradiction with R2.
- My O1 is not adopted, and O5 is superseded; the reasons given in `REVISIONS.md` are acceptable.

### (3) Build, metadata and checks

- **Build.** Fresh build in /tmp with four passes of `timeout 600 nice -n 10 pdflatex`, all with exit code 0.
  - The final log has no warnings, no overfull or underfull boxes, no undefined references or citations and no errors. The only rerun-related line is the `rerunfilecheck` note that `main.out` has not changed.
  - 26 pages.
  - The fresh PDF has the committed size (555964 bytes). It differs from the committed PDF in 70 bytes, all in the creation date, modification date and /ID fields, and is byte-identical after removing them.
  - The PDF text contains no `??`.
- **Metadata and credits.**
  - `pdfinfo`: Title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
  - The author line (l. 39) and the acknowledgment (l. 985–986) are unchanged. The acknowledgment line is still the only mention of software agents: the name and e-mail scan of `main.tex` and of the PDF text finds only that line.
  - The paper directory contains no auxiliary build files.
- **`code/check_v2.py`.** md5 `22776a66e866f3d33253235adffd0fdc`, rerun from a /tmp copy.
  - Result: 63 `[OK]`, no failures, "All checks passed.", in 2.3 s.
  - The output is byte-identical to `code/check_v2_output.txt` (md5 `1ef9d31d4f21842e8bf2af4247bab82d`).
  - Compared with the version-2 output, the only new line is the check of \(\varrho_i\le4i^2\) and \(M^\sharp_l\le4^l(l!)^2\) for \(l\le2^{17}\), which is correct by the argument under R2.
- **`code/check_constants.py`.** Unchanged, and its rerun output is identical to the committed output.

### Verdict (confirmation round)

**PASS.** Every change in revision 1 is mathematically correct and introduces no error or overclaim. My adopted suggestions O2, O4 and O6 are applied exactly, and the merged abstract wording is accurate. The build, metadata, author line, acknowledgment and the 63 checks are confirmed. There is no remaining problem.
