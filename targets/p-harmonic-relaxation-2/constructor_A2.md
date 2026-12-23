Curated by Paata Ivanisvili

# Constructor A2 — addition to constructor_A.md (problem N218): lower bounds for every order of the updates; sharpness for 1 < p < 2 proved here

Written 21 December 2026, 21:56–21:57 PT. `constructor_A.md` (md5 004eafcdafd86902dcff04953c4d1043) is unchanged; notation and facts (F1)–(F8), (12.0) are those of that file.

**STATUS: PROVED [claimed; audit pending].** In `constructor_A.md` the sharpness of Theorem 2 (1 < p < 2) was only quoted from an unrefereed paper (Gan–Peres–Zuo, arXiv:2512.05424v2, Theorem 4.8; ledger item X1). Theorem 7 below proves it directly. Theorem 8 is the corresponding statement for constant boundary data; for 2 ≤ p ≤ 3 it shows that Theorem 5 (arbitrary order, cyclic relaxation) is sharp as well. The idea of the argument
comes from a second reading of an earlier version; every step was re-derived for this file.

---

## 1. Claims

> Setting and notation as in `constructor_A.md`, Section 1 (|I| = n, 𝓜, h, τ_p(ε)). For an arbitrary deterministic sequence u_1, u_2, … in I let f_t be the profile after the first t updates and τ_p(ε) := min{t: max_V|f_t−h| ≤ ε} ∈ [0,∞].
>
> **Theorem 7 (1 < p < 2).** For every p ∈ (1,2) there are c_p > 0 and n_p such that for every n ≥ n_p and every ε ∈ (0,1/2] there are a finite connected simple graph with |I| = n, |B| ≤ 2 and f₀: V → [0,1] such that for **every** sequence of updates
>   τ_p(ε) ≥ c_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)}.
>
> **Theorem 8 (constant boundary data).** For every p > 1 there are c_p > 0 and n_p such that for every n ≥ n_p there is a finite connected simple graph with |I| = n, |B| = 1 such that for f₀ = 1 on I, f₀ = 0 on B, **every** sequence of updates and every ε ∈ (0,1/2]
>   τ_p(ε) ≥ c_p n^{2p/(p−1)} log(1/ε).

*Consequences.* (1) For 1 < p < 2 the bounds of Theorems 2 and 5 are sharp jointly in n and ε, for random order, for cyclic order and for any other order. (2) For 2 ≤ p ≤ 3, where β_p = 2p/(p−1), the bound C_pn^{β_p}log(1/ε) of Theorem 1 and of Theorem 5 is sharp for every order of the updates; Theorem 3 gave this for the random order only.
*Not claimed:* for p > 3 a lower bound c_pn³log(1/ε) for every order of the updates (Theorem 3 is for the random order; for fixed ε every order is covered by Amir–Nazarov–Peres, Theorem 5.1, and Gan–Peres–Zuo, Theorem 4.2); a refinement in terms of the average degree (this is in Gan–Peres–Zuo, Theorem 4.8).

---

## 2. The graphs

K is a clique with m vertices, v₀ ∈ K, K′ := K∖{v₀}, m′ := m−1.
**𝖦₁:** K and a path v₀ = x₀, x₁, …, x_L; B = {x_L}. m := ⌊n/2⌋, L := n−m+1; then |I| = m+(L−1) = n.
**𝖦₂:** K and a path x_{−L}, …, x_{−1}, x₀ = v₀, x₁, …, x_L; B = {x_{−L}, x_L}. m ∈ {⌊n/2⌋, ⌊n/2⌋−1} is chosen such that n−m is even, L := (n−m)/2+1; then |I| = m+2(L−1) = n.
In both graphs m, L ≥ n/5 for large n, and the vertices of K′ have all their neighbours in K. All profiles start with f₀ = 1 on I and boundary values in [0,1]. As in (12.0) (the induction there does not depend on the order of the updates): f_t ≥ 𝓜f_t on I for all t, f_{t+1} ≤ f_t, and f_t ≥ h by (F6). We call a profile with f ≥ 𝓜f on I superharmonic. For such f,
q_u := Σ_{v~u}φ(f(u)−f(v)) ≥ 0 for u ∈ I. Put Q := Σ_{u∈K}q_u ≥ 0; since φ is odd, the edges inside K cancel, and Q is the sum of φ(f(v₀)−f(x)) over the neighbours x of v₀ on the path.

**Lemma 11 (most values on the clique are close to the minimum).** Let f be superharmonic, Y := min_{K′}f, μ := (10Q/m′²)^{1/(p−1)}. Then Y ≥ f(v₀), and at most m′/10 vertices v ∈ K′ satisfy f(v) > Y+μ.
*Proof.* Let w ∈ K′, f(w) = Y. Then 0 ≤ q_w = φ(Y−f(v₀))−Σ_{v∈K′}(f(v)−Y)^{p−1}. So φ(Y−f(v₀)) ≥ Σ_{v∈K′}(f(v)−Y)^{p−1} ≥ 0; hence Y ≥ f(v₀) and
  Σ_{v∈K′}(f(v)−Y)^{p−1} ≤ (Y−f(v₀))^{p−1}.
Summing q_u over K′, the edges inside K′ cancel: Σ_{u∈K′}q_u = Σ_{u∈K′}(f(u)−f(v₀))^{p−1} ≥ m′(Y−f(v₀))^{p−1}, and Σ_{u∈K′}q_u ≤ Q because q_{v₀} ≥ 0. Therefore Σ_{v∈K′}(f(v)−Y)^{p−1} ≤ Q/m′. If Q = 0 then f = Y on K′. If Q > 0, every v with f(v) > Y+μ contributes more than μ^{p−1} = 10Q/m′² to the sum, so there are fewer than m′/10 of them. ∎

**Lemma 12 (one block of updates).** Let m′ ≥ 10, ℬ := ⌊m′/5⌋, and let Y(t), μ(t) be the quantities of Lemma 11 for f_t. For every order of the updates Y is non-increasing and Y(t) ≤ Y(t+ℬ)+μ(t+ℬ), t ≥ 0.
*Proof.* f_t is non-increasing in t, so Y is. At most ℬ ≤ m′/5 vertices of K′ are updated at the times t+1,…,t+ℬ; so at least 4m′/5 vertices of K′ keep their value. By Lemma 11 at least 9m′/10 vertices of K′ have values ≤ Y(t+ℬ)+μ(t+ℬ) at time t+ℬ. As 4/5+9/10 > 1, some v ∈ K′ belongs to both sets, and Y(t) ≤ f_t(v) = f_{t+ℬ}(v) ≤ Y(t+ℬ)+μ(t+ℬ). ∎

**Increments along an arm.** Let x₀ = v₀, x₁, …, x_L be an arm, d_j := f(x_{j−1})−f(x_j), 1 ≤ j ≤ L. For 1 ≤ j ≤ L−1, 0 ≤ q_{x_j} = φ(d_{j+1})−φ(d_j); so d₁ ≤ d₂ ≤ … ≤ d_L, and
  f(v₀)−f(x₁) = d₁ ≤ (f(v₀)−f(x_L))/L.  (2.1)

---

## 3. Proof of Theorem 8

Take 𝖦₁ with boundary value 0; h = 0. By (2.1) and Lemma 11, 0 ≤ Q = φ(d₁) ≤ (f(v₀)/L)^{p−1} ≤ (Y/L)^{p−1}. So μ ≤ (10/m′²)^{1/(p−1)}Y/L ≤ κY with κ := C_pn^{−1−2/(p−1)} = C_pn^{−(p+1)/(p−1)}. By Lemma 12, Y(t) ≤ (1+κ)Y(t+ℬ). Since Y(0) = 1,
  Y(kℬ) ≥ (1+κ)^{−k} ≥ e^{−κk}, k = 0, 1, 2, ….
Suppose max_V|f_t| ≤ ε at some time t, and let k := ⌈t/ℬ⌉. Then e^{−κk} ≤ Y(kℬ) ≤ Y(t) ≤ ε, so k ≥ κ^{−1}log(1/ε). For n ≥ n_p we have κ^{−1}log 2 ≥ 2, so k ≥ 2 for all ε ≤ 1/2, and t > (k−1)ℬ ≥ kℬ/2 ≥ (ℬ/(2κ))log(1/ε). Finally ℬ ≥ m′/10 ≥ c n, so ℬ/κ ≥ c_pn^{1+(p+1)/(p−1)} = c_pn^{2p/(p−1)}. ∎

---

## 4. Proof of Theorem 7

Let 1 < p < 2 and ϱ := (2−p)/(p−1) > 0, so 1/(p−1) = 1+ϱ.
**ε ∈ (1/4,1/2].** Theorem 8 gives τ_p(ε) ≥ c_pn^{2p/(p−1)}log 2, and ε^{−ϱ} ≤ 4^ϱ. This is the claim, with a smaller c_p.
**ε ∈ (0,1/4].** Take 𝖦₂ with the boundary values 0 at x_{−L} and 1 at x_L. The function h(x_j) = ½+j/(2L), h = ½ on K, is p-harmonic: at x_j, 0 < |j| < L, because the two neighbours are symmetric; at the vertices of K′ all neighbours have the value ½; at v₀ the neighbours in K have the value ½ and x_{±1} the values ½±1/(2L). Put y(t) := Y(t)−½. As f_t ≥ h, f_t(v₀) ≥ ½, and Y ≥ f(v₀) ≥ ½ by Lemma 11.
*Flux.* Apply (2.1) to both arms (φ is increasing and odd). With s := f(v₀)−½ ∈ [0,½],
  0 ≤ Q ≤ φ((½+s)/L)+φ((s−½)/L) = L^{−(p−1)}[(½+s)^{p−1}−(½−s)^{p−1}] ≤ C_pL^{−(p−1)}s ≤ C_pL^{−(p−1)}y.
(The bracket is ≤ 2(p−1)4^{2−p}s for s ≤ ¼ by the mean value theorem, and ≤ 1 ≤ 4s for s ≥ ¼; the last step is f(v₀) ≤ Y.) Hence μ = (10Q/m′²)^{1/(p−1)} ≤ κy^{1/(p−1)} = κy^{1+ϱ} with κ := C_pn^{−1−2/(p−1)} = C_pn^{−(p+1)/(p−1)}, and by Lemma 12
  y(t) ≤ y(t+ℬ)(1+κy(t+ℬ)^ϱ).  (4.1)
*Integration.* y(0) = ½, and by (4.1) y(kℬ) > 0 for all k. Since (1+x)^{−ϱ} ≥ 1−ϱx for x ≥ 0, (4.1) gives
  y(kℬ)^{−ϱ} ≥ y((k+1)ℬ)^{−ϱ}(1−ϱκy((k+1)ℬ)^ϱ) = y((k+1)ℬ)^{−ϱ}−ϱκ, hence y(kℬ)^{−ϱ} ≤ 2^ϱ+ϱκk.
Suppose max_V|f_t−h| ≤ ε at some time t, and let k := ⌈t/ℬ⌉. As h = ½ on K, y(kℬ) ≤ y(t) ≤ ε, so ε^{−ϱ} ≤ 2^ϱ+ϱκk. For ε ≤ ¼, 2^ϱ = 2^{−ϱ}4^ϱ ≤ 2^{−ϱ}ε^{−ϱ}; so k ≥ (1−2^{−ϱ})ε^{−ϱ}/(ϱκ), which is ≥ 2 for n ≥ n_p. Therefore t > (k−1)ℬ ≥ kℬ/2 ≥ c_p(ℬ/κ)ε^{−ϱ} ≥ c_pn^{2p/(p−1)}ε^{−ϱ}. ∎

---

## 5. Effect on the match with the question, and checks

- In the table of Section 15 of `constructor_A.md` the row for 1 < p < 2 can now read: "worst case over all graphs with n inner vertices: of the exact order n^{2p/(p−1)}ε^{−(2−p)/(p−1)}, 0 < ε ≤ 1/2 (Theorems 2 and 7)". Together with Theorems 1 and 3 the worst-case order is proved in these two files for every p ∈ (1,∞), without an external source.
- *Consistency.* p = 2 in Theorem 8: n⁴log(1/ε), the order of Theorem 1 for p = 2. For p → 2 in Theorem 7, ϱ → 0. For n of fixed size the ε-dependence in Theorem 7 is that of the example with |I| = |B| = 2 in the source.
- *Role of the data.* With constant boundary data the ε-dependence is only log(1/ε) (Theorem 8); the power ε^{−ϱ} comes from the gradient ±1/(2L) of h on the arms, which linearizes the flux in s while the exchange inside the clique remains of the order (difference)^{p−1}.
- *Steps to attack:* Lemma 11 (vertices of K′ have no neighbours outside K; q_{v₀} ≥ 0 is used), the overlap count in Lemma 12, the passage from (4.1) to the bound for y^{−ϱ}.

**Novelty.** Theorem 7: a statement of this form, with N = |I|+|B| in place of n and with an additional dependence on the average degree, is Theorem 4.8 of Gan–Peres–Zuo (v2, read 21 December 2026; it is stated for every ε ∈ (0,1/2]); the proof here is different and shorter. Theorem 8: for fixed ε known (Gan–Peres–Zuo, Theorem 4.2); jointly in n and ε, for every order of the updates, new as far as we can tell.
