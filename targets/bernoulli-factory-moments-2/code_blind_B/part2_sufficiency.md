## 5. Sufficiency, 3 ⇒ 1 (level 2): state of the work

NOT RECONSTRUCTED YET. What is settled and what is missing:

(S1) *A rule from the widths* (hint H8). For the rule T̂ = λ' min{k ∈ 𝔻 : w_k(X_{λ'k}) < Θ} the proof is complete up to the properties of the function a(p) from the end points (S3): for large λ', P_y(T̂>n) ≥ c·min{v(y)^β, b_n(f;y)/a(y)} by a union bound (the source (n,y) is seen along the whole path with probability ≥ ½, because Σ_j2exp(−λ'c²s_j²/4) and Σ_{j≥1/v}2exp(−λ'jv/256) are small), and a(p)Σn^αP_p(T̂>n) ≤ C(1+Σn^αW_n(p)) because a source seen from X_{λ'j} but not from p at scale j is seen from p at the scale j·c'²/D², D = √j·d(X_{λ'j},p), and D has Gaussian tails.
(S2) *Regularization of T̂*: Section 3 of this report (the same construction as in 1 ⇒ 2).
(S3) *End points* (hint H7): toss once, wait for the other symbol with a killing time, reduce to a function g on (0,1). Partly done.
(S4) *Main gap*: given a regular rule T with b_n(g;p) ≤ CP_p(T>n), construct a factory for g with P(N>Cn) ≤ CP_p(T>n) (hint H6). Idea under work: approximants that are updated only when P_{X}(T>k) at the observed frequency X falls below the next level B^{−i}, so that each change of the approximant (≤ CB^{−i}) is paid by the drop of the barrier from C'B^{−i} to C'B^{−i−1}.
