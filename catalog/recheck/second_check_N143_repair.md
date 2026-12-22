Curated by Paata Ivanisvili

# Second check: the gap in the printed proof of Theorem A of Nazarov–Sodin–Volberg and the repair on the sheet N143

Tuesday, 22 December 2026, 01:02–01:30 PT. Checked text: the item "A gap in the printed proof of Theorem A, and a repair" in `problems/N143-*/problem.tex`, version md5 `fbd0b434d6a606256e020b82eb82ceda`. I am not the author of the repair.

*Independence.* My own proof (Section 3) was finished at 01:14 PT, before I opened the item. The task named some ingredients (the end-point case for arbitrary sequences, divided differences, an inequality for the logarithm). So my attempt was not blind in the strict sense. The proof of the end-point case and the division into cases are different from those on the sheet and in the target folder.

## 1. Verdict

| Question | Answer |
|---|---|
| Is there a gap in the printed proof for an interior maximum and K ≥ 1? | **Yes**, in all three versions. The last inequality of §3 is false in general; two explicit examples in Section 2. |
| End-point case (∗), arbitrary sequences with M₀ = 1 and non-increasing u_j | **VALID** (three independent proofs, one of them in Section 3) |
| Case (a) | **VALID** |
| Case (b), with n ≤ K and with n > K | **VALID** |
| "Theorem A holds as stated", with the unrounded Bang degree | **VALID** |
| What the item says about the printed proof and about Bang's paper of 1953 | correct |

**The repair is VALID. No correction is necessary.** The sentence in brackets on the sheet has been replaced as requested (Section 8).

## 2. The gap

*Sources read:* Math. Scand. 95 (2004), 59–79 (journal PDF); arXiv:math/0208233, versions 1 and 2, and the TeX source.

*Place:* the last display of §3, journal p. 67 (arXiv v2 p. 10, v1 p. 8), second "≥". With u_j = M_{j−1}/M_j, K = K_f = ⌊log 1/‖f‖⌋ and N₁, N₂ zeros on the two sides of x_*, the text says

  1 > (1/e){Σ_{K<j≤N₁} + Σ_{K<j≤N₂}} u_j ≥ (1/e){Σ_{K<j≤N₁} + Σ_{N₁<j≤N₁+N₂}} u_j = (1/e) Σ_{K<j≤N} u_j.

The step needs Σ_{K<j≤N₂} u_j ≥ Σ_{N₁<j≤N₁+N₂} u_j. The left sum has max(N₂−K, 0) terms, the right sum has N₂ terms. Logarithmic convexity says that the terms on the right are not larger, but there are more of them. So the step is justified for K = 0. For K ≥ 1 it holds only if u_j decreases fast enough. For constant u_j it fails whenever K ≥ 1 and N₂ ≥ 1. In that case the two inequalities that the text has proved give only N < eA+2K, and the theorem says N < eA+K (A = 1/u_j).

*Example 1.* f(x) = (4/e)x(1−x), A ≡ 2, M_j = 2^j. Then ‖f‖ = 1/e, ‖f′‖ = 4/e ≤ 2, ‖f″‖ = 8/e ≤ 4, so f ∈ 𝒞_A. The function B_f = max{|f|, |f′|/(2e), |f″|/(4e²)} has its only maximum at x_* = ½, with B_f(½) = 1/e. K = 1 and N₁ = N₂ = 1. The printed line reads 1 > 0 ≥ 1/(2e).

*Example 2 (all sums nonempty).* f(x) = (16/e)x²(1−x)², A ≡ 5, M_j = 5^j. The norms of f, f′, …, f⁗ are 0.368, 1.133, 11.77, 70.63, 141.3, at most 1, 5, 25, 125, 625. The maximum of B_f is at ½. K = 1 and N₁ = N₂ = 2. The step reads 2/5 ≥ 3/5.

In both examples log 1/‖f‖ = 1 is an integer, so the rounding plays no role; e^{−1/2}f gives the same with log 1/‖f‖ = 3/2. Theorem A itself is true in both (½ < e and 3/5 < e).

*Other slips in §3 of the print. None of them affects the sheet.*
- The level count in the special case starts at the first integer above log 1/‖f‖. So it gives Σ_{j≥K+2} and not Σ_{j≥K+1} if log 1/‖f‖ is not an integer. This is the "rounding" named on the sheet; (∗) removes it.
- In property (iv), A(q) should be A(q+n); property (vi) is right.
- The property of the pasted function b_f is needed for steps towards x_* (b_f(x−h) < e^{−j+1}). It follows from (iii) and (iv) by multiplication over the switching points, as in formula (32) of Bang's paper.

## 3. My own proof of Theorem A for an interior maximum

Notation: u_j = M_{j−1}/M_j, non-increasing; [t] is the integer part.

**Lemma E (end-point case, unrounded).** Let u₁ ≥ … ≥ u_N > 0, M_j = M_{j−1}/u_j, 0 ≤ K < N, T = (1/e)Σ_{K<j≤N} u_j. Let F ∈ C^N[0,X], X ≤ T, |F^{(j)}| ≤ M_j for K < j ≤ N, and F^{(j)}(x_j) = 0 with 0 ≤ x₀ ≤ … ≤ x_{N−1} ≤ X. Then |F(0)| ≤ e^{−(K+1)}M₀.

By Rolle's theorem this contains (∗) (if N ≤ [λ], the sum in (∗) is empty): if |F(0)| = e^{−λ}M₀ and K = [λ] < N, then |F(0)| > e^{−(K+1)}M₀, so X > T, that is Σ_{K<j≤N} u_j < eX.

*Proof.* Let p be the largest index with u_p = u_{K+1}. Put Ψ_N = M_N, Ψ_j(s) = min(M_j, ∫₀^sΨ_{j+1}) for p ≤ j < N, and Ψ_j(s) = ∫₀^sΨ_{j+1} for j < p. Downward induction gives |F^{(j)}(x)| ≤ Ψ_j(X−x) for x ≤ x_j. So it is enough to show Ψ₀(T) ≤ e^{−(K+1)}M₀. Replace u₁,…,u_K by u_{K+1} and keep M_j for j ≥ p. Then the functions Ψ_j do not change and M₀ does not increase, so we may assume u₁ = … = u_p. After scaling, u₁ = … = u_p = 1 and M₀ = … = M_p = 1. We use induction on the number of different values among u_{K+1},…,u_N, for all K and N at once. Let n = p−K ≥ 1.

*Case p = N.* Ψ₀(T) = (n/e)^N/N! ≤ e^{−(K+1)}, because N!/n^N ≥ n!/n^n ≥ e^{1−n}.

*Case p < N.* Let v = u_{p+1} < 1, h = n(1−v)/e, T′ = T−h. So T′ is the number T for the sequence u′_j = min(u_j,v), which has fewer values. Let γ_m = e^{m−1}m!/m^m and γ = e^{n−1}p!/n^p. Then 1 = γ₁ ≤ γ₂ ≤ … (as (1+1/m)^m ≤ e) and γ ≥ γ_n. We claim

  Ψ_i(T′) ≤ γ·(nv/e)^{p−i}/(p−i)! for 0 ≤ i ≤ p.  (E)

- i = p: Ψ_p ≤ 1 ≤ γ.
- i ≤ K: we use the induction hypothesis for the sequence (u′_{i+j})_{j≥1} and K−i in place of K. Its number T is again T′, its M₀ is v^{p−i}, and its functions are not smaller than Ψ_i, Ψ_{i+1}, …, because fewer minima are taken. So Ψ_i(T′) ≤ e^{−(K−i+1)}v^{p−i}. This is at most the right side of (E), because n^i(p−i)! ≤ p!.
- K < i < p, l = p−i ≤ n−1: let T₀ = (1/e)Σ_{j>p}u_j and A_l(s) = v^{−l}Ψ_{p−l}(T₀+sv/e). Then A₀ ≤ 1 and A_l′ = A_{l−1}/e, and the induction hypothesis for (u′_{i+j})_{j≥1} with 0 in place of K gives A_l(l) ≤ 1/e. By induction on l, A_l(s) ≤ γ_{[s]}(s/e)^l/l! for s ≥ l: at s = l the right side is 1/e, between two integers we integrate the bound for l−1, and at an integer the right side does not decrease. For s = n this is (E), since T′ = T₀+nv/e and γ_n ≤ γ.

Taylor's formula from T′ to T, with Ψ_p ≤ 1, and the binomial formula give Ψ₀(T) ≤ Σ_{i≤p} γ·(nv/e)^{p−i}/(p−i)!·h^i/i! = γ(n/e)^p/p! = e^{−(K+1)}. ∎

**Theorem A, interior maximum.** Let ‖f‖ = |f(x_*)| = e^{−L}, K = [L], θ = L−K. Let the two sides have lengths ℓ₁+ℓ₂ = 1 and N₁ ≥ N₂ = n ≥ 1 zeros, N = N₁+n. Then Σ_{K<j≤N} u_j < e.

(a) *Let n > K and Σ_{K<j≤n} u_j ≥ n·u_n.* Lemma E on both sides gives e > Σ_{K<j≤N₁} u_j+Σ_{K<j≤n} u_j. The last sum is at least n·u_n ≥ Σ_{N₁<j≤N} u_j.

(b) *Otherwise* divide f by the n linear factors of the zeros on the short side. On the other side the quotient g is a divided difference, so |g^{(j)}| ≤ j!M_{n+j}/(n+j)!. For G = n!g/M_n the ratios are (1+n/j)u_{n+j}. Let |G(x_*)| = e^{−L′}, K′ = [L′] ≥ 0, y_i = eℓ₂/u_i, Y = y_n, r_i = u_i/u_n. Then L′+n ≤ L+Σ_{i≤n}log y_i−log n!. Lemma E for G gives Σ_{K′+n<j≤N} u_j < eℓ₁. It remains to bound S = Σ_{K<j≤K′+n} u_j. If K′+n ≤ K, then S = 0. Otherwise

  S/u_n ≤ Σ_{K<i≤n}(r_i−1)+(K′+n−K) ≤ θ+(n·log Y−log n!)+R, R = Σ_{K<i≤n}(r_i−1−log r_i)−Σ_{i≤min(K,n)}log r_i.

Here n·log Y−log n! ≤ Y−1, because n! ≥ e(n/e)^n. And R ≤ 0: this is clear for n ≤ K. For n > K the failure of (a) gives Σ_{K<i≤n}(r_i−1) < K. With r = r_{K+1}, the largest of these r_i, we get R ≤ K(1−log r/(r−1)−log r) ≤ 0, because r−1 ≤ r·log r (for r = 1, R ≤ 0 is trivial). So S ≤ u_n(Y−1+θ) < u_nY = eℓ₂. The sum of the two estimates is e(ℓ₁+ℓ₂) = e. ∎

## 4. The repair on the sheet, line by line

| Step | Check |
|---|---|
| Claim; reflection; n = 0 | "K < j" is the same as "log 1/‖f‖ < j" for integers j, also if l is an integer. The reflection x → 1−x preserves the class. For n = 0, (∗) on [x\*,1]; N = 0 is trivial. |
| (a), D ≥ nu_n | Σ_{K<j≤N} ≤ Σ_{K<j≤m}+Σ_{m<j≤m+n}, also if K > m. The last sum has n terms, each ≤ u_n, because m ≥ n. (∗) gives the strict inequality < e(1−x\*), and nu_n ≤ D = ex\*. Correct. |
| f = Pg | g(x) = f[x,z₁,…,z_n], since f vanishes at the z_i (confluent for multiple zeros). g^{(j)}(x) = j!·f[x,…,x,z₁,…,z_n] with j+1 entries x, and this is j!·f^{(n+j)}(η)/(n+j)!. P has no zero on [x\*,1], so g has exactly the m zeros on the right. Correct. |
| Sequence of n!g/M_n | M̃_j = j!n!M_{n+j}/((n+j)!M_n), M̃₀ = 1, M̃_{j−1}/M̃_j = (1+n/j)u_{n+j}, a product of non-increasing factors. (∗) applies. |
| κ | log(M_n/(n!\|g(x\*)\|)) = l+Σlog(1/u_i)+log\|P(x\*)\|−log n!, and \|P(x\*)\| ≤ (x\*)^n = (D/e)^n. This is the first inequality. With D = znu_n and n·log n−log n! ≤ n−1 one gets l−1+n·log z−Σlog y_i. Correct. |
| q ≥ 0 | \|n!g/M_n\| ≤ 1, so κ ≥ 0. Correct. |
| Use of (∗) for n!g/M_n | The integer of (∗) is at most q, and a larger lower limit makes the sum smaller. (1+n/j)u_{n+j} ≥ u_{n+j}. So Σ_{n+q<j≤N}u_j < e(1−x\*). Correct. |
| "It is enough to show Σ_{K<j≤n+q}u_j ≤ D" | D+e(1−x\*) = e; also right if n+q < K. |
| q < K+n·log z−Σlog y_i | From q ≤ κ and l−1 < K. Correct. |
| n ≤ K | The number of terms is less than n(1+log z), or zero. Every index is > K ≥ n, so every term is ≤ u_n. 1+log z ≤ z. The sum is ≤ nzu_n = D. Correct. |
| n > K | (∗) on [0,x\*] gives Σ_{K<j≤n}y_j < nz, so Y < K−(1−z)n ≤ K. For K = 0 this is a contradiction, so the case does not occur. Correct. |
| log y_j ≥ θ(y_j−1) | y_j ∈ [1,y]; the graph of log lies above its chord on [1,y]. For i ≤ K, y_i ≥ y. Correct. |
| Last estimate | (n−K)+Y+q ≤ n(1+log z)+(1−θ)Y−K·log y. Since 0 ≤ θ ≤ 1 and Y ≤ K, (1−θ)Y ≤ (1−θ)K. And 1−θ ≤ log y is equivalent to log y ≥ 1−1/y. Finally n(1+log z) ≤ nz. Correct. |

*Real values.* The item assumes that f is real-valued, as Rolle's theorem requires. This is no loss: if f is complex-valued and αf(x\*) > 0 with |α| = 1, then Re(αf) is in the same class, has the same norm, and vanishes at all zeros of f with at least the same multiplicity.

## 5. The end-point case (∗)

The sheet refers to the proof of (5) in N144. The sheet N144 contains only the idea. The complete proof is in `targets/bang-degree-2/constructor_A.md` (md5 `064554c254443dbc1f6c4e9d0fbf19cc`), Section 3, Lemma 1 (i), Lemma 2 and (3.3). I read it line by line.

- *Lemma 1 (i).* The comparison functions satisfy Ψ_j = Ψ_{j+1}/e on [0,h_{j+1}] and (Ψ_j/e)′ = A(i)Ψ_j on the i-th interval. Start: x ≤ e^{x−1}. Step (α): factor r = A(j+1)/A(j+2) ≤ 1. Step (β): G = ex−((e−1)²/2−1)r with (e−1)²/2 = 1.476 > 1 for x ≥ (e−1)r. For x ≤ (e−1)r, G is convex in r, with values ≤ ex and 1+x+x²/2 at the ends. All correct.
- *Hypotheses used:* 0 < A(1) ≤ … ≤ A(N) and |f^{(j)}| ≤ M_j along the path. No regularity of the sequence is used, and the length of the interval is arbitrary. So (∗) holds for every sequence with M₀ = 1 and non-increasing u_j, in particular for the sequence M̃_j of case (b).
- *Value at the end-point:* the proof of (3.3) uses only e^{−(K+1)} < |f(x₀)|. It does not use that x₀ is a maximum point. So the remark on the sheet is right.

The blind reconstruction of that target has a second proof (its Lemmas 1.1 and 2.1), and Lemma E above is a third one. The constant is sharp: N = 1, K = 0, f(x) = e^{−θ}(1−x), θ → 1.

## 6. Numerical tests (evidence only)

| Test | Result |
|---|---|
| Lemma E: extremal recursion Ψ, 60,000 random sequences, N ≤ 9, all K | max e^{K+1}Ψ₀(T)/M₀ = 1.0000 for K = 0 (N = 1), 0.500 for K = 1, smaller for K ≥ 2 |
| Inequalities of case (b) of the sheet, 497,028 random admissible cases (410,336 with n ≤ K, 86,692 with n > K); inequality of case (a), 92,622 cases | no violation; largest Σ_{K<j≤n+q}u_j/D = 0.876 |
| My case (b), 165,076 random cases (126,792 with n ≤ K, 38,284 with n > K) | no violation; largest S/(eℓ₂) = 0.961 |
| Theorem A: 12,000 random polynomials with N ≤ 5 zeros in [0,1], each with the worst admissible sequence and log 1/‖f‖ → K+1 | largest Σ_{K<j≤N}u_j/e: 0.452 for zeros on both sides of the maximum; 1.000 for zeros on one side only (N = 1) |

## 7. Literature

- Bang, Math. Scand. 1 (1953), 137–152 (scan read): Theorem V says z_q > (1/e)Σ_{j≤q}m_{j−1}/m_j − C for the zeros z₀ < z₁ < … on a half-line, with C independent of q. It is asymptotic, as the sheet says. The computation (32), (33) also gives the end-point case, with rounding, if the path starts at the maximum point.
- Rainer, Nonlinear Anal. 237 (2023), 113372, Corollary 3.6: at most 2𝔫 zeros in general, with a rounded degree, and at most 𝔫 if the base point is not strictly between two zeros. The same bound is Proposition 10.1 of arXiv:2606.08183 and Proposition 3.2 of arXiv:2610.21725. These papers do not mention the gap.
- I found no erratum and no complete proof for an interior maximum. The full bound 𝔫_f in this case is new as far as I can tell. It is a small result.

## 8. Wording

*Sheet N143.* The text of the item is accepted as it stands. Changed as requested: "(Our derivation; it has not been checked by a second reader.)" → "(Our derivation, checked by a second reader.)".

*Optional, not applied:*
1. After "(The proof of (5) in N144 uses only the value of the function at the end-point.)" add: "A complete proof of ($*$) is in \texttt{targets/bang-degree-2/constructor\_A.md}, Section 3, Lemmas 1 and 2."
2. After "because the second sum has more terms." add: "(Example: $f=\frac4ex(1-x)$, $M_j=2^j$; here $K=N_1=N_2=1$, the first sum is empty and the second is $\frac12$.)"

*Other places that still call the proof unchecked or the question open. I did not change them, because they are not part of the task.*
1. N145, remark on Theorem A: "a proof of the bound $\mathfrak n_f$ for an interior maximum, not yet checked by a second reader, is" → "a proof of the bound $\mathfrak n_f$ for an interior maximum, checked by a second reader, is".
2. N144, "What remains open": delete the item "The bound $\mathfrak n_f$ for the number of zeros when $|f|$ has its maximum only inside $(0,1)$: …".
3. N144, item (5): "(For the proof of Theorem~A in \cite{NSV} see the remark in N145.)" → "(For an interior maximum the bound $\mathfrak n_f$ holds too; a proof, checked by a second reader, is in the section on previous results of N143. For the proof of Theorem~A in \cite{NSV} see the remark in N145.)"
4. `targets/bang-degree-2/AUDIT.md`, "Open", line N144: delete "; Theorem A of [NSV] for an interior maximum", or add "(proved on N143, checked)".

## 9. Files changed

| File | md5 before | md5 after |
|---|---|---|
| `problems/N143-*/problem.tex` (one sentence) | `fbd0b434d6a606256e020b82eb82ceda` | `16c990ea33fb0b34bf141be65cc5d7d2` |
| `problems/N143-*/problem.pdf` (rebuilt; 5 pages, no overfull line, no undefined reference) | `2af3cf8c7ba712456889087ca253dd86` | `07d8bf9b3b58bf253b5c9dfa76766f20` |
| `catalog/recheck/second_check_N143_repair.md` | new | this file |

One line for the log is in `/tmp/coord/log/N143.md`. No git command that writes was run.
