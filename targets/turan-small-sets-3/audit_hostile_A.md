Curated by Paata Ivanisvili

# Hostile audit A: Turán's lemma with small exceptional sets, third pass (N234)

Audited: `constructor_A.md`, md5 b4f4863de040f83fcbaf67657bcb0f4b (version of 04:34 PT, 22 December 2026, with Corollary C2), and `blind_statements_A.md`, md5 65b76f3282c18581a54151d093a7184b. The first version (md5 ec5072d5…) was read completely, too; the new version adds only Corollary C2 and the paragraph after it. The blind reconstruction was not opened.
First version of this report: 05:07 PT; final version: 05:12 PT. Code: `code_audit_A/`.

Notation as in the target: I = [0,1], M = sup_I|P|, m_E = sup_{I∖E}|P|, N_δ(E) the δ-neighbourhood, Λ = Λ(P) the spread, C and c absolute constants.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Proposition R (reduction to the centre) | **VALID** (elementary) |
| Lemma B (window estimate) | **VALID** |
| Theorem C (neighbourhood criterion, all real frequencies) | **VALID** |
| Corollary C1 (at most m intervals, m\|E\| ≤ c) | **VALID** |
| Corollary C2 (form without r) and the consequence for families of sets | **VALID** (P ≢ 0 understood) |
| Theorem D (spread criterion, all measurable E) | **VALID** |
| Corollary D1 | **VALID** |
| Remark 4.3 (\|E\| ≤ cn^{−7}) | **VALID** |
| Section 5: what a counterexample must look like | **VALID** as a consequence of Theorems C, D and Remark 4.3 |
| Section 6 (numerical search) | reproduced; evidence only |
| The question of the sheet | stays **open**, and the target says so |
| Proposed sheet text | needs the wording fixes F1–F4 (Section 6) |

No proof needs a change. The required fixes concern only the proposed sheet text. Status: **partial**.

## 2. The proofs, checked line by line

**Inputs.**
- (H) Halász 1983, Theorem 1. Seen as a page image (p. 259): |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f(x)| for Re λ_j ≥ 0 and 0 < a ≤ 1. Used only for purely imaginary exponents, with a ≤ 2r ≤ 1/2.
- (L) is inequality (∗) of item (vii) of the sheet, after Cauchy–Schwarz over at most N terms. I went through its proof again: the case h = 0 is also covered (then D = 1 and δ ≥ ∫κ ≥ 3n).
- (T) is Theorem A of `paper/turan-small-sets`, rescaled to an interval K with Λ|K| in place of Λ.
- (BE06), used only in Remark 4.3, is Lemma 12.5 of Erdélyi, arXiv:1602.02315v1: |f(y)|² ≤ (n/δ)∫_{y−δ}^{y+δ}|f|² for sums of n exponentials with complex exponents. The class E_n is defined there with complex exponents (opened).

**Lemma 1, Proposition R.** With a = (r−t_*)/(1−2r) ≤ 2r the interval [a, a+1] is mapped onto [r, 1−r]. The window [s_*−r, s_*+r] lies in I. In Proposition R, |X| ≤ |E|/r = |E|^{1/2}, and B_c is non-decreasing. Correct. The converse needs the inequality only for |X| near 0; for larger |X| Turán–Nazarov gives a finite B_c.

**Lemma B.**
- (i) Mean number of holes: for k ≥ 3 the points sk/N, s ∈ [¾,1], sweep an interval of length k/(4N). For a point y ∈ F the sum of 1/k over the relevant k is at most 7/9. So E|J_s| ≤ 2 + 4Nξ.
- (ii) Outer holes: an outer hole k > N−8n+2 gives y ∈ F with |s−y| < 2ε. So t+ws or t−ws lies in N_{2εw}(X) ∩ A, and the probability is at most 4·(1/16).
- (iii) Markov and the union bound leave probability ≥ ¼. For k ∉ J_s both points t ± wsk/N lie in W∖X, which is what (L) needs.
- An exact computation with unions of intervals (`check_lemmaB_exact.py`, 4000 configurations) finds no violation of (i), (ii) or (iii). Bound (ii) is almost attained.

**Theorem C.** N = ⌈16nr/δ⌉ gives ε ≤ δ/(2r) and 2εw ≤ δ. For a fixed y the radii w ∈ [r/2, r] with y ∈ A_w have length ≤ |y−s_*|/3 ≤ r/3. So some w has |N_δ(E) ∩ A_w| ≤ r/48 ≤ w/16. The exponent 16N|E|/w ≤ 512n|E|/δ + 1 uses |E| ≤ |N_δ(E)| ≤ r/32. Correct, uniform in n, in the frequencies (equal, huge or clustered) and in δ. The constant C depends only on β = 128e/π.

**Corollary C1.** The components of a union of at most m intervals number at most m. So |N_δ(E)| ≤ |E| + 2mδ ≤ r/32 with r = 64(m|E|)^{2/3}, δ = r/(128m). Correct.

**Corollary C2.** r = max{32|N_δ(E)|, δ} ≤ 1/4; E ≠ ∅ gives |N_δ(E)| ≥ 2δ. Correct. The consequence for families with |N_δ(E)| → 0 and |E|/δ → 0 needs a bound for very small sets (Remark 4.3 or Remark S), as the text says. The example (E ⊂ N_δ(K), |E| = o(δ), K compact of measure 0) is right, because N_δ(N_δ(K)) ⊂ N_{2δ}(K).

**Theorem D.**
- *Case 1:* K ≤ 2^{12} and u ≤ 16|E|^{1/3} ≤ ½. Correct.
- *Case 2:* K_t ⊂ I, because h < 1. For t ∉ S, (T) on K_t with Λh = n−1 gives (1).
- |S| ≤ 2|E|/η, because a point y lies in K_t for a set of t of measure at most 2h.
- The components of U = N_{ηh/4}(S) have length ≥ ηh/2. So (2) holds, and the choice of δ makes its right side ≤ 7r/256 < r/32.
- Theorem C is then applied to the set S (relatively open, so measurable), not to E. This is legitimate, and I∖S ≠ ∅.
- *Exponents:* all powers of r check. η³r = 2^{27}r^{11/2}, and n/h ≤ 2Λ gives the term 2^{−14}nτ^{1/12}. Also r/δ ≤ 257/|E|.

**Corollary D1.** Correct. The hypothesis n ≥ κ^{−1}log(1/|E|) is needed only to absorb the factor |E|^{−1/2}.

**Remark 4.3.** r = n^{−2} makes the Halász factor e^{6√2}. The rest is one application of (BE06) on [s_*−r, s_*+r] and absorption of the term with M². Correct. A simpler and stronger statement is Remark S in Section 5.

**Section 5.**
- The lower bound |N_δ(S)| > r/32 for all C(c_0)|E| ≤ δ ≤ r follows as stated, and so does the number of components of N_{ηh/4}(S).
- For a family with n → ∞ the condition n ≥ κ^{−1}log(1/|E|) holds eventually: very small sets are excluded by Remark 4.3 (or Remark S), and otherwise log(1/|E|) = O(log n). The target does not say this.
- The dual formulation (Hahn–Banach, Riesz) is right.
- The two "observations" (subharmonic model, extremal nodes) are heuristic remarks. They are not used and should not go on the sheet.

**Section 6.** The rows for n = 16, 32 of `central_search_output.txt` are reproduced exactly by the script. In all 34 rows with condition number ≤ 10¹² the rate lies between 0.03y and 1.31y; the maximum is the progression with step π (one period in the window).

## 3. The attack points

| Point | Result |
|---|---|
| Explicit constants | all steps recomputed; the constant in Theorem C is max(30·2176^{1/2}β^9, 512 log β) |
| Halász's theorem | hypotheses satisfied (Re λ = 0, a ≤ ½); statement seen in the source |
| (L): holes only up to N−8n+2 | satisfied by construction; the last 8n−2 points are treated separately |
| (T) on K_t | relative density ≤ η ≤ 1/8, so u = x_t^{1/3} ≤ ½ |
| Bernstein, Markov, Remez | not used directly; only inside (T) |
| Uniformity in n, m, frequencies | yes; the frequencies enter only through Λ in Theorem D |
| n = 1; δ = r; \|E\| = 0; S = ∅; equal frequencies; c_k = 0 | trivial or covered |
| Extreme spread, P with isolated far frequencies | no condition is used in Theorem C; Theorem D has only τ ≤ c |
| Restriction of the class K in Theorem D | none: E is arbitrary measurable |

## 4. What is new

**Compared with the sheet and the paper `turan-small-sets` (version 2.1).**
- *Theorem C* is new. The nearest recorded result is Corollary 3 / 3′ of `halasz-gap-inequality`. With a collar found from the measure of N_δ(E), it gives the same exponent plus an additional term C·r/δ. Theorem C has only ½log(r/δ). The difference comes from Lemma B: dilations from a fixed range, a fine lattice, and a condition on the neighbourhood of E instead of a share 1/(64n) of mass near the ends.
- *Corollary C1* extends item (vi) (fixed m, exponent (4x)^{1/(2m)}) to m → ∞ with m|E| → 0. The locality remark of the sheet ("These inequalities can be used at every scale") does not contain it. Example: Cantor-type unions of 2^L intervals of length q^L, q < 1/4. Then m|E| = (4q)^L; locality gives the fixed rate C(q/(1−2q))^{1/2}, C1 gives C(4q)^{L/3} → 0.
- *Theorem D* extends item (i) from Λ|E| = o(n) to Λ|E|² = o(n).
- *Not contained in Theorem C:* item (vii)(b) (sets E ⊂ [2/5,3/5] with linear rate). There N_δ(E) can fill the whole middle interval.
- *Proposition R* is an elementary remark, not on the sheet.
- *Remark 4.3* is elementary: Halász and (BE06).

**Literature** (22 December 2026; 14 arXiv queries, web searches, OpenAlex lists of works citing Nazarov 1993 and 2000, Halász 1983, Borwein–Erdélyi 2006 and Friedland–Yomdin 2013, by title):
- Nazarov 1993 (Theorem 1.5, Proposition 4.4) and 2000: no B(0+) = 0 on an interval. The 1995 preprint says that the good estimate for sets close to I is not known.
- Friedland–Yomdin 2013: the measure of the good set is replaced by a metric span; the base C > 1 does not tend to 1.
- Fontes-Merz 2006: Nazarov's lemma on the torus 𝕋^d, with a constant of the form (14d/|E|)^m.
- Kovrizhkin 2001: Logvinenko–Sereda for spectra in N intervals, a constant (C/γ)^{…}. Jaye–Mitkovski (IMRN 2022): sparse spectra, good sets that are neighbourhoods or unions of intervals, L²(ℝ), a fixed constant. In spirit related to Theorem C, but with a condition on the good set and without a constant that tends to 1.
- Bourgain–Dyatlov-type uncertainty principles concern porous spectra and porous sets, with a gain h^β. They do not compare.
- Yu–Huang, arXiv:2607.17505 (SIAM J. Control Optim. 2026): fractal good sets of measure zero; the constant must depend on the bandwidth. The opposite regime.
- Friedland, arXiv:2606.24823, and Zhang, arXiv:2607.10501: already on the sheet.

**Verdict on novelty:** Theorems C and D and Corollaries C1, C2, D1 are new as far as I can tell.

## 5. Improvements (mine; not checked by anybody else)

**Remark S (very small sets, simpler than Remark 4.3).** For all n-term sums P with real frequencies and all measurable E ⊂ I with |E| ≤ 2/(π²n²): M ≤ (π/√2)·n·m_E.
*Proof.* The whole-interval Nikolskii inequality sup_I|P| ≤ (πn/2)‖P‖_{L²(I)} (Erdélyi, Theorem 2.1.3 in Sb. Math. 208 (2017) = Theorem 2.3 of arXiv:1602.02315v1, opened; quoted in item (iv) of the sheet) gives M² ≤ (π²n²/4)(m_E² + |E|M²) ≤ (π²n²/4)m_E² + M²/2. ∎
So for the problem one may assume |E| > 2/(π²n²), that is log(1/|E|) ≤ 2log n + O(1). Then the factor m^{1/2} in C1 (m ≤ c/|E|) and the factor |E|^{−1/2} in Theorem D are at most Cn.

- **O1 (D1 without the logarithm).** For every c_0 ∈ (0,1] there are κ > 0 and n_0 such that n ≥ n_0, 0 < |E| ≤ κ and M > e^{c_0n}m_E imply Λ(P)|E|² ≥ κn. *Proof.* If |E| ≤ 2/(π²n²), Remark S gives M ≤ 3n·m_E < e^{c_0n}m_E for n ≥ n_0. Otherwise log(1/|E|) ≤ 2log n + 2 ≤ κn for n ≥ n_0, and D1 applies. ∎
- **O2 (local form of Theorem C).** Let s_* be a maximum point of |P| over [r,1−r], ρ ≤ r and W = [s_*−ρ, s_*+ρ]. If 0 < δ ≤ ρ and |N_δ(E) ∩ W| ≤ ρ/32, then |P(s_*)| ≤ C(nρ/δ)^{1/2}exp(Cn|E ∩ W|/δ)m_E. *Proof.* The proof of Theorem C uses only N_δ(E) ∩ W and E ∩ W. ∎ So in a family of counterexamples with rate c_0 the set E is dust around such a point at *every* scale: |N_δ(E) ∩ [s_*−ρ, s_*+ρ]| > ρ/32 for all ρ ≤ r(c_0) and all δ with C(c_0)|E ∩ [s_*−ρ, s_*+ρ]| ≤ δ ≤ ρ and ρ/δ ≤ e^{c(c_0)n}.
- **O3 (covering form of Theorem C).** If E lies in the union of at most m intervals of total length at most ℓ ≤ 1/256, then M ≤ Cn^{5/2}m^{1/2}exp{C(√ℓ + m|E|/ℓ)n}m_E. *Proof.* Theorem C with r = 64ℓ and δ = r/(128m): |N_δ(E)| ≤ ℓ + 2mδ = r/32. ∎ Up to constants this is equivalent to Theorem C, since N_δ(E) has at most |N_δ(E)|/(2δ) components.

## 6. Fixes of the proposed sheet text

**Required.**
- **F1 (consequences in terms of the problem).** The problem asks for B(|E|) and ε_n independent of P and E. "ε_n = O(log(nm)), uniformly in m" and "a positive answer on every class with Λ(P)|E|² = o(n)" do not follow from the displayed inequalities alone, because of the factors m^{1/2} and |E|^{−1/2}; for |E| = e^{−n²} the factor |E|^{−1/2} is not e^{o(n)}. They follow with Remark S (or Remark 4.3). The sheet must say so.
- **F2 (quadratic and Cantor-type frequency sets).** "Open only for Λ(P)|E|² ≥ κn" is true but suggests more than is proved. For these sets Λ(P)/n → ∞, so Theorem D covers only |E| = o((n/Λ(P))^{1/2}); for fixed small |E| the question stays open for them. Say this.
- **F3 (families of counterexamples).** Say that Λ(P)|E|² ≥ κ(c_0)n holds for all large n (O1), or keep the hypothesis n ≥ κ^{−1}log(1/|E|).
- **F4 (Proposition R).** Restrict the central version to |X| ≤ x_0.

**Recommended.** In the proof in brief say that the lattice has N ≈ 16nr/δ points, so that the last 8n of them lie within relative distance δ/r of the end; without this the reader cannot see why a condition on N_δ(E) is enough. In the statement of C2 add P ≢ 0.

## 7. Accepted wording

```latex
\item[(viii)] \emph{Exceptional sets with small neighbourhoods, and larger spread} (third pass). Let $N_\delta(E)$ be the $\delta$-neighbourhood of $E$;
$C$ and $c>0$ are absolute constants.

(a) If $0<\delta\le r\le\frac14$ and $|N_\delta(E)|\le r/32$, then for all real frequencies
\[
\sup_I|P|\ \le\ Cn^{5/2}(r/\delta)^{1/2}\exp\bigl(6\sqrt{2r}\,n+Cn|E|/\delta\bigr)\sup_{I\setminus E}|P| .
\]
In particular, if $E$ is a union of at most $m$ intervals and $m|E|\le c$, then
$\sup_I|P|\le Cn^{5/2}m^{1/2}e^{C(m|E|)^{1/3}n}\sup_{I\setminus E}|P|$.

(b) If $n\ge2$, $0<|E|\le c$ and $\tau=\Lambda(P)|E|^2/n\le c$, then for every measurable $E$
\[
\sup_I|P|\ \le\ Cn^{5/2}|E|^{-1/2}\exp\bigl(Cn\max\{|E|^{1/6},\tau^{1/12}\}\bigr)\sup_{I\setminus E}|P| .
\]

(c) If $|E|\le\frac2{\pi^2n^2}$, then $\sup_I|P|\le\frac{\pi n}{\sqrt2}\sup_{I\setminus E}|P|$ for all $n$-term sums $P$: by the Nikolskii inequality quoted in (iv),
$\sup_I|P|^2\le\frac{\pi^2n^2}4\bigl(\sup_{I\setminus E}|P|^2+|E|\sup_I|P|^2\bigr)$. So in (a) and (b) one may assume $|E|>\frac2{\pi^2n^2}$, and then the
factors $m^{1/2}$ and $|E|^{-1/2}$ are at most $Cn$. Hence the problem has a positive answer
\begin{itemize}
\item for unions of at most $m(|E|)$ intervals, if $x\,m(x)\to0$ as $x\to0$, with $B(x)=C(x\,m(x))^{1/3}$ and $\epsilon_n=O(\log n)$; this extends
item (vi) to $m=o(1/|E|)$ intervals;
\item for every class of pairs with $\Lambda(P)|E|^2\le\varphi(n)$, $\varphi(n)=o(n)$, with $B(x)=Cx^{1/6}$; item (i) needs
$\Lambda(P)|E|\le\varphi(n)$.
\end{itemize}

(d) The question is equivalent to its central version: $|f(0)|\le e^{B(|X|)n+\epsilon_n}\sup_{[-1,1]\setminus X}|f|$ for all $n$-term sums $f$ and all
measurable $X\subset[-1,1]$ with $|X|\le x_0$, where $B(0+)=0$ and $\epsilon_n=o(n)$. The end points of $I$ cost only $e^{6\sqrt{2r}\,n}$, by Hal\'asz's theorem.

\emph{Proof in brief.} By Hal\'asz's theorem the maximum of $|P|$ over $I$ is at most $30n^2e^{6\sqrt{2r}\,n}$ times its maximum over $[r,1-r]$; let
$s_*$ be a maximum point there. Inequality $(*)$ of item (vii) is applied on a window of radius $w\in[r/2,r]$ around $s_*$, with $N\approx16nr/\delta$ lattice
points and with the window scaled by a random factor $s\in[\frac34,1]$. The last $8n$ lattice points lie within distance $\delta$ of $s_*\pm sw$. If one of them
lies in $E$, then $s_*+sw$ or $s_*-sw$ lies in $N_\delta(E)$; this has probability at most $\frac14$, if $|N_\delta(E)\cap\{\frac34w\le|y-s_*|\le w\}|\le w/16$, and averaging over $w$ gives
such a $w$. The mean number of other lattice points in $E$ is $O(1+n|E|/\delta)$, and each costs a constant factor. For (b), (a) is applied to the set $S$ of the points around which $E$ has density
more than $\eta$ at the scale $h=(n-1)/\Lambda(P)$: outside $S$ item (i) on intervals of length $h$ gives a local bound, and $S$ lies in at most $C|E|/(\eta^2h)+1$ intervals of
total length at most $C|E|/\eta+\eta h$. Here $r=\max\{|E|^{1/3},\tau^{1/6}\}$ and $\eta=512r^{3/2}$.
```

For "Open" (replacing the sentence on the necessary conditions):

```latex
By (i), (iii), (v), (vi) and (viii), in a family of counterexamples with rate $c_0$ (that is, $\sup_I|P|>e^{c_0n}\sup_{I\setminus E}|P|$, $|E|\to0$,
$n\to\infty$) one has $\Lambda(P)|E|^2\ge\kappa(c_0)n$ for all large $n$. Moreover, the points around which $E$ has density more than $\eta(c_0)$ at the
scale $(n-1)/\Lambda(P)$ form a set $S$ with $|N_\delta(S)|>r(c_0)/32$ for all $\delta$ with $C(c_0)|E|\le\delta\le r(c_0)$; so $S$ is spread like dust and
has at least $c(c_0)/|E|$ separate pieces. For quadratic or Cantor-type frequency sets, where $\Lambda(P)/n\to\infty$, (viii) covers only $|E|=o((n/\Lambda(P))^{1/2})$; for them the question for small fixed $|E|$
is open. The missing step is the central estimate of (viii)(d) for sets $X$ that reach the ends of $[-1,1]$ with positive density.
```

Do not write "solved", "for all measurable sets" without the condition on Λ, or "settled for quadratic frequencies". Credit for (viii): the lattice inequality of item (vii) and Halász's theorem.

## 8. Numerics (evidence only)

- `check_lemmaB_exact.py`: exact measures of unions of intervals, 4000 configurations, among them 226 with |N_{2εw}(X) ∩ A| ≤ w/16. The mean number of holes with k ≥ 3 is at most 0.34 of 4N|F|. The probability of an outer hole reaches the bound 4|N_{2εw}(X) ∩ A|/w. A good dilation s always exists.
- `check_geometry.py`: random sets with few or many intervals, Cantor-type sets and geometric trains. The mean number of holes is at most 0.29 of 2+4Nξ. When |N ∩ A| ≤ w/16, the share of good dilations is at least 0.94 (proof: ¼). In Theorem C, min_w|N_δ(E) ∩ A_w| ≤ 0.27·r/48. In Theorem D the bounds for |S|, |S′|, the number of components and (2) hold with factors 0.47, 0.32, 0.03 and 0.15.
- `central_search.py`: rows n = 16, 32 reproduced exactly.
