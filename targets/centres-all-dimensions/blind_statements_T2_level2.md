Curated by Paata Ivanisvili

# N121, statement T2 (boundary centroid and circumcentre relative to the mean width, d = 7): level 2

Released on Wednesday 30 December 2026, 10:35 PT, after the request of the blind reader. Statements and definitions only; no proofs. Use what you want; every statement that you use has to be proved in your report (or be replaced by your own).

**Notation.** o=0, R=1, n=d-1, b=c(bd K), M=w/(2 gamma_d) (w the mean width), S=|bd K|, E the mean over bd K, mu=d|K|/S, contact points p_j with weights lambda_j (sum lambda_j=1, sum lambda_j p_j=0), rho=(d/(d-2))|b|. The aim is M>rho; so suppose M<=rho. For p in K let e_p=E[((x-p).nu)nu]; |e_p|<=mu.
p* (written p-bar in the text) is a suitable convex combination of contact points; z=d b-e_{p*}, v=z/|z|, zeta=|z|/(d-2), tau_j=p_j.v, -t=min tau_j=p*.v (all contact points in the combination p* have p_i.v=-t), q=(z-p*)/n, c=q.v=((d-2)zeta+t)/n<=1.
theta=sum lambda_j tau_j^2, y=theta/t, p_j'=p_j-tau_j v, m_1=sum lambda_j tau_j p_j', m=|m_1|. T'=sum lambda_j p_j' (x) p_j' (trace 1-theta). (x)_+=max(x,0).

**L1.** (d b-e_p-p)/n in K for every p in K; one can choose p* so that -t=min tau_j=p*.v. So q in K.

**L2.** mu<=gamma_d M; rho<=zeta+mu/(d-2); with theta_0=gamma_d/(d-2): 1-theta_0<=zeta<=1+(1-t)/(d-2), rho<=zeta/(1-theta_0).

**L3.** |b|^2<=1-mu^2-(2/(d+1))[1-mu+((d-2)/d) zeta t].

**L4.** Let beta_0=(d-2)zeta/d, l^2=1+beta_0^2+2 beta_0 t, K_0=(1+1/d)l-(1+beta_0 t)/l, C_*=(1+K_0^2)^{1/2}+1/(4d). Then |b|^2<=1-((d-2)/d)mu^2-(2/(d+1))[1+((d-2)/d)zeta t-C_* mu]-l^2/d^2.

**L5 (second moments; compare your (c)).** For 0<=kappa<=1 let R_k^2=1-theta+kappa theta(y-t)-kappa^2 m^2, V_k=theta-kappa theta(y-t)-kappa^2 theta^2, and
J_k=(1/2)int_0^{pi/2} max(t cos f, kappa theta cos f+(R_k^2 sin^2 f-V_k cos^2 f)_+^{1/2}) df,
A=(1/2)int_0^{pi/2} max(c cos f, (sin^2 f-theta)_+^{1/2}) df,
D=(1/2)int_0^{pi/2} max(c cos f, ((m^2/theta) sin^2 f-theta cos^2 f)_+^{1/2}, (1/2)[(c+y)cos f+(m/t-(1-t^2)^{1/2}/n) sin f]) df.
Then m<=t(1-y^2)^{1/2} and M>=max_k J_k+max(A,D).
(Here M is split as M=(pi/2)^{1/2} E[(1/2)(h_K(G)+h_K(G*))+(1/2)(h_K(-G)+h_K(-G*)); G.v>0], G* the reflection of G in the axis v; "first half" and "second half" below are the two terms. J_k bounds the second half, A and D the first.)

**L6 (gain of first order in mu; thickness lemma).** For a subspace E, m=d-dim E, theta' uniformly distributed on the unit sphere of E^perp, w in E, r>=0: E h_K(w+r theta')>=b.w+r(m/d)mu.

**L7 (improved first and second half; d=7).** b.v>=b_v:=((d-2)^2 rho^2/d^2-mu^2/d^2)^{1/2}. E_k = mean length of a standard Gaussian vector in R^k, eps_1=((d-1)/d)mu E_{d-1}, eps_2=((d-2)/d)mu E_{d-2}, phi the normal density.
(a) First half >= A_T:=sup_{tau_0>=0} (pi/2)^{1/2}{int_0^{tau_0} phi(tau)a(tau)dtau+int_{tau_0}^inf phi(tau)max(c tau, b_v tau+eps_1)dtau}, a(tau)=E_g max{((1-theta)g^2-theta tau^2)_+^{1/2}, c tau}.
(b) Let sigma(1-theta) be the largest eigenvalue of T', 1/2<=s<=1.
If sigma>=s: first half >= C_1(s):=(1/2)int_0^{pi/2} Lambda(m(f), b_v cos f, eps_2)df, m(f)=max{c cos f,(s(1-theta)sin^2 f-theta cos^2 f)_+^{1/2}}, Lambda(m,a,k)=m+(2/pi)^{1/2}k-(m-a)_+ erf(k/(2^{1/2}(m-a))) for m>a, Lambda=a+(2/pi)^{1/2}k for m<=a.
If sigma<=s: first half >= H(c;s) and second half >= H_k(s): the same integrals as A and J_k, in polar coordinates of three variables, with the matrix of the eigenvalues (1-theta)(s,1-s) instead of the matrix of rank one (for H_k: eigenvalues L=min{R_k^2,(1+kappa t)s(1-theta)} and R_k^2-L).
So for 1/2<=s_1<...<s_N<=1: M>=min_i{max(A_T,C_1(s_i),H(c;s_{i+1}))+max(max_k J_k,max_k H_k(s_{i+1}))}, and M>=max_k J_k+max(A_T,D).

**L8 (case t<=0.99).** With U=min{zeta+mu/(d-2), zeta/(1-theta_0), (d/(d-2))(min of the right sides of L3 and L4)^{1/2}} one has rho<=U, and for d=7 one of the two lower bounds of L7 with rho=U in b_v is larger than U. This is a computation with interval or branch-and-bound methods in the five variables c, t, y, h=m/(t(1-y^2)^{1/2}), mu (about one million boxes, s_i between .82 and .965).

**L9 (case t>=0.99, thin cones).** Let p_0 be a contact point with p_0.v=-t, e=-p_0, eps=1-t, K_y the section {x.e=1-y}, r(y) the radius of the ball in R^{d-1} with the same surface area as K_y, r=max r(y).
(i) M-zeta>=0.1035 s/(1+s)-eps/5 with s=sin(f/2), f the angle between q and e; hence mu>=1.84 eps.
(ii) With G=(1/d)[s_0(1+f+...+f^{n-1})-2(1-f^n)], f^n=the part of the surface of K in {x.e<=1-s_0} divided by S: 1-b.e>=2/d+G-mu/d; this and |z|>=5M-mu give G<=.65 r.
(iii) M>=1-y/2+k b(y) with the mean half-width b(y) of K_y, k=(pi/8)^{1/2}E_6; so the sections near the tip are small, and for s_0=1.3 r one gets G>=.89 r. Contradiction.
