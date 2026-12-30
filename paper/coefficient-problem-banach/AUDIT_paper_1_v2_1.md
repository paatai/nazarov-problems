Curated by Paata Ivanisvili

# Paper audit 1 — paper/coefficient-problem-banach/main.tex, Section 8 (new), abstract, new sentences (problem N142)

Auditor 1 (hostile). Commit audited: a7c12aa6e, `main.tex` md5 `7f41cdc2e9fc33ce1a128a9c475eb02e`. Audit finished: 29 December 2026, 17:33 PT; additions until 17:44 PT.
Not read: `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md` of the target, the report of auditor 2.

## Verdict: ACCEPT WITH FIXES (only cosmetic fixes; no fatal, major or minor issue in the mathematics)

| Statement | Verdict |
|---|---|
| Proposition 8.1 | correct, proof complete (own derivation D1) |
| Text after the proof (weak* cluster points) | correct (D2) |
| Remark 8.2(a) | correct; one hypothesis is used silently, one phrase is too strong (issues 1, 2) |
| Remark 8.2(b) | correct; F' alone settles all x_{n,l} (issue 3) |
| New sentences in the abstract, after Corollary 5, in Sections 1.4 and 1.6 | claims agree with Proposition 8.1 |
| Shortened abstract | one unclear phrase (issue 4) |
| Sheet N142, item (x) | correct, same proof |

## Table: place – what was checked – result

| Place | What was checked | Result |
|---|---|---|
| Definition "finitely C-large" | homogeneous form for blocks: right side b_j > 0 on a finite set, norm ≤ C_0(Σb_j²)^{1/2} | ok |
| Order of the choices | n_1, F_1, n_2, F_2, …; b_j on J_i uses S_{i-2}, which is known when F_i is chosen; n_{i+1} is chosen after F_i, S_i | ok |
| (8.3) ⇒ \|x_j(S_i)\| ≥ (1+ε)a_j on J_i | triangle inequality, no information on the arguments of x_j(F_i) is needed | ok |
| (8.4) | both tails tend to 0, the second one by (1.1) for the fixed element S_i; the right side is positive because the minimum is over finitely many a_j > 0 | ok |
| (8.5) | indices of J_{i+2} exceed n_{i+1}; Minkowski; holds for every later choice of n_{i+2} | ok |
| ‖F_1‖, ‖F_2‖ | S_{-1} = S_0 = 0, so b_j = (1+ε)a_j; J_2 lies beyond n_1 | ok |
| Sums of norms | F: (1+ε)C_0\|a\| + ε(2^{-3}+2^{-5}+…) = … + ε/6; F': ε/4 + ε(2^{-4}+2^{-6}+…) = ε/3 | ok |
| Lower bounds | later terms of the same parity: j ≤ n_i ≤ n_{i+2s-2}, ‖x_j‖ ≤ 1 by (1.1), Σ_s 2^{-2s} = 1/3 | ok |
| Where completeness and (1.1) are used | convergence of the series; ‖x_j‖ ≤ 1 and the tail in (8.4) | ok, in agreement with the examples in the paper |
| a_j ≥ 0, finite J | not covered by the statement, trivial (enlarge a_j a little; one element is enough for finite J); the sentence after Corollary 5 is right | ok |
| Remark 8.2(a) | radius η_ja_j/\|x_j(F')\| ≤ 2η_j; area Σπ(2η_j)² < π; Cauchy–Schwarz | ok |
| Remark 8.2(b) | F' ∈ ℝ⊕c_0 since n/r_n → 0; x_0(F) = 1 ≥ 1/2; x_{n,l}(F') = n/r_n = a_{n,l} | ok |
| [Kad] | abstract read (arXiv:math/0312131), bibliographic data at zbMATH: vol. 11 (2004), no. 2, 161–168 | ok, relevant |
| Abstract | 1911 characters; compared sentence by sentence with version 2 | ok except issue 4 |
| "Two elements of X are always enough" (1.6) | for the second question, i.e. for finitely C-large X; not claimed for the dual condition | ok |

## Issues

**1. (cosmetic) Remark 8.2(a): inf‖x_j‖ > 0 is used.** The plank theorem as quoted in Section 1.4 needs inf_j‖x_j‖ > 0. This holds here, but it should be said. Replace "But then $\sum_j\eta_ja_j<\infty$, and for such right sides the plank theorem of Ball already gives a solution (Section 1.4)." by

```latex
But then $\sum_j\eta_ja_j<\infty$. Since $X$ is finitely $C_0$-large, $\|x_j\|\ge1/C_0$ for all $j$, and so for such right sides the plank theorem of Ball already gives a solution (Section~\ref{ssec:earlier}).
```

**2. (cosmetic) Remark 8.2(a): "do not help".** The remark shows that the obvious measure argument gives nothing beyond Ball's theorem. That combinations fail in general is also true, but for another reason. Suppose that for infinitely many j (they can only be indices with Σa_j² ≤ ε², since ‖F'‖ ≤ ε) one has |x_j(F')| = a_j and x_j(F) = -λ_j x_j(F'), where the numbers λ_j are dense in the closed unit disc (or in [-1,1]). This is compatible with (8.1), and for every λ with |λ| ≤ 1 we have inf_j |x_j(F+λF')|/a_j ≤ inf_j |λ-λ_j| = 0. Replace the first two sentences of (a) by

```latex
(a) We do not know how to get one element from two. If one knows only \eqref{eq:two}, then combinations $F+\lambda F'$ with a scalar $\lambda$, $|\lambda|\le1$, do not help. For example, if $|x_j(F')|=a_j$ and $x_j(F)=-\lambda_jx_j(F')$ for infinitely many $j$, with numbers $\lambda_j$ that are dense in the unit disc or in $[-1,1]$, then $\inf_j|x_j(F+\lambda F')|/a_j=0$ for all these $\lambda$. If one allows a loss, then one gets nothing new.
```
(The rest of (a), "Let $0<\eta_j\le\frac12$ …", stays.)

**3. (cosmetic) Remark 8.2(b).** The estimate of |x_{n,l}(F)| for |l| ≥ n is not needed: F' alone gives |x_{n,l}(F')| = a_{n,l} for all n and l, and F is needed only for x_0. Replace "we have $x_0(F)=1$, $|x_{n,l}(F)|=|l|/r_n\ge n/r_n$ for $|l|\ge n$, and $x_{n,l}(F')=n/r_n$ for all $l$." by

```latex
we have $x_0(F)=1\ge a_0$ and $x_{n,l}(F')=n/r_n=a_{n,l}$ for all $n$ and $l$.
```

**4. (cosmetic) Abstract, "have positive answers up to such a factor".** "Such a factor" refers to "a power of ln m" for m functionals; for Nazarov's question the family is infinite, and the loss is a power of ln(e/a_j) (Corollary 5). Replace "have positive answers up to such a factor" by "have positive answers up to powers of logarithms". The abstract then has 1918 characters (limit 1920).

```latex
and questions of Ball on cotype~$2$ and of Nazarov on finite subfamilies have positive answers up to powers of logarithms.
```

**5. (cosmetic) Proposition 8.1, a_j = 0.** The sentence after Corollary 5 speaks of all square-summable (a_j), the proposition of a_j > 0. Add at the end of the statement or in the text after the proof:

```latex
(If some of the $a_j$ vanish, one applies the proposition to slightly larger positive numbers.)
```

## Own derivations of the decisive steps

**D1. Proposition 8.1.** Put δ_i = min{1, a_1, …, a_{n_i}} > 0. Suppose n_1 < … < n_i, F_1, …, F_{i-1} are known, and set S_{i-2} = F_{i-2}+F_{i-4}+…. By homogeneity finite C_0-largeness gives F_i with |x_j(F_i)| ≥ (1+ε)a_j+|x_j(S_{i-2})| on J_i and ‖F_i‖ ≤ C_0‖((1+ε)a_j+|x_j(S_{i-2})|)_{j∈J_i}‖_2. Whatever the arguments of the x_j(F_i) are, |x_j(S_i)| ≥ (1+ε)a_j on J_i. Now S_i is a fixed element of X, so (x_j(S_i))_j ∈ ℓ² by (1.1), and n_{i+1} can be chosen
such that C_0[(1+ε)‖(a_j)_{j>n_{i+1}}‖_2+‖(x_j(S_i))_{j>n_{i+1}}‖_2] ≤ ε2^{-i-2}δ_i. The block J_{i+2} lies beyond n_{i+1}, therefore ‖F_{i+2}‖ ≤ ε2^{-i-2}δ_i, for every later choice of n_{i+2}. This is the point of the gap: the size of F_{i+2} is controlled by a tail that is chosen after S_i, and the block J_{i+1} in between is treated by the other element.
For j ∈ J_i the later terms of the same parity change x_j by at most Σ_{s≥1}‖F_{i+2s}‖ ≤ Σ_s ε2^{-i-2s}δ_{i+2s-2} ≤ (ε/3)a_j, because δ_{i+2s-2} ≤ a_j for j ≤ n_i. So |x_j(G)| ≥ (1+2ε/3)a_j. Norms: ‖F‖ ≤ (1+ε)C_0|a|+ε/6, ‖F'‖ ≤ ε/4+ε/12 = ε/3. ∎
With one element the construction fails exactly where it must: F_{i+1} is not small compared with a_1, …, a_{n_i}, because n_i was chosen before F_i.

**D2. Weak* formulation.** U = {φ ∈ X*: |φ(F)| < 1, |φ(F')| < 1} is a weak* neighbourhood of 0, and x_j/a_j ∉ U for all j is the same as max(|x_j(F)|,|x_j(F')|) ≥ a_j for all j. So 0 is not even in the weak* closure of {x_j/a_j}. One element would mean a neighbourhood {|φ(F)| < 1}. ∎

## Does Section 8 answer the question of the sheet?
No: N142 asks for one function; the paper and the sheet say so at every place where the proposition is mentioned. Novelty: elementary gliding-hump construction; no earlier source found; the paper calls it "elementary" and "new as far as we know", which is fair.

## What I did not check
The parts of version 2 that did not change (final after two audits). (I compiled `main.tex`: 18 pages, no warnings.)

## Patches
All five fixes are in `sidon_code_audit1/n142_fixes.diff` (`patch -p1` in the root of the repository; tested with a dry run). The patched paper was compiled in a scratch directory (three runs): no errors, warnings, undefined references, overfull or underfull boxes; 18 pages, abstract 1918 characters.
