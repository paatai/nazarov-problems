# AUDIT_paper_1 — paper/bernoulli-factory (independent paper audit 1)

Audited files: `main.tex` (md5 74f1f059df5602b8655a07071d4bf760, 672 lines), `main.pdf` (md5 3fec4720a6747ba95c4a988cffccdf05,
14 pp.), `STATUS.md`, `code/`. Verified list: `targets/bernoulli-factory/AUDIT.md` (Theorem A, Corollary B; required fixes:
Lemma 0, dependence of C, fair-coin converse of Result 3, Remark 3 rewording). Source: arXiv:0808.1936v3 (TeX + PDF fetched to
/tmp/pa1_bf/hnp, not into the repository).

(Work in progress — sections are filled in as the audit proceeds.)

Progress log: §§1–8 of main.tex read line by line (all proofs checked, see "Detailed checks" below once written). Interim
findings: (1) line 84 "the second sentence of Conjecture 34" should be "the last sentence"; (2) line 108 "proved in Sections 4–6
there" should be "Sections 4–5" (Section 6 of HNP is the counterexample to Lorentz's claim). No mathematical error found so far.

## Derivations made before reading the paper's proofs

### 2(a) Lemma 3.1: what Definition 31 literally assumes, and whether f^{(r)} is bounded and continuous

**HNP's text (arXiv v3, p. 28, Definition 31).** "Let α ∈ ℕ. A function f is said to be in the smoothness class C^α*[0,1] if f
is r := α−1 times differentiable and the following condition holds: The symmetric modulus of continuity of f^{(r)},
ω*(f^{(r)},h) := sup_{t<h, x∈[t,1−t]} |f^{(r)}(x+t) − 2f^{(r)}(x) + f^{(r)}(x−t)|, is of order O(h). In that case, we use the
notation ‖f‖_{C^α*} := sup_h ω*(f^{(r)},h)/h." Conjecture 34 adds: f is "bounded strictly between 0 and 1".

So the literal hypothesis is: (H1) f^{(r)} exists at every point of [0,1] (one-sided at 0, 1); nothing is said about continuity
or boundedness of f^{(r)}; for r = 0 (H1) is void. (H2) there are C_0, h_0 > 0 with ω*(f^{(r)},h) ≤ C_0 h for 0 < h ≤ h_0
("O(h)" read as h → 0; this is the weakest reading). Since the sup defining ω* runs over t < h, (H2) gives, for every t < h_0
and every h ∈ (t, h_0], |Δ²_t f^{(r)}(x)| ≤ C_0 h, hence |Δ²_t f^{(r)}(x)| ≤ C_0 t whenever 0 ≤ x−t < x+t ≤ 1, t < h_0.
(H3) 0 < f < 1 on [0,1].

**Claim.** Under (H1)–(H3), g := f^{(r)} is bounded and continuous on [0,1] (with modulus O(t log(1/t))), hence f ∈ C^r[0,1],
‖f‖_{C^α*} < ∞, and (by compactness) δ := min_{[0,1]} min(f, 1−f) > 0. In particular the reading "O(h) as h → 0" and the reading
"‖f‖_{C^α*} < ∞" of Definition 31 coincide.

*Step 0 (local boundedness somewhere).* If r = 0, g = f is bounded by (H3). If r ≥ 1, g = F' with F := f^{(r−1)} differentiable,
hence continuous, on [0,1]. Extending F to [0,2] by F(1) + F'(1)(x−1) (still differentiable), g(x) = lim_m m(F(x+1/m) − F(x))
on [0,1] is a pointwise limit of continuous functions, i.e. of Baire class 1. By Baire's theorem a Baire-1 function on [0,1] is
continuous at the points of a dense G_δ set; at such a point x_0, g is bounded on a neighbourhood. (Some regularity input of this
kind is unavoidable: a discontinuous additive function a satisfies Δ²_t a ≡ 0 but is unbounded on every interval; it is not a
derivative.) So in all cases g is bounded, say by K, on an interval [a,b] ⊂ [0,1] with ℓ := b − a > 0.

*Step 1 (propagation of boundedness).* Let s := min(ℓ, h_0)/2. For y ∈ (b, min(b+s,1)] put t := y − b < h_0; then x := y − t = b
and x − t = 2b − y ≥ b − s ≥ a, so x, x−t ∈ [a,b] and |g(y)| ≤ 2|g(b)| + |g(2b−y)| + C_0 t ≤ 3K + C_0. Symmetrically on
[max(a−s,0), a). So g is bounded on an interval of length ≥ ℓ + s (or reaching an endpoint); since ℓ only grows and s ≥
min(ℓ_initial, h_0)/2 stays bounded below, finitely many steps give sup_{[0,1]}|g| =: G < ∞.

*Step 2 (continuity).* Put A(t) := sup_{0≤x≤1−t} |g(x+t) − g(x)| ≤ 2G. For t ≤ min(1/3, h_0/2) and x ∈ [0, 1−t]: if x ≤ 1−2t,
g(x+t) − g(x) = ½(g(x+2t) − g(x)) − ½Δ²_t g(x+t); if x > 1−2t then x ≥ t (as t ≤ 1/3) and the mirror identity with x−t
applies. Hence A(t) ≤ ½A(2t) + ½C_0 t (the second difference is taken with step t < h_0). Iterating from t_1 ∈ (τ/2, τ],
τ := min(1/3, h_0/2): A(2^{−k}t_1) ≤ 2^{−k}·2G + ½ k C_0 2^{−k} t_1, i.e. A(t) ≤ (4G/τ) t + ½ C_0 t log_2(τ/t) → 0. So g is
uniformly continuous (modulus O(t log 1/t)).

*Step 3 (global Zygmund constant).* For t ≥ h_0: |Δ²_t g| ≤ 4G ≤ (4G/h_0) t. Hence g is M-Zygmund on the whole range
0 ≤ x−t < x+t ≤ 1 with M := max(C_0, 4G/h_0), and ‖f‖_{C^α*} = sup_h ω*(g,h)/h ≤ M < ∞ (for h > 1/2, ω*(g,h) = ω*(g,1/2+)
since [t,1−t] = ∅ for t > 1/2).

*Conclusion for 2(a).* Boundedness really does follow from the literal hypothesis — for r = 0 from 0 < f < 1, for r ≥ 1 because
f^{(r)} is a derivative (Baire class 1 ⇒ a point of continuity ⇒ bounded near it ⇒ bounded everywhere by Step 1). Continuity
then follows from boundedness by Step 2. A Baire argument (or a measurability/Steinhaus argument) is genuinely needed for r ≥ 1;
boundedness of f alone does not control f^{(r)} a priori.

### 2(b) Proposition 2.4: the fair-coin form of Result 3

Model (HNP Definition 1: "Each input is a toss of a p coin and a toss of a fair coin"). Round i reveals ω_i = (X_i, U_i),
X_i ~ Ber(p), U_i ~ Ber(1/2), all independent. An algorithm = sets T^1_n, T^0_n ⊂ ({0,1}²)^n of histories after which it has
stopped with output 1 / 0; T^1_n ∩ T^0_n = ∅ and T^ε_n × {0,1}² ⊂ T^ε_{n+1}. A history (x,u) of length n has probability
p^{|x|}(1−p)^{n−|x|}2^{−n}. Write #_k(T) := #{(x,u) ∈ T : |x| = k}; note #_k(({0,1}²)^n) = C(n,k)2^n.

**(⇒, simulability ⇒ polynomials; the converse direction).** Suppose P_p(output 1) = f(p) for p ∈ S. Put
g_n(p) := P_p(N ≤ n, out 1) = Σ_k #_k(T^1_n) 2^{−n} p^k(1−p)^{n−k}, h_n(p) := 1 − P_p(N ≤ n, out 0)
= Σ_k (C(n,k) − #_k(T^0_n)2^{−n}) p^k(1−p)^{n−k}. Thus C(n,k)a(n,k) = #_k(T^1_n)2^{−n} and C(n,k)b(n,k) = C(n,k) −
#_k(T^0_n)2^{−n}:
- (ii′): both are integer multiples of 2^{−n} (C(n,k) is an integer).
- (i): a ≥ 0; b ≤ 1; a ≤ b ⟺ #_k(T^1_n) + #_k(T^0_n) ≤ C(n,k)2^n, true by disjointness.
- (iii) on S: g_n ≤ P(out 1) = f ≤ 1 − P(out 0) ≤ h_n (no a.s. termination needed for this).
- (v): h_n − g_n = 1 − P(N ≤ n) = P(N > n).
- (iv): for m < n, every length-n extension of a history in T^1_m lies in T^1_n, so g_n − g_m = Σ over T^1_n minus the
  extensions of T^1_m of p^{|x|}(1−p)^{n−|x|}2^{−n} has nonnegative coefficients in the basis p^k(1−p)^{n−k}; by uniqueness of
  that representation these are the degree-n Bernstein coefficients of g_n minus those of the elevated g_m. So g_m ⪯_n g_n;
  likewise h_m − h_n = P(m < N ≤ n, out 0) ⇒ h_n ⪯_n h_m.
  Only counting is involved; the integrality (ii′) is exactly the statement that each x-word carries 2^n equally likely u-words.

**(⇐, polynomials ⇒ algorithm).** Given g_n, h_n (n ≥ 1) with (i), (ii′), (iv), g_n ≤ f ≤ h_n and h_n − g_n → 0 on S, build
T^ε_n inductively with #_k(T^1_n) = 2^n C(n,k)a(n,k), #_k(T^0_n) = 2^n C(n,k)(1 − b(n,k)) (integers by (ii′)); T^ε_0 = ∅
(i.e. g_0 := 0, h_0 := 1, and g_0 ⪯_1 g_1, h_1 ⪯_1 h_0 hold by (i)). Step n−1 → n: the extensions of T^1_{n−1} with |x| = k
number 2(#_k(T^1_{n−1}) + #_{k−1}(T^1_{n−1})) = 2^n(C(n−1,k)a(n−1,k) + C(n−1,k−1)a(n−1,k−1)) = 2^n × (k-th unnormalised
degree-n coefficient of g_{n−1}) ≤ 2^n C(n,k)a(n,k) by (iv) with m = n−1; similarly for T^0 with h. The extensions of T^1_{n−1}
and of T^0_{n−1} are disjoint, and the numbers still to be added, 2^nC(n,k)a(n,k) − #ext¹_k and 2^nC(n,k)(1−b(n,k)) − #ext⁰_k,
sum to at most the size C(n,k)2^n − #ext¹_k − #ext⁰_k of the remaining pool ⟺ a(n,k) ≤ b(n,k), by (i). Choose them arbitrarily.
Then P_p(N ≤ n, out 1) = g_n(p), P_p(N ≤ n, out 0) = 1 − h_n(p), P_p(N > n) = h_n − g_n → 0 on S, so N < ∞ a.s. and P(out 1)
= lim g_n = f (as g_n ≤ f ≤ h_n, h_n − g_n → 0). Only consecutive consistency (m = n−1) is used; the hypothesis "for all m < n"
is equivalent to it by transitivity (degree elevation preserves nonnegativity of coefficients).

Remarks for the comparison: (1) part (⇒) needs no a.s. termination; (2) the model must exclude extra randomness beyond one fair
toss per round (with an auxiliary uniform variable the coefficients would be arbitrary reals), consistent with HNP's
Definition 1; (3) "simulated at the rate ψ_n" (HNP Definition 1, "P_p(N>n) = O(ψ_n(p))") must be read with a constant uniform in
p for the equivalence with HNP Theorem 13, whose "Precisely" clause asks for h_n − g_n = O(Δ_n^{r+1}) uniformly in [0,1].
