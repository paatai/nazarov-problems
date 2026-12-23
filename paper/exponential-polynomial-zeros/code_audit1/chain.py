"""Test of the chain  log(Q+/Q- * B+/rho^N * Phi) <= bound of Lemma 2.5 <= bound of the step,  and of the bound for log S,
for Steps 1 and 2 of the proof. The maxima over the circles are taken over grids (so the left side is a lower estimate of the
true value). Frequencies: n points of the unit disc; zeros: N points of a disc of radius r; both centred at their means."""
import mpmath as mp, random, math
mp.mp.dps = 60
random.seed(7)
def simplex_mean(bs):
    """N! * int_simplex exp(sum t_j b_j) dt = N! * divided difference of exp at the b_j (contour integral)"""
    N = len(bs)-1; R = max(abs(x) for x in bs)+N+1; m = 400; s = mp.mpf(0)
    for j in range(m):
        ze = R*mp.expjpi(mp.mpf(2*j+1)/m)
        s += mp.exp(ze)*ze/mp.fprod(ze-x for x in bs)
    return mp.re(s/m)*mp.factorial(N)
def pts(k, R):
    kind = random.choice(['disc', 'circle', 'two points', 'segment'])
    if kind == 'disc': return [R*math.sqrt(random.random())*mp.expjpi(2*random.random()) for _ in range(k)]
    if kind == 'circle': return [R*mp.expjpi(mp.mpf(2*j)/k) for j in range(k)]
    if kind == 'two points': return [mp.mpf(R)*random.choice([1, -1]) for _ in range(k)]
    return [mp.mpf(R*(2*random.random()-1)) for _ in range(k)]
def run(n, N, r, M, rho):
    mu = pts(n, 1); z = pts(N, r)
    a = sum(mu)/n; b = sum(z)/N; mu = [x-a for x in mu]; z = [x-b for x in z]
    circ = [mp.expjpi(mp.mpf(2*j)/720) for j in range(720)]
    q = [abs(mp.fprod(M*u-x for x in mu)) for u in circ]
    B = max(abs(mp.fprod(rho*u-x for x in z)) for u in circ)
    Phi = mp.mpf(0)
    for j in range(12):
        ze = M*mp.expjpi(mp.mpf(j)/6)
        w = rho*mp.conj(ze)/abs(ze)                       # zeta*w = M*rho, the worst direction
        Phi = max(Phi, simplex_mean([mp.re(ze*w)]+[mp.re(ze*x) for x in z]))
    lhs = mp.log(max(q)/min(q)*B/rho**N*Phi)
    lem = 2/M**2*sum(abs(x)**2 for x in mu)+sum(abs(x)**2 for x in z)/rho**2+M*rho/(N+1)+(M*rho/(N+1))**2+M**2/mp.mpf(N+1)**2*sum(abs(x)**2 for x in z)
    S = lhs+mp.log(mp.fsum((n-k)*(M*rho)**(N-k)*mp.factorial(k)/mp.factorial(N) for k in range(n)))
    return lhs, lem, S
ok = True; count = 0
print('Step   n   N   r        log product <= Lemma 2.5 <= step bound |  log S <= bound')
for (n, q, r) in [(3,0,1/450.), (8,0,1/450.), (8,2,8/960.), (20,0,1/450.), (20,4,20/960.), (40,8,40/960.), (40,3,1/70.)]:
    for _ in range(3):
        beta = mp.mpf(1)/60; a, b, s = run(n, n+q, r, mp.sqrt(beta*n/r), mp.sqrt(beta*n*r))
        c = 721*r+q/4+0.017; d = 721*r-3.84*q-1.69; good = a <= b <= c and s <= d; ok &= good; count += 1
        print(' 1   %3d %3d  %.5f  %8.4f %8.4f %8.4f | %9.3f %8.3f  %s' % (n, n+q, r, a, b, c, s, d, 'ok' if good else 'FAIL'))
for (n, r) in [(1,.001), (3,.01)]:
    N = max(2*n, math.floor(64*math.e**4*r))+1
    for _ in range(2):
        a, b, s = run(n, N, r, mp.mpf(4), 8*mp.mpf(r))
        c = n/2+N/16+.75+r; d = -0.68*N+0.75; good = a <= b <= c and s <= d; ok &= good; count += 1
        print(' 2   %3d %3d  %.5f  %8.4f %8.4f %8.4f | %9.3f %8.3f  %s' % (n, N, r, a, b, c, s, d, 'ok' if good else 'FAIL'))
print(count, 'cases,', 'all inequalities hold' if ok else 'FAILURE')
