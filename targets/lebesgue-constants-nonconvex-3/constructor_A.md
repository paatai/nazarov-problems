Curated by Paata Ivanisvili

# N223, constructor A of lebesgue-constants-nonconvex-3: full lines and thin lines

Status: MAIN RESULT = Theorem 4 with Corollaries 5 and 6 (Section 7): the bound c log²N holds for every R for which, in one lattice direction, all but N^{2−ε} points lie on full lines. Theorem 1 with Corollaries 2 and 3 (Sections 1–4) treats sets with more intermediate lines, with the weaker bound (log N)^{3/2−}. All proved below, not audited. The lattice statement (Q*) is NOT proved and NOT refuted.

Notation. e(t) = e^{2πit}; for finite A ⊂ Z²: D_A(t) = Σ_{k∈A} e(k·t) on T² = [0,1)², ‖A‖ = ∫_{T²}|D_A|; A_y = {x : (x,y) ∈ A} is the row at height y. For a finite set B ⊂ Z, D_B(θ) = Σ_{n∈B} e(nθ), ‖D_B‖₂² = |B|. log = natural logarithm.

## 1. Claims

**Theorem 1 (thin rows are harmless).** There is an absolute constant c > 0 and for every ε ∈ (0,1) a number s₀(ε) such that the following holds. Let A ⊂ Z² be finite, s ≥ s₀(ε), E = {y : |A_y| > s^{1−ε}}, H = {y : |A_y| ≥ s}, r = |H| ≥ 1, h₁ > h₂ > … > h_r the elements of H, and suppose that for some Λ ≥ 1
(1.1) #{y ∈ E : y ≥ h_k} ≤ Λk for all k = 1, …, r.
Then, with L = min(log r, log s) (and L ≥ 1),
 ‖A‖ ≥ c ε^{3/2} log s · ( L / log(e²LΛ) )^{1/2}.
By symmetry (y → −y) the same holds with the order reversed. The rows with at most s^{1−ε} points may be arbitrarily many and may lie anywhere (between, above and below the rows of H).

Remark. If no row is "intermediate" (s^{1−ε} < |A_y| < s), then E = H and (1.1) holds with Λ = 1. Petridis' theorem [P, Theorem 1.2] (‖A‖ ≥ c log s (log r/loglog r)^{1/2}) assumes that ALL nonempty rows have at least s points; Hanson [H] gets log r · log s under the same kind of assumption. Theorem 1 allows thin rows. This is a step towards the question of Gowers quoted in [P]: is ‖A‖ ≥ c log r log s if A has at least r rows with at least s points? (The planar lattice statement (Q*) of the sheet is a special case of this question.)

**Corollary 2 (N223, any lattice direction).** Let C ≥ 1, 0 < c₀ < 1, 0 < ε < 1. Let [0,N)² ⊂ R ⊂ [−CN,CN]², let e = (p,q) ∈ Z² be primitive with |e|_∞ ≤ N^{1−c₀}, let ℓ_j = {k ∈ Z² : k·(−q,p) = j}, and s = ⌊N/(4|e|_∞)⌋. Suppose that (1.1) holds with Λ for the numbers j (in one of the two orders), where E, H are defined by |R ∩ ℓ_j| > s^{1−ε} and |R ∩ ℓ_j| ≥ s. Then for N ≥ N₀(ε,c₀)
 ‖R‖ ≥ c(ε,c₀) log N · ( log N / (loglog N + log Λ) )^{1/2}.
In particular, if for one such e no line ℓ_j has more than s^{1−ε} and fewer than s points of R, then ‖R‖ ≥ c(ε,c₀)(log N)^{3/2}(loglog N)^{−1/2}; for this special case Corollary 5 below gives even c log²N.

**Corollary 3 (a counterexample must be fuzzy in every direction).** Let C, c₀, ε, K be given. There are κ > 0 and N₀ such that for N ≥ N₀ and [0,N)² ⊂ R ⊂ [−CN,CN]² with ‖R‖ ≤ K log N the following holds for every primitive e with |e|_∞ ≤ N^{1−c₀} and for each of the two orders of the lines ℓ_j: with s = ⌊N/(4|e|_∞)⌋ there is k such that, up to and including the k-th line with at least s points (counted from that side), more than N^κ k lines have more than s^{1−ε} points. So near both ends of the heavy lines, in every direction, lines of intermediate size outnumber the heavy lines by a power of N. This complements item (xvi) of the sheet (many very short lines in every direction).

*Main result:*

**Theorem 4.** Let ε, δ, κ ∈ (0,1]. There are c > 0 and X₀, depending only on ε, δ, κ, such that the following holds for all integers X, Y ≥ X₀. Let A ⊂ Z × {0,…,Y−1} be such that every row A_y is contained in some interval of X consecutive integers (which may depend on y). Let H = {y : |A_y| ≥ δX}. Suppose |H| ≥ κY and that at most (XY)^{1−ε} points of A lie on rows y ∉ H. Then ‖A‖ ≥ c log X log Y.

**Corollary 5 (N223).** Let C ≥ 1, c₀, ε ∈ (0,1), δ ∈ (0,1]. There are c > 0, N₀ such that for N ≥ N₀: if [0,N)² ⊂ R ⊂ [−CN,CN]² and if for some primitive e ∈ Z², m := |e|_∞ ≤ N^{1−c₀}, at most N²(N/m)^{−ε} points of R lie on lattice lines parallel to e that contain fewer than δN/m points of R, then ‖R‖ ≥ c log²N.

**Corollary 6 (structure of a counterexample to (Q*)).** Let [0,N)² ⊂ R_N ⊂ [−CN,CN]² for a sequence N → ∞ with ‖R_N‖/log²N → 0. Then for all c₀, ε, δ ∈ (0,1) and all large N of the sequence, in EVERY direction e (primitive, m = |e|_∞ ≤ N^{1−c₀}), more than ½N²(N/m)^{−ε} points of R_N lie on lines parallel to e that contain more than (N/m)^{1−2ε} and fewer than δN/m points of R_N. So there are more than Nm(N/m)^{−ε}/(2δ) such intermediate lines in every direction.

## 2. Tools

**Lemma 1 (row functions).** Let B ⊂ Z be finite, |B| = n, 1 ≤ r₀ ≤ n (r₀ an integer). There is φ ∈ L^∞(T) with |φ| ≤ 1, ‖φ‖₂ ≤ ½ r₀^{−1/2}, and ∫D_B conj(φ) dθ is real and ≥ (1/10) log(n/r₀).

*Proof* (test functions of McGehee, Pigno and Smith in the form of Bloom–Green [BG, Lemmas 4.2, 4.3]; new here is only the bound for ‖φ‖₂). For g: Z → C write ĝ(θ) = Σg(n)e(nθ). Let b = 1/4, c = 1−e^{−b}.
(a) Let g be real, finitely supported, |ĝ| ≤ 1. Then |ĝ| = Σc_n e(nθ) with c_{−n} = conj c_n. Let h = c₀+2Σ_{n<0}c_n e(nθ), so Re h = |ĝ| ≥ 0, ‖h‖₂² = c₀²+4Σ_{n<0}|c_n|² ≤ 2‖ĝ‖₂². Let ρ_g = e^{−bh}−1. Then ρ_g has frequencies ≤ 0 only, |1+ρ_g| = e^{−b|ĝ|} ≤ 1, and |ρ_g| ≤ b|h| (since |e^{−z}−1| ≤ |z| for Re z ≥ 0), so ‖ρ_g‖₂ ≤ √2 b‖g‖₂.
(b) Let A_j be the set of the 4^{j−1}r₀ smallest elements of B, j = 1,…,J, J = 1+⌊log₄(n/r₀)⌋, g_j = |A_j|^{−1}1_{A_j}. Define G₁ = cĝ₁, G_{j+1} = G_j(1+ρ_{g_{j+1}})+cĝ_{j+1}. By induction |G_j| ≤ 1, because e^{−bx}+cx ≤ 1 for 0 ≤ x ≤ 1 (convex, equal to 1 at 0 and 1). So |G| ≤ 1 for G = G_J = cΣ_i ĝ_i Π_{i<l≤J}(1+ρ_{g_l}). Hence |G| ≤ cΣ_i|ĝ_i| and ‖G‖₂ ≤ cΣ_i|A_i|^{−1/2} ≤ 2c r₀^{−1/2} ≤ ½ r₀^{−1/2}.
(c) By telescoping, G = cΣ_i ĝ_i + cΣ_{i<j} ĝ_i f_ij, f_ij = ρ_{g_j}Π_{i<l<j}(1+ρ_{g_l}), with frequencies ≤ 0 and ‖f_ij‖₂ ≤ √2 b|A_j|^{−1/2}. Let G(n) denote the n-th Fourier coefficient of G. The coefficients g_i(n) of ĝ_i, n ∈ B, have the sum 1 (A_i ⊂ B). The coefficients of ĝ_i f_ij vanish for n > max A_i; since A_i is an initial segment of B, the elements n ∈ B with n ≤ max A_i are those of A_i. By Cauchy–Schwarz the sum over them of the coefficients of ĝ_i f_ij is at most |A_i|^{1/2}‖ĝ_i‖_∞‖f_ij‖₂ ≤ √2 b(|A_i|/|A_j|)^{1/2} = √2 b 2^{−(j−i)}. So |Σ_{n∈B}G(n)| ≥ cJ−c√2 bJ ≥ 0.14 J ≥ 0.1 log(n/r₀). As Σ_{n∈B}G(n) = ∫G conj(D_B), φ = uG with a suitable |u| = 1 has the claimed properties. ∎

**Lemma 2 (Pichorides [Pi]).** Let t ≥ 6 be an integer, z = P+iQ, |z| ≤ t²/2, t+2P ≥ 0. Then |1−1/t−z/t²+z²/t⁴| + (t+2P)^{1/2}/(4t^{3/2}) ≤ 1.

*Proof.* Let δ = 1/t ≤ 1/6, w = z/t² = a+ib, |w| ≤ ½, a ≥ −δ/2, v = (δ²+2aδ)^{1/2}; the second term is v/4. Since |1−w+w²|² = 1−2a+3a²−b²−2a|w|²+|w|⁴, it suffices that
X := −2a+3a²−b²−2a|w|²+|w|⁴ − 2δ(1−a+a²−b²)+δ² + v/2 ≤ 0 (then |1−w+w²−δ|² ≤ 1−v/2 ≤ (1−v/4)²).
*Case a ≥ 0.* 3a² ≤ 3a/2; −b²−2a|w|²+|w|⁴ ≤ −b²+|w|²/4 ≤ a²/4 ≤ a/8; 1−a+a²−b² ≥ 3/4−1/4 = ½; v ≤ δ+(2aδ)^{1/2} ≤ δ+3a/4+2δ/3. Sum: X ≤ −2a+3a/2+a/8−δ+δ²+δ/2+3a/8+δ/3 = −δ/6+δ² ≤ 0.
*Case −δ/2 ≤ a < 0.* Put a = −sδ/2, 0 < s ≤ 1: −2a+v/2 = δ(s+½(1−s)^{1/2}) ≤ (17/16)δ. Also 3a² ≤ ¾δ²; −b²−2a|w|²+|w|⁴ ≤ −b²+(δ+¼)|w|² ≤ (δ+¼)a² ≤ δ²/8; −2δ(1−a+a²−b²) ≤ −2δ(1−¼) = −(3/2)δ. Sum: X ≤ −(7/16)δ+2δ² ≤ 0. ∎

**Lemma 3 (dissociation; Davenport's idea for two sets).** Let S, E ⊂ Z be finite, H ⊂ E, t ≥ 2, N(p) = #{e ∈ E : e > p}. If T ≤ |H| and T > 5t³Σ_{p∈S}N(p)+t, then there are m₁ > … > m_t among the T largest elements of H such that for all p ∈ S, α < β, γ < δ
(3.1) p+m_α−m_β ∉ E and p+m_α−m_β+m_γ−m_δ ∉ E.

*Proof.* Choose x₁, x₂, … one after another among the T largest elements of H, so that (3.1) holds for all pairs formed by the chosen elements. Suppose x₁,…,x_{j−1} are chosen and let x be a new element. (3.1) fails for a pair containing x only if e = p+Δ with p ∈ S, e ∈ E, where Δ is a sum of one or two positive differences of elements of {x₁,…,x_{j−1},x}, x occurring in Δ; then e > p. Fix p and e. One difference (x−b or a−x): at most 2(j−1) values of x. Two differences, x in exactly one place, i.e. (x−b)+(c−d) or (a−x)+(c−d) with c > d: at most (j−1)³ values. x in two places: (x−b)+(x−d) or (a−x)+(c−x): at most 2(j−1)² values; (x−b)+(c−x) = c−b does not contain x, and p+c−b ∉ E is already known. So at most 5(j−1)³ values of x are forbidden for each pair (p,e), in total at most 5t³Σ_{p∈S}N(p). Together with x₁,…,x_{j−1} fewer than T values are excluded. ∎

## 3. Proof of Theorem 1

Let s ≥ s₀(ε), L = min(log r, log s) ≥ 1, t = ⌊(ε/20) L/log(e²LΛ)⌋. For y ∈ H let φ_y be the function of Lemma 1 for B = A_y and r₀ = ⌈|A_y|s^{−ε/2}⌉, and Φ_y(t₁,t₂) = φ_y(t₁)e(yt₂). Since |A_y| ≥ s, we have |A_y|/r₀ ≥ ½s^{ε/2}. With ⟨F,G⟩ = ∫F conj(G):
(3.2) |Φ_y| ≤ 1, ‖Φ_y‖₂ ≤ ½s^{−1/2+ε/4}, ⟨D_A,Φ_y⟩ = ∫D_{A_y} conj(φ_y) ≥ K := (ε/25) log s (s₀(ε) large).
Restricting D_A to one row does not increase the norm, so ‖A‖ ≥ K. If t < 6, then L/log(e²LΛ) < 120/ε, and the right side of Theorem 1 is less than 11cε log s ≤ K for c ≤ 1/275. So let t ≥ 6. Then
(3.3) (7t⁴Λ)^t ≤ r and t^{4t} ≤ s^{ε/5},
because log(7t⁴Λ) ≤ 4 log(e²LΛ) (t ≤ L), so t log(7t⁴Λ) ≤ L/5, and 4t log t ≤ (ε/5)L.

*Construction.* N(p) and E are as in Lemma 3; Σ_i := Σ_{p∈S_i}N(p). We define functions g_i with |g_i| ≤ 1 whose frequencies in the second variable lie in a finite set S_i, with
(3.4) |S_i| ≤ t^{4(i−1)}, max(1,Σ_i) ≤ (7t⁴Λ)^i, 1 ≤ i ≤ t.
g₁ = Φ_{h₁}, S₁ = {h₁}; N(h₁) ≤ Λ−1 by (1.1) for k = 1. Given g_i, i < t: T_i = 5t³Σ_i+t+1 ≤ 6t³max(1,Σ_i) ≤ (7t⁴Λ)^{i+1} ≤ r. Lemma 3 gives M_i = {m₁ > … > m_t} among the T_i largest elements of H with (3.1) for S = S_i. Put P_i = Σ_{α<β}Φ_{m_α} conj(Φ_{m_β}) and
g_{i+1} = g_i(1−1/t−P_i/t²+P_i²/t⁴) + (4t^{3/2})^{−1}Σ_αΦ_{m_α}.
At every point |P_i| ≤ t²/2 and |Σ_αΦ_{m_α}|² = Σ|Φ_{m_α}|²+2Re P_i ≤ t+2Re P_i; so Lemma 2 gives |g_{i+1}| ≤ 1. Let S_{i+1} = S_i ∪ M_i ∪ {p+m_α−m_β} ∪ {p+m_α−m_β+m_γ−m_δ} (p ∈ S_i, α<β, γ<δ). Then |S_{i+1}| ≤ (1+t²/2+t⁴/4)|S_i|+t ≤ t⁴|S_i|. The last two kinds of elements are > p, so N of them is ≤ N(p); and N(m_α) ≤ #{e ∈ E : e ≥ h_{T_i}} ≤ ΛT_i by (1.1). So Σ_{i+1} ≤ ½t⁴Σ_i+6t⁴Λmax(1,Σ_i) ≤ 7t⁴Λmax(1,Σ_i). This proves (3.4).

*Inner products.* For a bounded function G let G_p(t₁) = ∫G(t₁,τ)e(−pτ)dτ; then |G_p| ≤ ‖G‖_∞. We expand g_iP_i = Σ_{p∈S_i}Σ_{α<β} (g_i)_p(t₁)e(pt₂) Φ_{m_α} conj(Φ_{m_β}). Every term G has its frequencies in the second variable at one point q = p+m_α−m_β ∉ E. If A_q = ∅, then ⟨D_A,G⟩ = 0. Otherwise |A_q| ≤ s^{1−ε}, and by Cauchy–Schwarz and (3.2)
|⟨D_A,G⟩| = |∫D_{A_q} conj(G_q)| ≤ |A_q|^{1/2}‖G‖₂ ≤ s^{(1−ε)/2}‖Φ_{m_α}‖₂ ≤ ½s^{−ε/4},
because the other factors are bounded by 1. (This is the point where thin rows are harmless.) The same holds for the terms of g_iP_i², q = p+m_α−m_β+m_γ−m_δ. There are at most ½t²|S_i| terms in the first case and ¼t⁴|S_i| in the second one, so
|⟨D_A,g_iP_i⟩|/t² + |⟨D_A,g_iP_i²⟩|/t⁴ ≤ |S_i|s^{−ε/4}.
Since ⟨D_A,Φ_{m_α}⟩ ≥ K, we get Re⟨D_A,g_{i+1}⟩ ≥ (1−1/t)Re⟨D_A,g_i⟩+K/(4√t)−|S_i|s^{−ε/4}, and Re⟨D_A,g₁⟩ ≥ K > 0. After t−1 steps, by (3.3) and (3.4),
Re⟨D_A,g_t⟩ ≥ (K/(4√t))·t(1−(1−1/t)^{t−1}) − t·t^{4(t−2)}s^{−ε/4} ≥ 0.14K√t − s^{−ε/20} ≥ 0.1K√t
for s ≥ s₀(ε); here (1−1/t)^{t−1} ≤ e^{−(t−1)/t} ≤ e^{−5/6}. As |g_t| ≤ 1, ‖A‖ ≥ 0.1K√t = (ε/250) log s·√t, and t ≥ (6/7)(ε/20)L/log(e²LΛ) because t ≥ 6. This is Theorem 1 with a suitable absolute c. ∎

*Order of the constants:* the constants of Lemma 1 → t → c → s₀(ε). Only the t^{O(t)} rows used in the construction and the rows of E near the top of H matter; the thin rows enter only through the bound ½s^{−ε/4} for each of at most t^{4t} terms.

## 4. Proofs of the corollaries

**Corollary 2.** Let m = |e|_∞. There is U = [[a,b],[−q,p]] ∈ SL₂(Z) (ap+bq = 1). The substitution t → Uᵀt gives ‖UR‖ = ‖R‖, and the row of UR at height j is the image of R ∩ ℓ_j. We apply Theorem 1 to UR. For k ∈ Z² with N/4 ≤ k_i ≤ 3N/4−1 the points k+ie, |i| ≤ s, lie in [0,N−1]² ⊂ R. So all lines through these k have at least 2s+1 points and belong to H. Along a row (if q ≠ 0) or a column (if q = 0, p = ±1) of this set of k the values k·(−q,p) are distinct, so r ≥ N/2−1 ≥ N/3. Since m ≤ N^{1−c₀}, s ≥ N^{c₀/2} for large N. Hence log s, L ≥ (c₀/2) log N and L ≤ log N, so log(e²LΛ) ≤ 2(loglog N+log Λ) for large N, and Theorem 1 gives the bound. If no line has between s^{1−ε} and s points, then E = H and Λ = 1. For the other order apply this to −R. ∎

**Corollary 3.** Let Λ* = max_k #{j ∈ E : j ≥ h_k}/k ≥ 1; (1.1) holds with Λ*. Corollary 2 and ‖R‖ ≤ K log N give loglog N+log Λ* ≥ (c/K)² log N, so Λ* ≥ N^{2κ} for large N with κ = c²/(8K²). ∎

## 5. What is new here, checks

*Example not covered by the sheet.* Let R = [0,N)² ∪ {(x,y) : y ∈ H', x ∈ S_y} ∪ {thin rows}, where H' ⊂ [−CN,CN]∖[0,N) is arbitrary, S_y ⊂ [−CN,CN] are arbitrary sets with at least N/4 points, and at ALL other heights in [−CN,CN] there is a row with at most N^{1−2ε} points (arbitrary sets). Then no row is intermediate for s = ⌊N/4⌋ and ε, and Corollary 5 with e = (1,0) gives ‖R‖ ≥ c(ε,C) log²N (Corollary 2 gives (log N)^{3/2}(loglog N)^{−1/2}). The tree (T) and the fibre inequality (F) of the sheet give in general only c log N here (more than half of the rows may be thin, and they may lie in front of the heavy ones); the stability item (iv) does not apply, because the heavy part is not a dilate of a good set, and a coset that avoids the thin rows may thin out the heavy rows. Before: only ‖R‖/log N → ∞ without a rate (Alsalem's inverse theorem). [proved]

*Numerical checks (support only, nothing in the proof depends on them).* Lemma 2 on 2·10⁶ random points for t = 100,…,10⁴ (max 0.99995); Lemma 1 for an interval, a random set, a union of a progression and an interval, and the squares, r₀ = 1, 4, 30: |G| ≤ 1, ‖G‖₂ and the pairing satisfy the stated bounds with room.

*Literature search (30 December 2026, web and arXiv):* Petridis 2013, Hanson 2021, Burgin–Mao arXiv:2609.26619, Alsalem arXiv:2612.03970, 2612.39753: no lower bound for sets with arbitrarily many small rows was found; Gowers' question is stated as open in [P].

*Literature used:* [BG] T. F. Bloom, B. Green, Remarks on the inverse Littlewood conjecture, Q. J. Math. 77 (2026), 541–552, arXiv:2602.16482 (Lemmas 4.2, 4.3 and the proof of Proposition 4.4; the construction is that of McGehee, Pigno, Smith, Ann. of Math. 113 (1981)); [P] G. Petridis, The L¹-norm of exponential sums in Z^d, Math. Proc. Cambridge Philos. Soc. 154 (2013), 381–392, arXiv:1110.2014 (Theorem 1.2, Lemma 2.1: Cohen–Davenport–Pichorides scheme with test functions of rows; question of Gowers); [Pi] S. K. Pichorides, Lemma 1 of the paper cited there as [Pichorides1974] (the inequality in Lemma 2; a proof is given above); [H] B. Hanson, IMRN 2021, arXiv:2003.01561. New in comparison with [P]: rows with at most s^{1−ε} points are allowed without any restriction on their number and position (row functions with small L² norm, Lemma 1; dissociation only with respect to E, Lemma 3).

## 6. Where the method stops (precise)

1. *Exponent.* The Cohen–Davenport–Pichorides scheme gives (log r)^{1/2} in the second variable. The scheme of McGehee, Pigno and Smith in the second variable (as in the tree inequality) would give log r, but its test function has frequencies on all lines; thin rows then cost (number of thin points)^{1/2}‖G‖₂, which is not small unless the thin rows carry a power less points than the smallest block of rows; and with row functions of small L² norm the errors between different blocks of heavy rows grow by a factor s^{cε} [computed; fails].
2. *Intermediate rows.* If the sizes of the rows decrease gradually towards the boundary, intermediate rows are dense just above the top of H, and (3.1) is impossible there (p+m_α−m_β lies above p). Choosing the size level adaptively does not help: it is defeated by nested shells in which, near the top, the rows of size ≥ N^{a−(j+1)β} outnumber those of size ≥ N^{a−jβ} by a power N^{c/t} for every j [computed; fails]. Corollaries 3 and 6 say that a counterexample must be of this kind in every direction.
3. So (Q*) remains open. A proof along these lines needs an estimate for sets with a gradual (fuzzy) boundary in every direction, and a gain of log r instead of (log r)^{1/2}.

## 7. Full order log²: sets with almost only full or sparse lines in one direction

(Statements in Section 1.) (T) and 1(c) below are the tree inequality and the restriction to cosets of the sheet (McGehee–Pigno–Smith and Hanson; proofs there); C₀ is the constant of (M).

*Proof of Theorem 4.* Let M₁ = X^{ε/4}, M₂ = Y^{ε/4}, Q₁ = ⌊X/M₁⌋ ≥ X/(2M₁), Q₂ = ⌊Y/M₂⌋ ≥ Y/(2M₂). For a class (x₀,y₀) ∈ {0,…,Q₁−1}×{0,…,Q₂−1} let A^{x₀y₀} = {(u,v) : (x₀+Q₁u, y₀+Q₂v) ∈ A}; by 1(c), ‖A‖ ≥ ‖A^{x₀y₀}‖. We choose (x₀,y₀) uniformly at random.
(a) *Sparse rows disappear.* At most (XY)^{1−ε} classes contain a point of A on a row y ∉ H, and there are Q₁Q₂ ≥ XY/(4M₁M₂) classes. So the probability that the class contains such a point is ≤ 4M₁M₂(XY)^{−ε} = 4(XY)^{−3ε/4}.
(b) *Full rows stay full with positive probability.* Let y ∈ H and b_y(x₀) = |A_y∩(x₀+Q₁Z)|. Since A_y lies in an interval of X integers, b_y ≤ X/Q₁+1 ≤ 3M₁; and Σ_{x₀}b_y(x₀) = |A_y| ≥ δX. The x₀ with b_y(x₀) < δM₁/2 contribute less than Q₁δM₁/2 ≤ δX/2. So G_y = {x₀ : b_y(x₀) ≥ δM₁/2} has at least (δX/2)/(3M₁) ≥ (δ/6)Q₁ elements.
(c) *Many full rows in the class.* Let H(y₀) = {y ∈ H : y ≡ y₀ mod Q₂} = {y₁ < … < y_J}. J ≤ Y/Q₂+1 ≤ 3M₂, and Σ_{y₀}J(y₀) = |H| ≥ κY; as in (b), P(J ≥ κM₂/2) ≥ κ/6.
(d) *The tree value.* Put V = C₀² log(δM₁/2) Σ_{i≤J} 1[x₀ ∈ G_{y_i}]/i. For fixed y₀ with J ≥ κM₂/2, by (b) the mean of V over x₀ is ≥ (δ/6)C₀² log(δM₁/2) log(κM₂/2) = 2V₀, V₀ := (δ/12)C₀² log(δM₁/2) log(κM₂/2). On the other hand V ≤ C₀² log(δM₁/2)(1+log(3M₂)) ≤ 2C₀² log(δM₁/2) log(κM₂/2) = (24/δ)V₀ for Y ≥ X₀. Since 2V₀ ≤ V₀+P(V ≥ V₀)(24/δ)V₀, we get P(V ≥ V₀ | y₀) ≥ δ/24. With (c), P(V ≥ V₀) ≥ κδ/144.
(e) *Conclusion.* For X, Y ≥ X₀ we have 4(XY)^{−3ε/4} < κδ/144. So there is a class with V ≥ V₀ that contains no point of A on a row y ∉ H. The nonempty rows of A^{x₀y₀} come from rows y_i of H(y₀), in the same order; so the position of the row of y_i among the nonempty rows is at most i. If x₀ ∈ G_{y_i}, this row has b ≥ δM₁/2 points, and Σ_{l≤b}1/l ≥ log(b+1) ≥ log(δM₁/2). By (T), with the second coordinate taken first, ‖A^{x₀y₀}‖ ≥ V ≥ V₀. For X, Y ≥ X₀, V₀ ≥ (δ/12)C₀²·½ log M₁·½ log M₂ = (δε²/768)C₀² log X log Y. ∎

*Proof of Corollary 5.* We may assume δ ≤ 1/3: lines with fewer than min(δ,1/3)N/m points are among those with fewer than δN/m points. Let e = (p,q), ℓ_j = {k ∈ Z² : k·(−q,p) = j}, U = [[a,b],[−q,p]] ∈ SL₂(Z), R' = UR; ‖R'‖ = ‖R‖, and the row of R' at height j is the image of R∩ℓ_j.
(a) *Lengths.* Consecutive points of ℓ_j differ by e, and the first coordinate of Uk grows by ap+bq = 1 from one to the next. So ℓ_j∩[−CN,CN]² has at most 2CN/m+1 points, and the rows of R' lie in intervals of X = ⌊3CN/m⌋ integers (N large). Nonempty rows have |j| ≤ 2CNm; after a shift they are in {0,…,Y−1}, Y = 2⌊2CNm⌋+1.
(b) *Many full lines.* The linear form x·(−q,p) maps the square [N/4+m, 3N/4−1−m]² onto an interval of length (|p|+|q|)(N/2−1−2m) ≥ Nm/3 for large N. Let j be an integer in this interval and x a point of the small square with x·(−q,p) = j. The segment {x+τe : 0 ≤ τ ≤ 1} contains a point k of ℓ_j, and k ∈ [N/4,3N/4−1]² since |e|_∞ = m. The points k+ie, |i| ≤ ⌊N/(4m)⌋, lie in [0,N−1]² ⊂ R. So |R∩ℓ_j| ≥ N/(2m)−1 ≥ N/(3m) ≥ δN/m for at least Nm/4 integers j.
(c) *Theorem 4 applies* to R' with δ' = δ/(3C) (then δN/m ≥ δ'X), κ = 1/(20C) (then κY ≤ Nm/4) and ε' = c₀ε/3: the points on rows with fewer than δ'X points lie on lines with fewer than δN/m points, their number is at most N²(N/m)^{−ε} ≤ N^{2−c₀ε}, and XY ≥ N², so N^{2−c₀ε} ≤ (XY)^{1−ε'} for large N. Hence ‖R‖ ≥ c log X log Y ≥ c c₀ log²N, because X ≥ N/m ≥ N^{c₀} and Y ≥ N. ∎

*Proof of Corollary 6.* If the first claim fails for infinitely many N of the sequence, with some e, then at most ½N²(N/m)^{−ε} points lie on lines with more than (N/m)^{1−2ε} and fewer than δN/m points. There are at most 5CNm lines, so the lines with at most (N/m)^{1−2ε} points carry at most 5CN²(N/m)^{−2ε} ≤ ½N²(N/m)^{−ε} points for large N. So Corollary 5 gives ‖R_N‖ ≥ c log²N for these N, a contradiction. Each intermediate line has fewer than δN/m points, which gives the last claim. ∎

*Remarks.* (1) Theorem 4 is also a partial answer to the question of Gowers (see the remark after Theorem 1): r = κY rows with s = δX points in windows of length X, and in addition up to (XY)^{1−ε} points anywhere else, give c log r log s. Without the additional points this is Hanson's theorem. (2) If e = (1,0) and R differs from [0,N)² only outside, in at most N^{2−ε} points, Corollary 5 is item (iv) of the sheet for the square; here the full lines may form any set with at least κY elements, and they may be arbitrary subsets of windows of length X. (3) Where it stops: for "fuzzy" boundaries, where in every direction N^{2−o(1)} points of R lie on lines of intermediate size. By Corollary 6 this is the only possibility left for a counterexample.
