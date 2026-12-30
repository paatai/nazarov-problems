Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. All new theorems and proofs are correct as printed, including the order of the constants and the use of the two inequalities of `paper/zygmund-exponent-one`. One minor issue (credit and one missing remark on a quoted inequality, three places), three cosmetic ones; outside the paper one minor pointer (Z1, Z2) and two cosmetic changes of the sheet. Read: `EX/n234_paper_v2_audit_version/main.tex`, version 2, md5 612c07025260037f102de440acd9434b, 27 pages (the same file is on the branch at commit 598a0bada). Audit from 12:14 to 12:28 PT, December 30, 2026. The report of auditor 1 was not opened. Order of work, from my log: I read Section 9 and checked the exponents of its 23 inequalities (12:20) before I opened the audit and the blind reconstruction in `targets/small-exceptional-sets-2/` (after 12:21). The numerical check of the constants (12:22) and the writing of Sections 1 to 3 (12:24) came after that; these parts are therefore not fully independent of the two files.

# Paper audit 2 of `paper/small-exceptional-sets`, version 2 (N234): the new parts

Scope: Section 9 (all), Theorem 1.4, Corollary 1.5, the changed sentences of the abstract and of Sections 1, 8 and 10, and the parts of Sections 2 to 7 that Section 9 uses.

## 1. Table of the new statements

"VALID" means: true as printed, with a complete proof. Everything new was derived again, line by line.

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.4 | VALID | small n needs the factor n of Erdélyi's inequality, see issue 1 |
| Corollary 1.5, both inequalities | VALID | the three properties of ψ are all that the proof of Theorem 1.3 uses |
| Theorem 9.1 | VALID | |
| Section 9.2, (9.1) | VALID | the four numbers enter only there and through Lemma 7.1 |
| (9.2), (9.3), (9.4) | VALID | orders checked exactly, and numerically with explicit constants |
| (9.5), Lemma 9.2, (9.6), Lemma 9.3 | VALID | |
| Lemmas 9.4, 9.5 | VALID | |
| (9.13), (9.14), Lemmas 9.6, 9.7 | VALID | |
| Lemma 9.8 | VALID | |
| Section 9.8, (a) to (c), Lemma 9.9 | VALID | |
| Proposition 9.10, Lemma 9.11 | VALID | |
| Remarks 9.12, 9.13 | VALID | |
| New sentences in the abstract and in Sections 1, 8, 10 | correct, wording: issues 1 to 4 | |

## 2. Section 9, step by step

Equation numbers are those of the PDF. I went through the points of STATUS.md.

**1. Section 9.2.** Q enters in (2.6), (3.2), (3.3) and in the count z_j ("at most two indices"), K only in (3.4), ϱ in (3.5) and in 4r + 2ϱ ≤ ½ for Lemma 3.1(iv), |E| in (2.1) and in Lemma 3.1(iii). (3.4) needs exactly 2K/H ≥ (C₁+2+log(32/κ))²/r, which is (9.1). Lemma 5.1 uses none of the four numbers. The proof of Proposition 7.2 uses w₀ = Kn only through (3.4). Correct.

**2. Order of the constants.** Every inequality "for large Z" has the form X/Y ≤ C·Z^z β^b 𝓛^l (log Z)^k with z < 0 and b > 0, or b = 0 and l ≤ 0. I checked all of them (23) in this form with exact exponents, and all in the exact printed form with A = 316, explicit C_*, C₁₁ and C₉ = C₁₀ = 1, 10⁴, 10⁸, for β from ½ to 10⁻⁸: they hold for all tested Z from 10³⁵, 10³⁹, 10⁴³ on. n₁(β)β⁸ stays bounded. C₉, C₁₀, C₁₁ do not depend on Z; C₁₁ = max{32, 4(C₁+1), C₁+4} is enough. Two inequalities have no room in the power of β: DMηθ² against βM (Lemma 9.6) and m₀DMθ⁻¹log(A/ε) against κM (Lemma 9.8). This agrees with Remark 9.13.

**3. Lemma 9.4.** With Δ = Q^{1/8}δ_{l+1}: δ_{l′−1}/Δ = Q^{l′−l−2−1/8}, δ_j/Δ = Q^{j−l−9/8}, Δ ≤ C₂Q^{l−j−17/8}. The ranges cover all τ; for l = 1 > j only the last part is used, and there Δ^{1/4} ≤ 1. For i = j−l″ with l″ ≤ l+1 the difference P_i − P_{j−l′} costs the factor 2, because l′ ≥ l+1. Correct.

**4. Lemma 9.5.** Lemma 9.4 is used with i = j−l, which is in the range. W δ = Q^{−1/8}M; the number of terms times log(A/ε) is at most ½·2^l DM because θ ≥ Z𝓛 and DM ≥ Zβ⁻¹. Correct.

**5. Lemma 9.6.** Step 1: 10DM + 2DM terms. Step 2: 0.04y from Lemma 2.3, 2ζ ≤ 2σ/(100(2C₁₁+1)D); the density is ζ²/8, so |S′+[−R,R]| ≤ (16/ζ²)η₁δ₂ and η = 4η₁/ζ². The points s+v lie in Ω, because 4δ₂ ≤ r/2 and u ≥ 5r/2. Step 3: DMηθ² ≤ (C/Z)βM with the exponents −1−4+14−8 = 1 of β and 1+2−9+6 = 0 of 𝓛. The power 14 of [ZO] is not used here; the −14 of 𝓛 in x₁ is 9 + 5 from η₁ and η₂.

**6. Lemma 9.7.** For |v| ≥ 2: ¾ξ > 2w_{j−1} since Q^{1/2} > 8/3, so z_{j−1} + z_j ≤ 5DM, each frequency in at most three F_v; for j = 0 (4.1) gives n ≤ DM. Number: 15DM·5C₀/y ≤ 150C₀D/σ. Correct.

**7. Lemma 9.8.** Not regular: Lemma 9.5. Regular: d = Q^{1/8}M/w, ξδ_* = Q^{3/8}M, Wδ = (5/4)Q^{−1/4}M, and y/2 ≥ σM/4 = 2κM. The bad part of the union is at most εΣ|𝓘_t| ≤ 2ε|U|. Correct.

**8. Section 9.8.** (a), (b), (c) are correct, also if b − 1 = j_* and if b = J. Lemma 9.9: z_{j_*} is contained in Σ_a, so only i = 1, 2 are added: 3DM_{j_*}. m ≤ (C/Z)M_+, so mη₂ ≤ 1. The contradiction argument uses u_{j_*}(t) > μ. In Step 5 only M_{j_*} ≥ 1 is needed, because Q^{3/8} is larger than every power of Z/β.

**9. Proposition 9.10.** μ − ℓ_j ≤ ℓ_* + κΣ_j ≤ ℓ_* + g_j/8; for a critical j ≥ a: y ≥ (7/8)σM_j − ℓ_*; (1−2ε)^{N+1} ≥ ¾; ¾·η₂ϱ/6 = Z⁻⁸β²¹𝓛⁻¹⁴/8 > x₁ because Z > 8. If a = j_*, then a = b − 1 and M_{j_*} ≥ M_*. Correct.

**10. Lemma 9.11.** (3/2 − 1/16 − 1 − 1/16)βn = (3/8)βn, density ζ²/4, dist = r/2 ≥ κ₀|𝓙|. Correct.

**11. Theorem 1.4, Corollary 1.5.** 21·(2/3) = 14, β ≥ x, β^{−16}x → 0 (power 5/21). In Case 2 of the proof of Theorem 1.3 also ψ ≥ const on (1/20, 1/10] is used; this follows from the third property. Remark 9.12(b): |E ∪ E′| ≤ 2x. Correct.

## 3. The two inequalities of `paper/zygmund-exponent-one`

Compared with version 1.2 (md5 2372de6a7cd35f1a8b329c0268a35b2c).

- **Theorem 1.4** there: p ∈ 𝓔_n, W a bounded interval, H ⊂ 5W, |H| ≤ ϱ|5W|, 0 ≤ ϱ ≤ 1/100, loss exp{C(nϱ+1)log¹⁴(en)}. (9.6) is this statement with 𝓙 = 5W, 𝓙′ = W. The passage to 𝓔*_m by locally uniform limits is correct. It is used once (Lemma 9.9, Step 4) with η = η₂ = 1/(ZM_+) ≤ 1/100 and m ≤ M_+; the interval is [t−δ₂/5, t+δ₂/5]. Hypotheses satisfied.
- **Proposition 4.3** there: P ∈ 𝓔*_q, 0 < κ ≤ ¼, cells of length β ≤ κ|J|/16 with disjoint interiors, |B| ≤ v|J|, v ≤ ½, |P| ≤ 1 on J∖B, bound C₁(log(eq) + T + qvT²/κ) for dist(x₀, ∂J) ≥ κ|J|. Lemma 9.3: h′ = |𝓙|/⌊|𝓙|/h⌋ lies in [h, 2h), h′ ≤ κ₀|𝓙|/16, the cells that meet S lie in S+[−2h, 2h], and T ≤ 1.65𝓛_h because 𝓛_h ≥ log 128. It is used twice: Lemma 9.6 (κ₀ = ¼, |𝓙| = 4δ₂, h = R/3) and Lemma 9.11 (κ₀ = r/2, |𝓙| ≥ ½, h = R/3). Hypotheses satisfied in both cases.
- There is no circle: the other paper quotes this one only in its Sections 1.4 and 8.2 (remarks), not in proofs.

## 4. Issues (exact old and new text)

Fatal: none. Major: none. Every old text occurs exactly once in main.tex; with all new texts the paper compiles without warnings, 27 pages, no number changes.

**1a.** Minor (credit). Section 2.1, second paragraph, line 186. In version 1 this inequality was only mentioned; now the proof of Theorem 1.4 needs it. The introduction of [Er] says: the factor 2n is due to G. Kós (Acta Math. Hungar. 119 (2008), for all exponents with nonnegative real part), and the factor πn/2 to S. Denisov.

Old:

```latex
and the Nikolskii-type inequality $\sup_I|P|\le\frac{\pi n}2(\int_I|P|^2)^{1/2}$ of Erd\'elyi \cite[Theorem~2.3]{Er}. One could quote these results.
```

New:

```latex
and the Nikolskii-type inequality $\sup_I|P|\le\frac{\pi n}2(\int_I|P|^2)^{1/2}$ \cite[Theorem~2.3]{Er}. (By the introduction of \cite{Er}, this is due to K\'os with the factor $2n$ and to Denisov with the factor $\frac{\pi n}2$.) One could quote these results.
```

**1b.** Minor (credit). Section 1.1, after Corollary 1.5, line 116. Goes with 1a.

Old:

```latex
and for $n\le C(x)$ an inequality of Erd\'elyi.
```

New:

```latex
and for $n\le C(x)$ a known inequality of Nikolskii type \cite[Theorem~2.3]{Er}.
```

**1c.** Minor. Section 9.11, proof of Theorem 1.4, line 1222. Goes with 1a. The reader has seen in Section 2.1 that Corollary 2.2 replaces the quoted inequality. Here it does not: n < C'β^(−8) gives n²x ≤ 2/π², but n³x can be of the order β^(−24)x, which tends to infinity as x → 0.

Old:

```latex
The inequality of Erd\'elyi that was quoted in Section~\ref{sec:nazarov} gives
```

New:

```latex
We use the Nikolskii-type inequality that was quoted in Section~\ref{sec:nazarov}; Corollary~\ref{cor:nik} is not sufficient here, because of its factor $n^{3/2}$. It gives
```

**2.** Cosmetic. abstract, last four sentences, line 48. The last two sentences describe only the first part, but they follow the sentence on the second part. In the second part the set keeps almost all of its measure at the critical scales. (Contains the change of 1a for the abstract.)

Old:

```latex
This second part uses, in addition, two inequalities from a companion paper and an inequality of Erd\'elyi. We filter $P$ around a point of the frequency axis, scale by scale; the number of scales is not bounded. We show that the set where the filtered sum exceeds a suitable level keeps its measure at all scales except for a bounded number of them, and that at these scales it keeps a fixed proportion.
```

New:

```latex
This second part uses, in addition, two inequalities from a companion paper and a known inequality of Nikolskii type. In both parts we filter $P$ around a point of the frequency axis, scale by scale; the number of scales is not bounded. We show that the set where the filtered sum exceeds a suitable level keeps its measure at all scales except for a bounded number of them. At these scales it keeps a fixed proportion in the first part, and almost all of its measure in the second part, except for one initial stage.
```

**3.** Cosmetic. Section 8, before Proposition 8.2, line 759. Theorem 1.4 alone has the factor Cn; the statement for all n is Corollary 1.5, which needs Proposition 8.2, too.

Old:

```latex
For all $n$ this will follow from Theorem~\ref{thm:power}; the proof for small $n$ is elementary, and it is used in the proof of Corollary~\ref{cor:uniform}.
```

New:

```latex
For all $n$ this is Corollary~\ref{cor:uniform}, which will follow from this proposition and Theorem~\ref{thm:power}.
```

**4.** Cosmetic. Section 10.2, line 1265. Theorem 1.4 of [ZO] assumes that the density of the removed set is at most 1/100, that is, |X| ≤ 1/50 here.

Old:

```latex
for all $f\in\cE_n$ and all measurable $X\subset[-1,1]$ with $|X|\le\frac12$. Because of the logarithms this alone
```

New:

```latex
for all $f\in\cE_n$ and all measurable $X\subset[-1,1]$ with $|X|\le\frac12$; for $|X|>\frac1{50}$ this already follows from \eqref{eq:N}. Because of the logarithms this alone
```

### Outside the paper

Compiled in copies with these changes: the sheet has 14 pages, the paper `zygmund-exponent-one` 24 pages, no warnings.

**S1.** Cosmetic. sheet N234, "A power rate", (a), line 214. The paper proves 4βn (Theorem 9.1).

Old:

```latex
then $\ \sup_I|P|\le e^{5\beta n}\sup_{I\setminus E}|P|$.
```

New:

```latex
then $\ \sup_I|P|\le e^{4\beta n}\sup_{I\setminus E}|P|$.
```

**S2.** Cosmetic. sheet N234, "A linear rate at the centre", line 346. As issue 4.

Old:

```latex
(problem N133; \texttt{paper/zygmund-exponent-one}, Theorem~1.4). Because of the logarithms this alone
```

New:

```latex
(problem N133; \texttt{paper/zygmund-exponent-one}, Theorem~1.4; for $|X|>\frac1{50}$ by Nazarov's theorem). Because of the logarithms this alone
```

**Z1.** Minor. `paper/zygmund-exponent-one/main.tex`, line 171. The old Section 9.2 is Section 10.2 in version 2. I found no other pointer to the old Section 9 in the papers and sheets of the repository.

Old:

```latex
\cite[Section~9.2]{Iv5}
```

New:

```latex
\cite[Section~10.2]{Iv5}
```

**Z2.** Minor. the same paper, bibliography, [Iv5], line 1161. Goes with Z1.

Old:

```latex
\emph{Tur\'an's lemma with a small exceptional set}, preprint, 2026.
```

New:

```latex
\emph{Tur\'an's lemma with a small exceptional set}, companion preprint, version~2, December 2026.
```

STATUS.md says 17 references; there are 18 (all cited). After the merge the three places on pending audits on the sheet (lines 46, 240, 464) have to be changed.

## 5. Introduction, abstract, Section 10, credits

**Abstract and Section 1.1.** All new sentences follow from Theorem 1.4, Corollary 1.5, (1.4) and (1.6). "Optimal, up to a constant" is claimed only for the sup norm; correct, since the example in the proof of (1.6) gives nothing for a fixed q < ∞. "The proofs of Theorems 1.1 and 1.3 do not depend on that section": correct.

**Section 1.2.** As powers of |E| the rates of the older papers have the exponents ½, ⅓, ⅓, 1/6 and 1, all larger than 1/21; the comparison is correct. The clause on Corollary 1.5 in "The rate for all n" is correct.

**Sections 1.3, 9.1.** The descriptions of the two kinds of steps agree with the proofs.

**Section 8.** The new last sentence after Proposition 8.2 is correct: Cn/log(1/x) ≤ 4βn if x ≤ e^(−C/(4β)).

**Section 10.1.** 2√x ≤ log((1+√x)/(1−√x)) ≤ B_∞(x) ≤ Cx^(1/21)(log(e/x))^(2/3) for 0 < x ≤ ½: correct; the lower bound comes from (1.4) for every x in (0,1). The deleted sentences of version 1 were no longer true or no longer needed.

**Section 10.2.** x^(1/3) is better than x^(1/21); correct. For |X| ≤ ½ see issue 4.

**Sources.** [Er, Theorem 2.3] opened (arXiv:1602.02315): exactly the inequality that is used, for all sums with real frequencies on [0,1]. [ZO]: Section 3; I also derived Proposition 4.3 there and its Lemmas 4.1 and 4.2 again (correct), but not the proof of its Theorem 1.4. [Na93, Theorem 1.5] is used as in version 1.

**Sheet N234.** Header, first theorem with its history, "A power rate", "Checks", "Known and new" and the two open points were compared with the paper: correct; S1 and S2 make two of them exact. "In (b) ... the L^q norms are possible as well" is true for all n; the paper proves it only for n ≥ Cβ^(−8), see O2.

**Formal points.** First page, author field and acknowledgment sentence as prescribed; no other names of companies or products, no e-mail address; 27 pages, no warning in my build; the frozen file is the file on the branch.

## 6. Optional

**O1.** end of Remark 9.12, line 1242. The condition on n in Theorem 9.1 can be weakened to the natural order (up to a logarithm).

Old:

```latex
Hence for the $L^q$ norms the rate for fixed $x$ and $n\to\infty$ is at most $Cx^{1/21}(\log\frac ex)^{2/3}$, too.
```

New:

```latex
Hence for the $L^q$ norms the rate for fixed $x$ and $n\to\infty$ is at most $Cx^{1/21}(\log\frac ex)^{2/3}$, too.

(c) In Theorem~\ref{thm:P} the condition $n\ge C\beta^{-8}$ can be replaced by $n\ge C\beta^{-1}\log\frac e\beta$, if $c$ is made smaller. Indeed, if $n<C'\beta^{-8}$, then $n^2|E|\le C'^2c\,\beta^5\le\frac2{\pi^2}$ for small $c$, and as in the proof of Theorem~\ref{thm:power} we get $\sup_I|P|\le\frac{\pi n}{\sqrt2}\sup_{I\setminus E}|P|$. The factor is at most $e^{4\beta n}$ if $n\ge C\beta^{-1}\log\frac e\beta$. For small $\beta$ a condition $n\ge c'/\beta$ is necessary, by the example after Proposition~\ref{prop:small}.
```

**O2.** Remark 9.12(b), last sentence (compatible with O1), line 1242. The sheet says that part (b) of its theorem holds for the L^q norms, too. This is true; here is the statement for all n.

Old:

```latex
and $\int_I|P|^q\le m^q+x\sup_I|P|^q\le2e^{4\beta nq}m^q$.
```

New:

```latex
and $\int_I|P|^q\le m^q+x\sup_I|P|^q\le2e^{4\beta nq}m^q$. In the same way Theorem~\ref{thm:power}, and \eqref{eq:N} for $\frac14<x\le\frac12$, show that the inequality of Theorem~\ref{thm:power} holds for the $L^q$ norms, for all $n\ge1$, if the factor $Cn$ is replaced by $4^{1/q}Cn$.
```

Proof of O1: n²|E| < C'²β^(−16)·cβ²¹ = C'²cβ⁵; log(πn/√2) ≤ 4βn for n ≥ Cβ^(−1)log(e/β). For the necessity take n = ⌊1/(6β)⌋ and E₀ as in Section 8: |E₀| ≤ 5e^(−1/(96β)), which is smaller than cβ²¹(log(e/β))^(−14) for small β, and the quotient is at least 2 > e^(4βn).

Proof of O2: for x ≤ ¼ the set E ∪ E′ has measure at most 2x ≤ ½, so sup_I|P| ≤ K x^(−1/q) m with K = Cn·exp{C x^(1/21)(log(e/x))^(2/3) n} ≥ 1, and ∫_I|P|^q ≤ (1 + K^q)m^q. For ¼ < x ≤ ½ the set where |P| > 4^(1/q)m outside E has measure less than ¼, and (1.3) gives sup_I|P| ≤ (4A)^n 4^(1/q) m.

**O3.** `paper/zygmund-exponent-one`, Section 1.4, says that this paper "would give only the exponent 2" in its Section 3. This is true for Theorem 1.1. With Theorem 1.4 of version 2 (exponent of the order n^(20/21) at density 1/n) the same reduction would give 41/21, up to logarithms. A dated note is possible, not necessary.
