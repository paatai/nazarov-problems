Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 5 (three in the paper, two on the sheet). Cosmetic: 7.
All theorems, lemmas and constants are correct as printed; no fix changes a statement or a proof. The question of the source is answered as asked: yes, for every p < 1.
Paper: `paper/random-spectra-zygmund/main.tex`, md5 e164e54be48f4cc250afd6f5dd9c2c49 (1490 lines, version 2.0), read together with main.pdf (34 pages, md5 77ee829ea914422deaa98c9308db5488). Sheet: `problems/N233-…/problem.tex`, md5 bd46eaf591235385fa4c448e193e142e.
Paper auditor 1. Started 29 December 2026, 19:10 PT; finished 19:43 PT. The report of the other auditor was not opened. Read: AUDIT.md, INTEGRATION.md, STATUS.md, REVISIONS.md, the hostile audit of route B, the level 1 reconstruction (head and end).

# N233, paper audit 1: "Polynomials with random sparse spectrum on sets of positive measure"

Method: two complete line-by-line readings, every step and every constant derived again by hand; programs only as attempts to refute (Section 6). β = 1−p, v_0 = ⌊1/β⌋.

## 1. Statements

| Statement | Verdict | What decides |
|---|---|---|
| Theorem 1.1, Corollary 1.2 | VALID | Section 3 below (quantifiers); n = 1 trivial, 2^{−7} < 0.01 |
| Theorem 1.3, with the bounds for M, ε, n_0 | VALID | order of the parameters: C_δ, C̄ → H → θ → τ → M; ε(δ), C(δ) of Prop. 4.1 do not depend on M |
| Theorem 1.4 | VALID | (5.5) on 𝒞_n(N_*), Σ_s n^{s−(α+6)s} |
| Theorem 1.5 | VALID | q = 4q_1/(q_1+2) = 2+2β/(30+β) recomputed |
| Theorem 1.6 | VALID, given Theorem 8.1 | log of the constant ≤ exp(Cm^{−C}) |
| Theorem 1.7 | VALID | the parameters K, i_0, κ, δ_1, ε, M can be chosen in this order |
| Proposition 1.8 | VALID | γ = π^{2ℓ−2}/((2ℓ−1)·C(2ℓ−2,ℓ−1)); second moment |
| Lemma 2.1 | VALID | real k; D may be empty |
| Lemma 2.2 (Turán), Lemma 2.3 (interpolation) | VALID | 2+2·4^{v−1} ≤ 4^v; (m/6e)^{2n}·m/2 ≥ (m/20)^{2n+1} |
| Lemma 2.4 | VALID | exponent N−(βv−1)k_0 ≤ −α−2; all symmetric Q at once |
| Lemma 2.5 | VALID | (L_1+1)^{2N} ≤ (3N/κ)^{4N} |
| Lemma 3.1, 3.2, 3.3 (new section) | VALID | 1+4 = 5; 256·2^{βj/2} ≤ 512n^{β/2}; βk/4 = (β/64)2^{j−βj/4}σ ≥ 2K(j+1)σ |
| Lemma 4.2 | VALID | k_j ≥ 8/β pays for the n choices of a; π²/6 < 2 |
| Lemma 4.3 | VALID | S ⊂ A and b ∉ H give (4.5); 9θσ ≤ βk/4; D_0 is determined by S_0, rounded c on S_0, σ, σ′ |
| Proposition 4.1 | VALID | family n^{3(j+1)σ_k}; 5(δ/10+δ/10) = δ; n_0 independent of s and Ψ |
| Proposition 5.1(a), (b), Corollary 5.2 | VALID | v_0 Σ_a\|⟨G(a),w⟩\|² ≤ v_0\|w\|²; truncation (1+T_1)e^{−T_1} ≤ c_2/8; n^{3s}, n^{4s} against n^{−(α+6)s} |
| Lemma 6.1 | VALID | 24ε_2, 52ε_2 ≤ η_1 = 64ε_2; Z disappears after integration over 𝕋 |
| Lemma 6.2 | VALID | 3/(4L) per window; 7η_1^{1/2} ≤ c̄/(4L); L disjoint sets of measure ≥ c′ > 1/L |
| Lemma 6.3 | VALID | (12e°+9)/(θM) ≤ 21/(θM) |
| Lemma 6.4 | VALID | Markov 3/5 < 1; θ = 1/(20LH_2C̄); 3η against 4η |
| Section 6.7, Remark 6.5 | VALID | log n_0 ≤ exp((2/m)^C) |
| Proposition 7.1 with (7.1) | VALID | Section 4 below |
| Theorem 8.1 (quoted) | agrees with the author's source file | Section 5 below |
| Proposition 8.2 | VALID | (G) is used for μ(G_t) ≥ m/2; mean of ψ is m′(1−m′) > m′/(2l) |
| Lemma 9.1, (9.5) | VALID | Tθ²ι³ = 640³α⁵/β³ ≥ 2880·128; 20θσ = βk/4; failure ≤ n^{−20α} for each (σ,T) |
| Lemmas 10.1–10.11, second proof in 10.1 | VALID | X_j and Y″ are functions of the codes; exponent n^{m_0−L} in 10.2 |
| Section 11 (α-dependence of C, other sets) | VALID | n^{2−ℓβ} against n^{−α}; k_0 with 2N |

## 2. Issues and exact replacements

All replacements were tested together in a scratch copy: it compiles without warnings, 34 pages. Each old text occurs exactly once in main.tex.

### In the paper

**P1 (minor), Section 1.7, line 202.** "Section 10 is independent of them" is not correct ("them" = Sections 2–7 and 9). Section 10 uses (2.1) and Lemma 2.1, and Section 10.1 uses Lemmas 2.2, 2.4, 2.5, Section 5.1 and the end of the proof of Proposition 5.1(b).
Old: `Section~\ref{s:all} is independent of them and contains the proof of Theorem~\ref{thm:all}.`
New:
```latex
Section~\ref{s:all} contains the proof of Theorem~\ref{thm:all}, which uses only Section~\ref{ss:random}, and a second proof of the dimension bound, which uses in addition Sections~\ref{ss:turan}--\ref{ss:kernel} and~\ref{s:low}.
```

**P2 (minor), credits to Fournier and Hare, lines 115 and 198.** I opened both papers. Hare (Theorem A) extends Miheev's theorem to the uniformizable Λ(2)-sets and calls this a "formally larger class". Fournier (Theorem 2 and Remark 7) has these sets only under the additional condition that the gaps tend to infinity, so his theorem does not contain Miheev's. "Extended this to larger classes of spectra" says too much.
Line 115, old: `Fournier \cite{Fo} and Hare \cite{Ha} extended this to larger classes of spectra.`
New:
```latex
Hare \cite[Theorem~A]{Ha} extended this to a formally larger class of spectra, the uniformizable $\Lambda(2)$-sets, which Fournier \cite[Theorem~2]{Fo} had treated before under the additional condition that their gaps tend to infinity.
```
Line 198, old: `is due to Miheev \cite{Mi}, with extensions by Fournier \cite{Fo} and Hare \cite{Ha}.`
New:
```latex
is due to Miheev \cite{Mi}; see Section~\ref{ss:known} for the extensions by Fournier \cite{Fo} and Hare \cite{Ha}.
```

**P3 (minor), credit for the method, line 198.** The sentence gives the method to Nazarov alone. Nazarov writes at the beginning of the proof of Theorem 3.6: "Essentially, we shall copy the classical proof due to Zygmund, though some technicalities will differ slightly." Section 1.4 of the paper and the sheet already name both.
Old: `The question is Nazarov's, and so is the method by which the inequality is deduced from a bound for the dimension \cite{N93}.`
New:
```latex
The question is Nazarov's. The method by which the inequality is deduced from a bound for the dimension is due to Zygmund \cite{Zy} and, in its quantitative form, to Nazarov \cite{N93}.
```

**P4 (cosmetic), abstract, line 62.** F is not "given explicitly": the number C(p,α) is not computed.
Old: `which depends only on $p$ and is given explicitly, such that`
New: `which depends only on $p$ and is explicit up to the value of one constant, such that`

**P5 (cosmetic), after Theorem 1.7, line 170.** For a fixed ε the theorem gives nothing for δ′ < δ, so "compact, uniformly in n and φ" is not the exact statement.
Old: `So the compressions to $L^2_{A_n}$ of the multiplications by such functions are compact, uniformly in $n$ and $\varphi$.`
New:
```latex
So the compression to $L^2_{A_n}$ of the multiplication by such a function is the sum of an operator of rank less than $2M$ and an operator of norm less than $\delta$, and here $M$ does not depend on $n$ and $\varphi$.
```

**P6 (cosmetic), Section 1.5, line 194.** Theorem 1.8 of [RS] is stated only for ½ < p < 1 (standing assumption there).
Old: `For the sets $\{x\colon Dx\in I\}$ with an arc $I$ and $D\in\N$ this power is sharp if $2/(1-p)$ is not an integer`
New: `For $\frac12<p<1$ and the sets $\{x\colon Dx\in I\}$ with an arc $I$ and $D\in\N$ this power is sharp if $2/(1-p)$ is not an integer`

**P7 (cosmetic), Section 9.1, line 952.** The same for Lemma 7.3 of [RS]; its proof uses only q < 2/p.
Old: `the details are in \cite[Lemma~7.3]{RS}.`
New: `the details are in \cite[Lemma~7.3]{RS} (stated there for $\frac12<p<1$; the proof works for all $p<1$).`

**P8 (cosmetic), Section 10.7, "The event", line 1275.** Lemma 10.6 is stated for sets A with the condition ‖h‖_q ≤ B‖h‖_2 (Section 10.5), but the bound ‖Z_c‖_2 ≤ 15 is needed for all codes, also for A′ ⊂ [n] without this condition. This is correct, because the proof of Lemma 10.6 does not use the condition. One should say so.
Old: `then $\|Z_c\|_2\le15$ by Lemma~\ref{lem:X}(a).`
New: `then $\|Z_c\|_2\le15$ by Lemma~\ref{lem:X}(a), whose proof does not use the condition $\|h\|_q\le B\|h\|_2$.`

**P9 (cosmetic), title of Section 9, line 944.** The only warnings of the build (5 × "Token not allowed in a PDF string") come from this title. New:
```latex
\section{A uniform \texorpdfstring{$\Lambda(q)$}{Lambda(q)}-estimate for one exponent \texorpdfstring{$q>2$}{q > 2}}\label{s:lambdaq}
```

### On the sheet (`problems/N233-…/problem.tex`)

The mathematics of the sheet (statement, theorem, quantitative form, Steps 1–3, second proof, open questions) agrees with the paper and is correct. The scratch copy with the following changes compiles (7 pages, no warnings).

**S1 (minor), lines 166–167, "State of the checks".** Out of date: `EX/n233_blind_reconstruction.md` has the status COMPLETE; B1–B5 are proved there at level 1 (B5 with q = 2+(1−p)/16, no quantitative form of F). I read its head and its end, I did not check it.
Old: `A second blind reader, who knows only the statements of the theorems (level~1), is still at work.`
New:
```latex
A second blind reader, who knew only the statements of the theorems (level~1), also wrote complete proofs of all of them, by a partly different route (finished on 29~December 2026); these proofs have not been checked by another reader.
```
The same correction is needed in `AUDIT.md` (lines 5, 21, 31, 115), `INTEGRATION.md` (head, (d)–(f)) and `STATUS.md` (first line). State of the branch at 19:43 PT (commit 7e9db6b9a): paper, sheet and `AUDIT.md` unchanged; the reconstruction is there under the name `blind_reconstruction_1.md`, while `AUDIT.md` (line 21) calls it `blind_reconstruction_A.md`. When both paper audits are built in, also change lines 42, 124, 167 (last sentence) and 211 of the sheet ("audit is pending", "not yet checked").

**S2 (minor), lines 95–96.** Same point as P2.
Old: `Miheev \cite{Mi}; Fournier \cite{Fo} and Hare \cite{Ha} extended it to larger classes of spectra.`
New:
```latex
Miheev \cite{Mi}; Hare \cite[Theorem~A]{Ha} extended it to a formally larger class of spectra (the uniformizable $\Lambda(2)$ sets), which Fournier \cite[Theorem~2]{Fo} had treated before for gaps that tend to infinity.
```

**S3 (cosmetic), lines 41 and 152.** Same point as P4.
Line 41, old: `The paper gives an explicit, but very small function $F$; the true` New: `The paper gives a very small function $F$ of an explicit form (up to the value of one constant); the true`
Line 152, old: `All constants can be followed, and this gives an explicit $F$.` New: `All constants can be followed, and this gives the form of $F$ stated above.`

## 3. The chain Theorem 1.3 → Proposition 7.1 → Theorem 1.1, with all quantifiers

p and α are fixed. Every step was derived again; there is no gap and no circle.

1. *One Λ(q) event for each n.* Theorem 1.5 with α+1 gives q = q(p) and B = B(p,α). (7.6) holds for every n with probability ≥ 1−n^{−α−1}; for n < n_0 one takes B ≥ n_0^{1/2}.
2. *For each m.* Theorem 1.3 with (m/2, α+1, q, B) gives M(m), ϵ(m), n_0(m), which depend only on m, p, α. For n ≥ n_0(m) the event "(7.6) holds and A_n ∉ 𝒢_m" has probability ≤ n^{−α−1}. The class 𝒢_m asks for μ(Z) ≥ m/2, and this is the measure for which Theorem 1.3 is used.
3. *Deterministic part.* Proposition 7.1 gives c(m) from M(m), ϵ(m), m alone; it holds for all f ∈ L²_{A_n} and all E with μ(E) ≥ m at once. (7.4) and (7.1) give c(m) ≥ exp(−exp(exp(Cm^{−C}))): log(1/t) ≤ log(4M/m)+2·4^M log(8/m), and (10M/m)^{M+1} has a logarithm ≤ exp(Cm^{−C}).
4. *All measures at once.* For given n only j ∈ 𝒥(n) = {j : n_0(2^{−j}) ≤ n} are used. Since n_0(2^{−j}) ≥ exp(2^j) ≥ e^j, #𝒥(n) ≤ log n, and the total failure probability is ≤ n^{−α−1}(1+log n) ≤ n^{−α}, for every n ≥ 1.
5. *The good event* "A_n ∈ 𝒢_{2^{−j}} for all j ∈ 𝒥(n)" concerns A_n only. On it E and P are arbitrary, so they may depend on A_n. C (and F) is fixed before n: it comes from (7.4), (7.5) and step 6.
6. *Remaining measures.* If j ∉ 𝒥(n) then n < n_0(2^{−j}) ≤ exp(exp(Cx^{−C})), and Lemma 2.3 (all of L²_{[n]}, no probability) gives (x/20)^{2n+1} ≥ exp(−exp(exp(C′x^{−C′}))). The case x = 1 (j = 1) is included.

*Where Z, which may depend on A_n and f, is removed in the proof of Theorem 1.3.* Probabilistic statements are applied only to ū ∈ 𝒰_s and to Y_l, Z* ∈ 𝒴_s; these families are fixed by n, M, τ, L, 𝒯. Z enters only through μ(Y_l), μ(Z*) ≥ m/2 and through integrals of nonnegative functions over Z. The order of the choices is C_δ, C̄ → H, H_1, H_2 → θ, 𝒯 → τ → M → n_0. It has no circle, because C(δ) = (α+8)/c_1 and ε(δ) do not depend on M (M enters Section 4 only through nets, that is, through n_0).

## 4. Proposition 7.1, derived again

With λ_i = Q^iψ(λ): λ_I = tλ/245, γ_I² = t/49.
(a) The average of P_{V_y} is the diagonal part of P_V; ϱ_a−ϱ_a² ≤ γ² gives dist(ϱ_a,{0,1}) ≤ 2γ² ≤ γ; then ½t^{1/2} ≤ 3γ ≤ (3/7)t^{1/2}, a contradiction. (b) On Z−y outside of Z_{i+1}: Σ|h_j|² > 2Mγ²/ω, so the loss is ≤ ω/2+ω/2. (c) (P−P′)² = P(1−P′)P+(1−P)P′(1−P); N_{V′} ≤ 5λ_i/γ² = λ. Final measure ≥ m−Mω = 3m/4 ≥ m/2. (7.1): with x = M/m ≥ 1, b+log(1/ω)−log(1/t) ≤ 81.5x²+5.5+2x^{1/2} ≤ 100x². The case M = 1 (no step) and the case #A < M (then the hypothesis of the claim fails at k = #A, because d ≡ 0) are covered. No Λ(q) condition is used. The connectedness of 𝕋 is used once (choice of y) and in Lemma 2.2.

## 5. Quoted results, literature, abstract

*Theorem 8.1.* Compared with the author's English source file of the memoir (`paper.tex`, 28 December 1992, archived 22 March 2023, md5 347f6f8b717c4c5e0c658726c2e49bb3): Corollary 3.5′ is lines 3889–3900, the definition of EP^n_loc(τ,κ) lines 2916–2930, the conditions τ ≤ 1 and μ(E) < 1 lines 3827–3835. The statement in the paper is the same (l = n, A_0 = A‴), also the exponent 2n and the factor μ(Ẽ)². In Section 8 the hypotheses hold: τ = σ/l ≤ 1, μ(Ẽ) = 1−m′ ∈ (0,1), ν = ψ(σ) = m′/(2l) > 0, κ > 0 because of η. The choice of σ and the iteration are those of Nazarov's proof. A second complete proof of the spreading lemma is in Nazarov–Nishry–Sodin, arXiv:1301.0529, Lemma 2.3, Appendix C (exponent 2n+1).
Also compared in this file: Theorem 1.4 (constant 14/μ(E)), Theorem 3.6 (exponent 2+ε), Zygmund 1948 (constant depends on E and Λ), the open question on unions of two spectra (§3.4). All are quoted correctly.

*The question.* Compared with two captures of the web page: verbatim, with the original spelling. The case ½ < p < 1 and the probability 0.99 are answered by Corollary 1.2, for every n.

*Bourgain's theorem (Section 9.1).* Talagrand 1995, (2.7): bound for the expectation, independent selectors: as quoted. Jung–Langowski–Ortiz–Vu, (3.16) and Theorem 3.9: as quoted. Burstein–Iosevich–Krause, Corollary 1.2, the remark on Talagrand's method and the union bound over update histories with a potential: as quoted. Iosevich–Jaming–Mayeli, Theorem 3.7 (sheet): as quoted.

*Companion papers.* The descriptions of [RS] and [Si] in Sections 1.2, 1.5, 1.6, 9.1 are correct, apart from the range of p (P6, P7).

*Abstract and introduction.* Every sentence follows from the theorems, apart from P1–P7. No earlier solution of the problem was found (web searches of 29 December 2026). Bibliographic data of 16 of the 22 references compared with Crossref, Project Euclid, Math-Net or arXiv: correct.
*Not opened:* Zygmund 1948, Miheev 1975 (only the abstract, and the accounts of Nazarov and Hare), Nazarov 1992, the printed version of the memoir, Pisier 1981, Kleitman–Winston, Balogh–Morris–Samotij, Saxton–Thomason, Christ–Kiselev, Talagrand 2006 (used only for credits; the argument of Christ and Kiselev is proved in the text).

## 6. The new parts: points that decide

- *Lemma 3.3 / Section 4.3 / Section 9.3 (size of the families).* Sets n^{2σ_k}, net values (36^M 2^{βjM/4})^{σ_k} ≤ n^{(1+j)σ_k}, together ≤ n^{3(j+1)σ_k}; in 9.3 n^{16·2^j} against K = 16α. The condition 2^j ≤ 4n is needed for 16τ^{−4} ≤ 512n^{β/2}, and it holds in both applications. J(3) does not depend on α and M.
- *Lemma 4.2.* The factor n for the choice of each a_i is paid by k_j ≥ 8/β (this is the value 144 in ε_0). The B_i are disjoint, so the probabilities multiply. n_0 does not depend on K.
- *Lemma 4.3.* S_0 is not assumed to lie in A in the union bound, so nothing is conditioned. If 4θσ < 1, then S_0 = ∅ and D_0 = ∅; consistent.
- *Lemma 6.1.* The third summand in (6.4) and the first are integrated over 𝕋, too; 4(2+1+1+2)ε_2 = 24ε_2.
- *Lemma 9.1.* T, σ enter the code, therefore the sum over σ ≤ n and T = 2^i. If T > σ the left side of (9.1) is 0. The reduction to rounded coefficients costs 2^{1/5}ι(T)+6/n ≤ 2ι(T).
- *Section 9.3.* (9.6) is the Hölder relation for (9.10); X^q ≤ max{1, CX^{q−2}} gives X ≤ C.
- *Section 10.* X_j depends only on levels ≤ j; V_j is disjoint from A_{≤j}. Y″ is a function of (S_c, f|S_c, membership in S′, S″, l). S″ is independent of φ′. Lemma 10.2 holds for all sequences π at once, so it may be used for φ′, which depends on A.

## 7. Attempts to refute (small programs, exact fractions or numpy; no counterexample)

1. All relations between constants in Lemmas 4.2, 4.3, 6.1, 6.2, 6.4, 9.1 and in (7.1), (9.6): exact fractions, 2,000 random parameter sets, M ≤ 60, m ≥ 1/100: hold.
2. Lemmas 2.2 and 2.3: 800 random polynomials (also (1−z)^{n−1}), E = worst sublevel set, μ(E) ∈ {0.05, 0.2, 0.5, 1}: no violation. Lemma 2.4 (number of disjoint connected v-sets): 500 random graphs. Lemma 2.5: 60 sets Q, κ ≥ 0.3. Lemma 3.1: 3,000 coefficient sequences, sum of the α_k² ≤ 5.
3. Lemma 4.2, Steps 1 and 2: 300 random cases with large rows: Step 1 always finds a level j, k_j ≥ 8/β, and (ρ/2)#X ≤ #B holds (ratio ≤ 0.07).
4. Lemma 6.3: Monte Carlo, 40 systems with M ≤ 8: left side ≤ 0.04 of 21/(θM).
5. Proposition 7.1, (b) and (c): 300 random spaces V in L²_A, #A ≤ 8, 12 shifts each: the identity for the norm of P−P′, N_V ≤ 2N_{V_y}+2Σ|h_j|², N_{V′} ≤ λ_i(1+4/γ²) and ϱ_a−ϱ_a² = ‖(P_V−P̄)e_a‖² hold.
6. Section 9: Lipschitz constant 3 of Φ (2.998 observed), |Φ|² ≤ Φz̄, fourth moment (9.4) by enumeration (ratio ≤ 0.42), constants in (9.8) for q ∈ {2.01, 2.1, 2.5, 2.99}: ≤ 3 and ≤ 2.
7. Section 10: the decomposition h = h_1+…+h_6 (error 10^{−14}); Lemma 10.9 by enumeration of all selectors (ratio ≤ 0.04); Lemma 10.5(a), (b) with a convex solver on a cyclic group (480 cases, both hold up to 10^{−14}; a first run with a solver that had not converged showed a false violation of 2·10^{−3}); Lemma 10.6 (ratios ≤ 0.02).

## 8. Formal points

First page, running head and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: present, as prescribed. No other names of companies or products, no e-mail addresses, no "??", no undefined or unused reference (22 references), no overfull box. Warnings: only P9. Equation and theorem numbers in STATUS.md and AUDIT.md agree with the PDF. All 34 pages were looked at.

## 9. Optional improvements (not needed for acceptance)

1. Section 8, after Theorem 8.1, name the second source, which has a complete proof in print: `A complete proof of a statement of this kind for functions with values in a Hilbert space, with the exponent $2l+1$ in place of $2l$, is in F.~Nazarov, A.~Nishry and M.~Sodin, \emph{Log-integrability of Rademacher Fourier series, with applications to random analytic functions}, St. Petersburg Math. J. \textbf{25} (2014), no.~3, 467--494, arXiv:1301.0529, Lemma~2.3; this exponent would be sufficient for Theorem~\ref{thm:explicit}.`
2. Remark after Proposition 7.1: Lemma 2.2, Proposition 7.1 and their proofs hold for every compact connected abelian group with a finite set A of characters (a nontrivial character maps the Haar measure to μ). For groups that are not connected the inequality can fail: for two Walsh functions w_a, w_b the difference w_a−w_b vanishes on half of the group.
3. Section 11.2(2) speaks only of Theorem 1.1. For Theorem 1.7 one needs one more change: in Lemma 10.2 there are up to n² possible values of each r_k, so take m_0 = ⌈12/(βδ_1)⌉.
4. Section 10.1: the number D_0 has the same name as the sets D_0 in Lemmas 4.3 and 9.1; d_0 would be clearer.
5. Fournier (Remark 8) mentions an earlier theorem of Bonami (1970) for Λ(4)-sets whose gaps tend to infinity; [Si] cites it, the present paper does not.
6. Proof of Proposition 7.1, last part: add "(for M = 1 no step is needed)" after "We apply the claim M−1 times".
