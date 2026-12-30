# Curated by Paata Ivanisvili
# N133, Part III: mechanical test of all parameter comparisons ("for n >= n_0").  Everything in logarithmic scale, l = log n huge,
# all structural constants C_i set to 50 (c_i to 1/50), K_1 = 1e4; the free quantities X, Gam, mu, u, k, j, s are sampled over their whole admissible range.
import math, random
random.seed(1); C = 50.; K1 = 1e4; bad = {}; cnt = 0
def ck(name, lhs, rhs):          # lhs <= rhs ?
    global cnt; cnt += 1
    if not lhs <= rhs: bad[name] = bad.get(name, 0)+1
def ru(a, b): return math.exp(random.uniform(math.log(a), math.log(b)))
for _ in range(200000):
    l = ru(1e8, 1e11); h = l**4; J = math.ceil(l)+1; Xs = K1**2*l**6; kapp = 1/(8*l)
    lognmax = l                                   # log n = l, all n-powers in log scale
    n_big = math.exp(min(l, 700))                 # only used as 'very large'
    X = ru(Xs, 1e30*Xs); k = random.choice([0, 1, 2, 3, 10]); j = random.randint(2, min(J, 10**6))
    G = random.uniform(1, X/(K1*l**2)) if k >= 1 else random.uniform(1, 3*X)
    mu = ru(1, 1e40); u = X*random.uniform(1, 5); dl = X/(4*J); i = J-j
    tau = l+min(i, J-2)*dl; taup = tau+dl
    ck('tau<=X/3', taup, X/3)
    ck('del>=16l', 16*l, dl)
    ck('5h/4 >= 4l', 4*l, 5*h/4); ck('h/2-log8 >= 4l', 4*l, h/2-math.log(8)); ck('Delta rr<=1 (T3)', l-h/4, 0); ck('Delta rr<=1 (step2)', l-h/2, 0)
    # step 2
    if k >= 2:
        D = math.ceil((8/h)*(3*h*G+X+6*mu*l+l**2))
        logS = math.log(2*C*l)+u+3*h*G; logerr = math.log(2*C)+logS-h*D/2
        ck('(8): n^{6(mu+D)} err <= e^{u-X}', 6*(mu+D)*l+logerr, u-X)
        ck('6Dl <= X/12+mu l', 6*D*l, X/12+mu*l)
        ck('D <= mu+X', D, mu+X)
        ck('3n e^{-h} <= e^{-h/2}', math.log(3)+l-h, -h/2)
    # step 3
    M1 = random.randint(1, 10**9); C8 = 40; m = math.ceil(C8*X); C5 = C; a = math.log(2)+l+u-taup
    s = random.choice([random.uniform(0, 3), random.uniform(3, h*3)])
    lhs = 2*l+u+3*X*max(1, s)
    rhs = a+m/2+(0 if s <= 3 else m*s)
    ck('(ii) of Lemma 6 in step 3', lhs, rhs)
    ck('step 3 end', max(math.log(C5)+1.5*l+math.log(2)-0.75*dl, l-dl)+math.log(2), -dl/2)
    ck('step 4: b', math.log(C*l)-dl/2+math.log(2), -dl/4)
    ck('w <= r_k kap/(10J)', -7*h/4, math.log(kapp/(10*J)))
    ck('kap in range', math.log(8), math.log(1/(kapp/16))); ck('R1-2kap', kapp/4, kapp/2-kapp/8+1e-300)
    # flat steps
    Gf = ru(1, X); Dk = Xs+K1*l**2*Gf; uk = 4*Dk*random.uniform(1, 9); m = math.ceil(8*h*Dk); a = math.log(2)+l+uk-2*Dk
    s = random.uniform(0, 2*h); ck('(ii) Lemma 11, near', 2*l+uk+Gf*max(1, s), a+m/2)
    s = random.uniform(0, 50*h); ck('(ii) Lemma 11, far', 2*l+uk+Gf*max(1, s), a+m/2+m*max(0, s-math.log(2)))
    ck('Lemma 11 end', max(math.log(C)+1.5*l+math.log(2)-1.75*Dk, l-2*Dk)+math.log(2), -1.5*Dk)
    ck('Lemma 11 (b)', math.log(4*C*l), Dk)
    ck('absorption 4*20 K1/l <= 1/8', 80*K1/l, 1/8); ck('l^{-17} <= c3/(8h)', 8*h*50, l**17)
print(cnt, 'comparisons, failures:', bad)
