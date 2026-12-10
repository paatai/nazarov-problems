# Constructor H (eighth pass) — reflectionless-products (N060): Lemma NS and Lemma H1-loc

Curated by Paata Ivanisvili

Eighth pass, 2026-12-10. Version 2 (final for this pass; earlier versions were incremental saves). Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**,
**[heuristic]**. Everything in this file is UNAUDITED. No constants are optimized (owner directive); c_β, C_β denote positive constants
depending only on β, with explicit admissible values where convenient.

## 0. Summary

Standing assumptions throughout: ν ≠ 0 is a locally finite Borel measure on ℝ with restricted growth (∫(1+|τ|)^{−1−β}dν < ∞) that is
k-reflectionless, k(t) = sign(t)|t|^{−β}, 0 < β < 1, and ν is not a single atom. **(H1) is never assumed.** S = supp ν, A = set of atoms,
A′ = Ā∖A, A″ = points that are limits of atoms from the left and from the right. W = W_ν is the field, c the reflectionless constant.
Only two-pass results are used as inputs of the [proved] claims (§1).

**Target 1 (NS: ν(A″) = 0).** Not settled. What is proved:

1. **Lemma 1.2 (field-difference identity) [proved]** and its two consequences:
   - **Lemma H (atoms hold gaps open) [proved].** For every bounded component (a,b) of ℝ∖S, g = b − a,
     ν({a}) + ν({b}) ≥ c_β ∫_{ℝ∖[a,b]} min{1, (g/dist(τ,[a,b]))^{1+β}} dν(τ),   c_β = min{1 − 2^{−β}, β2^{−1−β}}.
     The atoms at the ends of a gap carry at least a fixed fraction of the mass lying within one gap length of the gap.
   - **Lemma Z (screened clusters) [proved].** If a < b are points of S, a is an atom or ν((a−η,a)) = 0, and b is an atom or
     ν((b,b+η)) = 0 (some η > 0), then
     ν((a,b)) ≤ 2^{−1−β}(b−a)^β ∫_{ℝ∖[a,b]}[d^{−β} − (d + b − a)^{−β}]dν(τ), d = dist(τ,[a,b]).
2. **Theorem P (integrated porosity bound) [proved].** For R ≥ 1 let 𝒢_R be the set of bounded gaps G of S with |G| ≤ 1 and G ∩ [−R,R] ≠ ∅,
   and M_R(τ) = Σ_{G∈𝒢_R, τ∉Ḡ} min{1, (|G|/dist(τ,G))^{1+β}}. Then ∫M_R dν ≤ (2/c_β)·ν(A ∩ [−R−1,R+1]) < ∞.
3. **Corollary P2 (NS under porosity) [proved].** S has porosity 0 at ν-a.e. point that is not an endpoint of a component of ℝ∖S. Hence
   ν({x ∈ A″ : por(S,x) > 0}) = 0, and **NS holds whenever S is porous at ν-a.e. point of A″.**
4. **Corollary P3 (NS for non-crowded atoms) [proved].** If for ν-a.e. x ∈ A″ there are θ > 0 and atoms p_n → x with
   dist(p_n, S∖{p_n}) ≥ θ|p_n − x|, then ν(A″) = 0.
5. **Corollary P4 (Cantor model) [proved].** If K is a central Cantor set with relative gaps ε_n, each gap of K contains exactly one point of
   S (an atom), and Σ_nε_n^{1+β} = ∞, then ν(K) = 0.
6. **Lemma U (scale-free atom bound) [proved].** For every atom p, with g_p = dist(p, S∖{p}),
   ν({p}) ≤ C_β ∫_{ℝ∖{p}} min{1, (g_p/|τ−p|)^{1+β}} dν(τ).
   Together with Lemma H: atom weights are comparable to the local mass at the scale of their gaps.

**Is NS true?** [heuristic] Probably not in general. §5 describes a fat-Cantor configuration (a.c. mass on a fat Cantor set K, one atom of
weight ≈ C_β·ρ·|G| in each gap G of K) that is consistent with every constraint proved here and in earlier passes, including Theorem P, which
for this configuration only requires Σ|G| < ∞. Numerical evidence [numerical] for its building block (one small hole with an atom in an otherwise
full support): w/(ρ̄g) stays bounded as g → 0 (≈ 1.11 for β = 0.3, ≈ 1.21 for β = 0.5, ≈ 1.40 for β = 0.8). **Smallest missing lemma for a counterexample:**
an existence/stability lemma for reflectionless measures with infinitely many small holes (Lemma C, §5.4).

**Target 2 (H1-loc).** **[failed]** Not proved, no counterexample. §6 records why the window/cut identities are circular at atoms, and that the
heuristic fat-Cantor example satisfies (H1), so a counterexample to NS would not be a counterexample to H1-loc.

## 1. Setting and the results used

Notation as in constructor_G.md and blind_reconstruction_G.md (henceforth "blind G"). κ(t,τ) = k(t−τ) − k(−τ)1_{|τ|>1}, k(0) = 0,
W(t) = ∫κ(t,τ)dν(τ) at admissible t (∫_{|τ−t|<1}|t−τ|^{−β}dν(τ) < ∞; then the integral converges absolutely by restricted growth).
A *gap* is a component of ℝ∖S; it is *bounded* if both endpoints are finite.

| Ref. | Statement used (exact hypotheses) | Status |
|---|---|---|
| (F1) blind G Thm R1 | ν as above: every atom is an isolated point of S. | two-pass (AUDIT) |
| (F2) blind G Lemma 5.1 | x ∈ S, ν({x}) = 0, ν((x−η,x)) = 0 for some η > 0 ⇒ (a) ∫_{(x,x+1)}(τ−x)^{−β}dν < ∞, x admissible; (b) W(x) ≥ c. Mirror (via ν̌(B) = ν(−B), which is k-reflectionless with constant −c): ν((x,x+η)) = 0 ⇒ x admissible and W(x) ≤ c. | two-pass |
| (F3) blind G Def. 3.1, Lemma 3.2 | 𝒢 = good points: ν([x−h,x+h]) ≤ Mh for small h. m₁(ℝ∖𝒢) = 0; good points are admissible and non-atoms. (Every point of ℝ∖S is good: immediate.) | two-pass |
| (F4) blind G Prop. 3.5 | For a window I (bounded interval whose endpoints are good, or screened), W^e_I(t) = ∫_{ℝ∖I}κ(t,τ)dν converges absolutely for ν-a.e. t ∈ I, and (3.2): ∫_I(W^e_I − c − C_I)dν = 0, C_I = ∫_{I∩{|τ|>1}}k(−τ)dν. (3.3): W(t) = ∫_Ik(t−τ)dν + W^e_I(t) − C_I at admissible t ∈ I. | two-pass |
| (F5) blind G Thm R2 | Every bounded gap (a,b) has an atom at a or at b. | two-pass |

Nothing else is used in §§1–4. (Corollary 3.3, Theorem 4.3, Lemmas 8.1–8.2 and Proposition 7.10 of constructor G are one-pass; where a
statement of this file coincides with one of them it is re-proved from (F1)–(F5).)

**Lemma 1.1 (field at atoms) [proved].** Every atom p is admissible and W(p) = c.

*Proof.* By (F1) there is ε ∈ (0,1) with (p−ε,p+ε) ∩ S = {p}. Then ∫_{|τ−p|<1}|p−τ|^{−β}dν(τ) ≤ ε^{−β}ν((p−1,p+1)) < ∞, so p is admissible.
Points of (p−ε,p) ∪ (p,p+ε) lie outside S and are good (F3). Let I = (u,v) with p−ε < u < p < v < p+ε. Then I is a window with good endpoints
and ν|_I = ν({p})δ_p. (3.2) reads ν({p})(W^e_I(p) − c − C_I) = 0, where W^e_I(p) converges absolutely because p is admissible. Since
ν({p}) > 0, W^e_I(p) − C_I = c. By (3.3) at t = p, W(p) = ν({p})k(0) + W^e_I(p) − C_I = c. ∎

**Lemma 1.2 (field-difference identity) [proved].** Let a < b be admissible and put D = b − a. Then ∫|k(b−τ) − k(a−τ)|dν(τ) < ∞ and
W(b) − W(a) = (ν({a}) + ν({b}))D^{−β} + ∫_{(a,b)}[(b−τ)^{−β} + (τ−a)^{−β}]dν(τ) − ∫_{ℝ∖[a,b]} f_D(dist(τ,[a,b])) dν(τ),
where f_D(s) = s^{−β} − (s + D)^{−β} > 0 for s > 0. All three integrals converge absolutely.

*Proof.* κ(b,τ) − κ(a,τ) = k(b−τ) − k(a−τ) for every τ, and ∫|κ(b,·)|dν, ∫|κ(a,·)|dν < ∞ (admissibility plus restricted growth). Hence the
difference is absolutely integrable and W(b) − W(a) = ∫[k(b−τ) − k(a−τ)]dν(τ). Evaluate the integrand: at τ = a it is k(D) − k(0) = D^{−β};
at τ = b it is k(0) − k(−D) = D^{−β}; for a < τ < b it is (b−τ)^{−β} + (τ−a)^{−β} > 0; for τ > b it is −(τ−b)^{−β} + (τ−a)^{−β} = −f_D(τ−b);
for τ < a it is (b−τ)^{−β} − (a−τ)^{−β} = −f_D(a−τ). The pieces have constant signs, so each converges absolutely. ∎

## 2. Gaps and screened clusters

**Lemma 2.1 (pointwise bounds on f_D) [proved].** For D > 0 and s > 0: f_D(s) ≥ c_βD^{−β}min{1, (D/s)^{1+β}}, c_β = min{1−2^{−β}, β2^{−1−β}};
and f_D(s) ≤ min{s^{−β}, βD s^{−1−β}}.

*Proof.* If s ≤ D: f_D(s) = s^{−β}(1 − (s/(s+D))^β) ≥ s^{−β}(1−2^{−β}) ≥ D^{−β}(1−2^{−β}), since s/(s+D) ≤ ½. If s ≥ D:
f_D(s) = β∫_s^{s+D}u^{−1−β}du ≥ βD(s+D)^{−1−β} ≥ βD(2s)^{−1−β} = β2^{−1−β}D^{−β}(D/s)^{1+β}. The upper bounds: f_D(s) ≤ s^{−β}, and
f_D(s) = β∫_s^{s+D}u^{−1−β}du ≤ βDs^{−1−β}. ∎

**Lemma H (atoms hold gaps open) [proved].** Let (a,b) be a bounded gap of S, g = b − a. Then a and b are admissible, W(b) ≥ W(a), and
(ν({a}) + ν({b}))g^{−β} ≥ ∫_{ℝ∖[a,b]} f_g(dist(τ,[a,b]))dν(τ) ≥ c_βg^{−β}∫_{ℝ∖[a,b]}min{1, (g/dist(τ,[a,b]))^{1+β}}dν(τ).
In particular ν({a}) + ν({b}) ≥ (1−2^{−β})·ν((a−g,a) ∪ (b,b+g)). Equality holds in the first inequality when a and b are both atoms.

*Proof.* a, b ∈ S and ν((a,b)) = 0.
- Both atoms: by Lemma 1.1, both are admissible and W(a) = W(b) = c.
- a atom, b not: W(a) = c (Lemma 1.1). b ∈ S, ν({b}) = 0 and ν((b−g,b)) = ν((a,b)) = 0, so (F2) gives b admissible with W(b) ≥ c.
- b atom, a not: W(b) = c, and the mirror of (F2) (ν((a,a+g)) = 0) gives a admissible with W(a) ≤ c.
- Neither an atom: (F2) and its mirror give W(b) ≥ c ≥ W(a), both admissible.
In every case W(b) − W(a) ≥ 0 (= 0 in the first case). Apply Lemma 1.2 with D = g; the middle integral vanishes because ν((a,b)) = 0:
0 ≤ W(b) − W(a) = (ν({a}) + ν({b}))g^{−β} − ∫_{ℝ∖[a,b]}f_g(dist(τ,[a,b]))dν(τ). Lemma 2.1 gives the second inequality; restricting to
dist(τ,[a,b]) < g gives the last statement. ∎

*Remark 2.2 (re-proof of (F5)).* In the fourth case the inequality reads ∫_{ℝ∖[a,b]}f_g(dist)dν ≤ 0. Since f_g > 0, ν(ℝ∖[a,b]) = 0; as
ν({a}) = ν({b}) = ν((a,b)) = 0, this gives ν = 0, which is excluded. So the fourth case never occurs, and Lemmas 1.2 and (F2) re-prove (F5)
(this is essentially the proof of blind G Theorem R2, written as an identity). The proof of Lemma H does not use (F5).

**Lemma Z (screened clusters) [proved].** Let a < b, where a is an atom or a non-atom of S with ν((a−η,a)) = 0 for some η > 0, and b is an
atom or a non-atom of S with ν((b,b+η)) = 0. Then, with D = b − a,
ν((a,b))·2^{1+β}D^{−β} ≤ ∫_{(a,b)}[(b−τ)^{−β} + (τ−a)^{−β}]dν(τ) ≤ ∫_{ℝ∖[a,b]}f_D(dist(τ,[a,b]))dν(τ).

*Proof.* By Lemma 1.1 and (F2) (and its mirror), a and b are admissible, W(a) ≥ c and W(b) ≤ c. Lemma 1.2:
∫_{(a,b)}[(b−τ)^{−β} + (τ−a)^{−β}]dν = W(b) − W(a) − (ν({a})+ν({b}))D^{−β} + ∫_{ℝ∖[a,b]}f_D(dist)dν ≤ ∫_{ℝ∖[a,b]}f_D(dist)dν.
For a < τ < b, (b−τ)^{−β} + (τ−a)^{−β} ≥ 2(D/2)^{−β} by convexity of u ↦ u^{−β}. ∎

So a cluster of S that is screened from outside on both sides carries at most C·D^β times the "tidal" quantity of the exterior mass. Lemma H is
the same identity read on a gap.

## 3. Integrated porosity

**Theorem P [proved].** For R ≥ 1 let 𝒢_R = {G bounded gap of S : |G| ≤ 1, G ∩ [−R,R] ≠ ∅} and, for τ ∈ ℝ,
M_R(τ) = Σ_{G∈𝒢_R} 1_{τ∉Ḡ} min{1, (|G|/dist(τ,G))^{1+β}} ∈ [0,∞].
Then M_R is Borel and ∫M_R dν ≤ (2/c_β)·ν(A ∩ [−R−1,R+1]) ≤ (2/c_β)·ν([−R−1,R+1]) < ∞. In particular M_R < ∞ ν-a.e.

*Proof.* The gaps are disjoint open intervals, so 𝒢_R is countable, and each summand is a nonnegative Borel function of τ (dist(τ,G) =
dist(τ,Ḡ) > 0 for τ ∉ Ḡ). By Tonelli and Lemma H (note dist(τ,Ḡ) = dist(τ,[a_G,b_G])),
∫M_R dν = Σ_{G∈𝒢_R}∫_{ℝ∖Ḡ}min{1,(|G|/dist(τ,G))^{1+β}}dν(τ) ≤ c_β^{−1}Σ_{G∈𝒢_R}(ν({a_G}) + ν({b_G})).
Every G ∈ 𝒢_R has |G| ≤ 1 and meets [−R,R], so a_G, b_G ∈ [−R−1,R+1]. A point is the left endpoint of at most one gap and the right endpoint of
at most one gap, and ν({x}) > 0 only for x ∈ A, so the last sum is at most 2ν(A ∩ [−R−1,R+1]). ∎

Let E be the (countable) set of endpoints of gaps of S (bounded or not). For x ∈ ℝ and r > 0 let λ(x,r) = sup{|J| : J an open interval,
J ⊂ (x−r,x+r)∖S} (sup ∅ = 0), and por(S,x) = limsup_{r↓0}λ(x,r)/r (upper porosity).

**Corollary P1 (finitely many nearby gaps) [proved].** For ν-a.e. τ the following holds: for every θ ∈ (0,1] and L > 0, only finitely many
bounded gaps G with |G| ≤ L satisfy τ ∉ Ḡ and dist(τ,G) ≤ |G|/θ.

*Proof.* Theorem P applies verbatim with the bound 1 on |G| replaced by L (the constant becomes (2/c_β)ν([−R−L,R+L])): put
M_{R,L}(τ) = Σ 1_{τ∉Ḡ}min{1,(|G|/dist(τ,G))^{1+β}} over bounded gaps with |G| ≤ L meeting [−R,R]; then ∫M_{R,L}dν < ∞. Let N be the ν-null set
where M_{R,L} = ∞ for some R, L ∈ ℕ. For τ ∉ N and given θ, L, choose integers R ≥ |τ| + L/θ and L′ ≥ L. Every gap G with |G| ≤ L, τ ∉ Ḡ and
dist(τ,G) ≤ |G|/θ ≤ L/θ meets [−R,R] and contributes at least min{1,θ^{1+β}} = θ^{1+β} to M_{R,L′}(τ) < ∞. So there are at most
θ^{−1−β}M_{R,L′}(τ) of them. ∎

**Corollary P2 (ν-a.e. non-porosity; NS under porosity) [proved].** ν({x ∈ S∖E : por(S,x) > 0}) = 0. Since A″ ∩ E = ∅,
ν({x ∈ A″ : por(S,x) > 0}) = 0. Consequently: **if por(S,x) > 0 for ν-a.e. x ∈ A″, then ν(A″) = 0.**

*Proof.* Let x ∈ S∖E with por(S,x) > 0 and outside the null set N of Corollary P1. Take θ ∈ (0, min{1, por(S,x)}) and r_n ↓ 0 (r_n < 1) with
open intervals J_n ⊂ (x−r_n,x+r_n)∖S, |J_n| ≥ θr_n. Let G_n be the gap containing J_n. Since x ∈ S∖E, x ∉ Ḡ for every gap G, so
dist(x,G) > 0 for every gap; as dist(x,G_n) < r_n → 0, each fixed gap equals G_n for only finitely many n, and the G_n include infinitely many
distinct gaps. Only finitely many gaps have length > 1 and meet [x−1,x+1] (they are disjoint and each contains an interval of length ½ inside
[x−2,x+2]), and at most two gaps are unbounded; so for n large G_n is bounded with |G_n| ≤ 1. For these n, |G_n| ≥ |J_n| ≥ θr_n > θ·dist(x,G_n).
This gives infinitely many distinct bounded gaps G with |G| ≤ 1, x ∉ Ḡ and dist(x,G) ≤ |G|/θ, contradicting x ∉ N. Hence
{x ∈ S∖E : por(S,x) > 0} ⊂ N. Finally, a point of E has a gap (an open interval free of S, hence of atoms) on one side, so it is not a limit
of atoms from that side: A″ ∩ E = ∅, and A″ ⊂ Ā ⊂ S. ∎

**Corollary P3 (non-crowded atoms) [proved].** Let x ∈ A″ and suppose there are θ > 0 and atoms p_n → x, p_n ≠ x, with
g_{p_n} := dist(p_n, S∖{p_n}) ≥ θ|p_n − x|. Then por(S,x) ≥ θ. Hence, if this holds for ν-a.e. x ∈ A″, then ν(A″) = 0.

*Proof.* Passing to a subsequence and reflecting if necessary, p_n > x for all n. Let q_n = max(S ∩ [x,p_n)), which exists since S is
closed and x ∈ S. Then (q_n,p_n) is a gap, contained in (x − r_n, x + r_n) with r_n = p_n − x, and |(q_n,p_n)| ≥ g_{p_n} ≥ θr_n because
q_n ∈ S∖{p_n}. So λ(x,r_n) ≥ θr_n with r_n → 0, and por(S,x) ≥ θ. Apply Corollary P2. ∎

**Corollary P4 (a Cantor model) [proved].** Let K = ∩_nK_n ⊂ [0,1] be a central Cantor set: K_0 = [0,1], and each of the 2^n closed intervals
of K_n, of length ℓ_n, loses an open central interval of length ε_nℓ_n (0 < ε_n < 1). Suppose that S ∩ [0,1] = K ∪ {p_H : H a gap of K}, with
exactly one point p_H of S in each gap H of K. If Σ_nε_n^{1+β} = ∞, then ν(K) = 0.

*Proof.* Each p_H is an isolated point of S, so it is an atom: an isolated point x of S with ν({x}) = 0 would have ν = 0 near x, contradicting
x ∈ supp ν. The two gaps of S inside H are (u_H,p_H) and (p_H,v_H); the longer one, G_H, has length ≥ |H|/2. Let x ∈ K∖E. For each n let H_n
be the gap removed from the level-n interval I_n(x) ∋ x. Then |G_{H_n}| ≥ ε_nℓ_n/2, dist(x,G_{H_n}) ≤ ℓ_n (both lie in I_n(x)), and
x ∉ Ḡ_{H_n} (x ∈ S∖E). Each G_{H_n} lies in [0,1], so it belongs to 𝒢_R for every R ≥ 1, and the G_{H_n} are distinct (they lie in distinct
H_n). Hence M_R(x) ≥ Σ_n(ε_n/2)^{1+β} = ∞. By Theorem P, ν(K∖E) = 0. K ∩ E contains no atom (the atoms of ν in [0,1] are the p_H, which lie in the open gaps of K), and E is countable, so ν(K∩E) = 0. ∎

Since Σε_n^{1+β} = ∞ forces Σε_n = ∞, i.e. m₁(K) = 0, Corollary P4 only concerns Lebesgue-null Cantor sets. This is not an artefact of the proof:
§5 explains why fat Cantor sets (Σε_n < ∞) are not excluded by Theorem P.

*Remark 3.1 (what Theorem P cannot do).* For a fat Cantor set K with ν = ρ1_Kdt + Σ_Gw_Gδ_{p_G}, Lemma H forces w_G ≳ ρ|G|, and Theorem P
then demands Σ_Gρ|G| < ∞, i.e. finite total gap length: automatic. Slabs are a second obstruction: S can contain intervals (with continuous
densities, (F1)–(F5) and blind G R3) separated by tiny gaps with tiny atoms; then S is non-porous at the accumulation points even when Ā is
porous, and Corollary P2 says nothing. Theorem P is a statement about S, not about Ā.

## 4. A scale-free upper bound for atoms

**Lemma U [proved].** Let p be an atom, w = ν({p}), and let g_+ = dist(p, S ∩ (p,∞)), g_− = dist(p, S ∩ (−∞,p)) (inf ∅ = ∞), and
g_p = min{g_+, g_−} = dist(p, S∖{p}) < ∞. Then
(a) for every r ∈ 𝒢 with r > p + g_+ (if g_+ < ∞):  w(r−p)^{−β} ≤ Q_+(r) + Q_−(r), where
    Q_+(r) = ∫_{(r,∞)}[(τ−r)^{−β} − (τ−p)^{−β}]dν(τ) ∈ [0,∞],  Q_−(r) = ∫_{(−∞,p)}[(p−τ)^{−β} − (r−τ)^{−β}]dν(τ) < ∞;
(b) w ≤ C_β ∫_{ℝ∖{p}} min{1, (g_p/|τ−p|)^{1+β}} dν(τ), with C_β = 2^β3^{1−β}4^{1+β}/(1−β) + β2^{2+2β}.

*Proof.* Translate so that p = 0. (a) Let r ∈ 𝒢, r > g_+, and a ∈ (0,g_+). The point a lies in the gap (0,g_+), so it is good, and I = (a,r) is
a window with good endpoints. ν(I) > 0 because g_+ ∈ S ∩ I. Let t ∈ I be a point where W^e_I(t) converges absolutely (ν-a.e. t ∈ I, (F4)).
Since 0 is admissible (Lemma 1.1), W(0) = ∫k(−τ)1_{|τ|≤1}dν(τ) converges absolutely, and ∫_I|k(−τ)|dν ≤ a^{−β}ν(I) < ∞. Splitting these
absolutely convergent integrals and using W(0) = c (Lemma 1.1),
W^e_I(t) − C_I − c = ∫_{ℝ∖I}[k(t−τ) − k(−τ)]dν(τ) − ∫_Ik(−τ)dν(τ),
where the first integral converges absolutely, being a combination of absolutely convergent ones. Now ν((0,a]) = 0 and ν({r}) = 0, so
ℝ∖I carries ν only on {0} ∪ (r,∞) ∪ (−∞,0):
- τ = 0: w[k(t) − k(0)] = wt^{−β} ≥ wr^{−β};
- τ > r: k(t−τ) − k(−τ) = −[(τ−t)^{−β} − τ^{−β}] ≥ −[(τ−r)^{−β} − τ^{−β}], since τ − t > τ − r > 0;
- τ < 0: k(t−τ) − k(−τ) = (t+|τ|)^{−β} − |τ|^{−β} ≥ (r+|τ|)^{−β} − |τ|^{−β}, since t < r;
- −∫_Ik(−τ)dν(τ) = ∫_Iτ^{−β}dν(τ) ≥ 0.
Hence W^e_I(t) − C_I − c ≥ wr^{−β} − Q_+(r) − Q_−(r) for ν-a.e. t ∈ I. If Q_+(r) = ∞ there is nothing to prove; otherwise integrate over I
against ν and use (3.2): 0 = ∫_I(W^e_I − c − C_I)dν ≥ ν(I)(wr^{−β} − Q_+(r) − Q_−(r)). Divide by ν(I) > 0. Finiteness of Q_−(r): its integrand
is at most min{|τ|^{−β}, βr|τ|^{−1−β}} (Lemma 2.1 with D = r), integrable near 0 by admissibility of 0 and at infinity by restricted growth.

(b) By reflection (ν̌ is k-reflectionless, and Lemma 1.1 holds for it) we may assume g_+ = g_p =: g. Since m₁(ℝ∖𝒢) = 0, (a) holds for a.e.
r ∈ (g,2g); integrate over (g,2g). Left side: ∫_g^{2g}wr^{−β}dr ≥ wg(2g)^{−β}. By Tonelli (nonnegative integrands),
∫_g^{2g}Q_+(r)dr = ∫_{(g,∞)}h(τ)dν(τ), h(τ) = ∫_g^{min{τ,2g}}[(τ−r)^{−β} − τ^{−β}]dr.
For g < τ ≤ 4g, h(τ) ≤ ∫_0^{3g}u^{−β}du = (3g)^{1−β}/(1−β). For τ > 4g and r < 2g, τ − r ≥ τ/2 and the mean value theorem gives
(τ−r)^{−β} − τ^{−β} ≤ βr(τ−r)^{−1−β} ≤ 2βg(τ/2)^{−1−β}, so h(τ) ≤ β2^{2+β}g²τ^{−1−β}. Similarly
∫_g^{2g}Q_−(r)dr ≤ g∫_{(−∞,0)}min{|τ|^{−β}, 2βg|τ|^{−1−β}}dν(τ). Multiplying by 2^βg^{β−1}:
w ≤ (2^β3^{1−β}/(1−β))ν((g,4g]) + β2^{2+2β}∫_{(4g,∞)}(g/τ)^{1+β}dν + 2^β∫_{(−∞,0)}min{(g/|τ|)^β, 2β(g/|τ|)^{1+β}}dν.
On (g,4g], 1 ≤ 4^{1+β}(g/τ)^{1+β}. On (−∞,0) ∩ S, |τ| ≥ g_− ≥ g, so min{(g/|τ|)^β, 2β(g/|τ|)^{1+β}} ≤ 2β min{1,(g/|τ|)^{1+β}}. Collecting
(β2^{1+β} ≤ β2^{2+2β}) gives (b). ∎

*Remarks 4.1.* (i) Lemma U improves constructor F's Remark I.6 (w ≤ K_β(∫_{(g,1/2]}min{1,(g/τ)^β}dν + C_1g^β)): measuring against W(p) = c
removes the additive term C_1g^β, and the tail weight improves from (g/τ)^β to (g/τ)^{1+β}. Both sides of Lemma U scale in the same way under
ν ↦ ν(λ·), so the bound is scale-free.
(ii) Lemmas H and U together: for a gap G = (a,b) with both endpoints atoms,
c_β∫_{ℝ∖Ḡ}min{1,(|G|/dist)^{1+β}}dν ≤ ν({a}) + ν({b}) ≤ C_β Σ_{p∈{a,b}}∫_{ℝ∖{p}}min{1,(g_p/|τ−p|)^{1+β}}dν.
Since g_p ≤ |G|, both sides are "Poisson masses at the gap scale"; they differ in that the upper bound includes the mass on the far side of
the atom and uses the possibly smaller scale g_p.

## 5. Is NS true? A fat-Cantor picture [heuristic]

### 5.1 The candidate
Let K ⊂ [0,1] be a fat Cantor set (Σ|H| < 1 over its gaps H, so m₁(K) > 0). To have restricted growth, take everything 1-periodic
(K + ℤ, with one more gap around the integers). The candidate is
ν = ρ(t)1_K(t)dt + Σ_H w_Hδ_{p_H},
with one atom p_H inside each gap H of K, ρ > 0 a.e. on K, and w_H ≈ C_β ρ_H|H|, ρ_H the density of ν near H at scales ≫ |H|. Then
S = K ∪ {p_H}, every point of K∖E is a two-sided limit of atoms, so A″ ⊃ K∖E and ν(A″) ≥ ∫_Kρ > 0: **NS would fail**, and ν|_{A″} would be
absolutely continuous.

### 5.2 Consistency with everything proved
- (F1), (F5): atoms are isolated, every gap of S has an atom endpoint (the gaps of S are (u_H,p_H) and (p_H,v_H)).
- Lemma H: needs w_H ≥ c_β·(mass of ν within |H| of the two S-gaps) ≈ c ρ_H|H| — compatible with w_H ≈ C_βρ_H|H|.
- Lemma U: needs w_H ≲ (local Poisson mass at scale |H|) ≈ ρ_H|H| — compatible.
- Theorem P: needs Σ_Hρ_H|H| < ∞ — automatic.
- Theorem 4.3 of constructor G (W = c at admissible two-sided points; one-pass): W = c a.e. on K; this is the defining equation of the
  candidate, not an obstruction.
- Under (H1) the paper's `lem:pointwise` gives W = c ν-a.e.; the candidate satisfies (H1) heuristically (§6.3), so even the paper's (H1)
  machinery would not exclude it. This matches the paper's own list of NS as open.

### 5.3 Why the infinitely many holes should not interact badly (linear response)
Write ν = ρ_0m₁ + δν near a single hole H of length g with its atom. Since ν is σ-harmonic on int S (blind G R3; σ = β/2),
(−Δ)^σν is supported on H̄, so δν = G_σ ∗ T with G_σ(x) = C|x|^{β−1} (the fundamental solution of (−Δ)^σ on ℝ, 2σ = β < 1) and T a
distribution supported on H̄. Since k̂(ξ)·Ĝ_σ(ξ) ∝ i sign(ξ)|ξ|^{β−1}·|ξ|^{−β} = i/ξ, k ∗ G_σ ∝ sign(x): a σ-charge ⟨T,1⟩ ≠ 0 would make
the field take different constant values on the two sides of the hole. Reflectionlessness (one constant c) therefore forces ⟨T,1⟩ = 0, and
this one scalar condition is what fixes w_H. The far field is then a dipole: δρ(x) ≈ ρ_0·A·(g/|x−p_H|)^{2−β}, which is integrable
(2 − β > 1). Summing over the holes, the relative density perturbation at x ∈ K is Σ_H(|H|/dist(x,H))^{2−β}. This is finite at a.e.
point of K: since Σ_H|{x : dist(x,H) < |H|}| ≤ 3Σ_H|H| < ∞, Borel–Cantelli leaves finitely many "near" holes at a.e. x (each giving a finite
term when x ∉ E), and the far holes are dominated by the Marcinkiewicz integral ∫dist(y,K)^{1−β}|x−y|^{β−2}dy, finite a.e. on K (classical). So a fat Cantor arrangement should be a convergent superposition of
single holes, each balanced by its own atom. Numerically [numerical], the single periodic hole exists for each tested gap size and its atom
scales linearly: w/(ρ̄g) ≈ 1.11–1.12 (β = 0.3), ≈ 1.21–1.22 (β = 0.5), ≈ 1.40–1.45 (β = 0.8) for g = 0.1 down to 0.0125 (§7).

### 5.4 Smallest missing lemmas
For a **counterexample** to NS:
> **Lemma C (stability of holes; missing).** Let ν be a 1-periodic k-reflectionless measure whose support in each period is a finite union of
> closed intervals and finitely many isolated points (atoms, one in each gap), with density bounded below at distance ≥ δ from the gaps. For
> every finite family of disjoint closed holes H_j ⊂ int S, with |H_j| ≤ η·dist(H_j, ℝ∖int S ∪ ∪_{i≠j}H_i) and η = η(β,δ,ν) small, there is
> a 1-periodic k-reflectionless ν′ with supp ν′ = (S∖∪_jH_j°) ∪ {p_j} (one atom p_j ∈ H_j°), whose density satisfies
> |ρ′/ρ − 1| ≤ CΣ_j(|H_j|/dist(·,H_j))^{γ} away from the holes, for some γ > 1.

Given Lemma C, a fat Cantor counterexample would follow from an iteration (levels n = 1, 2, …, holes at level n of relative size η_n with
Ση_n small) and a weak-limit lemma for periodic reflectionless measures with uniform restricted growth (tightness and preservation of the
reflectionless identity under weak limits; the latter needs uniform control of the tails of ∫κdν, which periodicity provides). Neither Lemma C
nor the iteration is attempted here.

For a **proof** of NS, Corollary P2 shows what would suffice: porosity of S at ν-a.e. point of A″. The candidate shows that this cannot hold in
general (S = K ∪ {p_H} is non-porous at density points of K).

## 6. Target 2: Lemma H1-loc

### 6.1 Status
**[failed]** No proof, no counterexample. By constructor G's Proposition 7.1 (two-pass as part of blind G R6: E(K) < ∞ for compact K ⊂ ℝ∖A′)
and Proposition 7.10 (one-pass: the straddling energy across any point is finite), H1-loc at x ∈ A′ is equivalent to finiteness of the two
one-sided energies E((x−r,x]) and E((x,x+r)), and only a side from which atoms accumulate can fail.

### 6.2 Why cut averaging is circular at atoms
A pair τ < t lies on the two sides of the cut y of the window (y−ℓ,y+ℓ] exactly when y ∈ [τ,t) and ℓ ≥ max{y−τ, t−y} (up to endpoint
conventions), and ∫_τ^t dy∫_{max{y−τ,t−y}}^∞ℓ^{−2}dℓ = 2 log 2. So, by Tonelli,
∬_{τ<t}(t−τ)^{−β}dν(τ)dν(t) = (2 log 2)^{−1}∫_0^∞ℓ^{−2}∫X_{(y−ℓ,y+ℓ]}(y)dy dℓ,
with X the straddling energy of Proposition 7.10. Insert its bound X ≤ [c − W(b) + ∫_{(y−ℓ,b)}(b−τ)^{−β}dν(τ)]·ν((y,b]), b = y + ℓ.
- The second term: for a pair τ < t at distance d it contributes ∫_{ℓ>d/2}ℓ^{−2}∫_{[t,t+ℓ)∩(τ,τ+2ℓ)}(b−τ)^{−β}db dℓ ≍ d^{−β}, i.e. a multiple
  of E itself.
- The first term: near an atom q, with b ↑ q, c − W(b) ≈ w_q(q−b)^{−β}, and against dℓ/ℓ² it returns ≈ w_q∫(q−τ)^{−β}dν(τ) over the mass
  left of q, again the atom's share of E.
So the bound reads E ≤ C·E + (finite terms): circular. An absorption argument would need C < 1 and a truncation of E; I did not pursue it.
Averaging cuts over y alone gives the (1−β)-energy ∬|t−τ|^{1−β}dνdν (virial identity), which is finite anyway. The window/cut identities
control antisymmetric quantities (fields), not the symmetric potential Σ_jw_j|p−p_j|^{−β} at an atom; Lemmas H and U are of the same
antisymmetric type.

### 6.3 The fat-Cantor candidate satisfies (H1) [heuristic]
With w_H ≈ C_βρ|H| and ρ bounded, the atom–atom energy near x ∈ K is ≲ ρ²Σ_{H≠H′}|H||H′|dist(H,H′)^{−β} ≲ ρ²∬|t−τ|^{−β}dtdτ, and the
atom–K and K–K energies are bounded likewise. So a counterexample to NS of this type is not a counterexample to H1-loc, and the two targets are
logically independent as far as the known constructions go.

### 6.4 Smallest missing lemma for Target 2
> **Lemma H1-loc.** For x ∈ A′, E((x,x+r)) < ∞ for some r > 0 (and the mirror statement).

The obstruction, in one line: the identities available without (H1) (Lemma 1.1, Lemmas H, Z, U, Proposition 7.10) control the
antisymmetric field ∫k(p−τ)dν at an atom p, whereas the pairs (p,τ) with τ near p enter E through the symmetric potential
U_r(p) = ∫_{0<|τ−p|<r}|τ−p|^{−β}dν(τ). A scale-invariant bound of the form w_pU_r(p) ≤ C·(local mass at the scale of p)²·(scale)^{−β},
summable over the atoms near x, would give the atom–atom and atom–continuum parts of E near x; I did not find one, and the continuum–continuum
part (infinitely many slabs and ν|_{A″}) would still need a separate argument.

## 7. Numerics (evidence only) [numerical]

`code_H/gap_scaling.py` reuses `code_A/slab_atom.py` (first pass): 1-periodic ν = ρ1_{[−l,l]}dt + wδ_{1/2}, ρ even with regular endpoint
behaviour (1−u²)^{β/2}×polynomial, solved by least squares for F = 0 on (−l,l) with w = 1; the gap is g = 1 − 2l, ρ̄ = (slab mass)/(2l).
Command (from `targets/reflectionless-products`): `nice -n 10 python3 code_H/gap_scaling.py β 8 0.45 0.475 0.4875 0.49375` for
β = 0.3, 0.5, 0.8; one core, ≈ 15 s per configuration. Output in `code_H/gap_scaling.out`. Results (n = 8):

| β | g = 0.1 / 0.05 / 0.025 / 0.0125: rel. residual | w/(ρ̄g) |
|---|---|---|
| 0.3 | 2e−5 / 4e−4 / 3e−3 / 1e−2 | 1.119 / 1.113 / 1.111 / 1.115 |
| 0.5 | 6e−5 / 9e−4 / 6e−3 / 3e−2 | 1.225 / 1.211 / 1.206 / 1.210 |
| 0.8 | 1e−4 / 2e−3 / 1e−2 / 5e−2 | 1.447 / 1.416 / 1.402 / 1.401 |

The residual grows as g → 0 because the polynomial basis does not resolve the edge layer of width ≈ g, so the smallest-g entries are the least
reliable; the ratio is nevertheless stable, and the density stays positive (column min(poly) of the output). This supports the single-hole
building block of §5 (existence and w ∝ ρg), nothing more. Total run time ≈ 4 minutes.

## 8. Ledger

| Claim | Tag | Inputs |
|---|---|---|
| Lemma 1.1 (atoms: admissible, W = c) | [proved] | (F1), (F3), (F4) |
| Lemma 1.2 (field-difference identity) | [proved] | definitions, restricted growth |
| Lemma 2.1 (bounds on f_D) | [proved] | calculus |
| Lemma H (atoms hold gaps open); re-proof of (F5) (Remark 2.2) | [proved] | (F2), Lemmas 1.1, 1.2, 2.1 |
| Lemma Z (screened clusters) | [proved] | (F2), Lemmas 1.1, 1.2 |
| Theorem P (integrated porosity) | [proved] | Lemma H, Tonelli |
| Corollary P1 (finitely many nearby gaps) | [proved] | Theorem P |
| Corollary P2 (non-porosity ν-a.e.; NS under porosity of S on A″) | [proved] | Corollary P1 |
| Corollary P3 (NS for non-crowded atoms) | [proved] | Corollary P2 |
| Corollary P4 (central Cantor model, Σε_n^{1+β} = ∞ ⇒ ν(K) = 0) | [proved] | Theorem P, (F1) |
| Lemma U (scale-free atom upper bound) | [proved] | (F3), (F4), Lemma 1.1 |
| NS in general | [failed]; counterexample [heuristic] (§5) | missing Lemma C |
| Single-hole building block, w ∝ ρg | [numerical] | §7 |
| H1-loc | [failed] | missing Lemma H1-loc (§6.4) |
| Candidate of §5 satisfies (H1) | [heuristic] | §6.3 |
