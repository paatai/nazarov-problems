Curated by Paata Ivanisvili

# Paper audit 2 — `paper/log-integrability-spectra/main.tex` (N128, N127)

21 December 2026, Pacific time; start 16:26, end 16:51. The report of the other auditor was not opened.

- md5 of `main.tex` at the start: cc30534e47b2cc6d2845da69d6061de0; at the end: cc30534e47b2cc6d2845da69d6061de0 (881 lines, 18 pages, compiles without warnings).
- **Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 9.** All theorems are correct as printed. The nine replacements were tested together on a copy: 18 pages, no warnings,
  no overfull lines. `code_audit2/fixes.diff` applies with `patch -p1` inside the paper folder.
- **Scope.** The task text describes the second example as *one* set that is not a Λ(4+ε)-set for *any* ε > 0. The paper does not prove this and does not claim it: in Theorem 4 the
  set depends on q, and Section 1.7(4) lists the uniform statement as open. No summary of the paper may use the stronger wording. Appendix A of this report contains a proof of
  the stronger statement. It is my own, nobody else has checked it, and it is not part of the verdict.

## 1. Statements

| Statement | How checked | Result |
|---|---|---|
| Theorem 1; Lemmas 2.1, 2.2, 2.3; (2.8)–(2.12) | re-derived line by line; Lemma 2.2 in 372 random cases (s = 2, 3, 4, smallest admissible prime); toy run with p = 11, 1361 | correct |
| Corollary 2 | re-derived | correct |
| Theorem 3; Lemma 3.1; Section 3.4 | re-derived, given Theorem A and the Littlewood–Paley inequality; order of choice of M_i, t_i checked | correct |
| Theorem 4 (a), (b), (c) | re-derived line by line (Section 3 below) | correct |
| Theorem 5; Corollary 6; Lemmas 4.1, 4.2 | re-derived line by line, all constants | correct |
| Lemmas 5.1, 5.2; (5.1), (5.2) | re-derived; Lemma 5.2(i) also by computer for n = 3, 5, 7, r = 4 | correct |
| Lemmas 6.1, 6.2, 6.3 | re-derived; Lemma 6.1 also in exact rational arithmetic | correct |
| Remark 7.1(1) | only sketched; complete argument written out (fix 5) | correct |
| Remark 7.1(2), Remark 2.4 | re-derived | correct |
| Sections 8.1, 8.2, 8.3 | re-derived | correct; fixes 6 and 7 |
| Theorem A = [Tal, (2.7)], Theorem B = [N93, Theorem 1.4] | statements compared with the sources; proofs not checked | quoted correctly |

## 2. Issues (all MINOR) with exact replacement texts

Every old text occurs exactly once in `main.tex`.

**1. Abstract.** Havin's question has two parts. The paper answers the second one in the negative; Nazarov answered the first one positively. The abstract does not say this.

Old:
```tex
This gives a negative answer to a question of Havin, which Nazarov published in 1992. The function $\log x$ can be replaced by $\log x/\log\log\log x$.
```
New:
```tex
This gives a negative answer to the second part of a question of Havin; Nazarov published the question in 1992 and answered its first part positively. The function $\log x$ can be replaced by $\log x/\log\log\log x$.
```

**2. Abstract.** The bound in Theorem 5 contains the factor λ_4(F)^4. So it is uniform in r only for sets F with bounded λ_4(F).

Old:
```tex
is a small-ball estimate for polynomials on $\mathbb T^r$ whose frequencies are pairwise far apart in the Hamming distance. The estimate is uniform in the dimension $r$.
```
New:
```tex
is a small-ball estimate for polynomials on $\mathbb T^r$ whose frequencies are pairwise far apart in the Hamming distance. The estimate depends on the $\Lambda(4)$-constant of the set of frequencies, but not on the dimension $r$.
```

**3. Section 1.1.** C(E,Λ) is introduced as some constant for which (1.1) holds, but (1.2) is an upper bound for it. It has to be the least constant.

Old:
```tex
where $C(E,\Lambda)<\infty$ does not depend on $f$; see \cite{Zyg} and \cite[Section~3.4]{N93}.
```
New:
```tex
where $C(E,\Lambda)<\infty$ does not depend on $f$; see \cite{Zyg} and \cite[Section~3.4]{N93}. We denote by $C(E,\Lambda)$ the least constant with this property.
```

**4. Section 1.5.** "Cannot have about t^{1/2} elements for all large t" is vague. The precise statement is true. I checked the argument for R(Λ) < ∞: cut [0,N²] into N intervals of
length N with D_l elements; then ΣD_l² = O(N) and ΣD_l l^{-1/2} = O((N log N)^{1/2}), while a lower bound ct^{1/2} for the counting function gives ΣD_l l^{-1/2} ≥ c'N^{1/2} log N.

Old:
```tex
A set with $R(\Lambda)<\infty$, however, cannot have about $t^{1/2}$ elements in $[0,t]$ for all large $t$, by an argument of Erd\H os; see \cite[Chapter~II]{HR}.
```
New:
```tex
If $R(\Lambda)<\infty$, however, then for no $c>0$ does $\Lambda$ have at least $ct^{1/2}$ elements in $[0,t]$ for all large $t$. This follows from an argument of Erd\H os for $B_2$-sets; see \cite[Chapter~II]{HR}.
```

**5. Remark 7.1(1).** The claim is correct, but the text does not say why the u_j can be chosen, which properties of δ_j are used elsewhere, and what happens for N = 1 and u < 8.

Old:
```tex
where $C$ depends on $q$ and $\psi$. For this we replace \eqref{eq:delta} by $\delta_j=\frac12e^{-u_j}$ with an increasing sequence $u_j\ge j$ such that $4T_j\psi(u)\le u$ for all $u\ge u_j$. In Case~II we then have $N\le T_{j-1}\le u/(4\psi(u))$, and $\mu(E)\le14\,t^{1/N}\le14\,t^{4\psi(u)/u}\le Ce^{-\psi(u)}$. The other terms are not larger than $Ce^{-\psi(u)}$, and in the last step one uses that $\psi(u)-\psi(u-\log4)\le\psi(\log4)$.
```
New:
```tex
where $C$ depends on $q$ and $\psi$. For this we replace \eqref{eq:delta} by $\delta_j=\frac12e^{-u_j}$ with an increasing sequence $u_j\ge j$ such that $4T_j\psi(u)\le u$ for all $u\ge u_j$. Such a sequence exists, because the numbers $T_j$ do not depend on the $\delta_j$. Section~\ref{s:glue} and the proofs of (b) and (c) use only that $\delta_j\le\frac12$ and that $\delta_j$ decreases to $0$. In the proof of (a) let again $u\ge8$. Case~I does not change. In Case~II we have $\delta_{j-1}>e^{-u}$, so $u>u_{j-1}$ and $N\le T_{j-1}\le u/(4\psi(u))$. The case $N=1$ is excluded as before. For $N\ge2$ we get $\mu(E)\le14\,t^{1/(N-1)}\le14\,t^{4\psi(u)/u}=14\cdot2^{6\psi(u)/u}e^{-\psi(u)}$, and $\psi(u)/u\le\psi(8)/8$, because $\psi$ is concave and $\psi(0)=0$. The other terms are at most $Ce^{-\gamma u/8}$ and $e^{-u/2}$. They are not larger than $Ce^{-\psi(u)}$, because $\psi(u)/u\to0$. For $u<8$ we take $C\ge e^{\psi(8)}$. In the step from finite to arbitrary spectrum one uses that $\psi(u)-\psi(u-\log4)\le\psi(\log4)$ for $u\ge\log4$.
```

**6. Section 8.1.** Λ(p)-sets are defined in this paper for p > 2 (and for p = 2 in the next subsection), not for all p > 0.

Old:
```tex
a $\Lambda(p)$-set, $p>0$, contains no such sets of arbitrarily large dimension $k$, by theorems of Mikheev \cite{Mik,Mih} and Hare \cite[Theorem~1.2]{Hare}, and our set is a $\Lambda(4)$-set.
```
New:
```tex
a $\Lambda(p)$-set, $p>2$, contains no such sets of arbitrarily large dimension $k$, by theorems of Mikheev \cite{Mik,Mih} and Hare \cite[Theorem~1.2]{Hare} (which hold for all $p>0$ with the usual definition), and our set is a $\Lambda(4)$-set.
```

**7. Section 8.2, last parenthesis.** Convergence of the joint distributions alone does not give convergence of K_p, because log^σ(1+1/t) is unbounded. Theorem B gives what is missing:
if f has M terms and ‖f‖_2 = 1, then μ{|f| ≤ e^{-u}} ≤ 14e^{-u/(M-1)}, whatever the frequencies are.

Old:
```tex
if the integers $N_j$ grow fast enough, this changes $K_p$ and $\lambda_q$ as little as we wish.)
```
New:
```tex
if the integers $N_j$ grow fast enough, this changes $K_p$ and $\lambda_q$ as little as we wish. For $K_p$ one needs that the functions $\log^{(p-2)/2}(1+1/|f|)$ are uniformly integrable. This follows from Theorem~\ref{thm:turan}, because the bound there does not depend on the frequencies.)
```

**8. Reference [Man].** The publisher is ONTI (library catalogues; Levin–Livshits 1941 and Belov 1976 also cite it so). "GIITL" is taken over from the list of references in [N93].

Old:
```tex
\emph{Quasianalytic Classes of Functions}, GIITL, Moscow--Leningrad, 1937 (Russian).
```
New:
```tex
\emph{Quasianalytic Classes of Functions}, ONTI, Leningrad--Moscow, 1937 (Russian).
```

**9. Reference [N95].** The entry gives no address. The server of the original page delivered only a robot check to me; the archived copy is complete.

Old:
```tex
unrefereed preprint, 1995, available on the author's preprint page.
```
New:
```tex
unrefereed preprint, 1995; archived copy: \url{https://web.archive.org/web/20240918000148/https://users.math.msu.edu/users/fedja/Preprints/logp.tex}.
```


Optional, not in the diff: (i) a page reference for Zygmund's theorem in [Zyg] (a paper of Kovrizhkin, arXiv:math/0212129, gives Vol. I, pp. 202–208; I did not open the book);
(ii) the book [HJ] should be looked at before submission. Havin's survey of 2000 says that pp. 80–85 contain Belov's proof of a case of Mandelbrojt's theorem and pp. 102–110 the
definitions for Mikheev's theorem.

## 3. Sections 4 to 7: what was checked

- **Lemma 4.1.** |P_i| ≤ 2 and |P_i(z)| ≥ ½|z−e^{iθ_i}| in both cases; dβ ≤ ½; ∫|z−1|^{-1/2}dμ ≤ √2; the total constant is 2^{3dβ} ≤ 2^{3/2} < 3.
- **Lemma 4.2.** Jensen's inequality is applied to the convex function t^{-β/2} with the weights σ_a²/σ²; indices with σ_a = 0 are left out. The factor per variable is 3.
- **Theorem 5.** V_J is the exact conditional mean of |f|². For V_J > ¼ the conditional bound is 3^{|J|}ε^β4^{β/2} ≤ 2·3^{|J|}ε^β. The set J is chosen after f and before ε^β is used; it
  depends on f, and this is allowed, because the final bound does not depend on J. γ = κβ/(2 log 3) = κ/(4(n−1) log 3) ≤ β/2 because κ ≤ 1 < log 3. For k_0 > r the case J = {1,…,r}
  is used. The sum of the constants is 2e+2 < 8. The case |F| = 1, ε = 1 is covered. No step depends on r.
- **Lemma 5.2.** Exponent of n: ¼ − κ/2 − 1/q = κ/2. For κr < 1 condition (ii) is empty and the count of the ball is still correct. λ_4(F_r)^4 ≤ 2, so the constant in (5.2) is 16.
- **Order of choice in Section 6.** q (given) → κ, n(q), γ → sets E_j → T_j → δ_j → q_1, q_2, … one after another. N_{j−1} depends only on Q_l with l < l_j, and (6.4) is a lower
  bound for q_{l_j−1}. There is no circle.
- **Lemma 6.1.** x̂ uses θ_l (l < l_j) and U_0; ẑ_l uses θ_l, U_l (l ≥ l_j). So x̂ and all ẑ_l are independent, also for j = 1.
- **Lemma 6.2.** The two errors are at most δ_j/4 each. The estimate holds for every value of the variables, not only on average.
- **Lemma 6.3.** Both cases give ε^{γ/4} with a constant that depends only on A and γ, not on the number of blocks. This is essential in Case I.
- **Section 7.3.** The two cases are exhaustive (σ ≥ e^{-u/2} or not). Case I: 2e^{-u} ≤ e^{-u/2} ≤ σ for u ≥ 8. Case II: j ≥ 2, σ² < e^{-u}, N ≤ T_{j−1} < √u, and Theorem B is applied
  with exponent N−1; 14·2^{3/(2√8)} = 20.22 ≤ 21. The case N = 1 is excluded by 2e^{-2} < 2^{-1/2}. The passage to infinite spectrum is correct.
- **Consequence for the conjecture.** (c)_p ⇒ (b)_{p−ε} fails for every p > 4: take 4 < q < p. For p ≤ 4 the example says nothing. The paper states exactly this.

## 4. What was asked, what was known, what is new

- **Havin** ([N92, pp. 117–118], read in the scan). For Λ with R(Λ) < ∞ and f ∈ L², spec f ⊂ Λ: is ∫φ(1/|f|) finite for some fixed φ with φ(x) → ∞? And can one take φ(x) = log(1+x)?
  The translation in the paper is faithful.
- **Source of N127** ([N92, p. 122], read in the scan). A "cautious version" of a conjecture, which "should apparently be attributed to S. V. Kislyakov", and the sentence that no
  implication (b)_p ⇒ (c)_q or (c)_p ⇒ (b)_q is known. The paper quotes both correctly.
- **Hruščev.** I found no question of his on this subject in [N92], [N93], [N95], in Havin's survey of 2000 or on the sheets of N127 and N128. The paper does not mention one. Nothing to
  correct; if such a source exists, I do not know it.
- **Known.** [N92]: exponent ¼−ε, announced. [N93]: exponent ½−ε for R(Λ) < ∞; the exponent of μ(E) cannot be less than 1. [N95]: if DΛ is a Λ(p)-set, all powers σ < p/4, no cyclic
  vectors for p > 4. Mandelbrojt, Belov, Levin–Livshits: depth of zeros on arcs. The statement in the paper on Levin–Livshits (density t^{1/2}, ∫_{|x|<α}|f| ≤ e^{-A/α}) agrees with
  their p. 700. Hajela, 2.1.3 and Section 5: the sets {(x,x²)}. Hare, Theorem 1.2: no large parallelepipeds in Λ(p)-sets, p > 0. The credits in Section 1.5 are fair.
- **New**, as far as my searches show: Theorems 1, 3, 4, 5 and the corollaries. Sections 1.5 and 1.7 describe the limits correctly (the case 2 < p < 3, q > 4 is known).
- **Citations opened:** [N92], [N93] (1.4, 3.4, 3.6, 3.7, 4.3), [N95], [LL], [Bel] (introduction), [Rud] (3.5, 4.4, 4.5, 4.7, 4.8), [Haj], [Hare] (introduction), [Bou] (introduction), [Tal]
  (Sections 1, 2), [Sar] (4.3), [Nis] (II, 2.3), [Ast] (introduction). Statements and numbering agree. Theorem 4.5(b) of [Rud] is stated for non-negative integers; Section 3.2 of the
  paper proves what is needed for two-sided sets.

## 5. Writing

Author line, Acknowledgments and metadata follow the rules. No undefined symbol besides issues 3 and 6. No repeated part; the length is adequate. Abstract accurate after fixes 1, 2.

## 6. Not checked

- The book [HJ]; [Zyg], [Dur], [HR, Chapter II] (standard facts; the argument of Erdős was re-derived); [Man], [MW], [Mik], [Mih] (used through [Bel], [LL], [N93] and [Hare]); [CW], [NSV],
  [ET], [NNS] beyond the abstract.
- Page images were read for [N92, pp. 117, 118, 121, 122], [N93, Theorem 1.4 and references], [Rud, 3.5, 4.4–4.8] and [Tal, Theorem 1.3]; for the other sources I used the text layer.
- The proofs of the quoted theorems of Bourgain, Talagrand, Nazarov, Sartori and Hajela. The page numbers of the English translations of [N92] and [N93].
- The search for earlier work consisted of about ten web queries, no review database.
- Appendix A has been checked by nobody but me.

## Appendix A (not part of the verdict): one set for all q > 4

**Theorem A1.** There is a Λ(4)-set Λ of positive integers that satisfies (1.4), hence K_p(Λ) < ∞ for all p > 2, and is not a Λ(q)-set for any q > 4.

This would answer item (4) of Section 1.7 positively. The difficulty with Lemma 5.2 is that n → ∞, γ → 0 as q → 4. Here n = 2 is fixed and the graph of x² is replaced by a random set
of the largest possible size. Notation: B = {0,1}^r, N = 2^r, ‖·‖_s is the norm of L^s(T^r), c(s) = ‖1+z‖_s/√2.

**Proposition A2.** There are absolute constants K_0, r_0 such that for r ≥ r_0 there is F_r ⊂ B with (i) λ_4(F_r) ≤ K_0, (ii) pairwise Hamming distances at least r/25,
(iii) |F_r| ≥ ¼(4/√6)^r. For every q > 4 it follows that λ_q(F_r) ≥ ½ρ_q^r, ρ_q = ‖1+z‖_q/‖1+z‖_4 > 1.

*Proof.* *Preliminaries.* For s ≥ 2 and |a|²+|b|² = 1 the integral ‖a+bz‖_s^s = ∫(1+2|ab|cos θ)^{s/2} increases with |ab|, so λ_s({0,1}) = c(s), and λ_s(B) = c(s)^r by Minkowski's
inequality. ‖1+z‖_4^4 = 6. Let δ = c(4)^{-2r} = (2/3)^{r/2}, so δN = (4/√6)^r. Let F contain every point of B independently with probability δ (indicators ξ_m). Let β = 0.55, A = 2^{βr}.

*Step 1.* By duality λ_4(F)² = sup{Σ_{m∈F}|ĥ(m)|² : ‖h‖_{4/3} ≤ 1}. Put H_a = {‖h‖_{4/3} ≤ 1, ‖h‖_∞ ≤ A}, H_b = {‖h‖_{4/3} ≤ 1, P(h ≠ 0) ≤ A^{-4/3}}. From h = h1_{|h|≤A} + h1_{|h|>A} we get
λ_4(F)² ≤ 2S_a + 2S_b, where S_a, S_b are the suprema of Σ_{m∈F}|ĥ(m)|² over H_a, H_b.

*Step 2: E S_a = O(1).* Let 2 < s < 4, 1/t = 1−1/s. For h ∈ H_a, ‖h‖_t ≤ A^{1−4/(3t)} = A^{(4−s)/(3s)}, so τ := sup_{H_a}Σ_{m∈B}|ĥ(m)|² ≤ c(s)^{2r}A^{2(4−s)/(3s)}, and
(δτ)^{1/2} ≤ [c(s)c(4)^{-1}2^{β(4−s)/(3s)}]^r. The logarithm of the bracket is −(4−s)(D − (β log 2)/12) + O((4−s)²), where D = (d/ds) log‖1+z‖_s at s = 4. As
∫|1+z|^s dμ = Γ(s+1)/Γ(s/2+1)², D = 7/48 − (log 6)/16 = 0.03385. So the bracket is < 1 for s close to 4 if β < 12D/log 2 = 0.58599. (For β = 0.55, s = 3.66 its binary logarithm is
−0.00054.) Hence δτ ≤ N^{-2η} with an absolute η > 0. Now apply [Tal, Theorem 1.3] with θ = 2 to X = L⁴(T^r) as a real space, the norms ‖f‖ = sup_{h∈H_a}|∫f h̄| ≤ ‖f‖_~ = ‖f‖_4 (2-smooth)
and the N vectors z^m. By the bipolar theorem the dual unit ball of ‖·‖ is H_a. The theorem allows every density up to 1/(τ(log N)^K N^η), and δ is smaller for large r. So
E sup_{H_a}Σξ_m(Re ĥ(m))² ≤ K/η; the same for Im (replace h by ih).

*Step 3: E S_b = O(1)* (the method of Giné and Zinn, as in [Tal, Lemmas 2.4–2.8]). For h ∈ H_b, |ĥ(m)| ≤ ‖h‖_1 ≤ A^{-1/3}. By symmetrization
E S_b ≤ δ sup_{H_b}Σ_{m∈B}|ĥ(m)|² + 2E sup_{H_b}|Σε_mξ_m|ĥ(m)|²|, and the first term is ≤ δc(4)^{2r} = 1. For the second term the contraction principle for x² on [−A^{-1/3},A^{-1/3}] gives
the bound CA^{-1/3}E sup_{H_b}|∫h̄G|, G = Σ_{m∈F}ε_mz^m. By Hölder's inequality the supremum is at most sup{‖G1_E‖_4 : P(E) ≤ A^{-4/3}} ≤ A^{-1/3+4/(3p)}‖G‖_p for p ≥ 4. Take p = 4+log A and use
Khinchine's inequality, E‖G‖_p ≤ C(p|F|)^{1/2}. In total the second term is at most C(1+r)^{1/2}A^{-2/3}(δN)^{1/2} = C(1+r)^{1/2}2^{(−2β/3+0.35376)r} → 0, because
β > (3/4)(1−½log_2(3/2)) = 0.53064.

*Step 4: choice.* So Eλ_4(F)² ≤ K_1 for large r. |F| is concentrated at its mean δN → ∞. The mean number of pairs in F at distance < r/25 is at most δN·δ2^{H(1/25)r}, H(1/25) = 0.2423 (binary
entropy), δ = 2^{−0.2925r}. So with positive probability λ_4(F)² ≤ 4K_1, |F| ≥ ½δN, and there are at most ¼δN such pairs. Remove one point of each pair. This gives (i)–(iii).

*Step 5: λ_q.* Let φ(z) = 2‖1+z‖_q^{-q}|1+z|^{q−2}(1+z). Its Fourier coefficients at 0 and 1 are equal to 1, and ‖φ‖_{q'} = 2/‖1+z‖_q. As in Lemma 5.1, with Φ = Πφ(z_j):
λ_q(F_r) ≥ |F_r|^{1/2}(‖1+z‖_q/2)^r ≥ ½((4/√6)^{1/2}‖1+z‖_q/2)^r = ½ρ_q^r. ∎

*Proof of Theorem A1.* Use Sections 6 and 7 with n = 2, κ = 1/25, r_j = r_0+j, E_j = F_{r_j}. By Theorem 5, P(|f| ≤ ε‖f‖_2) ≤ 8K_0^4ε^γ for spec f ⊂ E_j, with γ = 1/(100 log 3) for all j. This
replaces (5.2), and the proof of (a) remains valid with A = 8K_0^4 in Lemma 6.3. The proof in Section 7.2 gives ‖f‖_q ≥ ½ρ_q^{r_j} − ½ → ∞ for every q > 4. Since q_l ≥ 4, sums of two elements of Λ
have no carries. So for f = Σw_jf_j the norm ‖f‖_4 is the same as for independent variables, and ‖f‖_4^4 = Σ‖f_j‖_4^4 + 2Σ_{i≠j}‖f_i‖_2²‖f_j‖_2² ≤ (K_0^4+2)‖f‖_2^4. ∎

*Remarks.* (1) Theorem A1 does not contain Theorem 4: the set of Theorem 4 has R(Λ) = 1. In a random set F of this size a difference with t nonzero coordinates has (4/3)^r2^{-t}
representations on average, so R is unbounded. (2) Numerical evidence only: maximization over coefficient vectors for random F gave lower bounds for λ_4(F) between 1.27 and 1.39 for r = 6, …, 13,
without growth. (3) Points for a checker: the use of [Tal, Theorem 1.3] in Step 2 (the statement was compared with the printed page, its proof was not checked), and the window
0.53064 < β < 0.58599, without which the two steps do not fit together. (4) If the proof is confirmed, item (4) of Section 1.7 has to be replaced and the theorem can be added after
Theorem 4. Until then the paper should stay as it is.
