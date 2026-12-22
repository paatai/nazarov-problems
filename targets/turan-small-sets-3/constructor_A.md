Curated by Paata Ivanisvili

# Turán's lemma with small exceptional sets: a neighbourhood criterion and a spread criterion (N234, third pass)

Work: 22 December 2026, 02:35–04:28 PT. Status: **PARTIAL. The question of the sheet (all frequencies and all measurable E) stays open.**
Proved: (1) a reduction of the question to a two-sided estimate at the centre of an interval; (2) an inequality for arbitrary frequencies and
every measurable E whose δ-neighbourhood is small for some δ much larger than |E|; in particular for unions of at most m intervals with
m|E| → 0, uniformly in m; (3) an inequality for arbitrary measurable E whenever Λ(P)|E|²/n is small. Not claimed: anything for general E
with Λ(P)|E|² ≥ cn. Section 5 describes exactly which configurations remain and why the method stops there.

## Claims

Notation: I = [0,1]; an *n-term sum* is P(t) = Σ_{k≤n} c_k e^{iρ_kt}, c_k ∈ ℂ, ρ_k ∈ ℝ, with spread Λ(P) = max ρ_k − min ρ_k (over c_k ≠ 0);
|·| is Lebesgue measure; N_δ(X) = {y ∈ ℝ : dist(y,X) < δ}; M = sup_I|P|, m_E = sup_{I∖E}|P|. C, c are absolute constants.

> **Proposition R.** Let B_c : [0,1] → [0,∞) be non-decreasing, ε_n ≥ 0, and suppose that |f(0)| ≤ exp{B_c(|X|)n + ε_n} sup_{[−1,1]∖X}|f| for all
> n ≥ 1, all n-term sums f and all measurable X ⊂ [−1,1] with |X| ≤ 1. Then for all P and all measurable E ⊂ I with 0 < |E| ≤ 1/16
> M ≤ 30n² exp{6√2 |E|^{1/4} n + B_c(|E|^{1/2}) n + ε_n} m_E.
>
> **Theorem C.** If n ≥ 1, P is an n-term sum, E ⊂ I is measurable, 0 < δ ≤ r ≤ 1/4 and |N_δ(E)| ≤ r/32, then
> M ≤ C n^{5/2} (r/δ)^{1/2} exp{6√(2r) n + C n|E|/δ} m_E.
>
> **Corollary C1.** If E ⊂ I is a union of at most m intervals and m|E| ≤ c, then M ≤ C n^{5/2} m^{1/2} exp{C (m|E|)^{1/3} n} m_E.
>
> **Corollary C2.** If n ≥ 2, E ≠ ∅, 0 < δ ≤ ¼ and |N_δ(E)| ≤ 1/128, then log(M/m_E) ≤ C n (|N_δ(E)|^{1/2} + |E|/δ) + C log(n/δ).
>
> **Theorem D.** If n ≥ 2, 0 < |E| ≤ c and τ := Λ(P)|E|²/n ≤ c, then M ≤ C n^{5/2}|E|^{−1/2} exp{C n max(|E|^{1/6}, τ^{1/12})} m_E.
>
> **Corollary D1.** For every c_0 ∈ (0,1] there is κ > 0 such that n ≥ 2, 0 < |E| ≤ κ, n ≥ κ^{−1}log(1/|E|) and M > e^{c_0n} m_E imply
> Λ(P)|E|² ≥ κn.

Proposition R and Theorem C hold for all real frequencies; Theorem D holds for all measurable E.

## Claim ledger

| Claim | Tag |
|---|---|
| Proposition R | [proved], uses Halász's theorem (H) |
| Lemma B (window estimate) | [proved], uses (L) |
| Theorem C, Corollaries C1, C2 | [proved], uses (H), (L) |
| Theorem D, Corollary D1 | [proved], uses Theorem C and (T) |
| Remark 4.3 (|E| ≤ cn^{−7}) | [proved], uses the Nikolskii inequality of Borwein and Erdélyi |
| Section 5 (what a counterexample must look like) | [proved], consequence of Theorems C and D |
| Section 6 (search at the centre) | [numerical] |
| The question of the sheet | open |

## 1. Tools

**(H)** (G. Halász, 1983, Theorem 1 of his paper in *Studies in Pure Mathematics*, pp. 259–269; statement as printed on the sheet N234.)
For f(x) = Σ_{j≤n} b_je^{λ_jx} with b_j, λ_j ∈ ℂ, Re λ_j ≥ 0, and 0 < a ≤ 1: |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f(x)|.

**(L)** (Lattice inequality with holes; inequality (∗) in item (vii) of the sheet N234, with proof there; Theorem 2 of
`targets/halasz-gap-inequality`, VERIFIED on 22 December 2026.) Let f(x) = Σ_{j≤n}b_je^{λ_jx} with b_j, λ_j ∈ ℂ, N ≥ 8n an integer, and
J ⊂ {1,…,N−8n+2}, |J| = h. With β = 128e/π,
|f(0)| ≤ (128N)^{1/2} β^{2h} max_{1≤k≤N, k∉J} max(|f(k/N)|, |f(−k/N)|).
(On the sheet: |f(0)|² ≤ 128β^{4h} Σ_{k≤N,k∉J}|g(k/N)|² with g(x) = ½(f(x)+f(−x)), and |g(x)| ≤ max(|f(x)|,|f(−x)|).)

**(T)** (Theorem A of `paper/turan-small-sets`, version 2.1; item (i) of the sheet N234; verified.) Let n ≥ 2, P an n-term sum with spread Λ,
E ⊂ I measurable, |E| ≤ x. If u = max{√x, (Λx/(n−1))^{1/3}} ≤ ½, then sup_I|P| ≤ e^{7.2u(n−1)} sup_{I∖E}|P|. By an affine change of
variables: for a compact interval K, sup_K|P| ≤ e^{7.2u(n−1)}sup_{K∖E}|P| with x = |E∩K|/|K| and Λ|K| in place of Λ, if u ≤ ½.

For n = 1, |P| is constant and all statements are trivial; so let n ≥ 2 where needed.

## 2. The ends of the interval; proof of Proposition R

**Lemma 1.** Let 0 < r ≤ 1/4 and let s_* ∈ [r, 1−r] be a point where |P| attains its maximum over [r, 1−r]. Then M ≤ 30n²e^{6√(2r)n}|P(s_*)|.

*Proof.* Let |P(t_*)| = M. If t_* ∈ [r,1−r], then M = |P(s_*)|. Let t_* ∈ [0,r). Put f(x) = P(t_* + (1−2r)x) and a = (r−t_*)/(1−2r); so
0 < a ≤ r/(1−2r) ≤ 2r ≤ ½. The map x ↦ t_* + (1−2r)x sends 0 to t_* and [a, a+1] onto [r, 1−r]. The exponents of f are iρ_k(1−2r), with real part
0. By (H), M = |f(0)| ≤ 30n²e^{6n√a} max_{[a,a+1]}|f| ≤ 30n²e^{6n√(2r)}|P(s_*)|. If t_* ∈ (1−r,1], apply this to t ↦ P(1−t), which is again an
n-term sum. ∎

*Proof of Proposition R.* Let r = |E|^{1/2} ≤ 1/4 and take s_* from Lemma 1. Put f(x) = P(s_* + rx) and X = {x ∈ [−1,1] : s_* + rx ∈ E}. Then
|X| ≤ |E|/r = |E|^{1/2} ≤ 1/4, and s_* + rx ∈ I for |x| ≤ 1, so sup_{[−1,1]∖X}|f| ≤ m_E. By hypothesis |P(s_*)| = |f(0)| ≤ exp{B_c(|X|)n + ε_n}m_E ≤
exp{B_c(|E|^{1/2})n + ε_n}m_E. With Lemma 1 and √(2r) = √2|E|^{1/4} the claim follows. ∎

(The converse is trivial: the central estimate is a special case of the inequality of the sheet on [−1,1].) So the question of the sheet is
equivalent to its central version, where the point is the middle of the interval and no end-point effect is expected.

## 3. A window estimate; proofs of Theorem C and Corollary C1

**Lemma B.** Let P be an n-term sum, t ∈ ℝ, w > 0, X ⊂ ℝ measurable, N ≥ 16n an integer, ε = 8n/N, W = [t−w, t+w] and
A = {y : ¾w ≤ |y−t| ≤ w}. If |N_{2εw}(X) ∩ A| ≤ w/16, then
|P(t)| ≤ (128N)^{1/2} β^{8 + 16N|X∩W|/w} sup_{W∖X}|P|.

*Proof.* Let ξ = |X∩W|/w and F = {y ∈ [0,1] : t+wy ∈ X or t−wy ∈ X}. The maps y ↦ t+wy and y ↦ t−wy send [0,1] onto the two halves of W, so
|F| ≤ ξ. For s ∈ [¾,1] put f_s(x) = P(t + wsx), an n-term sum, and J_s = {1 ≤ k ≤ N : sk/N ∈ F}. Then k ∈ J_s if and only if t + wsk/N ∈ X or
t − wsk/N ∈ X. Let s be uniformly distributed on [¾,1].

(i) *Mean number of holes.* For k ≥ 3, the probability of k ∈ J_s is 4|{s ∈ [¾,1] : sk/N ∈ F}| = (4N/k)|F ∩ [3k/(4N), k/N]|. Hence
E#{k ∈ J_s : k ≥ 3} = 4N∫_F Σ_k 1/k dy, where the sum is over the integers k ≥ 3 with 3k/(4N) ≤ y ≤ k/N, i.e. k ∈ [Ny, 4Ny/3]. If there is such a
k, then Ny ≥ 9/4, the number of these k is at most Ny/3 + 1 ≤ Ny/3 + 4Ny/9 ≤ Ny, and each 1/k is at most 1/(Ny). So the sum is at most 1, and
E|J_s| ≤ 2 + 4N|F| ≤ 2 + 4Nξ.

(ii) *Outer holes.* Suppose some k with N−8n+2 < k ≤ N lies in J_s. Then y = sk/N ∈ F, and k/N ≥ 1 − (8n−3)/N > 1−ε, so
s = yN/k ∈ [y, y/(1−ε)) ⊂ [y, y+2ε), because ε ≤ ½ and y ≤ 1. By the definition of F one of the points t ± wy lies in X; hence one of the points
t + ws, t − ws lies in N_{2εw}(X), and both lie in A, because ¾ ≤ s ≤ 1. The set of s ∈ [¾,1] with t + ws ∈ Y or t − ws ∈ Y has measure at most
|Y|/w for every Y ⊂ A. So the probability of an outer hole is at most 4·(1/w)·(w/16) = ¼.

(iii) By Markov's inequality, |J_s| > 2E|J_s| has probability at most ½. So with probability at least ¼ we have |J_s| ≤ 4 + 8Nξ and
J_s ⊂ {1,…,N−8n+2}. Fix such an s. For k ∉ J_s the points t ± wsk/N lie in W∖X. Now (L), applied to f_s with J = J_s, gives
|P(t)| = |f_s(0)| ≤ (128N)^{1/2}β^{2|J_s|} sup_{W∖X}|P| ≤ (128N)^{1/2}β^{8+16Nξ} sup_{W∖X}|P|. ∎

*Proof of Theorem C.* Put N = ⌈16nr/δ⌉ and ε = 8n/N. Since δ ≤ r, N ≥ 16n; and ε ≤ δ/(2r). Let s_* be as in Lemma 1.

*Choice of the window.* For w ∈ [r/2, r] let A_w = {y : ¾w ≤ |y−s_*| ≤ w}. For a fixed y, the set of w with y ∈ A_w is contained in
[|y−s_*|, (4/3)|y−s_*|] and has length at most |y−s_*|/3; it is empty if |y−s_*| > r. Hence
∫_{r/2}^r |N_δ(E) ∩ A_w| dw ≤ (r/3)|N_δ(E)| ≤ r²/96, and there is w ∈ [r/2, r] with |N_δ(E) ∩ A_w| ≤ r/48 ≤ w/24 ≤ w/16. Since 2εw ≤ 2εr ≤ δ,
also |N_{2εw}(E) ∩ A_w| ≤ w/16. The window W = [s_*−w, s_*+w] lies in [s_*−r, s_*+r] ⊂ I.

*Conclusion.* Lemma B with t = s_*, X = E gives |P(s_*)| ≤ (128N)^{1/2}β^{8+16N|E|/w}m_E. Here
16N|E|/w ≤ 32N|E|/r ≤ 32(16nr/δ + 1)|E|/r ≤ 512n|E|/δ + 1, because |E| ≤ |N_δ(E)| ≤ r/32. Moreover 128N ≤ 128(16nr/δ + 1) ≤ 2176nr/δ. By Lemma 1,
M ≤ 30n²e^{6√(2r)n}(2176nr/δ)^{1/2}β^{9+512n|E|/δ} m_E, which is the claim. ∎

*Proof of Corollary C1.* If |E| = 0, then M = m_E by continuity. Let 0 < y = m|E| ≤ c := 2^{−12}, r = 64y^{2/3} ≤ ¼ and δ = r/(128m) ≤ r. Then |E| ≤ y ≤ y^{2/3} = r/64, and N_δ(E) is a union of at
most m intervals, each at most 2δ longer than an interval of E; so |N_δ(E)| ≤ |E| + 2mδ ≤ r/64 + r/64 = r/32. In Theorem C, 6√(2r) = 48√2·y^{1/3},
|E|/δ = 128m|E|/r = 2y^{1/3} and (r/δ)^{1/2} = (128m)^{1/2}. ∎

**Corollary C2 (form without r).** There is an absolute constant C such that for every measurable set ∅ ≠ E ⊂ I and every δ ∈ (0,¼] with
|N_δ(E)| ≤ 1/128:  log(M/m_E) ≤ C n (|N_δ(E)|^{1/2} + |E|/δ) + C log(n/δ)  for all n-term sums P, n ≥ 2.

*Proof.* Put r = max{32|N_δ(E)|, δ} ≤ ¼. Then δ ≤ r and |N_δ(E)| ≤ r/32, so Theorem C gives log(M/m_E) ≤ 6√(2r)n + Cn|E|/δ + log C + (5/2)log n +
½log(r/δ). For y ∈ E the interval (y−δ, y+δ) lies in N_δ(E), so |N_δ(E)| ≥ 2δ and √r ≤ √32|N_δ(E)|^{1/2} + √δ ≤ 7|N_δ(E)|^{1/2}. ∎

So the question has a positive answer for every family of sets for which there are scales δ with |N_δ(E)| → 0 and |E|/δ → 0 (as |E| → 0): for
|E| ≤ cn^{−7} use Remark 4.3 below, and otherwise δ ≥ |E| ≥ cn^{−7} and log(n/δ) = O(log n). Example: sets E ⊂ N_δ(K) with |E| = o(δ), where K is a
fixed compact set of measure 0 (then |N_δ(E)| ≤ |N_{2δ}(K)| → 0 as δ → 0).

## 4. The spread criterion

*Proof of Theorem D.* Let c be a small absolute constant (c = 2^{−48} is enough). Put
r = max{|E|^{1/3}, τ^{1/6}} ≤ 2^{−8},  η = 512r^{3/2} ≤ 1/8.

*Case 1:* Λ ≤ K(n−1), K = max{1, 128η/r}. Here 128η/r = 2^{16}r^{1/2} ≤ 2^{12}, so K ≤ 2^{12}, and (T) applies on I with
u ≤ max{|E|^{1/2}, (K|E|)^{1/3}} ≤ 16|E|^{1/3} ≤ ½. So M ≤ e^{116|E|^{1/3}n}m_E.

*Case 2:* Λ > K(n−1). Then h := (n−1)/Λ < min{1, r/(128η)}; in particular ηh < r/128.

*Dense spots.* For t ∈ I let κ(t) = min{max{t, h/2}, 1−h/2} and K_t = [κ(t)−h/2, κ(t)+h/2]; this is a compact interval of length h in I that
contains t, and κ is 1-Lipschitz. Let S = {t ∈ I : |E∩K_t| > ηh}. The function t ↦ |E∩K_t| is continuous, so S is relatively open in I. For t ∈ I∖S we apply
(T) on K_t: the density is x_t = |E∩K_t|/h ≤ η ≤ 1/8, and the spread of the rescaled sum is Λh = n−1, so u = max{x_t^{1/2}, x_t^{1/3}} = x_t^{1/3} ≤ η^{1/3} ≤ ½
and |P(t)| ≤ e^{7.2η^{1/3}(n−1)}m_E. Hence
m_S := sup_{I∖S}|P| ≤ e^{7.2η^{1/3}n} m_E.  (1)
(If S = I, then I∖S is empty; below we see that this does not happen.)

*Measure and pieces of S.* For y ∈ E the set {t ∈ I : y ∈ K_t} has measure at most 2h (h for κ(t) = t, and h/2 for each of the two end parts where κ is
constant). So ∫_I|E∩K_t|dt ≤ 2h|E|, and |S| ≤ 2|E|/η; in the same way S' := {t ∈ I : |E∩K_t| > ηh/2} satisfies |S'| ≤ 4|E|/η. If t ∈ S, t' ∈ I and |t'−t| ≤ ηh/4,
then |E∩K_{t'}| ≥ |E∩K_t| − 2|κ(t')−κ(t)| > ηh/2, so t' ∈ S'. Hence U := N_{ηh/4}(S) satisfies U∩I ⊂ S' and |U| ≤ 4|E|/η + ηh/2. Every component of U has
length at least ηh/2, so U has at most 2|U|/(ηh) ≤ 8|E|/(η²h) + 1 components. For δ > 0,
|N_δ(S)| ≤ |N_δ(U)| ≤ |U| + 2δ·#comp(U) ≤ 4|E|/η + ηh/2 + 16δ|E|/(η²h) + 2δ.  (2)

*Application of Theorem C to S.* Let δ = min{r/256, η²hr/(2048|E|)} ≤ r. Since |E| ≤ r³, 4|E|/η ≤ 4r³/(512r^{3/2}) = r^{3/2}/128 ≤ r/128; also ηh/2 ≤ r/256,
16δ|E|/(η²h) ≤ r/128 and 2δ ≤ r/128. So the right side of (2) is at most 7r/256 < r/32, and Theorem C can be applied to P and the set S (so I∖S ≠ ∅, because
|S| ≤ r/32 < 1). Together with (1),
M ≤ C n^{5/2}(r/δ)^{1/2} exp{6√(2r)n + Cn|S|/δ + 7.2η^{1/3}n} m_E.

*The exponents.* 6√(2r) ≤ 9r^{1/2} and 7.2η^{1/3} = 57.6r^{1/2}, and r^{1/2} = max{|E|^{1/6}, τ^{1/12}}. Further
n|S|/δ ≤ (2n|E|/η)(256/r + 2048|E|/(η²hr)) = 512n|E|/(ηr) + 4096n|E|²/(η³hr).
The first term is n|E|r^{−5/2} ≤ n|E|^{1/6}, because r ≥ |E|^{1/3}. For the second, n/h = nΛ/(n−1) ≤ 2Λ and η³r = 2^{27}r^{11/2}, so it is at most
2^{13−27}Λ|E|²r^{−11/2} = 2^{−14}nτr^{−11/2} ≤ nτ^{1/12}, because r ≥ τ^{1/6}. Finally r/δ ≤ 256 + 2048|E|/(η²h); since 1/h = Λ/(n−1) ≤ 2Λ/n = 2τ/|E|² and
η² = 2^{18}r³ ≥ 2^{18}τ^{1/2}, the second summand is at most 2^{12}τ/(2^{18}τ^{1/2}|E|) ≤ 1/|E|. So (r/δ)^{1/2} ≤ 17|E|^{−1/2}. This proves the
theorem in case 2. ∎

*Proof of Corollary D1.* Suppose Λ(P)|E|² < κn, i.e. τ < κ, with κ ≤ c. Theorem D and M > e^{c_0n}m_E give
c_0n < log C + (5/2)log n + ½log(1/|E|) + Cn max(|E|^{1/6}, τ^{1/12}) ≤ log C + (5/2)log n + (κ/2 + Cκ^{1/12})n.
For small κ (depending on c_0) the last bracket is at most c_0/2, and n ≥ κ^{−1}log(1/κ) is so large that log C + (5/2)log n ≤ c_0n/2: a contradiction. ∎

**Remark 4.3 (very small sets).** For |E| ≤ cn^{−7} one has M ≤ Cn^{5/2}m_E for all P. *Proof.* Take r = n^{−2} in Lemma 1 (n ≥ 2):
M ≤ 30n²e^{6√2}|P(s_*)|. By the inequality of P. Borwein and T. Erdélyi (Proc. Amer. Math. Soc. 134 (2006), 3243–3246; quoted as Lemma 12.5 in T. Erdélyi,
Sb. Math. 208 (2017), 433–464), |P(s_*)|² ≤ (n/r)∫_{s_*−r}^{s_*+r}|P|² ≤ n³(2r m_E² + |E|M²). So M² ≤ 900e^{12√2}n⁴(2n m_E² + n³|E|M²), and for
900e^{12√2}n⁷|E| ≤ ½ the claim follows. ∎ Consequently, in Theorem D one may replace |E|^{−1/2} by Cn^{7/2}, and on every class of pairs with
Λ(P)|E|² ≤ φ(n), φ(n) = o(n), the question of the sheet has the answer yes, with x_0 = c, B(x) = Cx^{1/6} and ε_n = o(n). (The finitely many n with
φ(n) > cn are covered by Nazarov's lemma with a constant ε_n.)

## 5. Bearing on the question, and what remains

**Comparison with the sheet.** (a) Item (vi) of the sheet has B(x) = 6√3(4x)^{1/(2m)} for unions of at most m intervals, with m fixed; the unrecorded
improvement in `targets/halasz-gap-inequality/audit_hostile_A.md`, Section 8, has 6√(m(m+1)x/(1−x)) with the factor (30n²)^m. Corollary C1 needs only
m|E| → 0, with a rate that depends on m|E| alone. (b) Item (i) needs Λ|E| = o(n); Theorem D needs Λ|E|² = o(n). (c) Item (vii)(b) and Corollary 3′ of
`halasz-gap-inequality` need the outer part of the window to be free of E, or to contain at most the share 1/(64n) of its measure in E; Lemma B replaces this
by a condition on the neighbourhood of E, because the window and its dilation can be chosen.

**What a counterexample must look like.** Let c_0 > 0 and consider pairs (P,E) with |E| → 0, n ≥ κ^{−1}log(1/|E|) and M > e^{c_0n}m_E. By Corollary D1,
Λ(P) ≥ κn/|E|². Let h = (n−1)/Λ(P) ≤ |E|²/κ and S = {t ∈ I : |E∩K_t| > ηh} as in Section 4 with a small η = η(c_0) (then (1) holds and
|S| ≤ 2|E|/η). By Theorem C applied to S, with a small r = r(c_0): for every δ with C(c_0)|E| ≤ δ ≤ r,
|N_δ(S)| > r/32.
(Otherwise Theorem C and (1) give M ≤ C n^{5/2}(r/δ)^{1/2}e^{(6√(2r) + C|S|/δ + 7.2η^{1/3})n}m_E < e^{c_0n}m_E, if η and r are small, C(c_0) is large and κ is
small.) So the spots where E is dense at the scale h must be spread like dust: the δ-neighbourhood of S has measure at least r/32 for every δ between C(c_0)|E|
and r, and N_{ηh/4}(S) has at least c(c_0)/|E| components, each of length at least ηh/2 with h ≤ |E|²/κ (take δ = C(c_0)|E| in (2)). In particular the configurations named on the sheet
(quadratic or Cantor-type frequency sets, sparse clusters at intermediate spacing) are settled for Λ(P)|E|² = o(n), and open only beyond this.

**The exact point where the method stops.** For f_s in the proof of Lemma B, (L) is proved with a polynomial R = Σ_{k≤N}r_kT_k (Chebyshev
polynomials T_k) that vanishes at the n numbers cos(ρ_jws/N) and has r_k = 0 at the holes; its zero-producing factor has degree about 8n, so the
outermost 8n lattice points must be free of holes. For a set
X of positive density in the outer part of every window, about 8n·|X∩A|/|A| of these points are holes for a typical dilation. Some condition on the outer holes is
necessary: if the holes are all multiples of q, the lattice inequality is false (Proposition 7 of `halasz-gap-inequality/constructor_A2.md`; between the
lattice points the sum of that example is large, so it does not contradict the central estimate). What is missing is exactly the central estimate of Proposition R for
sets X that reach the ends of [−1,1] with positive density; if it holds for all of them, the question has a positive answer. Equivalently (Hahn–Banach and the Riesz representation theorem), one needs for every such X a complex measure μ on the closure of [−1,1]∖X with
∫e^{iρ_kx}dμ(x) = 1 for all k and ‖μ‖ ≤ e^{β(|X|)n+o(n)}, β(0+) = 0.

**Two observations on other approaches.** (i) Subharmonicity of u = log|P| with the growth of an exponential sum with frequencies in [0,Λ] (bounded in the
upper half-plane, at most Λ|Im z| below) does not suffice, already for intervals E. Let φ be a smooth function on ℝ with φ(t_*) = 1, 0 ≤ φ ≤ 1 and support in an
interval E of length w; let ψ be its Poisson extension in the upper half-plane, and ψ(z) = (Poisson extension of φ)(z̄) + L|Im z| in the lower half-plane. On
the real line the normal derivative of ψ jumps by L − 2(−Δ)^{1/2}φ ≥ 0 if L = C/w with a constant C depending only on the shape of φ, so ψ is subharmonic in ℂ. Then u = c_0n(ψ − 1) satisfies u(t_*) = 0, u = −c_0n on ℝ∖E,
u ≤ 0 above and u ≤ c_0nL|Im z| below; for Λ = c_0nL this allows |E| = w = Cc_0n/Λ → 0, whereas Halász's theorem excludes this for exponential sums. So a proof
has to use more than growth. (ii) Interpolation at extremal nodes: for polynomials (frequencies tending to 0) and an end interval E, the ratio of the maximal
generalized Vandermonde determinants |det(e^{iρ_js_k})| over I and over I∖E tends to the ratio for polynomials, which is (1−|E|)^{−n(n−1)/2} (scaling), so this
route gives a rate of order n|E|,
which does not tend to 0 uniformly in n.

## 6. Numerical search at the centre (exploration only)

`code_A/central_search.py` (floating point; output in `code_A/central_search_output.txt`): for given frequencies it maximizes |P(0)|²/∫_{[−1,1]∖E}|P|² alternately over P
and over sets E of measure 2y. Families: progressions (steps π and 1.3, and with random jitter), quadratic frequencies εk² with ε from 0.1 to π, random frequencies in
[0, 10n], [0, 40n], [0, 160n], base-3 Cantor sets, a Fibonacci model set, sparse clusters of size 4, and half a cluster plus half a progression; n = 16, 32, 64 and
y between 0.02 and 0.2. The normalized rate (1/2n)log of the gain is between 0.03y and 1.31y in all rows whose Gram matrix has condition number at most 10¹² (the polynomial
cluster and some clustered sets are not reliable in double precision). The largest values occur for the progression of period 2 (one full period in the window),
the case of Nazarov's theorem on the circle; quadratic and random frequencies with large spread stay far below. The search gives no hint of a counterexample; it is a
local search and proves nothing.

## 7. Literature

Read or checked for this pass: the sheet N234 and its references; the 1995 preprint of Nazarov on the circle (`turan2.tex`, archived copy of his preprint page),
whose induction uses the group structure of the circle (even and odd parts, z ↦ z²) and whose closing remark (i) is the source of the question; the statement of Halász's Theorem 1
as printed on the sheet; the Nikolskii inequality of Borwein and Erdélyi (statement as quoted in Erdélyi, Sb. Math. 208 (2017), Lemma 12.5).

Searches on 22 December 2026 (web and arXiv: Turán–Nazarov, Remez inequalities for exponential sums, small exceptional sets, unions of intervals, number of components,
neighbourhoods, spread or bandwidth of the frequencies), in addition to the sweep `catalog/recheck/sweep3_F.md` of the same day:
- R. Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, arXiv:2607.10501v2: extrapolation from an interval, exponent O(k√δ) (on the sheet); no exceptional sets inside.
- P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), Theorem 2.1: the central estimate for all measurable exceptional sets, for real exponents (real-valued λ_j in e^{λ_jt}); its proof does not
  apply to real frequencies.
- O. Friedland, Y. Yomdin, *An observation on the Turán–Nazarov inequality*, arXiv:1107.0039: the measure of the good set is replaced by a quantity defined with covering numbers;
  the constant is (C/ω)^{n−1} with an absolute C > 1, so nothing with B(0+) = 0.
- O. Friedland, arXiv:2606.24823 (on the sheet): measurable form, no sharp base constant.

**Verdict.** Theorem C, Corollary C1 and Theorem D: new as far as we can tell. Proposition R is an elementary combination of Halász's theorem with a change of variables. Credit: the lattice
inequality (L) and its use with random dilations are from `targets/halasz-gap-inequality` (item (vii) of the sheet), where Corollary 3′ already allows a little mass of E near the ends;
the local bound (T) is Theorem A of the paper `turan-small-sets`; (L) rests on Nazarov's Turán lemma on the circle (1993).

## 8. Steps an auditor should attack first

1. Lemma B (ii): that an outer hole forces s to lie within 2ε of a point of F, and the measure estimate in terms of N_{2εw}(X) ∩ A.
2. Theorem C: the choice of w by averaging (the interval of w for a fixed y has length ≤ |y−s_*|/3), and 2εr ≤ δ.
3. Theorem D: the Lipschitz property of κ near the ends, the bound #comp(U) ≤ 2|U|/(ηh), and the application of Theorem C to S instead of E.
4. The exact hypotheses of (L): J must not contain any of the indices N−8n+3,…,N; and of (H): Re λ_j ≥ 0 and a ≤ 1.
5. The bookkeeping of the powers of r in the proof of Theorem D.

## 9. Proposed sheet text

For the section "Our progress", after item (vii):

```latex
\item[(viii)] \emph{Exceptional sets with small neighbourhoods, and larger spread} (third pass). Write $N_\delta(E)$ for the $\delta$-neighbourhood of $E$.
\begin{itemize}
\item[(a)] If $0<\delta\le r\le\frac14$ and $|N_\delta(E)|\le r/32$, then for all real frequencies
\[
\sup_I|P|\ \le\ Cn^{5/2}(r/\delta)^{1/2}\exp\bigl(6\sqrt{2r}\,n+Cn|E|/\delta\bigr)\sup_{I\setminus E}|P| .
\]
In particular, for unions $E$ of at most $m$ intervals with $m|E|\le c$ the problem has a positive answer with $B=C(m|E|)^{1/3}$ and
$\epsilon_n=O(\log(nm))$, uniformly in $m$; this extends item (vi) to $m=o(1/|E|)$ intervals.
\item[(b)] If $0<|E|\le c$ and $\tau=\Lambda(P)|E|^2/n\le c$, then for all measurable $E$
\[
\sup_I|P|\ \le\ Cn^{5/2}|E|^{-1/2}\exp\bigl(Cn\max\{|E|^{1/6},\tau^{1/12}\}\bigr)\sup_{I\setminus E}|P| .
\]
So the problem has a positive answer on every class of pairs with $\Lambda(P)|E|^2=o(n)$ (item (i) needs $\Lambda(P)|E|=o(n)$).
\item[(c)] The question is equivalent to its central version: $|f(0)|\le e^{B(|X|)n+o(n)}\sup_{[-1,1]\setminus X}|f|$ for all $n$-term sums $f$ and all
measurable $X\subset[-1,1]$. The end points of $I$ cost only $e^{6\sqrt{2r}\,n}$, by Hal\'asz's theorem.
\end{itemize}
\emph{Proof in brief.} By Hal\'asz's theorem a maximum point of $|P|$ can be moved into $[r,1-r]$ at the cost $30n^2e^{6\sqrt{2r}\,n}$. There inequality $(*)$ of item (vii)
is applied on a window of radius $w\in[r/2,r]$, scaled by a random factor $s\in[\frac34,1]$. The only obstacle, a point of $E$ among the outermost $8n$ lattice
points, has probability at most $\frac14$ if the neighbourhood of $E$ in the outer part of the window is small; averaging over $w$ gives such a window. The mean number of holes
is $O(n|E|/\delta)$, and each hole costs a constant factor. For (b), (a) is applied to the set $S$ of the points around which $E$ has density $>\eta$ at the scale
$(n-1)/\Lambda(P)$; outside $S$ item (i) gives a local bound, and the number of intervals needed to cover $S$ is of order $|E|\Lambda(P)/n$.
```

For the paragraph "Open": *By (i), (iii), (v), (vi) and (viii), a family of counterexamples with rate $c_0$ needs $\Lambda(P)|E|^2\ge\kappa(c_0)n$, and $E$ must contain at least
$c(c_0)/|E|$ separate spots at which its density at the scale $n/\Lambda(P)$ is bounded below, spread so widely that all their $\delta$-neighbourhoods with
$C(c_0)|E|\le\delta\le r(c_0)$ have measure at least $r(c_0)/32$. Quadratic and Cantor-type frequency sets are therefore open only for $\Lambda(P)|E|^2\ge\kappa n$. The missing step is a
central estimate for exceptional sets that reach the ends of the window with positive density.*

## 10. Errata after the audit (added by the recorder, 06:30 PT, 22 December 2026)

Sections 1–9 are unchanged (md5 of the audited text b4f4863de040f83fcbaf67657bcb0f4b). E1–E4 are required by `audit_hostile_A.md` (F1–F4). No proof changes.

- **E1 (F1; Section 9, items (a), (b)).** The problem asks for ε_n independent of P and E. Because of the factors m^{1/2} and |E|^{−1/2} the class statements need the remark that very small sets are harmless: Remark 4.3, or, simpler, |E| ≤ 2/(πn)² implies M ≤ (πn/√2)m_E, by sup_I|P| ≤ (πn/2)‖P‖_{L²(I)} (Erdélyi, Sb. Math. 208 (2017), Theorem 2.1.3). So C1 gives a positive answer for unions of at most m(|E|) intervals if x·m(x) → 0, with B(x) = C(x·m(x))^{1/3} and ε_n = O(log n).
- **E2 (F2; Sections 5, 9).** For quadratic and Cantor-type frequency sets Λ(P)/n → ∞. So Theorem D covers only |E| = o((n/Λ(P))^{1/2}); for fixed small |E| the question stays open for them. "Settled for Λ(P)|E|² = o(n)" has only this meaning.
- **E3 (F3; Section 5 and the paragraph "Open").** With E1 the hypothesis n ≥ κ^{−1}log(1/|E|) in Corollary D1 can be replaced by n ≥ n_0(c_0): in a family of counterexamples with n → ∞ it holds eventually.
- **E4 (F4; Section 9, item (c)).** In the central version take |X| ≤ x_0.
- **E5.** In Corollary C2 assume P ≢ 0.
- **E6.** `blind_reconstruction_A.md`, Sections 3 and 5, has shorter proofs of Theorems C and D; the second one gives max{|E|^{1/4}, τ^{1/6}} in place of max{|E|^{1/6}, τ^{1/12}} (checked by one further reader).
- The text proposed in Section 9 is replaced by item (viii) of the sheet N234.
