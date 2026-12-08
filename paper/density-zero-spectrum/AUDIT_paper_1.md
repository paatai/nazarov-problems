STATUS (2026-12-08, paper auditor 1): COMPLETE. Verdict: **PASS WITH FIXES.** No error in the proofs of Theorems 1–2,
their corollaries or the propositions. Required: five scope fixes (S1–S5), because Nazarov's 1993 theorem holds under his
partition condition (3.4), which covers some skeletons with full projections modulo every period, and because the first
question of Problem 2 has a routine positive answer; one false sentence in Remark 5.9 (M1); one inaccurate description of
the source of the quoted question (C1). All 18 references are correct. Hygiene passes.

# Paper audit 1 — `paper/density-zero-spectrum/main.tex` (revision 0)

Audited files: `main.tex` (md5 d0f6e5b7af80fca38d7d7f438a80eac6), `main.pdf` (md5 6989ddada2e666aec013191ccefb97c8),
`STATUS.md`. Both md5 values were rechecked at the end of the audit and are unchanged. The verified scope is fixed by
`targets/density-zero-spectrum/AUDIT.md`: Theorem B (= Theorem 1) and Theorem H (= Theorem 2) with Corollaries H.1–H.2
(= 6.2–6.3) verified; Theorem L and Cor L_d known; N161 PARTIAL. Background read: `NOTE.md`, `audit_hostile.md`,
`blind_reconstruction.md`, parts of `constructor_A.md`. `AUDIT_paper_2.md` was not read. Third-party sources were
downloaded to `/tmp/dzs_audit1/` only (§3.7). No script was needed, so `code_audit1/` was not created.

Line numbers refer to `main.tex`; result numbers are those of the compiled PDF.

## 1. Verdict by check

| Check | Result |
|---|---|
| (1) Proofs | All complete and correct, constants included: Theorem 1 (block equations, compact-group lift, Lipschitz path), Lemma 4.1, Theorem 2, the zero-one law, Benedicks' argument (Lemma 3.1, Prop 3.3), the periodic-gap lemmas (Lemma 3.5, Cor 3.6), Props 4.2 and 7.1–7.5. The only defect is one sentence of Remark 5.9 (M1). |
| (2) 16 BEYOND items | Items 1–15 proved and correct (item 10 up to M1). Item 16 is clearly labelled as an expectation, but its first question is not open in substance (S5). |
| (3) Hostile fixes | Applied, except the last part of fix 3 (that (3.4) fails for Riesz skeletons; S2) and the proof sentence of fix 6 (M1). |
| (4) Scope and novelty | PARTIAL is stated correctly; Theorems 1–2 are new as far as I can tell; known results are credited correctly (Nazarov §3.5, Benedicks, Amit–Olevskii with κ = 6 checked, Riesz products, Rajchman H-sets, the weak form of Nazarov's Turán lemma). The delimitation of the new content must take Nazarov's partition condition into account (S1–S5). |
| (5) References | 18 of 18 entries correct (DOI, volume, issue, pages, year); every cited statement found in its source. |
| (6) Hygiene | Pass: author line, PDF metadata, acknowledgment, no other names, clean compile, md5 values. |

## 2. Required fixes

The exact replacement texts are in §2.5, keyed by ID. They are kept out of the tables because they contain the character
`|`.

### 2.1 Mathematical

| ID | Location | Problem | Fix |
|---|---|---|---|
| M1 | Remark 5.9, l. 390, second sentence | For a general norm the smear set is the norm ball of radius W, so the sets that must be disjoint are the translates of the ball of radius 2W, not of the cube with half-side 2W. For the ℓ¹ norm the stated claim is false: (0,0) and (3W,3W) are 6W apart, but their cubes overlap. The Lipschitz constant also depends on the norm. The ℓ^∞ case is correct. Hostile fix 6 was applied to the statement of the remark but not to this sentence. | Replace the sentence (block M1). |

### 2.2 Scope

| ID | Location | Problem | Fix |
|---|---|---|---|
| S1 | §1.2 item (5), l. 87 | The paper states Nazarov's result under the dyadic condition (3.3) only. In the original (§3.5, pp. 54–57) the inequality is derived from the partition condition (3.4), with the constant depending only on the bounds in (3.4); the dyadic condition is only shown to imply (3.4). Condition (3.4) also holds, with single intervals as pieces, for the smear of any skeleton whose differences of distinct elements are pairwise more than 4W apart (§3.5(b)). | Replace item (5) (block S1). |
| S2 | Remark 3.7(2), l. 251 (append) | After S1, the paper must show that Riesz skeletons, and Λ^{[d]} with d ≥ 2, violate (3.4), not only (3.3). Otherwise the novelty of Theorems 1–2 relative to Nazarov's theorem is unsupported. The hostile audit asked for this in fix 3. The proof is short (§3.5(c)). | Append (block S2). |
| S3 | §1.4, l. 128, the sentence "The new content of Theorem 1 therefore concerns ..." | Overclaim: some skeletons with full projections modulo every c satisfy (3.4), so Nazarov's theorem already excludes every example on them. Such skeletons exist (§3.5(d)). | Replace the sentence (block S3). |
| S4 | §8, first bullet, l. 569 | Restricted to the dyadic condition, as in S1. | Replace the bullet (block S4). |
| S5 | Problem 2 and the paragraph after it, l. 580–584 | The first question (general Λ) has a positive answer by a routine random construction (§3.5(d)). The sets it produces satisfy (3.4), so Theorem 1 adds nothing for them, and the sentence "Theorem 1 excludes indicator functions while the periodization argument gives no information" is misleading for them. Only the Riesz-skeleton question is open and relevant. | Replace (block S5). |

### 2.3 Citation

| ID | Location | Problem | Fix |
|---|---|---|---|
| C1 | §1.1, l. 64 | The paper says that the sentence preceding the quoted one says that the measure of Q ∩ (−R,R) cannot be bounded. In the source (end of §2 of the arXiv version) the sentence immediately before the quote is "However the proof above shows that it may increase arbitrarily slowly."; "it can not be bounded" comes one sentence earlier. | Replace the clause (block C1). |

### 2.4 Presentation (all optional)

| ID | Location | Problem | Fix |
|---|---|---|---|
| P1 | §1.3, l. 115 | "Theorem 1 extends to functions with finitely many values" omits that Corollaries 5.5–5.6 need stronger separation. | Block P1. |
| P2 | Kurtosis paragraph, l. 562 | "only through the hypothesis M_J ≤ Cσ_J⁴" ignores the standing growth condition k_J ≥ 32(r_J+W) and the threshold (★), which also use the skeleton. | Block P2. |
| P3 | §1.2 item (2), l. 84 | Kislyakov and Kislyakov–Perstneva allow arbitrary prescribed disjoint intervals I_k ⊂ (0,∞) with lengths tending to infinity ([KP], Introduction). The paper's wording leaves this quantifier implicit and so states less than the source. | Block P3. |
| P4 | §1.1, l. 60 | "Density zero" (the non-uniform notion, Definition 2 of [AO]) is defined only in the abstract but is used in §1.2(4) and §7.2. | Block P4. |
| P5 | Lemma 2.1 proof, l. 145 | Two open intervals of radii R₁ and R₂ cover the open interval of radius R₁+R₂ only up to one point. This is harmless for measures. | Block P5. |
| P6 | §1.2 item (3), l. 85 | The sets Q_n are those of [NO], whose normalization differs from the paper's (cos k_n t has frequencies ±k_n there). This is harmless for uniform density. | Block P6. |
| P7 | Bibliography | [HJ] lacks the series volume; [Ka] lacks the pages of the Russian original. | Block P7. |

### 2.5 Exact texts

**M1** (Remark 5.9, replace the second sentence):
```latex
The proof is the same: if $B_\rho$ denotes the closed ball of radius $\rho$ in the chosen norm, the sets $\mu+B_{2W}$, $\mu\in\Lambda+\Lambda$, are pairwise disjoint when $\Lambda+\Lambda$ is $4W$-separated in this norm, and the Lipschitz bound of Lemma~\ref{lem:PW} holds along every line, with a constant depending on $n$, $W$ and the norm, so that Step~3 shows that $\Phi_x$ is constant along every line.
```

**S1** (§1.2, replace item (5)):
```latex
\item \emph{Sparse spectra in the sense of Zygmund.} Nazarov \cite[\S3.5]{Na} extended Zygmund's theorem on lacunary series to the line. Suppose that $\Sigma\subset\R$ is the disjoint union of measurable sets $\Sigma_j$, $j\in\Z$, such that
\[
\sup_j|\Sigma_j|<\infty\qquad\text{and}\qquad H(\Sigma)=\sup_{t\in\R}\Bigl|\bigcup_{j'\ne j''}\bigl(\Sigma_{j'}\cap(\Sigma_{j''}+t)\bigr)\Bigr|<\infty;
\]
this is condition (3.4) of \cite{Na}. Then $\|f\|_2^2\le C\int_{\R\setminus E}|f|^2$ for every $f\in L^2(\R)$ with $\spec f\subset\Sigma$ and every set $E$ of finite measure, with $C$ depending only on $|E|$ and on the two bounds. Nazarov shows that (3.4) holds when $\sup_k|\Sigma\cap I_k|<\infty$, where $I_0=[-1,1)$, $I_k=[2^{k-1},2^k)$ and $I_{-k}=[-2^k,-2^{k-1})$ for $k\ge1$; every such $\Sigma$ has $\Dstar(\Sigma)=0$. Condition (3.4) also holds for $\Sigma=\Lambda+[-W,W]$, with the pieces $\lambda+[-W,W]$ and $H(\Sigma)\le2W$, if $|(\lambda_1-\lambda_1')-(\lambda_2-\lambda_2')|>4W$ whenever $(\lambda_1,\lambda_1')\ne(\lambda_2,\lambda_2')$ with $\lambda_1\ne\lambda_1'$ and $\lambda_2\ne\lambda_2'$ in $\Lambda$: then for each $t$ at most one such pair $(\lambda,\lambda')$ has $|\lambda-\lambda'-t|\le2W$. No example has its spectrum in a set satisfying (3.4). For instance, no example has its spectrum in $\{0,\pm k_1,\pm k_2,\dots\}+[-W,W]$ when $\inf_j k_{j+1}/k_j>1$.
```

**S2** (Remark 3.7(2), append after "... $=\infty$."):
```latex
Condition (3.4) of Section~\ref{ssec:known}(5) fails as well, for every Riesz skeleton satisfying (S1) and for $\Lambda^{[d]}$ with $d\ge2$ under the assumptions of (a); we only use that $\Lambda$ is $2W$-separated and contains $k_J$ and $k_J+k_i$ for $1\le i<J$. Let $\Lambda+[-W,W]$ be the disjoint union of measurable sets $\Sigma_\nu$ with $|\Sigma_\nu|\le M$, and put $C_J=k_J+[-W,W]$ and $L_{J,i}=k_J+k_i+[-W,W]$ for $1\le i<J$; these intervals are pairwise disjoint. For $t=k_i+\eps$ with $|\eps|<2W$, the set $\bigcup_{\nu'\ne\nu''}(\Sigma_{\nu'}\cap(\Sigma_{\nu''}+t))$ contains every $y\in L_{J,i}$, $J>i$, such that $y-t\in C_J$ and $y$ and $y-t$ lie in different pieces. Integrating over $\eps$ and substituting $z=y-t$ gives
\[
\sum_{J>i}\Bigl(4W^2-\sum_\nu|\Sigma_\nu\cap C_J|\,|\Sigma_\nu\cap L_{J,i}|\Bigr)\le4W\,H(\Lambda+[-W,W]).
\]
The terms are nonnegative and $\sum_{i<J}|\Sigma_\nu\cap L_{J,i}|\le M$, so summing over $i\le m$ gives $\sum_{J>m}(4W^2m-2WM)\le4Wm\,H(\Lambda+[-W,W])$. With $m>M/(2W)$ the left side is infinite, so $H(\Lambda+[-W,W])=\infty$.
```

**S3** (§1.4, replace "The new content of Theorem~\ref{thm:B} therefore concerns skeletons for which
$\Lambda+[-W,W]+c\Z$ has full measure for every $c>0$."):
```latex
Nazarov's theorem (Section~\ref{ssec:known}(5)) excludes all examples on skeletons satisfying his partition condition (3.4), for instance when the differences of distinct elements of $\Lambda$ are more than $4W$ apart from each other; Riesz skeletons satisfying (S1) violate (3.4) (Remark~\ref{rem:fast}(2)). The new content of Theorem~\ref{thm:B} therefore concerns skeletons for which $\Lambda+[-W,W]+c\Z$ has full measure for every $c>0$ and $\Lambda+[-W,W]$ violates (3.4).
```

**S4** (§8, replace the first bullet):
```latex
\item If $\Lambda+[-W,W]$ satisfies Nazarov's partition condition (3.4) (Section~\ref{ssec:known}(5)), there are no examples, by \cite[\S3.5]{Na}. This covers sets of bounded measure in the dyadic intervals $I_k$ (for instance $\Lambda=\{0,\pm k_j\}$ with $\inf k_{j+1}/k_j>1$) and skeletons whose differences of distinct elements are more than $4W$ apart from each other, but not Riesz skeletons satisfying (S1) (Remark~\ref{rem:fast}(2)).
```

**S5** (§8, replace Problem 2 and the paragraph after it):
```latex
\begin{problem}\label{prob:dioph}
Is there a Riesz skeleton $\Lambda$ satisfying \textup{(S1)} and \textup{(S2)} such that $\Lambda+[-W,W]+c\Z$ has full measure for every $c>0$?
\end{problem}

For such $\Lambda$, Theorem~\ref{thm:B} excludes indicator functions, while neither the periodization argument of Section~\ref{sec:periodic} nor Nazarov's theorem \cite[\S3.5]{Na} gives information (Remark~\ref{rem:fast}(2)). We expect a positive answer, for instance for Riesz skeletons with $A_j=1$ whose ratios $k_{j+1}/k_j$ are bounded and whose $k_j$ are chosen generically, but we have not proved this.
```
The sentence of §1.4 that refers to Problem 2 ("We do not prove that such Riesz skeletons ... see Problem 2") stays
consistent and needs no change.

**C1** (§1.1, replace "the sentence preceding the quoted one says that $|Q\cap(-R,R)|$ cannot be bounded"):
```latex
an earlier sentence of the same remark says that $|Q\cap(-R,R)|$ cannot be bounded
```

**P1** (l. 115, replace "Theorem~\ref{thm:B} extends to functions with finitely many values (Corollaries~\ref{cor:B6}
and~\ref{cor:B7})."):
```latex
Under stronger separation hypotheses, Theorem~\ref{thm:B} extends to functions with finitely many values (Corollaries~\ref{cor:B6} and~\ref{cor:B7}).
```

**P2** (l. 562, replace "The structure of the skeleton enters Proposition~\ref{prop:L2} only through the hypothesis
$M_J\le C\sigma_J^4$."):
```latex
Apart from the growth conditions $k_J\ge32(r_J+W)$ and \eqref{eq:star}, the structure of the skeleton enters Proposition~\ref{prop:L2} only through the hypothesis $M_J\le C\sigma_J^4$.
```

**P3** (§1.2 item (2), replace "where $K$ is compact and the $I_k$ are disjoint intervals with $|I_k|\to\infty$"):
```latex
where $I_k\subset(0,\infty)$ are arbitrary prescribed disjoint intervals with $|I_k|\to\infty$ and $K$ is a compact set
```

**P4** (§1.1, l. 60, after "satisfies $|Q\cap(-R,R)|=o(R)$ as $R\to\infty$" insert):
```latex
 (we then say that $Q$ has \emph{density zero})
```

**P5** (Lemma 2.1 proof, replace "is covered by an interval of radius $R_1$ and an interval of radius $R_2$"):
```latex
is covered, up to one point, by an interval of radius $R_1$ and an interval of radius $R_2$
```

**P6** (§1.2 item (3), replace "In \cite{NO} the spectrum" by):
```latex
In \cite{NO}, in the normalization used there (in which $\cos k_nt$ has frequencies $\pm k_n$), the spectrum
```

**P7** (bibliography): in [HJ] insert `vol.~28,` after `Grenzgebiete (3),`; in [Ka] replace `no.~3 (Russian)` by
`no.~3, 397--411 (Russian)`.

## 3. Details

### 3.1 Hygiene
- I compiled a copy in `/tmp/audit1_build` with three `pdflatex` passes. Each pass exited 0, and `main.log` has no LaTeX or
  package warnings, no undefined references or citations, and no overfull or underfull boxes. The PDF has 14 pages.
- The md5 values of `main.tex` and `main.pdf` match `STATUS.md`; I rechecked them at the end of the audit.
- `pdfinfo`: Title is the paper title, Author is "Curated by Paata Ivanisvili", Creator and Producer are empty.
- The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no address, e-mail or affiliation. The running
  heads show the same line, not capitalized.
- The acknowledgment is an unnumbered subsection, the last text before the bibliography. It is exactly the required
  sentence, checked character by character; per the writing rule it is not reproduced here. No other company, product or
  lab name appears in `main.tex`, `STATUS.md`, `code/` or the PDF text.
- `code/checks.py` runs single-threaded in about 2 s, and its output is identical to `code/checks_out.txt`.

### 3.2 Proofs, section by section
- **§2.** In Lemma 2.1 (Fekete), subadditivity and monotonicity of h with h(R) ≤ 2R give h(R) ≤ n·h(R₀) + 2R₀, hence lim =
  inf (P5 is cosmetic). Lemma 2.2: ‖ĝ‖₁ ≤ (2W)^{1/2}‖g‖₂ and the Lipschitz constant 2πW(2W)^{1/2} are correct. Lemma 2.3:
  2W-separation makes the closed intervals disjoint, and Σ_λ|f_λ(x)|² ≤ Σ_λ‖f̂_λ‖₁² ≤ 2W‖F‖₂². The compact-group facts are
  standard [Ru, Ch. 1].
- **§3.** In Lemma 3.1, (i) follows by Fubini. In (iii), for a.e. t the function α ↦ e^{2πiαt}g_α(t) is a finite
  exponential sum with distinct frequencies mp that vanishes on a set of positive measure. Cor 3.2 is correct. Prop 3.3:
  (A1) is Cor 3.2. In (A2), B is a countable union of G_δ sets, hence Borel. The negative-index coefficients of
  u = e^{2πiNt/p}·conj(g_α) are conjugates of F̂(α+nc)/p with n > N, so they vanish. F. and M. Riesz then gives
  u ∈ H¹ with boundary values vanishing on E (|E| > 0), so u = 0 by [Du, Theorem 2.2]. The case n ≤ 0 is symmetric.
  Cor 3.4 is correct. In Lemma 3.5, taking the least integer n ≥ ak+η puts a component of V(k,η) inside every closed
  interval of length ≥ (1+2η)/k, and the nested choice is consistent. Cor 3.6: 8W(1+η₁) ≤ 9W in both cases;
  (1+2η)/(2η) = 4d+1 in (a); in (b), (33/32)·8 = 8.25 ≤ 9 and Σ_j 1/(16j²) = π²/96 < 1/8; and ‖Pq‖ ≤ 1/4. Remark 3.7(1)–(4)
  is correct (items 2–5 of §3.3).
- **§4.** Lemma 4.1: (a) the top-index estimate k_{j₀} − 2n·r_{j₀} is correct. In (b), at most 4ℓ/k_J translates h meet the
  enlarged interval, each contributing at most 2W·C_J, which gives 8W(C_J/k_J)ℓ. In (c), the recursion gives k_J ∈ cℕ,
  k_J > 4(r_J+W) and C_J/k_J ≤ 1/(cJ). Prop 4.2: representations with digits in {−1,0,1} are unique. The Riesz product
  with ratio > 4 > 3 and Σa_j² = ∞ is singular [Zy, Vol. I, Ch. V, §7]. Poisson summation has one nonzero term for W < 1/2,
  ν is finite, and ν(ℝ) = F̂₀(0) > 0.
- **§5.** Lemma 5.1 is correct, including the Fubini argument in (c) and the disjointness of the intervals μ + [−2W,2W].
  - Theorem 1, Step 1: for ν ∈ Λ with ν + [−W,W] meeting U = μ + (−2W,2W) we get |ν − μ| < 3W, so ν = μ by the 4W-separation
    of Λ ∪ (Λ+Λ). Hence H_μ and the Fourier transform of e_μf_μ agree on U and vanish off its closure, which gives
    h_μ = f_μ. For γ ∈ Λ∖(Λ+Λ) all H_μ vanish on γ + [−W,W], so f_γ = 0.
  - Step 2: Φ_x² and Φ_x have the same coefficients, so Φ_x is idempotent with values 0 and 1. Then
    ‖Φ_x − Φ_y‖₁ = ‖Φ_x − Φ_y‖₂² ≤ (2πW(2W)^{1/2})²|S||x−y|² = 8π²W³|S||x−y|².
  - Step 3: subdividing [x,y] into n pieces bounds ‖Φ_x − Φ_y‖₁ by O(1/n), so Φ_x = Φ_y. The amplitudes are then constant
    and in L², hence 0.
  - Cor 5.3 is checked under item 8 of §3.3, and Cor 5.4 is immediate.
  - Cor 5.5: the sets iΛ are separated, hence closed, and F^i has spectrum in iΛ + [−iW, iW]. The Lagrange polynomial L_v has
    no constant term because 0 ∈ V∖{v}, and Λ' ∪ (Λ'+Λ') ⊂ ⋃_{i ≤ 2d−2} iΛ.
  - Cor 5.6: |V| ≤ r+1, 2d−2 ≤ 2r, 8(d−1)W ≤ 8rW, and Λ−Λ is closed.
  - Remarks 5.7–5.8 are correct; for Remark 5.9 see M1.
- **§6.** Lemma 6.1: for every J, Z coincides with 𝕋^J × N_J up to a null set; cylinder sets form a π-system, and the π–λ
  theorem gives m(Z) = m(Z)². Theorem 2: the coefficient of Φ_xΨ_x at n equals h_{ι(n)}(x), because (m,m') ↦ (ι(m),ι(m'))
  is a bijection onto the pairs with sum ι(n), using injectivity of ι on Box_{2A}. The zero-one law and the isolated real
  zeros of the entire amplitudes finish the proof. Cor 6.2 uses Λ = −Λ. Cor 6.3: (i) follows by dominated convergence; in
  (ii), τ(t,θ) = (t, θ+θ_t) preserves dt × m, sections are identified a.e., and Fubini applies; (iii) follows. Remark 6.4 is
  correct.
- **§7.** Prop 7.1: the bound |Q∩I| ≤ Σ_{n≤n₀}|Q_n| + κ|I|/n₀ + Σ_n 2κ/(nN_n) gives D*(Q) ≤ κ/n₀. Q is closed,
  |S| ≤ 1, and S has periodic gaps.
  - Prop 7.2: c_N = 4^N/C(2N,N) ≤ 2√N, and Φ_N ≤ 2√N·e^{−π²d²N} for ‖x‖ ≥ d via log cos y ≤ −y²/2. On J' the estimate
    uses ‖x−y‖ ≥ σ/3, and Turán is applied with |J'| = σ/3. This gives (n_N − 1)log(3A/σ) ≥ π²σ²N/9 − log(4A√N), so
    liminf n_N/N ≥ 2ε_E(σ). The identity ∫₀¹ n_N dα = |Q ∩ [−N,N+1)| holds. Integer N suffice for d_* by monotonicity, and
    Fatou gives |B| < 1.
  - Prop 7.3: k_n > 4q_{n−1}, (4n−2)q_{n−1} ≤ k_n − 2q_{n−1} and Σ q_{n−1} ≤ (4/3)q_{n(X)−1} hold, and the block count
    3 + 4n(X) + 16(X+1)/(3n(X)) is o(X).
  - Prop 7.4: |ν| ≥ k_{j₀} − 2Σ_{j<j₀}k_j > 4W' > 2W'.
  - Prop 7.5: Steps 1–7 are correct. I re-derived δ₁, δ₂, the bound σ² ≤ 4δ₁ + √δ₂ from (s−δ₁)² ≤ (s²+δ₂)/2, and
    C₀ = 4π²c₂ + 4π√(2c₂). The conditional-Jensen step is fine, and the final constant 8CC₀C_N C_J W|S| W_J e^{...}/k_J is
    correct.
  - Kurtosis remark: E(1+cos)² = 3/2 and E(1+cos)⁴ = 35/8 give the ratio (35/18)^{|L|}. For truncated Riesz products,
    X_t = F₀(t)∏(1+cos 2πφ_j).
- **§8.** The bullets and Problems 1–3 are correct apart from S4–S5. The claims after Problem 1 (necessity of full
  measure by (A1), and that an example there is not an indicator function) are correct.

### 3.3 The 16 BEYOND items of `STATUS.md`

| # | Item | Status |
|---|---|---|
| 1 | Cor 3.6(b), growth 9j²A_j | Proved; constants checked (§3.2). |
| 2 | Remark 3.7(1) | Proved. The tail reduction gives W' = r_{j₀}+W. Starting the nested intervals at j = 2 requires k₂ ≥ (8d+1)k₁, so the first component lies below η/k₁. |
| 3 | Remark 3.7(2) | Proved for the dyadic condition (3.3); the (3.4) part is missing (S2). |
| 4 | Remark 3.7(3) | Correct (Rajchman's H-set definition; k_j → ∞). |
| 5 | Remark 3.7(4) | Proved: r_J ≤ k_J/8 in case (b), C_J/k_J ≤ k₁⁻¹∏(3j²)⁻¹, and Λ^{[d]} lies in the skeleton with A_j = d, with k_J − 4r_J ≥ (4d+2)k_{J−1}/(4d+1) > 4W. |
| 6 | Prop 3.3(A2) route and Borel B | Proved (§3.2); [Du, Theorem 2.2] confirmed (§3.6). |
| 7 | Lemma 4.1(c) recursion | Proved. |
| 8 | Cor 5.3 dilation | Proved. W' = 1/4 < 1/2; (S1)–(S2) are invariant under k ↦ sk, W ↦ sW; Λ'₁ ⊂ Λ' satisfies (S1); the image of ν' under x ↦ x/s has transform ν̂'(ξ/s). |
| 9 | Remark 5.7 | Proved: ⋃_{i≤n} iΛ ⊂ ι(Box_{nA}), ⋃_{i≤n} i(Λ−Λ) ⊂ ι(Box_{2nA}); the thresholds 4(d−1)(r_J+W) and 8r(r_J+W) follow from Lemma 4.1(a). |
| 10 | Remark 5.9 | Sketch, correct for ℓ^∞; the general-norm sentence is false as written (M1). |
| 11 | Prop 7.2, weak Turán form and threshold | Proved. The weak form follows from Nazarov's Theorem I (n terms give exponent n−1; for real frequencies the exponential factor is 1; A ≥ 1). |
| 12 | Paragraph after Prop 7.3 | Correct as a logical remark: 1_A vanishes on a set of measure 3/4, and its spectrum meets R-blocks of centred density zero. |
| 13 | Prop 7.4 "Consequently" | Proved (monotone convergence; F₀ ≠ 0 a.e. since its real zeros are isolated). |
| 14 | Kurtosis remark | The computation is correct; the wording is loose (P2). |
| 15 | Remark 6.4(3) | Follows from Cor 6.3(iii). |
| 16 | Problem 2 and "We expect … but we have not proved this" | Clearly labelled, but the first question has a routine positive answer and is covered by Nazarov's theorem (S5, §3.5(d)). |

### 3.4 Fixes of `audit_hostile.md` §6

| Fix | Applied? |
|---|---|
| 1 Theorem L, Cor L_d known; drop (L2) and growth | Yes: Cor 3.6 is credited as known in substance, with both derivations (Benedicks plus nested intervals; Nazarov for d = 1). |
| 2 Remark L.1 "[open]"; frontier bullets | Yes: no "[open]" label remains, and the §8 bullets are rewritten. |
| 3 Open problem "M1" of the hostile audit restricted to full projections; evidence | Mostly. Problem 1 is restricted, and bounded degree is settled by Cor 3.6. The statement that (3.4) fails for Riesz skeletons and for Λ^{[d]}, d ≥ 2, is missing (S2). |
| 4 Note-keeper items | Not addressed to the paper. |
| 5 Cor B.1 dilation; Prop C uses integer k_j and A_j = 1 | Yes (Cor 5.3, Prop 4.2). |
| 6 Remark B.8 norms | Statement yes; proof sentence no (M1). |
| 7 Prop F "3+" | Yes. |
| 8 Norm identity with \|F₀\|² | Yes (Prop 7.4). |
| 9 AO Lemma 5 constant | Yes (κ = 6 discussed in §7.1). |
| 10 Constants | Moot: the constants concerned no longer occur. |
| 11 Zero-one law labelled folklore | Yes (Lemma 6.1). |
| 12 Remark B.3 heuristic deleted | Yes (Remark 5.8 has no heuristic; §1.4 states the periodic-gap exclusion). |
| 13 Cor L.2 "consequently" clause | Yes (no such clause in Prop 7.5). |
| 14 Lattice skeletons need 2W < c | Yes (Cor 3.4(a), §8). |
| 15 Theorem H under (S1) | Yes (Theorem 2, Remark 6.4(1)). |

### 3.5 Scope and novelty

**(a) What Nazarov proves.** In §3.5 of the Russian original (pp. 54–57), after defining the dyadic condition (3.3), he
writes (my translation): such spectra Σ "satisfy a somewhat weaker condition, namely there is a partition Σ = ⋃_{j∈ℤ} Σ_j
such that sup_j μ(Σ_j) < +∞ and sup_t μ(⋃_{j'≠j''}(Σ_{j'} ∩ (Σ_{j''}+t))) =: H(Σ) < +∞ (3.4). We shall check later
that (3.3) implies (3.4), and now we show how to derive from (3.4) the inequality ‖f‖² ≤ exp exp{Bμ(E)} ∫_{ℝ∖E}|f|²
for every f ∈ L²(ℝ) with spec f ⊂ Σ and every set E ⊂ ℝ of finite Lebesgue measure (the constant B depends only on the
upper bounds in (3.4))." The proof on pp. 54–56 uses only (3.4). On pp. 56–57 he proves that (3.3) implies (3.4) with
sup|Σ_j| ≤ 2D(Σ) and H(Σ) ≤ 20D(Σ). The paper's item (5) is therefore correct, but weaker than the source in a way that
matters for the scope statements.

**(b) Skeletons satisfying (3.4).** Suppose the differences λ−λ' of distinct elements of Λ are pairwise more than 4W
apart, as ordered pairs. Then the pieces λ + [−W,W] are disjoint, and for each t at most one ordered pair has
|λ−λ'−t| ≤ 2W, so H ≤ 2W. Such Λ automatically have D*(Λ+[−W,W]) = 0. If a window of length R contains m points, their
m(m−1) differences lie in (−R,R) and are more than 4W apart, so m(m−1) ≤ R/(2W) + 1. These Sidon-type sets are therefore a
natural density-zero class, and Nazarov's theorem excludes every example on them.

**(c) Riesz skeletons violate (3.4).** This is the argument in block S2, which I re-derived independently from the hostile
audit's §2.1, item 4. For fixed ε, the sets counted for different J are disjoint subsets of the union in the definition of
H. The integral over ε equals |C_J||L_{J,i}| − Σ_ν|Σ_ν∩C_J||Σ_ν∩L_{J,i}|. The rest is the counting in S2. Condition (3.4)
passes to subsets (intersect the pieces with the subset), so every superset of a Riesz skeleton's smear also violates it.
Hence Theorems 1–2 on Riesz skeletons are not covered by Nazarov's theorem.

**(d) The first question of Problem 2 has a positive answer (sketch).** Fix W > 0 and T₁ > 4W. Stage n ≥ 1 adds M_n
points, i.i.d. uniform on [T_n, T_n+L_n], to the N_{n−1} points chosen earlier, and then T_{n+1} = T_n+L_n+1.
- *Separation.* A bad event is a pattern λ_a−λ_b (a≠b), λ_a+λ_b−λ_c, or λ_a+λ_b−λ_c−λ_d with {a,b} ≠ {c,d} as multisets,
  landing in [−4W,4W], in which some new point has nonzero net coefficient (±1 or ±2). Conditionally on the other points,
  each bad event has probability at most 8W/L_n, and there are at most 3(N_{n−1}+M_n)⁴ of them. Patterns in which all new
  points cancel reduce to patterns among old points, which are handled by induction.
- *Covering.* Covering is needed for c ∈ [2W,n]; for c ≤ 2W it is trivial. Take a net of moduli c' with mesh
  δ = W²/(2(T_n+L_n+n)) and targets x' with mesh W/2. If L_n ≥ 2n, one uniform point lands in x' + [−W/2,W/2] + c'ℤ with
  probability at least W/(2c') ≥ W/(2n). So a fixed net point is missed with probability at most e^{−M_nW/(2n)}. For λ
  within distance W/2 of x' + qc', we have |q| ≤ (T_n+L_n+n)/(2W), so |q|δ ≤ W/4. Hence every pair (c,x) is covered within
  W/2 + W/4 + W/4 = W.
- *Choice of parameters.* Take L_n = 48W(N_{n−1}+M_n)⁴ + 2n, and M_n so large that e^{−M_nW/(2n)} times the net size, which
  is polynomial in M_n, is below 1/2. A good outcome then exists.
- *Conclusion.* Λ ∪ (Λ+Λ) is 4W-separated, Λ satisfies the difference condition of (b) (so (3.4) holds and D* = 0), and
  Λ + [−W,W] + cℤ = ℝ for every c > 0. So the first question is answered, but by a set on which Nazarov's theorem already
  excludes every example. The genuinely open and relevant part is the Riesz-skeleton question (block S5).

**(e) Optional observation, not needed for the verdict; sketch only, not written out in full.** Interleave the stages of
(d) with the scales of a Riesz skeleton Λ_R satisfying (S1)–(S2), choosing each k_J after the previous stage and each
stage after the previous k_J. All constraints at each step are finitely many, because the k-fold sum sets of Λ_R meet
bounded intervals in finite sets. This appears to give Λ = Λ_R ∪ Λ_S with Λ ∪ (Λ+Λ) 4W-separated, D* = 0 and full
projections modulo every c. Its smear violates (3.4) by (c). For such Λ neither the periodization argument nor Nazarov's
theorem applies, so Theorem 1 would have unconditional new content. The paper does not need this.

**(f) Other novelty checks.**
- I found no source proving Theorem 1 or Theorem 2. The checks covered all entries of the bibliography, Nazarov 1993
  §§3.4–3.5 in full, the Nazarov–Olevskii note, Amit–Olevskii, and Kislyakov–Perstneva. "New as far as we can tell" is
  justified. The credits in §1.5 are accurate.
- Amit–Olevskii, Lemma 5 (the fifth lemma in their numbering, as cited): the explicit Q_n are intervals of length 2/(nN)
  centred at the points (j+½)/N. For |I| > 1/N, at most N|I| + 2/n + 1 of them meet I. So
  |Q_n ∩ I| ≤ (2 + 4/n + 2)|I|/n ≤ 6|I|/n for n ≥ 2; for n = 1 the bound |Q_1 ∩ I| ≤ |I| is trivial. Hence κ = 6 is correct.
  Their Theorem 1 uses non-uniform density zero (their Definition 2) and periodic gaps in the paper's sense (their
  Definition 3). Their proof is based on the uniqueness sets of [OU1].
- Nazarov's Theorem I (p. 5 of the original): for p = Σ_{k=1}^n c_k e^{λ_k t} with complex λ_k,
  sup_I|p| ≤ e^{|I|·max|Re λ_k|}(A|I|/|E|)^{n−1} sup_E|p|. For real frequencies this implies the paper's weak form.

### 3.6 References

| Key | Data check | Cited statement |
|---|---|---|
| AB | DOI metadata: J. Funct. Anal. 24 (1977), no. 3, 258–267 | Amrein–Berthier theorem (title; standard) |
| AO | arXiv:1711.04131 (v2, 15 Nov 2017); no journal version exists, so citing the preprint is right | Theorems 1 and 2, Lemma 5 and Definitions 2–3 read in the source; the proof uses [OU1] |
| Be | DOI metadata: J. Math. Anal. Appl. 106 (1985), no. 1, 180–183 | Benedicks' theorem and periodization (standard; as in [NO]) |
| Du | Pure and Applied Mathematics 38, New York, 1970 (as printed) | Theorem 2.2 (log of the modulus of the boundary function of a nonzero Nevanlinna function is integrable, so it is nonzero a.e.); two independent papers cite [Du, Theorem 2.2] for exactly this |
| HJ | DOI metadata: 1994 book (series volume 28 missing, P7) | background only |
| Ka | DOI metadata: Math. USSR-Sb. 45 (1983), no. 3, 397–410 (correct; the Russian original has pp. 397–411, P7) | title matches the described result |
| KV | DOI metadata: Indiana Univ. Math. J. 41 (1992), no. 4, start page 1143; pages 1143–1164 per [NO] and the Folland–Sitaram survey (MR 94d:42018) | as described in [NO]: nonzero F, support of finite measure, complement of the spectrum of infinite measure, answering Benedicks |
| Ki | DOI metadata: J. Math. Sci. (N.Y.) 243 (2019), no. 6, 895–899 | per [KP, Introduction]: a modification of the [NO] construction turns any set of finite positive measure into such an E by a small perturbation |
| KP | DOI metadata: J. Fourier Anal. Appl. 27 (2021), no. 2, Paper No. 33; arXiv:2006.02561 | Introduction and Theorems 1.3, 1.8 |
| Ko | DOI metadata: Proc. Amer. Math. Soc. 129 (2001), no. 10, 3037–3047 | bounded spectra (finite unions of intervals) |
| LS | 20 (1974), 102–111 (MR 0477719), matching three independent reference lists | bounded spectra |
| Na | Algebra i Analiz 5:4 (1993), 3–66; St. Petersburg Math. J. 5:4 (1994), 663–717 (journal archive page) | Theorem I (Turán), Theorem II (quantitative Amrein–Berthier: ‖f‖² ≤ C e^{C\|E\|\|Σ\|}(...)), §3.5 read in full (§3.5(a)) |
| NO | DOI metadata: book chapter, Oper. Theory Adv. Appl. 261, 2018, pp. 389–393; arXiv:1701.09114 (v1 only) | theorem and construction of Q_n; the quote is verbatim at the end of §2 (page 4 of v1); C1 concerns the description of the preceding sentence |
| OU1 | DOI metadata: C. R. Math. Acad. Sci. Paris 349 (2011), no. 11–12, 679–681 | uniqueness sets for unbounded spectra (used by [AO]) |
| OU2 | University Lecture Series 65, Amer. Math. Soc., 2016, DOI 10.1090/ulect/065 (publisher's catalogue) | background |
| Pe | DOI metadata: Ann. Inst. Fourier 25 (1975), no. 2, 127–169 | Riesz products, singularity |
| Ru | Interscience Tracts 12, 1962 (standard) | Ch. 1, dual groups, Plancherel, uniqueness |
| Zy | 2nd ed., 1959 (standard) | Vol. I Ch. V §7 Riesz products; Vol. I Ch. IX H-sets (Kahane's survey places Bari's theorem at Vol. I p. 349, in this chapter) |

No invented reference; every DOI resolves to the cited work.

### 3.7 Sources consulted (all downloaded to `/tmp/dzs_audit1/`)
- The Nazarov–Olevskii arXiv PDF (v1) and the project's existing copy of its source (`data/src/P113`).
- The Amit–Olevskii arXiv PDF (v2) and source.
- The Kislyakov–Perstneva arXiv PDF (v1).
- Nazarov 1993, Russian original (full text from the journal archive, 64 pp.).
- DOI registration metadata for 11 of the 12 DOIs; the twelfth (OU2) was checked on the publisher's catalogue page.
- Two papers citing [Du, Theorem 2.2] for the boundary-uniqueness statement.
- Kahane's survey "Sets of uniqueness and sets of multiplicity" (2002), for the Zygmund locator.
- The Folland–Sitaram survey and two other reference lists, for the pages of [KV] and [LS].

## Re-review of revision 1

STATUS (2026-12-08, paper auditor 1, re-review): COMPLETE. Verdict on revision 1: **PASS.** All seven required fixes of
this audit (S1–S5, M1, C1) are applied verbatim, S2 with a consistent renaming. The merged scope statement is accurate and
introduces no error. No theorem, constant, equation or number changed apart from the required new Problem 2. The build is
clean and the md5 values match. No required fix remains; three optional wording points are in R.5.

Audited files: `main.tex` md5 12770e67d3cca47fa024aede222df18d, `main.pdf` md5 da3d1bc7ec8ff2dc6be91e27c85900c1, 15 pp.
Both values equal those in `STATUS.md` and `REVISIONS.md` and were rechecked at the end. I compared revision 1 word by word
with my saved copy of revision 0 (md5 d0f6e5b7af80fca38d7d7f438a80eac6) and read `REVISIONS.md` and `STATUS.md`.
`AUDIT_paper_2.md` was not read. Line numbers below refer to revision 1.

### R.1 Required fixes of this audit

| ID | Location | Applied? |
|---|---|---|
| S1 | §1.2(5), l. 87–91 | Yes, verbatim. Rechecked: the difference condition implies 2W-separation, since the ordered pairs (λ,λ') and (λ',λ) give 2\|λ−λ'\| > 4W. So the pieces λ+[−W,W] are disjoint with measure 2W. For each t at most one ordered pair has \|λ−λ'−t\| ≤ 2W, so H ≤ 2W. |
| S2 | Remark 3.7(2), l. 255–259 | Yes, verbatim, with my interval C_J = k_J+[−W,W] renamed L_{J,0} in all four places. C_J now keeps its paper-wide meaning ∏(2A_j+1), as in item (4) of the same remark. Argument rechecked under the new name (below). |
| S3 | §1.4, l. 132 | Yes, verbatim, followed by the merged sentences (R.2). |
| S4 | §8, first item, l. 579 | Yes, verbatim, followed by one merged sentence (R.2). |
| S5 | Problem 2 and the paragraph after it, l. 590–594 | Yes, verbatim. The general (non-Riesz) question is dropped, and the paper makes no claim about it. |
| M1 | Remark 5.9, l. 400 | Yes, verbatim: norm balls μ+B_{2W}, and a constant depending on n, W and the norm. |
| C1 | §1.1, l. 64 | Yes, verbatim ("an earlier sentence of the same remark"). |

Recheck of S2. For fixed ε, the sets counted for different J are disjoint, because the L_{J,i} are. The ε-integral equals
|L_{J,0}||L_{J,i}| − Σ_ν|Σ_ν∩L_{J,0}||Σ_ν∩L_{J,i}|. Summing over i ≤ m < J uses Σ_{i≤m}|Σ_ν∩L_{J,i}| ≤ M and
Σ_ν|Σ_ν∩L_{J,0}| = 2W. The hypotheses hold for both families:
- For Riesz skeletons, (S1) makes Λ ∪ (Λ+Λ) 4W-separated, and all A_j ≥ 1.
- For Λ^{[d]} under (a), a nonzero element of Λ^{[2d]} with top index J ≥ 2 has modulus at least k_J − (2d−1)k_{J−1} > k_J/2,
  and one with J = 1 has modulus at least k_1 ≥ 9W. So Λ^{[d]} is 2W-separated.

Optional items of this audit: P1 and P4–P7 were taken verbatim. P2 was superseded by the other audit's rewrite of the same
sentence, which I checked (R.3). P3 was declined, which is acceptable for an optional item.

### R.2 The merged scope statement
I checked it in all five places (the abstract; §1.3 after Corollary 1.1; §1.4; the paragraph after the proof of Corollary
5.3; §8, first item) and in the new clause of §1.5.
- **Lattice skeletons.** The skeletons constructed for Corollary 5.3(iii) have k_j = 4Wk'_j with integers k'_j, so
  Λ ⊂ 4Wℤ. Corollary 3.4(a) applies with c = 4W and b = W < c/2 and excludes every nonzero function vanishing off a set of
  finite measure. The statement is correct in the abstract, §1.3, §1.4 and the proof of Corollary 5.3.
- **"Information not available from (3.4) or periodization only if Λ+[−W,W]+cℤ has full measure for every c > 0 and
  Λ+[−W,W] violates (3.4)."** Correct. Both known exclusions pass to subsets: a periodization gap of Λ+[−W,W] is a gap of
  every subset, and (3.4) passes to subsets by intersecting the pieces. So if Λ+[−W,W] has a gap modulo some c or satisfies
  (3.4), every function vanishing off a set of finite measure with spectrum in it is already excluded, by Proposition
  3.3(A1) or [Na, §3.5]. The statement is a necessary condition, so it stays true if further known exclusions exist.
- **"Riesz skeletons satisfying (S1) violate (3.4)."** This is Remark 3.7(2), rechecked in R.1. In the abstract, "our growth
  conditions" includes (S1).
- **"No such Riesz skeleton is known" and "we do not know whether any of them has the first property."** This is Problem 2
  (Riesz skeletons with (S1) and (S2)), and the expectation after it is labelled. The paper makes no claim about non-Riesz
  skeletons, so my optional observation in §3.5(e), which the writer did not take, creates no conflict.
- **"Theorem 1 is new in its generality."** Accurate, and qualified at once by the sentence on known exclusions; the new
  clause of §1.5 refers to it.
- **"Theorem 2 is not affected."** Correct: the exclusions concern functions vanishing off sets of finite measure, while
  Theorem 2 concerns every pair F, G in H_{Λ,W} with FG = 0, which they do not imply.
- **Unchanged text.** No unchanged sentence conflicts with the merged statement. I searched for "dyadic", "new", "no
  information", "periodization argument" and "Nazarov's theorem".

### R.3 Nothing else changed in substance
- The word diff between the revisions has 21 hunks, each listed in `REVISIONS.md`. Of the 32 theorem-like and problem
  environments, only Problem 2 changed, as required. The two numbered equations, (5.2) and (7.6), are unchanged, and all 52
  labels keep their revision 0 numbers.
- Proofs changed only in four places: the wording "up to one point" in Lemma 2.1, the addition to Remark 3.7(2), the last
  sentence of the proof of Corollary 5.3 (correct, see R.2), and Remark 5.9 (M1).
- Other changes from the other audit, which I checked for correctness without reading that audit:
  - "Every sufficiently large integer N" before Proposition 7.1 is correct and matches the source. Its construction places
    the support intervals at the points jN and needs them to avoid [k+0.4, k+0.6] for every integer k.
  - The rewritten remark after Proposition 7.5 is correct. The threshold (7.6) involves F only through C and |S|, since C_0
    and C_N are absolute and C_J and W_J come from the skeleton. The identity M_J/σ_J⁴ = (35/18)^{|L|} forces C ≥ (35/18)^{|L|}.
  - The Russian original of [Ki], Zap. Nauchn. Sem. POMI 467 (2018), 108–115, is confirmed in zbMATH (Zbl 1440.43014,
    "translation from Zap. Nauchn. Semin. POMI 467, 108-115 (2018)").
  - I also reconfirmed vol. 28 of [HJ] (Zbl 0827.42001) and pages 397–411 of the Russian original of [Ka] (Zbl 0523.42005).

### R.4 Hygiene
- **Build.** I compiled a copy in `/tmp/dzs_rereview1/build` with three `pdflatex` passes. Each exited 0, and `main.log` has
  no warnings, no undefined references or citations, and no overfull or underfull boxes. The PDF has 15 pages, and its text
  (`pdftotext`) is identical to that of the shipped `main.pdf`.
- **Metadata.** `pdfinfo` gives the paper title as Title, "Curated by Paata Ivanisvili" as Author, and empty Creator and
  Producer.
- **Names.** The author line, the PDF author and the acknowledgment line are unchanged from revision 0. No company or product
  name occurs in `main.tex` outside the acknowledgment line.
- **md5.** Both values match `STATUS.md`.

### R.5 Optional wording points (not required)

| ID | Location | Point | Suggested text |
|---|---|---|---|
| Q1 | §1.3, l. 119 | The last statement of Corollary 1.1 is existential. Lying in 4Wℤ is a property of the constructed skeletons, as §1.4 and the proof of Corollary 5.3 say. | Replace "The skeletons in its last statement lie" by "The skeletons constructed for its last statement lie". |
| Q2 | Remark 3.7(2), l. 255 (from my block S2) | The disjointness of the intervals L_{J,0} and L_{J,i} also uses that the points k_J and k_J+k_i are pairwise distinct. This holds for both families, because k_{j+1} > 4k_j. | Replace "contains $k_J$ and $k_J+k_i$ for $1\le i<J$" by "contains the pairwise distinct points $k_J$ and $k_J+k_i$, $1\le i<J$". |
| Q3 | §1.2(5) and the later uses of "(3.4)" | Theorem-like environments share the equation counter, so 3.4 is also the number of Corollary 3.4, which is cited in the same sentences of §1.4. Every use of "(3.4)" is tied to [Na] or §1.2(5), so the context is unambiguous. | Optionally write "condition [Na, (3.4)]" at the first use in each section. |
