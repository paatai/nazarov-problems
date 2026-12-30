Curated by Paata Ivanisvili

# Hostile audit no. 2 of the paper on N233 (`paper/random-spectra-zygmund`) and of the sheet

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 5 in the paper, 3 on the sheet. Cosmetic: 5 in the paper, 2 on the sheet. No fix changes a theorem, a constant or a proof.

- `main.tex` md5 `e164e54be48f4cc250afd6f5dd9c2c49` (version 2.0, 34 pages); sheet `problem.tex` md5 `bd46eaf591235385fa4c448e193e142e`. Both files are unchanged in commit 7e9db6b9a.
- Started 19:10 PT, finished 19:43 PT, 29 December 2026. All proofs were read twice and rederived. Not read: `n233_AUDIT_paper_1.md`.
- All replacement texts below were put into a copy: each old text occurs exactly once; the copy compiles (34 pages, sheet 7 pages) without warnings of LaTeX or hyperref.

## 1. Statements

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1, Corollary 1.2 | VALID | explicit F and probability 1−n^{−α} for every n included; C depends on p, α only |
| Theorem 1.3 (dimension bound), with the bounds for M, ε, n_0 | VALID | Sections 6.1–6.7 |
| Theorem 1.4, Theorem 1.5 | VALID | Sections 5, 9 |
| Theorem 1.6 | VALID | given Nazarov's Corollary 3.5′, which is quoted correctly |
| Theorem 1.7 | VALID | the remark after it is wrong as printed, issue 1 |
| Proposition 1.8 | VALID | Section 11.1; last paragraph: issue 10 |
| Lemmas 2.1–2.5 | VALID | 2.2 and 2.3 also tested numerically |
| Lemmas 3.1, 3.2, 3.3 (new) | VALID | n_0 in 3.3 depends on p only |
| Proposition 4.1, Lemmas 4.2, 4.3 (new proofs), Remark 4.4 | VALID | ε, C, c_1 do not depend on M |
| Proposition 5.1, Corollary 5.2 | VALID | |
| Lemmas 6.1 (new proof), 6.2, 6.3, 6.4, Remark 6.5 | VALID | |
| Proposition 7.1 (new proof), (7.1), Section 7.1 | VALID | |
| Theorem 8.1 (quoted), Proposition 8.2 | VALID | |
| Lemma 9.1, (9.6), Section 9.3 (new proofs) | VALID | q = 2+2(1−p)/(31−p) confirmed |
| Section 10.1, Lemmas 10.1–10.11 | VALID | 10.6(a): cosmetic issue 6 |
| Section 11.2 | VALID | |
| Sheet, theorem, quantitative form, Steps 1–3, open points | VALID WITH FIX | S1–S5 |

## 2. The points named in the task

**Quantifiers, Theorem 1.3 → Proposition 7.1 → Theorem 1.1.** q and B come from Theorem 1.5 with α+1, so they depend on p and α. For every m Theorem 1.3 (with m/2 and α+1) gives M(m), ε(m), n_0(m), which depend on m, p, α. Its event contains "there are Z and U", so Z and U may depend on A_n. Proposition 7.1 is deterministic: c(m) depends on M, ε, m only, and f and E are arbitrary, also dependent on A_n and on each other. All measures at once: only m = 2^{−j} with n_0(2^{−j}) ≤ n are used; there are at most log n of them because n_0(m) ≥ e^{1/m}, and n^{−α−1}(1+log n) ≤ n^{−α}. For the other m we have n < exp(exp(Cm^{−C})), and Lemma 2.3 gives the same form of F. For x ∈ (0,1] the least j ∈ ℕ with 2^{−j} ≤ x satisfies x/2 ≤ 2^{−j}, also for x > 1/2. So F is fixed before n, A_n, E and P. Correct.

**Explicit F (Section 6.7, (7.1)).** M and N_δ are at most exp((2/m)^C), so log n_0 is at most exp((2/m)^C). The factor (10M/m)^{M+1} and log(1/t) ≈ 4^M are at most exp(exp(Cm^{−C})). This gives three exponentials in F. Correct.

**Order of the parameters.** M is chosen after H and θ. This is allowed because C_δ and C_*(m/2) do not depend on M; M enters Section 4 only through the nets, that is, through n_0.

**Theorem 1.6.** The statement was compared with the author's file of Nazarov's paper (§3.1, §3.3, §3.4): the class EP_loc, the constant (A l³μ(Ẽ)²/ν²)^{2l}, the direction of the shift and the two side conditions τ ≤ 1, μ(Ẽ) < 1 agree. In Proposition 8.2 all hypotheses are checked, also ν > 0 and κ > 0.

**Theorem 1.7.** Second complete reading of Sections 10.2–10.9: X_j and Y″ are determined by their codes; the functions Z_c do not depend on A; Lemma 10.2 is applied only to φ′ ∈ 𝒮_ε; the order K, i_0, κ, δ_1, ε, M is consistent; 4δ_0 < 5δ_0.

## 3. Issues in the paper (no fatal, no major)

**1 (minor).** *after Theorem 1.7, line 170.* The sentence "the compressions … by such functions are compact, uniformly in n and φ" is not proved, and it is false for p > 1/2 if "such functions" means the class with a fixed ε. Theorem 1.7 gives for every δ an ε(δ). Example: φ = 2ε cos 2πx has |φ| ≤ 1 (ε ≤ 1/2) and coefficients ≤ ε. Every maximal run of at least two consecutive integers in A_n gives an eigenvalue ≥ ε, and for p > 1/2 the number of these runs tends to infinity (about n^{2p−1}). Replace
```latex
So the compressions to $L^2_{A_n}$ of the multiplications by such functions are compact, uniformly in $n$ and $\varphi$. If $R(A_n)$ is bounded, this follows
```
by
```latex
So the compression to $L^2_{A_n}$ of the multiplication by $\varphi$ is the sum of an operator of rank less than $2M$ and of an operator of norm at most $\delta$, uniformly in $n$ and $\varphi$; here $\eps$ and $M$ depend on $\delta$. If $R(A_n)$ is bounded, this follows
```

**2 (minor).** *abstract, line 62.* "is given explicitly": the number C = C(p) in (1.1) is not computed; the paper proves only that it exists. The same applies to the sheet (S1, S4). Replace
```latex
which depends only on $p$ and is given explicitly, such that with probability tending to $1$
```
by
```latex
which depends only on $p$ and is explicit up to one constant, such that with probability tending to $1$
```

**3 (minor).** *Section 1.2, line 115.* Not exact for Fournier. His Theorem 2 (with Remark 7) is for uniformizable Λ(2)-sets whose gaps tend to infinity, and this class does not contain all Λ(q)-sets. The theorem for all uniformizable Λ(2)-sets is Hare's Theorem A. Fournier's Theorem 1 is the characterization by uniform integrability. Nazarov (1993, §3.4) quotes Miheev's theorem already under this condition. (Sources opened: Fournier 1987, Hare 1988, Nazarov 1993.) Replace
```latex
Fournier \cite{Fo} and Hare \cite{Ha} extended this to larger classes of spectra.
```
by
```latex
Hare \cite{Ha} proved this for all uniformizable $\Lambda(2)$-sets. By Fournier \cite[Theorem~1]{Fo} these are the spectra for which the functions $|f|^2$ with $\|f\|_2\le1$ are uniformly integrable; all $\Lambda(q)$-sets with $q>2$ belong to this class, and in \cite[\S3.4]{N93} Miheev's theorem is quoted for the whole class.
```

**4 (minor).** *Section 1.2, line 117.* The number c is not explained. In [RS, Theorem 1.6] the admissible number of arcs is κ(m,n), so c depends on μ(E′), too. Replace
```latex
where $D\in\N$ and $E'$ is a union of at most $c\,n^{1-p-\eps}$ arcs; by the same paper
```
by
```latex
where $D\in\N$ and $E'$ is a union of at most $c\,n^{1-p-\eps}$ arcs, with a number $c>0$ that depends on $p$, $\eps$ and $\mu(E')$; by the same paper
```

**5 (minor).** *Section 1.5, line 194.* [RS] assumes 1/2 < p < 1 throughout; here 0 < p < 1 is allowed. (In Section 1.3 the same restriction is stated for [RS, Proposition 1.5].) Replace
```latex
this power is sharp if $2/(1-p)$ is not an integer \cite[Theorem~1.8]{RS}
```
by
```latex
this power is sharp if $\frac12<p<1$ and $2/(1-p)$ is not an integer \cite[Theorem~1.8]{RS}
```

**6 (cosmetic).** *Section 10.7, line 1275.* Lemma 10.6(a) is stated for sets A with ‖h‖_q ≤ B‖h‖_2. Here it is used for an arbitrary A′ ⊂ [n], because the functions Z_c must be defined for all codes before A is chosen. This is allowed, since the proof of the lemma does not use the condition, but it has to be said. Replace
```latex
We put $Z_c=X_j$; then $\|Z_c\|_2\le15$ by Lemma~\ref{lem:X}(a).
```
by
```latex
We put $Z_c=X_j$; then $\|Z_c\|_2\le15$ by Lemma~\ref{lem:X}(a), whose proof does not use the condition $\|h\|_q\le B\|h\|_2$ (we do not assume it for $A'$).
```

**7 (cosmetic).** *Section 1.7, line 202.* Section 10 is not independent of Section 2: it uses (2.1) and Lemma 2.1, and Section 10.1 uses Sections 2.3, 2.4 and 5.1. Replace
```latex
Section~\ref{s:all} is independent of them and contains the proof of Theorem~\ref{thm:all}.
```
by
```latex
Section~\ref{s:all} contains the proof of Theorem~\ref{thm:all}, which uses only Section~\ref{s:prelim}, and a second proof of the first part of Theorem~\ref{thm:dim}.
```

**8 (cosmetic).** *Section 1.6, line 199.* The same point as issue 3. Replace
```latex
is due to Miheev \cite{Mi}, with extensions by Fournier \cite{Fo} and Hare \cite{Ha}.
```
by
```latex
is due to Miheev \cite{Mi}, see also Fournier \cite{Fo} and Hare \cite{Ha}.
```

**9 (cosmetic).** *title of Section 9, line 944.* hyperref warnings (mathematics in a bookmark). Replace
```latex
\section{A uniform $\Lambda(q)$-estimate for one exponent $q>2$}\label{s:lambdaq}
```
by
```latex
\section{\texorpdfstring{A uniform $\Lambda(q)$-estimate for one exponent $q>2$}{A uniform Lambda(q)-estimate for one exponent q>2}}\label{s:lambdaq}
```

**10 (cosmetic).** *Section 11.1, last paragraph, line 1409.* The conclusion is stated for all ℓ < (2+α)/β. If 2/β is an integer, the case ℓβ = 2 is missing. The same second moment estimate covers it: then E X is bounded below and P(X ≠ 0) ≥ c. Replace
```latex
For fixed $\ell$ with $\ell\beta>2$ the set $A_n$ contains a progression with $\ell$ terms
```
by
```latex
For fixed $\ell$ with $\ell\beta\ge2$ the set $A_n$ contains a progression with $\ell$ terms
```

## 4. Issues on the sheet

The theorem, the quantitative form, Steps 1–3, "A second proof", "What remains open" and the earlier results (i)–(x) agree with the paper and with the companion papers.

**S1 (minor).** *header, line 41.* See issue 2. Replace
```latex
The paper gives an explicit, but very small function $F$; the true
order is not known.
```
by
```latex
The paper gives a very small function $F$ that is explicit up to one constant; the true
order is not known.
```

**S2 (minor).** *"Single sets E", line 96.* See issue 3. Replace
```latex
Fournier \cite{Fo} and Hare \cite{Ha} extended it to larger classes of spectra.
```
by
```latex
Hare \cite{Ha} extended it to all uniformizable $\Lambda(2)$ sets; by Fournier \cite[Theorem~1]{Fo} these are the spectra for which the functions $|f|^2$ with $\|f\|_2\le1$ are uniformly integrable.
```

**S3 (minor).** *"State of the checks", line 167.* Out of date: the level 1 reconstruction is complete (B1–B5 PROVED; for B5 with q = 2+(1−p)/16). The same sentence is in STATUS.md, line 5, and in AUDIT.md. Replace
```latex
A second blind reader, who knows only the statements of the theorems (level~1), is still at work.
```
by
```latex
A second blind reader, who knew only the statements of the theorems (level~1), also found complete proofs of all of them (29~December 2026).
```

**S4 (cosmetic).** *Step 3, line 152.* See issue 2. Replace
```latex
All constants can be followed, and this gives an explicit $F$.
```
by
```latex
All constants can be followed, and this gives the quantitative form above.
```

**S5 (cosmetic).** *Step 3, line 153.* The probability is missing. Replace
```latex
for all $E$ with $\mu(E)\ge m$ and all $n\ge\exp(\exp(C m^{-C}))$. \hfill$\square$
```
by
```latex
for all $E$ with $\mu(E)\ge m$ and all $n\ge\exp(\exp(C m^{-C}))$, with probability at least $1-n^{-\alpha}$. \hfill$\square$
```

After the two paper audits these places have to be updated as well: line 42 ("its audit is pending"), line 124 ("not yet checked by a paper auditor"), line 167, last sentence ("not yet audited"), line 211 ("draft, paper audit pending").

## 5. Optional improvements

**o1.** *Section 1.2, line 113.* Nazarov himself used random sets with p < 1/2: at the end of §4.3 of the paper of 1993 he takes independent selectors with P(ξ_k = 1) = k^{−1/2−ε} as sets with R(Λ) < ∞ for which his Theorem 3.6 is nearly sharp (by Mandelbrojt's theorem, already for arcs). Neither the paper nor the sheet mentions this. This is close to the question and deserves one sentence. Replace
```latex
and the answer is yes by Nazarov's theorem. If $p>\frac12$
```
by
```latex
and the answer is yes by Nazarov's theorem. (Random sets of this kind with $p<\frac12$ occur already in \cite[\S4.3]{N93}, where they show that the exponent $2+\eps$ cannot be replaced by a number smaller than $1$, not even for arcs $E$.) If $p>\frac12$
```

**o2.** *Section 1.2, line 113.* R(A_n) = 0 if ⌊n^p⌋ = 1 (for example n = 2). Replace
```latex
If $p>\frac12$, then $R(A_n)\ge cn^{2p-1}$ for all sets with $\lfloor n^p\rfloor$ elements,
```
by
```latex
If $p>\frac12$, then $R(A_n)\ge cn^{2p-1}$ for all large $n$ and all sets with $\lfloor n^p\rfloor$ elements,
```

**o3.** *Section 1.6, line 199.* The results of [IM] and [IJM] on random spectra are for finite abelian groups ([IJM, Theorem 3.7 and Remark 3.9]). Replace
```latex
Uncertainty principles for random spectra and for sets $E$ whose measure is close to $1$ were derived from Bourgain's theorem
```
by
```latex
Uncertainty principles in finite abelian groups, for random spectra and for sets $E$ whose measure is close to $1$, were derived from Bourgain's theorem
```

**o4.** The companion paper [RS] (version 2.1) still says that the question is open. A new version, or a footnote with a reference to this paper, would avoid a contradiction between the two papers.

## 6. Checks, sources, log

**Recomputed by hand, twice:** every inequality between constants in Sections 2–11. Main points: Lemma 4.2: 2^j ≥ (4/9)(j+1)² (equality for j = 2), k_j ≥ 8/β, exponents ¾ = ¼+½. Lemma 4.3: 1/8 (Chebyshev), ¼+¼ (Markov), 3/32 ≥ 1/16, #D_0 ≤ 1024k/(θτ⁴), 9θσ ≤ βk/4. Proposition 4.1: 5(δ/10+δ/10) = δ. Lemma 6.1: 24ε_2, 52ε_2 ≤ 64ε_2. Lemma 6.2: (L+3)/(4L) ≥ 1/(2L), 6η_1^{1/2}+45ε_2 ≤ 7η_1^{1/2}. Lemma 6.3: 12+9 = 21. Lemma 6.4: 3/5 < 1, 6τ²+2√30 τ ≤ 18τ, m/4+m/4, 3η < 4η. Proposition 7.1: 2γ² ≤ γ, 3/7 < 1/2, 4Mγ²/ω, 5λ_i/γ² = λ, 82M²/(λm). Lemma 9.1: 720 = 9·80, 2880·128 < 640³, 20θσ = βk/4. Section 9.3: 1/2 = 1/q_1+(q−2)/q, n^{16·2^j}. Section 10: 98 ≤ 100, 48+2 = 50, 84, 128, 4δ_0 < 5δ_0.

**Programs (evidence only):** relations between the constants for 2000 random parameter sets in exact fractions; random tests of Lemmas 2.2, 2.3, 2.5, 3.1 (Σα_k² ≤ 2.88 found, bound 5), 6.3 (≤ 0.72 found, bound 21), 10.9 (≤ 1.34, bound 84), of the Lipschitz constant 3 in Section 9.2 and of steps (a)–(c) in the proof of Proposition 7.1; the example in issue 1 and the case ℓβ = 2 in issue 10. No contradiction to any lemma.

**Degenerate cases:** n = 1; ⌊n^p⌋ = 1; #A_n < M (then (G) is trivially true and the claim in the proof of Proposition 7.1 is empty for V = L²_A); empty Q, S_0, S_c; 4θσ < 1; s_l < 1; m = 1; M = 1 in Proposition 7.1; m ≥ μ_* in Proposition 8.2. All are covered.

**Literature.** Opened and compared: Nazarov 1993 (author's file, md5 347f6f8b717c4c5e0c658726c2e49bb3: Theorem 1.4, §§3.1–3.4, 4.3), Fournier 1987, Hare 1988 (statements and introduction), [BIK] (Theorem 1.1, Corollary 1.2, remark on Talagrand's method), [JLOV] ((3.16), Theorem 3.9), [IJM] (Theorem 3.7), [PP] (introduction), the companion papers [RS] and [Si], and the sheet of N127 with the verbatim text of Nazarov 1992, p. 122. They are described correctly, except for the points above. The theorem of Bourgain is used only as a remark (Section 9.1); the statement there follows from [BIK, Corollary 1.2] and from [RS, Lemma 7.3]. A search for an earlier uniform result for all sets E found nothing.
**Not opened:** Nazarov's problem page (the archive refused the request; the quotation agrees with [RS] and with the sheet), Bourgain 1989 (only the abstract), Talagrand 1995 and 2006, Miheev 1975, Zygmund 1948, Nazarov 1992 (original), Kleitman–Winston, [BMS], [ST], Christ–Kiselev, Pisier, [IM].

**Formal points:** first page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgment sentence is present; no e-mail addresses, no other product names; no undefined references, all 22 references are cited; no overfull boxes; own compilation gives the same text as main.pdf.
