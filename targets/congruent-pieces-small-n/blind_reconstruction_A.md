Curated by Paata Ivanisvili

# Blind reconstruction A: congruent convex pieces of an equilateral triangle (N230)

Source: `blind_statements_A.md` (md5 c1ffc5b6b7f4ee8f7cf38f0f7daf41ea). Started 07:33 PT, first version 08:20 PT, 22 December 2026.
Disclosure: I opened `blind_hints_A.md` (md5 75cc1a953da0b7a2bf299ed6ddbd92f1) at 08:03 PT. Before that I had only the counting identity, condition (C) below and the exact enumeration behind Statement 2 (first complete outputs 07:55-07:56 PT). The proof in Section 3 was found after reading the hints; it uses the ideas of H3 and H4 and completes them with my own argument.

## Verdicts (first version)

| Statement | Verdict | What is proved here |
|---|---|---|
| 2 (angles) | VALID | complete proof: counting + exact finite enumeration (Section 2) |
| 1 (primes) | PARTIALLY RECONSTRUCTED | triangles: quoted (Beeson; source check pending); quadrilaterals with angles 60, θ, 120, 180-θ in this cyclic order, θ not in {30,60,80,90,100,120,150}: complete proof (Section 3); all other quadrilaterals and all pentagons: not reconstructed |
| 3 (seven pieces) | PARTIALLY RECONSTRUCTED | the same cases for p = 7 |

## 1. Vertices and counting

Let n congruent convex k-gons dissect Δ (side L). A *vertex* is a point that is a corner of some piece. Around a vertex P the pieces that have a corner at P fill an angle of 60° (P a corner of Δ), 180° (P on a side of Δ but not a corner of Δ, or P inside Δ and in the relative interior of a side of one piece), or 360° (otherwise). Reason: a piece containing P either has a corner at P or P in the relative interior of a side. If P is on ∂Δ and in the relative interior of a side of a piece, that side lies on ∂Δ and the piece fills the half-disc at P, so no corner can be at P. If P is inside Δ and in the relative interior of a side of a piece, that piece fills a half-disc, and the corners fill the other one; two such pieces would leave no room for a corner. At a corner of Δ no piece has P inside a side.

Let H be the number of vertices with angle sum 180° (*half vertices*), F the number with 360° (*full vertices*), and E the sum of the *excesses*: (number of corners at P) minus 1, 2, 3 for corners of Δ, half and full vertices. Since every corner angle is less than 180°, the excess is at least 0. Total angle: n(k-2) = 1 + H + 2F. Total number of corners: nk = 3 + 2H + 3F + E. Eliminating F,

(1) H = n(6-k) - 3 - 2E, F = n(k-4) + 1 + E.

H ≥ 0 and E ≥ 0 give n(6-k) ≥ 3, so k ≤ 5.

## 2. Statement 2

**Condition (C).** Write the angles in units of 60° as α = (α_1,...,α_k), 0 < α_i < 3, Σα_i = 3(k-2). For a vertex P let m ∈ N^k count its corners of each kind, and let t ∈ {1,3,6} be its angle sum. Then m·α = t. Each kind of corner occurs n times in total, and exactly three vertices have t = 1, so

(C) (1,...,1) = Σ λ_v m_v with λ_v ≥ 0 over vectors m_v ∈ N^k, m_v·α ∈ {1,3,6}, and with positive total weight on the m_v with m_v·α = 1.

(λ_v = 1/n for every vertex.) So every dissection gives an α that satisfies (C).

**Exact enumeration.** `code_blind_A/angles.py` finds all α that satisfy (C). By symmetry it suffices to consider α_1 ≤ ... ≤ α_k. The program keeps an affine subspace A of angle vectors, defined by a set R of relations m·α = t (starting with Σα_i = 3(k-2)), and G, the list of all relations with t ∈ {1,3,6} that hold on all of A.
- If A does not meet the open cell 0 < α_1 ≤ ... ≤ α_k < 3, this is certified by an exact Farkas certificate and A is dropped.
- If (C) holds with the relations of G, the whole family A is recorded (this decision is made by a floating linear program, so the recorded list can only be too long).
- Otherwise the program finds rational w with w_i > 0, Σw_i ≤ 3(k-2), w·m ≥ t for all (m,t) in G, and w·m > t for those with t = 1 if Σw_i = 3(k-2). These inequalities are checked exactly. If α ∈ A satisfies (C), then Σw_i - 3(k-2) = Σλ_v (w·m_v - t_v), so α satisfies some relation outside G with w·m < t, or with t = 1 and w·m ≤ 1. There are finitely many such relations, because w_i > 0, and all of them are enumerated exactly. The program branches on each of them; every branch has smaller dimension.
- A single point α is tested by one linear program; a negative answer is again certified exactly.

Output (`angles_output.txt`), in degrees. All recorded families have the claimed form, identically on the family: for k = 3 some angle is 60 or two angles have sum 60 (then the third is 120); for k = 4, 5 some angle is 60 and another is 120, so the rest have sum 180 resp. 360. The isolated points outside these families are exactly {30,45,105}, {12,72,96}, {30,40,110} for k = 3; the nine sets of the statement for k = 4; and {30,90,120,135,165}, {60,90,105,135,150} for k = 5. The program compares these lists with the statement automatically, and they agree.

Independent check (`crosscheck.py`, brute force, floating linear programs): among all angle multisets that are multiples of 1° (k = 3; 2700 cases), 4° and 5° (k = 4; 2619 and 1353 cases) and 15° (k = 5; 111 cases), exactly those of the statement satisfy (C).

With k ≤ 5 from Section 1, Statement 2 is proved. QED

## 3. Statement 1 for quadrilaterals with angles 60, θ, 120, 180-θ in cyclic order

**Theorem A.** Let Q be a convex quadrilateral whose angles in cyclic order are 60, θ, 120, 180-θ with θ ∉ {30,60,80,90,100,120,150}. If Δ is dissected into n congruent copies of Q, then N_1 N_{-1} = 3n for two integers N_1, N_{-1}, each a sum of n signs; and if |N_1| = n or |N_{-1}| = n, then n = 3. In particular n is not a prime p ≥ 5.

The last sentence: for a prime p ≥ 5, N_1 N_{-1} = 3p with |N_i| ≤ p forces {|N_1|,|N_{-1}|} = {3,p}, hence p = 3, a contradiction.

Notation: corners 1,2,3,4 with angles 60, θ, 120, 180-θ; side j joins corners j and j+1 (side 4 joins corners 4 and 1) and has length s_j. Copies may be direct or reflected.

**Step 1 (all vertices are generic).** Let a vertex have m_60, m_θ, m_120, m_{180-θ} corners of each kind and angle sum 60t, t ∈ {1,3,6}, and put δ = m_θ - m_{180-θ}. If δ ≠ 0, then (m_{180-θ} - m_θ)(180-θ) = 60(t - 3m_θ - m_60 - 2m_120) or the same with θ and 180-θ exchanged, i.e. |δ|·(180-θ) (resp. |δ|·θ) is a multiple of 60 and at most 360. For θ < 90 a vertex with δ < 0 has |δ| ≤ 3 (since 180-θ > 90), so 180-θ ∈ {60, 120}, {30s: s = 3,4,5} or {20s: s = 5,6}, i.e. θ ∈ {60, 90, 30, 80}. All of these are excluded, so for θ < 90 every vertex has δ ≥ 0; for θ > 90, by symmetry, every vertex has δ ≤ 0. The number of corners of angle θ equals the number of corners of angle 180-θ (n each), so Σδ = 0 and δ = 0 at every vertex. Then m_60 + 2m_120 + 3m_{180-θ} = t: every vertex type is one that exists for all θ (*generic*). Consequently: a corner of Δ with excess 0 is covered by one corner of angle 60; a half vertex with excess 0 has two corners with angles {60,120} or {θ,180-θ}; a full vertex with excess 0 has three corners of angle 120 (the triples with sum 360 that contain θ or 180-θ require θ ∈ {30,60,120,150}).

**Step 2 (character identity).** Consider formal sums xa + yb (x, y ∈ Z), where a stands for 60° and b for θ, and for w ∈ {1,-1} the homomorphism χ_w(xa + yb) = (-1)^x w^y. The angles of Q are a, b, 2a, 3a - b. At every vertex the formal angle sum of its corners is ta by Step 1, so χ_w of it is (-1)^t, as for a true angle of 60t degrees. Hence the directions of all sides of all pieces can be assigned formal directions, starting from the directions 0, 2a, 4a of the sides of Δ (counterclockwise), such that the χ_w-values are consistent around every vertex; Δ is simply connected, so they are consistent globally. The formal directions of the sides of Q, traversed counterclockwise, are 0, 3a - b, 4a - b, 4a, with χ_w-values 1, -w, w, 1. For every piece T there is a sign σ_w(T) such that the χ_w-value of the counterclockwise direction of side j of T is σ_w(T)χ_w(u_j) (for reflected copies the directions are mirrored and the values are the same, since χ_w is real). Sum |v|·χ_w(v) over all counterclockwise side vectors v of all pieces. Along interior edges the two pieces contribute opposite values, and on ∂Δ the values are 1. With N_w = Σ_T σ_w(T) and ℓ_w = s_1 + s_4 + w(s_3 - s_2),

(2) N_w ℓ_w = 3L.

Let d be the distance between corners 2 and 4. By the law of cosines at corners 1 and 3, s_1² + s_4² - s_1s_4 = d² = s_2² + s_3² + s_2s_3; this will be called (3). The area of Q is (√3/4)(s_1s_4 + s_2s_3), so s_1s_4 + s_2s_3 = L²/n. By (3), ℓ_1ℓ_{-1} = (s_1+s_4)² - (s_3-s_2)² = 3(s_1s_4 + s_2s_3) = 3L²/n > 0. Together with (2), N_1N_{-1} = 3n. Moreover ℓ_1 and ℓ_{-1} have the same sign and sum 2(s_1+s_4) > 0, so both are positive, and so are N_1, N_{-1}.

**Step 3 (the case N_1 = n).** Then σ_1(T) = 1 for all pieces. The side 2 of each piece has χ_1-value -1, the others +1. Call side 2 the *minus side* and sides 1, 3, 4 *plus sides*. Two pieces that share an edge inside Δ have opposite signs there. So every interior edge is covered by the minus side of exactly one of its two pieces, and every edge on ∂Δ belongs to a plus side.
*Counting.* The union X of ∂Δ and the n minus sides is the union of all edges, and its complement in Δ is the union of the n open pieces, so χ(X) = 1 - n. Two minus sides meet in finitely many points, and a minus side meets ∂Δ only in its end points (otherwise it would lie on ∂Δ). Adding the minus sides to ∂Δ one by one gives Σ_P (d_P - 1) = 2n - 1, where d_P is the number of minus sides through P plus 1 if P ∈ ∂Δ. At a vertex P with c corners, d_P = c, except at a half vertex inside Δ whose flat side (the side that contains P in its interior) is a plus side; there d_P = c + 1. Let W be the number of these exceptional vertices. Since the number of vertices is 3 + H + F = 2n + 1 - E by (1), Σ_P (d_P - 1) = 4n - (2n + 1 - E) + W = 2n - 1 + E + W. So E = W = 0 and F = 1.
*The full vertex O.* It has three corners of angle 120 (Step 1), i.e. corners 3. Three minus sides end there, one for each edge at O, belonging to the three pieces at O. So these pieces are all direct or all reflected; reflecting the dissection, we may assume that they are direct. Then along each edge at O the minus side of one piece and the side 3 of the next piece both start at O.
*Walks.* Let S be a minus side, of a piece T. The sides on the other side of S are plus sides. If one of them extended beyond an end point of S, that end point would be a half vertex with a flat plus side, which is impossible since W = 0. So S is covered exactly by plus sides on its other side. Where two of them meet, the two corners there are the only corners, since E = 0, and they have angles {60,120} or {θ,180-θ}. At the end of S at the corner 2 of T, the edge between the corner of T and the one other corner there must lie on S, since only one of its two sides can be a minus side and the side 1 of T is a plus side; so the other corner is a corner 4 on the other side of S. At the end of S at the corner 3 of T, either P = O, and then the other side starts with a corner 3 (side 3 of the neighbour), or the other corner there is a corner 1 on the other side of S. So the plus sides along S form a walk: from the corner 3 or 1 at the first end, along plus sides, with the junction rule 1↔3, 2↔4, ending at a corner 4. Put u = s_1 + s_3. Enumerating these walks:
- from corner 3 (the three minus sides that end at O): s_2 = s_3 + au with an integer a ≥ 0;
- from corner 1: s_2 = s_4 + cu with an integer c ≥ 0.
Similarly, each side of Δ consists of plus sides, starts and ends with corners 1 and has the same junction rule, which gives L = s_1 + s_4 + bu with an integer b ≥ 0.
*Conclusion.* If n > 3, some minus side does not end at O, so both formulas for s_2 hold. Put x = s_3, so s_1 = u - x, s_2 = x + au, s_4 = x + (a-c)u. Substituting in (3): 3x(1 + c) = u(1 - a + c - 2ac + c²). From x > 0 we get a(1 + 2c) < 1 + c + c², and from s_4 > 0 we get a(2 + c) > 2c² + 2c - 1. For c ≥ 1 these would give (2c² + 2c - 1)(2c + 1) < (c² + c + 1)(c + 2), i.e. 3(c + 1)²(c - 1) < 0, which is false. So c = 0, then a = 0, x = u/3, and s = (2/3, 1/3, 1/3, 1/3)u. This is the trapezoid with angles 60, 60, 120, 120, i.e. θ = 60, which is excluded. So n = 3.

**Step 4 (the case N_{-1} = n).** Reflect Q: the reflected quadrilateral has the angles 60, 180-θ, 120, θ, with corners 1, 4, 3, 2 and sides 4, 3, 2, 1. The excluded set is symmetric under θ → 180-θ, and χ_{-1} for Q becomes χ_1 for the reflected quadrilateral, with the same signs σ(T). So Step 3 applies and n = 3. QED

## 4. What is missing (first version)

Statement 1 for: (i) quadrilaterals with angles 60, θ, 120, 180-θ in this order and θ ∈ {30,60,80,90}; (ii) trapezoids (60 and 120 adjacent); (iii) the nine exceptional quadrilateral angle sets; (iv) all pentagons. For triangles I quote Beeson; the exact statement in the source is still to be checked. Statement 3 is open in the same cases with p = 7.

## 5. Code

`code_blind_A/angles.py` (exact enumeration; output `angles_output.txt`), `code_blind_A/crosscheck.py` (independent brute-force check; output `crosscheck_output.txt`).
