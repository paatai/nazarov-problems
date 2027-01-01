# Revisions — paper/sqg-gradient-growth

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH MINOR REVISIONS)

Every required change of both audits is applied; no optional change that alters content was taken. Page count unchanged (15 pp.).

| Change | Location | New text (summary) |
|---|---|---|
| Audit 1 R1 = Audit 2 R1 | Proof of Lemma 4.1 | "With r = ℓt, \|ω′(r)\| r dr = ℓ⁻²\|4 − 3t\| t⁻⁴ dt, and" |
| Audit 2 R2 | Theorem 2.2 and the paragraph after it | Header now cites [CMT94] only; added: "Local existence and uniqueness for H^k data, k ≥ 3, are also stated in [Wu97, Prop. 2.1]; [Wu97, §2] attributes the continuation criterion to [CMT94]." |
| Audit 2 R3 | §1.5 | "… there is no explicit lower bound tending to infinity, lim_{M→∞} G_𝕋(M) = ∞ is proved only conditionally (Theorem D), and G_ℝ(M) → ∞ is not proved." |
| Audit 2 R4 | §1.4 | [DEJ, Theorem 3.10] is no longer listed as proved: "Drivas, Elgindi and Jeong [DEJ, Theorem 3.10] stated growth of the L¹ norm of the gradient, in the form 'blow-up or linear growth'; its published proof uses [DEJ, Theorem 2.5], to which the revision [DEJ, v3] gives a counterexample." |
| Audit 2 R5 | After Corollary E | "Equivalently" → "In particular" |
| Audit 1 R2 + Audit 2 R6 (merged) | §7, after Table 1 | "By the proof of Corollary 5.5, R(MΘ₀) → ∞ as M → ∞ whenever the inviscid solution from Θ₀ has unbounded Lipschitz norm; computations with two data and M ≤ 96 cannot decide this and say nothing about the limit of G. The numbers show …" (replaces the false "A fixed datum cannot give G → ∞") |
| Audit 1 R3 = Audit 2 R7 | Remark 8.5 | "transported by a steady divergence-free velocity field u with the same symmetries" |
| Audit 1 R4 | §1.3, after Theorem C | "Letting M → ∞ in the proof of Theorem C we obtain (Corollary 5.5)" |
| STATUS | `STATUS.md` | §1.5 now states the conditional status (as STATUS already claimed); the [Wu97] note updated; md5 values and audit record added. |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 789568179059fe732748b9a504e182c2; `main.pdf` md5 bfac5afdbcd44bb65dc91663e45a762c.

## Version 1.1 (00:22 PT, 22 December 2026): one credit and status sentences

Reason: the inviscid blow-up problem N169 is solved in the literature; see `catalog/recheck/paper_credit_updates_C.md`.

1. Abstract.
   - Old: `which is contained in an unrefereed 2026 revision of their published paper. Moreover,`
   - New: `which is contained in an unrefereed 2026 revision of their published paper. The same conclusion follows from the recent theorem of Silvestre (unrefereed) that smooth periodic solutions of the inviscid equation can blow up in finite time. Moreover,`
2. Section 1.3, before Theorem D.
   - Old: `We therefore state the consequence as a conditional result.`
   - New: `We therefore state the consequence as a conditional result. A second source for its hypothesis is the theorem of Silvestre \cite[Theorem~1.1]{Sil26} on finite-time blow-up for the inviscid equation on $\T^2$, an unrefereed manuscript of December 2026; see the note after the proof of Theorem~\ref{thm:D}.`
3. Section 1.4, the inviscid equation.
   - Old: `Only the result of \cite{DEJ} concerns the gradient in a norm that controls $\|\nabla\Theta\|_\infty$ from below on the torus, and only in a qualitative form.`
   - New: `Among these results only that of \cite{DEJ} concerns the gradient in a norm that controls $\|\nabla\Theta\|_\infty$ from below on the torus, and only in a qualitative form. In December 2026 Silvestre \cite[Theorem~1.1]{Sil26} (unrefereed manuscript) proved that there is a smooth datum on $\T^2$ whose inviscid solution has a finite maximal time $T^*$, with $\int_0^{T^*}\|\nabla\Theta(s)\|_\infty\dd s=\infty$.`
4. Section 1.5, what remains open.
   - Old: `$\lim_{M\to\infty}G_\T(M)=\infty$ is proved only conditionally (Theorem~\ref{thm:D}), and`
   - New: `$\lim_{M\to\infty}G_\T(M)=\infty$ rests on unrefereed theorems on the inviscid equation (Theorem~\ref{thm:D} and the note after its proof), and`
5. Note after the proof of Theorem D. Inserted: `\emph{Note added in version 1.1 (December 2026).} Hypothesis~\ref{hyp:H} also follows from the theorem of Silvestre \cite[Theorem~1.1]{Sil26}: there is a function $\Theta_0\in C^\infty(\T^2)$ with zero average whose inviscid solution $\Theta$ has a finite maximal time $T^*$ of smooth existence, and $\int_0^{T^*}\|\nabla\Theta(s)\|_\infty\dd s=\infty$. So $\sup_{s<T^*}\|\nabla\Theta(s)\|_\infty=\infty$, and Theorem~\ref{thm:D} gives $\lim_{M\to\infty}G_\T(M)=\infty$ independently of \cite{DEJ}. The manuscript is unrefereed; two readers of our project have checked its complete proof independently of each other and found no gap \cite{N169}. It gives no information on the growth of the norms before $T^*$. Hence it gives no rate for $G_\T$, and it does not verify the hypotheses of Corollary~\ref{cor:E}. For the plane, two further unrefereed preprints, which we have not checked, claim blow-up from compactly supported smooth data (see \cite{N169}); by Remark~\ref{rem:plane} this would give $\lim_{M\to\infty}G_\R(M)=\infty$.`
6. Acknowledgment.
   - Old: the earlier acknowledgment line
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
7. References [N169], [Sil26]. Inserted: `\bibitem[N169]{N169} Curated by Paata Ivanisvili, \emph{Finite-time blow-up for inviscid SQG from smooth data}, problem sheet N169 of a collection of open problems found in the papers of F.~Nazarov, December 2026. \bibitem[Sil26]{Sil26} L.~Silvestre, \emph{Formation of singularities for the surface quasi-geostrophic equation}, preliminary version, December 2026, \url{https://math.uchicago.edu/~luis/sqg.pdf} (unrefereed; automated assistance disclosed by the author).`
8. Version line "Version 1.1, 22 December 2026" on the first page.

md5: `main.tex` c298a207fe5145f01176eb02fbdff34a, `main.pdf` 2edb35d5b32502779cff7c0ab7ba9a42. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2 (02:10 PT, 22 December 2026): new main theorem, new text

Reason: the lower bound c(M/log M)^{1/2} for G on the torus and on the plane, verified in `targets/sqg-gradient-growth-2` (see `AUDIT.md` there). The paper is written anew; title and question are unchanged.
New md5: `main.tex` c0fbe144fc208141b42b19e5fcb8d285, `main.pdf` 6d443a9141cb91d5ea0676576370fc8c, 11 pages.
Version 1.1 stays citable as commit 0c266332, `main.tex` md5 c298a207fe5145f01176eb02fbdff34a, `main.pdf` md5 2edb35d5b32502779cff7c0ab7ba9a42 (15 pages).

### What became of the results of version 1.1
Numbers and notation as in version 1.1; G_𝕋, G_ℝ as in version 2.

| Version 1.1 | Statement | In version 2 |
|---|---|---|
| Theorem A | θ₀ = (M/2)(f(x₁) − f(x₂)), f(x) = sin x + ¼cos 2x: ‖θ₀‖_∞ = M, ‖∇θ₀‖_∞ = (3√6/8)M, attained exactly at {−π/6, −5π/6}²; the right derivative of log‖∇θ(t)‖_∞ at t = 0 equals M/8 − 4/3. So G_𝕋(M) > 1 and G_ℝ(M) > 1 for M > 32/3. | absorbed in Theorem 3(b), with the same datum and a short proof of G > 1. **Only in version 1.1:** the exact derivative of the norm, the list of all maximum points, the cut-off on the plane (Propositions 3.2, 3.4). |
| Theorem B | If ½osc θ₀ ≤ m_* = (2π^{3/2}/(171√3))^{2/3} = 0.1122…, then ‖∇θ(t)‖_∞ is non-increasing (𝕋² and ℝ²). So G = 1 for M ≤ m_*. | absorbed in Theorem 3(a) with an absolute constant m₀. **Only in version 1.1:** the explicit constant, and the hypothesis on the oscillation. |
| Theorem C | Θ inviscid on 𝕋², smooth on [0,S], ‖Θ(0)‖_∞ ≤ 1, a = ‖∇Θ(0)‖_∞ > 0, ‖∇Θ(S)‖_∞ ≥ 2Ka. With L = ∫₀^S‖∇Θ‖_∞, P = max‖∇Θ(s)‖₂, H = ‖∇²Θ(S)‖_∞ and M ≥ M_K = C₀ S P e^L H²/(Ka)³, C₀ = (27/4)√(6/π), the datum MΘ(0) gives ‖∇θ(S/M)‖_∞ ≥ K‖∇θ₀‖_∞. | dropped; not contained in version 2. |
| Corollary 5.5 | lim G_𝕋(M) ≥ sup of the inviscid ratios ‖∇Θ(S)‖_∞/‖∇Θ(0)‖_∞. | dropped; its use (G_𝕋 → ∞) is contained in Theorem 1. |
| Theorem D | G_𝕋(M) → ∞ if some smooth inviscid solution on 𝕋² has unbounded Lipschitz norm (conditional). | superseded by Theorem 1, which is unconditional and has a rate. |
| Corollary E | A blow-up of the inviscid equation on 𝕋² with c₁/(T*−s) ≤ ‖∇Θ(s)‖_∞ ≤ c₂/(T*−s) and ‖∇²Θ(s)‖_∞ ≤ c₃/(T*−s)² gives G_𝕋(M) ≥ (M/C_*)^{1/(2+c₂)} for large M; exponent 1/(1+c₂) if ‖∇Θ(s)‖₂ is bounded. By Remark 5.3 there the exponent 1/(1+c₂) holds without this extra assumption. | dropped. It would be better than Theorem 1 only if c₂ ≤ 1. |
| Section 7 | numerical growth ratios (Table 1), evidence only | dropped |
| Section 8 | Problems 8.1–8.4, heuristics, remark on the saddle mechanism | see below; heuristics and remark dropped |

### Sentences of version 1.1 that were wrong or are outdated
Line numbers of `main.tex`, version 1.1.
1. **Line 180, wrong.** About Guo and Luo: "This concerns ‖∇θ‖_{L²}, not ‖∇θ‖_∞, and gives no information on G." The statement of their theorem is about H¹, but the estimates in its proof, (3.27), (3.28) with q = ∞ and (4.12), for β = 1, also give an arbitrarily large growth factor of ‖∇θ‖_∞, on both domains and without a rate in terms of ‖θ₀‖_∞. So G → ∞ follows from them. Corrected in Section 1.3.
2. Line 46 (abstract): "As far as we can tell, no lower bound beyond the trivial $G(M)\ge1$ was known." Not correct in view of item 1, in the sense that unboundedness follows from estimates in print, although nobody stated it. "Consequently, $G(M)\to\infty$ on the torus, conditionally on a corrected theorem of Drivas, Elgindi and Jeong": outdated by Theorem 1.
3. Line 153: "We therefore state the consequence as a conditional result." Outdated by Theorem 1.
4. Line 185: "there is no explicit lower bound tending to infinity", and "$G_\R(M)\to\infty$ is not proved". Outdated by Theorem 1.
5. Line 606, Problem "An explicit rate": it was posed as a way to a rate for G. The rate is now proved without it; the problem on the inviscid equation itself is not treated.
6. Line 612, Problem "The plane": answered, G_ℝ(M) ≥ c(M/log M)^{1/2}.
7. Line 621, Problem "Upper bounds", first question (is G(M) ≤ Ce^{CM}?): answered in the literature before version 1. On ℝ²: Miao and Xue, J. Differential Equations 252 (2012), Theorem 1.1 with α = 1. On 𝕋²: from Dabkowski, Kiselev, Silvestre and Vicol, Anal. PDE 7 (2014), Section 3, or from the plane by Theorem 2. Version 1.1 cited neither paper. The second question (a polynomial bound) stays open.
8. The heuristic order M^{1/2} for twisting (Section 8 there) agrees with Theorem 1 up to the logarithm.

### References
Added: Dabkowski–Kiselev–Silvestre–Vicol, Miao–Xue, Nadirashvili. Removed, because the text that used them is gone: Caffarelli–Vasseur, Constantin–Lai–Sharma–Tseng–Wu, Constantin–Majda–Tabak, Córdoba (1998), Córdoba–Martínez-Zoroa, Kiselev–Nazarov (2010), Wu (1997, 2002), the sheet N169. Kept: the preprint of Silvestre, now only in the survey of known results.

## Version 2, final (03:00 PT, 22 December 2026): fixes of paper audits 3 and 4
Before: `main.tex` md5 c0fbe144fc208141b42b19e5fcb8d285. After: `main.tex` 077bc4faf5dbc00844b0e69fe63b63f2, `main.pdf` 45e154a8dbbdcb0b66e6dd28ef914bf9, 11 pages. No statement, proof or number changed.

| Finding | Answer | New text |
|---|---|---|
| Audit 3, M1: the size of the datum in the construction of Guo and Luo comes from their (3.5), (3.6), which are not named (Section 1.3) | applied; checked in the source | "then (3.5) and (3.6) at the time 0, (3.27) and (3.28) with q = ∞, and (4.12) in [GL] show that also …" |
| Audit 3, M2: the entry [Sil] does not mention the automated assistance that its author discloses | applied | "preliminary version of 14 December 2026, … (not refereed; automated assistance disclosed by the author)" |
| Audit 4, 1: "a winding identity without boundary terms" was listed as our addition; in the application in [DEJ, v3] the boundary term of Theorem A.8 vanishes as well (Section 1.3) | applied; checked in the source (the stream function is zero on the boundary there) | "We also use the winding identity [DEJ, v3, Theorem A.8] in a form for the strip itself, without a change of variables (Lemma 3.3)" |
| Audit 4, 2: Remark 4.3 of Jeong and Kim is stated for the torus; the plane is in their Remark 1.1 (Section 1.3) | applied; checked in the source | "for the torus [JK, Remark 4.3], which can be replaced by the plane [JK, Remark 1.1]" |
| Audit 4, 3: the winding angle in Lemma 3.3 is counted clockwise (Section 1.4) | applied | "counted clockwise and integrated over …" |
| Audit 4, 4: the letter a is used for the mean value and for the approximate solution (Section 4) | applied | the mean value is called b |
| Audit 4, 5: the transport term in (5.3) vanishes only because ∇|∇θ₀|² = 0 at the point (proof of Theorem 3(b)) | applied | "… and ∇|∇θ₀|²(x̄) = 0, (5.3) gives" |
| Audit 3, optional: a sentence on the rate that the construction of Guo and Luo would give | not used: the auditor did not track all constants | – |
| Audit 4, optional: G_𝕋(M) = G_ℝ(M) for every M | not used: it needs a second check | – |

The same correction of credit (audit 4, 1) was made on the sheet N165.

## Version 3, draft 1 (08:42 PT, 22 December 2026): new main theorem; not yet checked

Version 2 is kept as `main_v2.tex`, `main_v2.pdf`, `STATUS_v2.md`.
New: `main.tex` 7f0adb183d6f9bdbacfddf8572be4575, `main.pdf` d5bc875677efc51fbcb305c5739a23b6, 26 pages.

| Version 2 | Version 3 |
|---|---|
| Theorem 1 (c(M/log M)^{1/2}) | replaced by Theorem 1 (every power a < 4/7), which follows from the new Theorem 2 (Sections 3–7) |
| Proposition 3.1 (data MΘ₀) | Theorem 3; proof unchanged, now Section 8. Lemma 2.2 (change along trajectories) moved there as Lemma 8.1 |
| Theorem 2 (torus and plane) | Theorem 4; proof unchanged, Section 9; the proof of Theorem 1 at its end is new |
| Theorem 3 (small and moderate M) | Theorem 5; unchanged, Section 10 |
| Section 1 | results, credit (new paragraph on the wave activity), idea of the proofs and open questions rewritten; the question and the paragraphs on known upper bounds, lower bounds and the inviscid equation are unchanged |
| Section 2 | the symmetry argument is now Section 2.2; new: inequality (2.3) for convex functions, L^p bound (2.4) |

## Version 3, draft 2 (09:22 PT, 22 December 2026): exponents below 2/3; not yet checked

Replaces draft 1. New: `main.tex` 9fbc012852d9a26f7630fbd94134977d, `main.pdf` af569733860a31c9ca141a1675026ec8, 22 pages.

| Draft 1 | Draft 2 |
|---|---|
| Theorems 1 and 2, exponents below 4/7 | the same statements with every exponent below 2/3; new proof in Sections 4 to 6; Sections 3 and 7 with new exponents |
| Theorem 3 (data MΘ₀), Section 8 | left out; quoted in Remark 1.1 from version 2 |
| Theorem 4 (torus and plane), Section 9 | Theorem 3, Section 8; proof unchanged |
| Theorem 5 (small and moderate M), Section 10 | left out; quoted in Remark 1.1 from version 2 |
| Section 1 | credit, idea of the proofs and open questions rewritten; the question and the paragraphs on upper bounds, lower bounds and the inviscid equation are unchanged |
| References | Constantin–Córdoba–Wu and Nadirashvili left out; Wang–Zuo and version 2 added |

## Version 3, merged (10:13 PT, 22 December 2026): fixes of paper audits 3_1 and 3_2

Before: `main.tex` md5 9fbc012852d9a26f7630fbd94134977d (draft 2, 22 pages; the text that both audits read). After: `main.tex` 21b2a50e3eb51f19a6d9735418e26d26, `main.pdf` 913e05b07e6c5e14881181fa4d9922cf, 23 pages.
Both audits: ACCEPT WITH FIXES, 0 fatal, 0 major; 9 and 10 minor. No theorem, no lemma and no number changed. One formula inside a proof changed, (6.12); the bound that is used after it is the same.

| Finding | Answer | New text or change |
|---|---|---|
| 3_1, M1 = 3_2, M8: Denisov (2009) is not cited; 3_2 also asks for Jeong, Yao and Zhou (Section 1.3) | applied; all four sources opened | text of 3_1, with one sentence on Jeong–Yao–Zhou; entries [De], [JYZ]. The last sentence differs from 3_1, see deviation 2 |
| 3_1, M2: the inequality for p in Section 1.4 needs that Θ has its values between inf B and sup B | applied | "If the values of Θ lie between inf B and sup B everywhere, then …"; the exterior of the box gives additional small terms |
| 3_1, M3: O is not exactly a hyperbolic point of u_b (Sections 1.4, 4.3) | applied, with a correction, see deviations 1 and 3 | "So the velocity u_c near O is that of a hyperbolic point, up to an error of the size b in the first component …" |
| 3_1, M4: the entry [Sil] had lost the note on automated assistance | applied | "(not refereed; automated assistance disclosed by the author)", as in version 2 |
| 3_1, M5 = 3_2, M6: α has two meanings | applied in the form of 3_1 | the order of the dissipation in the paper of Miao and Xue is called δ |
| 3_1, M6: Remark 1.1 cites version 2 without numbers | applied; numbers compared with version 2 | [v2, Proposition 3.1], [v2, Theorem 3] |
| 3_1, M7: "A larger power probably needs a repeated compression" has no support (Section 1.5) | applied | "For a larger power one would have to follow the change of the values ±b and the returning fluid more precisely, or to compress the front repeatedly. We have not tried this." |
| 3_1, M8: date line | applied | "Version 3, 22 December 2026" |
| 3_1, M9: C₂ has two meanings | applied | C₄ in Section 7.3 |
| 3_2, M1: (6.12) is false for small t₁, where A < 0 | applied; the chain of inequalities was derived again | minimum with 1 in the two middle terms; the last bound κ^{1/3−18ε} is unchanged |
| 3_2, M2: 7/10 ≤ λ ≤ 1 is not verified | applied | one sentence before the definition of R(t) |
| 3_2, M3: (5.14) needs an absolute constant in front of √P | applied | "again with an absolute constant in front of √P" |
| 3_2, M4: g(ψ) ∈ 𝒳 is used in Lemma 4.1 | applied | "Since g is odd, g(h) ∈ 𝒳 for h ∈ 𝒳." |
| 3_2, M5: the value of χ_b for y ≤ 0 | applied | "This function vanishes for y ≤ ½y_b(t), in particular for y ≤ 0" |
| 3_2, M7: p is formula (5.15) of Killworth and McIntyre, with the same sign | applied; page 478 seen | "It is the density of the finite-amplitude wave activity of Killworth and McIntyre [KM, (5.15)], and McIntyre and Shepherd [McS, (7.11)] interpret −p as the density of a pseudomomentum." |
| 3_2, M9: the sentence on energy–Casimir functionals is true for sinusoidal flows only | applied, joined with the sentence before | "For sinusoidal flows on flat tori such functionals give stability if the frequency of the flow is the lowest one in the class of functions considered; see [WZ]." |
| 3_2, M10: house style | applied | "new as far as we can tell" |
| Hostile audit of the target, W2: that 2/3 is the limit of the construction is heuristic and must be marked | applied (Section 1.5) | "A heuristic count suggests that the exponent 2/3 is the limit of our construction; we do not suggest that it is the true order." |

**Deviations from the audits**
1. 3_1, M3: the replacement text said "No symmetry of 𝒦 fixes O". This is not right, because the reflection y ↦ −y fixes O. The paper says that the symmetries do not imply u_{c,1}(O) = 0, and that only the estimates (4.8)–(4.12) for u_c are used.
2. 3_1, M1: instead of "Whether his argument can be used for the surface quasi-geostrophic equation is discussed in …" the paper says what Kiselev and Nazarov write in Section 1, Remark 3: Denisov's arguments can also be used for this equation. For a difficulty it refers to He and Kiselev, Section 1.
3. The point of 3_1, M3 was applied to one more explanatory sentence, before Lemma 6.2 ("near which the flow is hyperbolic up to small errors").

**Not used, because optional:** the references on linear Hamiltonian equations and on the cellular flow of the Euler equation (3_1, end of Section 3; hostile audit, Section 6). Hostile audit, W4, second part (t₁ has different meanings in Lemmas 6.2 and 6.4): both are local; not changed.

## Version 3, final (13:41 PT, 22 December 2026): one remark added

Before: `main.tex` md5 21b2a50e3eb51f19a6d9735418e26d26 (merged 10:13 PT). After: `main.tex` fd7b1b40107199de638f3915a84ef0f6, `main.pdf` 130d3a1b4134fb88cf18b694788eb5ca, 23 pages.

Reason: the blind reconstruction of `targets/sqg-gradient-growth-4` is complete (VALID, own proof by another method). The paper did not say which of its results have two independent proofs.

**New: Remark 1.2** (after Remark 1.1). It says that Theorem 2, and with it the lower bounds in Theorem 1, has a second proof that was found independently and is not included, in what this proof differs from the printed one, that it uses none of the lemmas of Sections 3 to 7, that Theorem 3 also has a second independent proof, and that the upper bounds in Theorem 1 are known. The remark was written after both paper audits; the auditors have not seen it. Nothing in the paper depends on it. No other word of the paper changed, and no number of a statement or a formula.

## Note on a later result (31 December 2026, 21:39 PT; no theorem, no proof and no number changed)

Before: `main.tex` md5 fd7b1b40107199de638f3915a84ef0f6, `main.pdf` 130d3a1b4134fb88cf18b694788eb5ca. After: `main.tex` 6403fb03c1bfeac030a501c09ff29f97, `main.pdf` 2caf0e3ca408164044727fa4c1c7937e, 23 pages.

Reason: since 30 December 2026 every exponent below 1 is proved (Theorem A on the sheet N165, `paper/sqg-gradient-growth-2`), and this paper did not say so.

**New, at the end of Section 1.5**, after "We have not tried this.": "(\emph{Note added on 31 December 2026.} For every $\alpha<1$ the lower bound $G(M)\ge c_\alpha M^\alpha$ for large $M$ is now proved on both domains, by another construction; see Theorem~A on the problem sheet N165 of this project. For data that are bounded in $C^1(\T^2)$ we know nothing better than Theorem~\ref{thm:visc}.)"

Nothing was removed. The new sentences were not read by the paper auditors.
