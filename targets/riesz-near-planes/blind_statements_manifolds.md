Curated by Paata Ivanisvili

# Statements without hints (constructor P1, second text): measures that are close to m-planes, every dimension d

Notation: K(z)=z|z|^{-s-1}, R^s_delta mu(x)=int_{|x-y|>delta}K(x-y)dmu(y), growth Lambda: mu(B(x,r))<=Lambda r^s for all balls. theta(x,r)=mu(B(x,r))/r^s. "Positive pair (s,m)": definition with (A1), (A2), (A3) in Section 1 of targets/riesz-null-forms-integer/constructor_A.md. May be used: all of targets/riesz-square-function/constructor_A.md and constructor_A.md, constructor_A4.md of riesz-null-forms-integer (audited), and that (s,m) is positive if s>1 and s<=15 or m-s<=15.

Definition. mu a finite measure on R^d, 1<=m<=d, 0<eps<1. A pair (x,r), x in supp mu, r>0, is eps-planar if there is an m-dimensional linear subspace T with mu({y in B(x,r): dist(y,x+T)>eps r})<=eps mu(B(x,r)). N_eps: the pairs that are not eps-planar.

S1. Let (s,m) be positive, s not an integer, d>=m. There are eps in (0,1) and C, depending only on s, m, d, such that for every finite measure mu on R^d with growth Lambda
int int_0^oo theta(x,r)^2(dr/r)dmu(x) <= C( liminf_{delta->0}int|R^s_delta mu|^2dmu + Lambda^2 mu(R^d) + int int_{N_eps}theta(x,r)^2(dr/r)dmu(x) ).

S2. Let s, m, d, eps be as in S1, mu a finite measure with growth, R^s_mu bounded on L^2(mu), H^s(supp mu)<oo. Then int_0^1 1{(x,r) in N_{eps/2}}theta(x,r)^2dr/r=oo for mu-almost every x. In particular mu(F)=0 for every C^1 submanifold F of R^d of dimension <=s+15.

S3. Let n>=2 be an integer, d>n, 0<H^n(E)<oo, R^n bounded on L^2(H^n|_E), and suppose that H^n-almost all of E is covered by countably many C^{1,alpha} submanifolds of R^d of dimension at most n+15. Then E is n-rectifiable.
