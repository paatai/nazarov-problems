Curated by Paata Ivanisvili

# N223, target `quasiperiodic-halos`: hostile audit A

Role: hostile auditor. Work 22:56 PT, 21 December 2026, to 23:34 PT.
Audited: `constructor_A.md`, md5 2ec452046a035422d101fe1449aaec2f, with the clarification `constructor_A2.md`, md5 0c4a9152e325d7f8a5097cf86984ce5d. No `blind_*` file was read. Code and output: `code_audit_A/`. Third-party papers were kept outside the repository.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (‖R_N‖ ≥ c (log N)² for quasi-periodic halos with Lipschitz profile and Diophantine θ) | **VALID** |
| (A1)–(A3), Lemmas 1, 2, 3, 5, Proposition 4 | **VALID** |
| `constructor_A2.md` ((A3) for sequences on ℤ) | correct, and needed for Step 2 of Proposition 4 |
| Section 8, item 5 (the same bound in ℤ^n, n ≥ 2) | **VALID**; it holds for n = 1 too |
| Section 8, item 4 (numbers for the trapezoid) | confirmed by my own computation |
| Section 9 (match with the sheet) | **VALID WITH FIXES** (F3) |
| Section 10, credits and literature | **VALID WITH FIXES** (F1, F2, F5). F1 is important: two steps are claimed as added here but are Ohrysko's |
| Section 10, conditional remark for general W | **VALID**, given Theorem 3.15 of arXiv:2612.03970, which is quoted correctly; two words to change (F4). The sheet already contains it with a complete derivation |
| Section 12 (proposed sheet text) | **VALID WITH FIXES** (F1, F6); accepted text in Section 7 |

**Novelty.** *New as far as I can tell.* In substance it is a localization lemma for quasi-periodic sets (Lemmas 1–3; short, and new as far as I can tell) followed by Ohrysko's proof of Kahane's conjecture on a grid.
**Scope in one sentence.** The theorem proves the planar *lattice statement* of the sheet, item (i), for one more family of sets; it settles Nazarov's conjecture for no fixed set W.

## 1. The proof, line by line

**(A1)–(A3).** Correct. (A3): μ is the image of ĝ(ξ)e(−k_0·ξ)dξ under ξ ↦ v·ξ; μ and p dη have the same Fourier coefficients, so they agree. For n = 1 take v = D (`constructor_A2.md`).
**(3.1).** 4h_0 ≤ N^{1/2}/2; |sin πη| ≥ 2 dist(η,ℤ); dist(ξ,ℤ²) ≤ 2 max dist(ξ_i,ℤ). Correct.
**Lemma 1.** (P_m g)^(ξ) = ν^(ξ) g^(ξ−mθ). The points ξ+mθ, m ≤ M, are d_M-separated in the torus with d_M = c_0M^{−s}; M^s ≤ N^{1/32}, so h_0d_M → ∞. At most C4^i of them have 2h_0 dist ≤ 2^i, and Σ4^i2^{−4(i−1)} < ∞. Correct.
**Lemma 2.** Since m is an integer, e(−m(k−h)·θ) = e(−mt_h). The indicator changes only if t_h lies between u and F((k−h)/N), so |t_h−u| ≤ w = ΛN^{−1/2}. Variation ≤ 2+2πm. |∫e(lt)dμ_k| = |ν^(lθ)| does not depend on k; this gives the uniformity. The exponents: 4εs < 1, so the sum in Erdős–Turán is ≤ N^{−2+4εs} log N ≤ CN^{−ε}. The weights ν(h) are rational, so the inequality for finite sequences applies. Correct.
**Lemma 3 and (5.1).** The error E_m lives on ≤ CL points and is ≤ C(1+m)N^{−ε}, so its norm is ≤ CL^{1/2}(1+m)N^{−ε}; summed over m ≤ M this is N^{ε/8+ε/4−ε} = N^{−5ε/8}. Correct.
**Proposition 4.** *Step 1:* G ≥ 1/2 at x gives G ≥ 7/16 on [x−r,x+r], so χ(x) = 1; G ≤ 1/4 gives G ≤ 5/16 there, so χ(x) = 0. The bound for ‖χ(δ·)‖_A does not depend on δ. *Step 2:* fewer than n_1²/2 pairs, each excluding a σ-interval of length ≤ 2γ/δ_0; total < σ_0/2. One σ serves all t. *Step 3, Step 4:* see Section 2. *Step 5:* δ_0 ∈ [(C_5/T)^{1/3}, 2(C_5/T)^{1/3}] ≤ 1, T ≥ C_5δ_0^{−3}. If δ_0 is so large that no x_i lies in I_1, then T is bounded and C_4 takes care of it. Correct.
**Lemma 5.** 1−w_t = (1−w_m)+(1−w_r)−(1−w_m)(1−w_r). Poisson summation holds for u = 1−e(rG), Lipschitz with compact support, since u^ ∈ L¹. Correct.
**End of the proof.** N^{3ε/4} ≥ N^{ε/8}/c_4 for large N, so all T = 2^i ≤ M/2 are admissible; Σ i over i ≤ log_2 M gives (log M)². Correct.
No limit is interchanged with N; all constants are uniform in the height y of the line.

## 2. The constructor's doubts

* **Step 3 (the largest phases have weight 1).** Correct. If χ(x_i) < 1 and i ∈ W, then G(x_i) < 1/2 and |σx_i| ≤ σ_0(C_3+1) = 1/16, so f_i < 9/16. At least n_2 indices have f_i ≥ 15/16. So none of the n_2 largest f_i belongs to an index with χ < 1.
* **Step 4 (reordering and rescaling).** Correct. The inequality counts from the *smallest* frequency; the constructor uses −f_(k)/γ, whose smallest value belongs to the largest f. Gaps ≥ 1 between neighbours give |λ_k−λ_l| ≥ |k−l|. Conjugation turns e(tf) into e(−tf); t ↦ γt turns the condition T' ≥ 72 into T ≥ 72/γ; a translation of the interval changes the coefficients by unimodular factors only. The left side is then integrated over η (Fubini, continuous integrand).
* The constants 72 and 1/122 are not needed. Nazarov's inequality (constant C_T for every T > 1), used on disjoint intervals of length 2, suffices.

## 3. Sources

* **Ph. Jaming, K. Kellay, C. Saba, arXiv:2303.10919v2, Theorem 1.1(iii)** (Math. Ann. 389 (2024), no. 2, 1939–1961). Quoted exactly: λ_1 < … < λ_N real, a_k complex, |λ_k−λ_l| ≥ |k−l|, T ≥ 72: (1/T)∫_{−T/2}^{T/2}|Σa_ke(λ_kt)|dt ≥ (1/122)Σ|a_k|/(k+1). There is no restriction on the number of terms. With a constant C_T for every T > 1 this is F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, 106–120 (St. Petersburg Math. J. 7 (1996), 265–275), Theorem E in the paper above; it is the source of N138.
* **P. Ohrysko, arXiv:2610.14981v1** (10 October 2026, unrefereed; automated assistance disclosed by the author), Theorem 1.2. I read the proof (Sections 3–6). Comparison:

| Step of the constructor | Ohrysko |
|---|---|
| Step 1, cut-off χ with χ = 1 away from the unwanted values of the phase | Section 4, (4.2); Lemma 3.4 (norm bound uniform in the linear term) |
| Step 2, one small σ that separates all phases by c n^{−3} | Lemma 4.2 |
| Step 2, restriction to a coarse grid | Lemma 3.3 |
| Step 3, the first phases have weight 1 | Lemma 4.1 |
| Step 4, rescaled inequality | Corollary 3.2 |
| Step 5, n ~ T^{1/3} | Section 5, (5.3)–(5.6) |
| Lemma 5 and the passage to integers | Lemma 2.4, Corollary 6.1 |

  What is different in Proposition 4: sequences on a grid δℤ instead of functions on the circle, the range T ≤ c_4δ^{−3}, and constants that depend only on Λ, C_3, l_1. This uniformity is needed (the profile F_1 depends on N), so his theorem cannot simply be quoted. But Section 10 says "here the cut-off, the perturbation by sigma and the localization … are added". The first two are his (F1).
* **A. E. Alsalem, arXiv:2612.03970v1, Theorem 3.15** (unrefereed; automated assistance disclosed by the author). Statement as quoted: m = m(K,η) progressions with signs ±1, each with at most |A| terms; exceptional set at most |A|^η; norm normalized on ℝ/ℤ. I checked the derivation of L_N(W)/ln N → ∞ again: with η = 1/4 at most (2CN+1)^{1/2} blocks contain an exceptional point; progressions with difference > 2CN cover at most m of the cN points in a block; every remaining block needs its own progression of small difference; m does not depend on H. Correct. I did not check the proof of Theorem 3.15.

## 4. What this settles, and what stays open

* By item (i) of the sheet the conjecture for n = 2 is equivalent to: ‖R‖ ≥ c(C) ln²N whenever Q_N ⊂ R ⊂ [−CN,CN]². Theorem 1 proves this for the sets R_N(F,θ), with a constant that depends on F only through Λ, C_3, r_0, and on θ only through c_0, s. It answers, for profiles that are Lipschitz on the scale N and vanish at the edge, the test cases named in `paper/lattice-lebesgue`, Problem `prob:density`: non-concave profiles, and Diophantine frequencies without condition (BA).
* It does **not** contain item (iv) of the sheet: there the profile is any concave function (no Lipschitz bound, cut off at the edge of a window) and the constant C_0²/12 does not depend on it.
* **The Diophantine condition is essential.** For θ = 0, R_N is the set of lattice points of N{F > 0}. Every nonempty bounded open set W is {F > 0} for a Lipschitz F that is 1 on a disc (F = min(1, A dist(x, W^c))). So Theorem 1 with θ = 0 would be Nazarov's conjecture for all bounded open sets in the plane. (For rational θ = p/q it would follow from that case: restrict to k ∈ qℤ², where {k·θ} = 0.) The report does not mention this; it is the best explanation of what is *not* proved.
* **Still open:** the conjecture for general W, already for n = 2; frequencies that are not Diophantine; profiles with growing Lipschitz constant; several frequencies; halos that are not quasi-periodic. The bound comes from one line, so for n ≥ 3 the method gives ln²N, not ln^nN.
* I do not know whether ln²N is the right order for some F. In my computations (32 ≤ N ≤ 512, F a truncated pyramid, two choices of θ) ‖R_N‖/ln²N lies between 0.88 and 1.26.

## 5. Novelty

*Searches (21 December 2026).* arXiv listings: Lebesgue constants with Beatty / quasi-periodic / Bohr set / cut-and-project 0; Littlewood problem with Bohr, Beatty, Sturmian, fractional part 0; ti:"Lebesgue constants" 36; "Wiener norm" 9; "Beurling-Helson" 8; new postings since September 2026. Citing works: Liflyand 2006 (47), Wooley 2026 (2), Konyagin–Skopina 2001 (2), Jaming–Kellay–Saba (4 of 9; the rest could not be loaded), Ohrysko (0). Four web searches in English and Russian. Read: the papers of Section 3, Chen and Wooley (below).
*Result.* No source treats quasi-periodic sets in the plane or proves (log N)² for them.
*Nearest relatives, both in dimension one, missing in Section 10:* T. D. Wooley, *Subconvex L^p-sets, Weyl's inequality and equidistribution*, J. Inst. Math. Jussieu 25 (2026), no. 5, 2919–2959, arXiv:2508.13384, Theorem 2.3 (≪ log²(2N) for Beatty sequences of finite Diophantine type); D. Chen, arXiv:2611.01494 (≫ (log N)² for one such sequence and infinitely many N). They concern a constant density on an interval, not a Lipschitz profile, and use other methods.

## 6. Required fixes (no theorem or proof is affected)

* **F1 (credit; Section 10, second bullet).** Replace "here the cut-off, the perturbation by sigma and the localization of the quasi-periodic set (Lemmas 1, 2) are added" by: "Proposition 4 and Lemma 5 are Ohrysko's proof (his Lemmas 3.3, 3.4, 4.1, 4.2 and Corollaries 3.2, 6.1), carried out on a grid with constants that depend only on Λ, C_3, l_1. Added here: the localization of the quasi-periodic set (Lemmas 1–3)."
* **F2 (credit).** The non-harmonic inequality is due to Nazarov (1995); Jaming, Kellay and Saba have the explicit constants.
* **F3 (Section 9, "Stays open").** Add: frequencies that are not Diophantine, with the remark on θ = 0 (Section 4). Add that item (iv) of the sheet is not contained in Theorem 1. "A single slowly growing sequence ‖e(mF)‖_A" should read "averages of ‖e(mF)‖_A over m ≤ M that are o(log M)".
* **F4 (conditional remark).** "by restriction to Z^2 x {0}" → "by restriction to a suitable coset of Z^2 x {0}" (the ball need not meet the plane through 0); "m = m(K)" → "m = m(2K, 1/4)".
* **F5 (literature).** Add Wooley and Chen.
* **F6 (sheet text).** "gives (1−e^{−2πimF(k/N)})/(2πim) up to a power of N" → "up to an error O(N^{−c})"; "at least c log T" → "at least c log T − C, for T ≤ N^c".

## 7. Accepted wording for the sheet

As a new item (vi) in "Our progress" (compiled in a copy of the sheet: no overfull box, no undefined reference). If the second proof does not give the dependence of the constants on F, write "The constants depend only on F, c_0 and s".

```latex
\item[(vi)] \emph{Quasi-periodic halos with a Lipschitz profile.} Let $F\colon\R^2\to[0,1]$ be Lipschitz with compact support and $F=1$ on a disc, and let $\theta\in\R^2$ be Diophantine, that is, $\operatorname{dist}(l\theta,\Z^2)\ge c_0l^{-s}$ for all integers $l\ge1$, with some $c_0>0$ and $s\ge0$. Then the sets
\[
R_N=\{k\in\Z^2:\ \{k\cdot\theta\}<F(k/N)\},\qquad\{x\}=x-\lfloor x\rfloor,
\]
satisfy $\|R_N\|\ge c\ln^2N$ for all $N\ge N_0$. The constants depend only on $c_0$, $s$, the Lipschitz constant of $F$, the size of its support and the radius of the disc. So the planar lattice statement in (i) holds for these sets, without the concavity assumed in (iv). (This does not contain the result in (iv): there the profile need not be Lipschitz on the scale $N$, and the constant does not depend on it.)

\emph{Proof in brief.} For integers $1\le m\le N^{c_1}$ the averages of $1_{R_N}(k)e^{-2\pi imk\cdot\theta}$ over boxes of side about $N^{1/2}$ are equal to $(1-e^{-2\pi imF(k/N)})/(2\pi im)$ up to an error $O(N^{-c_2})$, because the numbers $h\cdot\theta$ are equidistributed modulo~$1$ on such boxes. The points $m\theta$, $m\le N^{c_1}$, are well separated modulo $\Z^2$; therefore the sum over $m$ of the norms of these averages is at most a constant times $\|R_N\|$. On a grid on a line through the disc, the mean over $t\in[T,2T]$ of the norm of $1-e^{2\pi itF}$ is at least $c\ln T-C$ for $T\le N^{c_1}$. Summation over $m$ with the weights $1/m$ gives $\ln^2N$. The bound for the mean is Ohrysko's proof of Kahane's conjecture \cite{Ohr26}, carried out on a grid with uniform constants: a cut-off, a small linear perturbation that separates the phases, sampling on a coarse grid, and Nazarov's non-harmonic version of the McGehee--Pigno--Smith inequality \cite{Naz96}, in the explicit form of Jaming, Kellay and Saba \cite[Theorem~1.1(iii)]{JKS24}.

\emph{Scope.} This settles the conjecture for no fixed set $W$. The Diophantine condition cannot be dropped without proving the conjecture in the plane for all bounded open sets: for $\theta=0$ the set $R_N$ consists of the lattice points of $N\{F>0\}$, and $\{F>0\}$ can be any nonempty bounded open set.
```

New references:

```latex
\bibitem{Ohr26} P.~Ohrysko, \emph{A proof of Kahane's conjecture in the Wiener algebra}, arXiv:2610.14981v1 (10~October 2026), unrefereed preprint; automated assistance disclosed by the author.
\bibitem{Naz96} F.~L.~Nazarov, \emph{On a proof of the Littlewood conjecture by McGehee, Pigno and Smith}, Algebra i Analiz \textbf{7} (1995), no.~2, 106--120 (Russian); English transl.\ St.\ Petersburg Math.\ J.\ \textbf{7} (1996), no.~2, 265--275.
\bibitem{JKS24} Ph.~Jaming, K.~Kellay, C.~Saba, \emph{The Littlewood problem and non-harmonic Fourier series}, Math.\ Ann.\ \textbf{389} (2024), no.~2, 1939--1961, DOI~10.1007/s00208-023-02692-w; arXiv:2303.10919.
```

The sentence "Still open" of the sheet must then read: "the planar lattice statement in (i), for protrusions of positive density near every corner at almost all scales that are not of the quasi-periodic forms in (iv) and (vi)". Status of N223: **unchanged, partial**; literature status STILL OPEN. *Not acceptable:* "the conjecture holds for quasi-periodic sets" without the words "Lipschitz profile" and "Diophantine", or any wording that suggests a case of the conjecture for a fixed W.

## 8. Additions of the auditor (one check only; not needed for N223)

**8.1. F = 1 on a disc is not needed.** *Let F: ℝ^n → [0,1], n ≥ 1, be Lipschitz with compact support, max F ≥ κ > 0, θ ∈ ℝ^n Diophantine. Then ‖{k ∈ ℤ^n : {k·θ} < F(k/N)}‖ ≥ c (log N)² for N ≥ N_0, with constants depending only on n, κ, the Lipschitz constant, the support radius, c_0, s.*
*Proof.* Take the line at distance ≤ Cδ from a maximum point of F; then g = max F_1 ≥ κ/2 for large N. In Proposition 4 use χ = η_r∗1_{G ≥ 3g/8} with r = g/(16Λ), so χ = 1 where G ≥ g/2 and χ = 0 where G ≤ g/4; σ_0 = g/(16(C_3+1)); I_1 = {|x−x_0| ≤ g/(4Λ)}, where G ≥ 3g/4. On I_1, f_i ≥ 11g/16; if χ(x_i) < 1, then f_i < 9g/16. The rest is unchanged. For n = 1 no line is needed. ∎

**8.2. Beatty sequences.** *Let ‖lγ‖ ≥ c_0l^{−s} for l ≥ 1, 0 < ρ < 1, b ∈ ℝ, A_N = {1 ≤ k ≤ N : {kγ+b} < ρ}. Then ‖1_{A_N}‖_A ≥ c (log N)² for all N ≥ N_0(c_0,s,ρ).*
So Wooley's upper bound has the right order for *every* Beatty sequence ⌊αm+β⌋, α > 1, 1/α of finite type, and for *all* large N (Chen: one sequence, infinitely many N). This uses only Lemmas 1–3 and the Dirichlet kernel.
*Proof.* Use the parameters of the report with d = 1 and P_mg(k) = Σ_hν_1(h)g(k−h)e(−m((k−h)γ+b)), g = 1_{A_N}. Lemma 1 holds. ν_1 is unimodal with maximum ≤ C/h_0, so for every interval J Abel summation gives |Σ_{h∈J}ν_1(h)e(lhγ)| ≤ Cl^s/(c_0h_0). With J = {h : 1 ≤ k−h ≤ N} and μ_k = ν_1(J), the proof of Lemma 2 gives P_mg(k) = μ_k(1−e(−mρ))/(2πim)+O((1+m)N^{−ε}) for all k (the sum in Erdős–Turán is ≤ CN^{εs−1/2} ≤ CN^{−1/4}). Restrict to k = qj. Since q > 2N^{1/2}, the sequence (μ_{qj})_j differs from the indicator function of an interval of ≥ L/2 integers in at most two places, so its norm is ≥ c log L − 2. Hence ‖P_mg‖_A ≥ (|sin πmρ|/(πm))(c log L − 2) − CL^{1/2}(1+m)N^{−ε}. Finally |sin πmρ| ≥ (1−cos 2πmρ)/2 gives Σ_{m≤M}|sin πmρ|/m ≥ ½ log M − C_ρ. Sum over m ≤ M and use Lemma 1. ∎
A Beatty set is of this form with −γ in place of γ and ρ = γ = 1/α, up to finitely many elements.

## 9. Files

`code_audit_A/`, output in `.out` files; evidence only, no proof depends on it.
* `check_lemmas.py`: Lemma 2 evaluated directly for three θ, two profiles, N = 10³,…,10⁶ (error for m ≤ 20 at N = 10⁶: at most 0.0022); Lemma 1: Σ_{m≤M}|ν^(ξ+mθ)| ≤ 3.4 in all trials, also for M = N^{1/2}.
* `growth.py`: Proposition 4 for four profiles (trapezoid, very steep sides, staircase, smooth bump); planar norms for N ≤ 512; Beatty sets for N ≤ 2^20.
* `pieces.py`, `pieces_window.py`: end-to-end test in dimension one, N = 2^20: the integral of |1̂_R| over |ξ+mθ| < r against the prediction of Lemma 2, m ≤ 40. The difference is 0.038, 0.006, 0.0003, 0.00002 for r = 1/512, 1/2048, 1/8192, 1/32768, so it is leakage of far frequencies into the window, and the pieces are as predicted. Also the numbers of Section 8, item 4: 6.81, 8.66, 10.59, 11.79, 10.95, 11.22.
