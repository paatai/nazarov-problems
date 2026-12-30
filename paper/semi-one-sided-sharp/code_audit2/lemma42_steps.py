# Curated by Paata Ivanisvili
# Steps 1, 3 and 4 of Lemma 4.2 with small parameters: quotient of Poisson kernels, two constants bound, ODE bound.
import numpy as np
rng = np.random.default_rng(11)
# Step 1: sup of the quotient over |x-x0|<=9Y/2, y0/2<=y<=3Y/2 against max(3, 83 Y/y0)
for R in (4., 64., 1024.):
    Y, y0 = R, 1.; best = 0
    for y in np.geomspace(y0/2, 1.5*Y, 60):
        for x in np.linspace(0, 4.5*Y, 60):
            tau = np.concatenate([x+y*np.sinh(np.linspace(-12, 12, 4001)), np.linspace(-20*Y, 20*Y, 4001)])
            best = max(best, np.max((y/Y)*((tau)**2+Y**2)/((x-tau)**2+y**2)))
    print('Step 1: Y/y0=%6.0f  sup quotient=%.1f  bound=%.1f' % (R, best, max(3, 83*R)))
# Step 3: (y-y0)/(Y-y0)+2 omega on the axis against 2 y/Y
for R in (64., 1024.):
    Y, y0 = R, 1.; y = np.linspace(y0, Y, 100001); om = 2/np.pi*np.arctan((y-y0)/(4*Y))
    print('Step 3: Y/y0=%5.0f  max of (y-y0)/(Y-y0)+2 omega-2y/Y = %.4f (must be <= 0)' % (R, np.max((y-y0)/(Y-y0)+2*om-2*y/Y)))
# Step 4: phi_{i-1}' = kappa_i phi_{i-1} + phi_i solved downwards, extremal data |phi_i(Y)|=e^{A0+D}, |phi_l|=e^{A0+alpha y}, worst signs
for q in (3., 10., 50.):
    D = 6.; Y = 8*q*D; al = 1/(4*q); y0 = D/128; l = 6
    y = np.linspace(y0, Y, 200001); h = y[1]-y[0]; phi = np.exp(al*y); ok = True; worst = 0
    for i in range(l, 0, -1):
        k = 1/(2*q)*(1+1e-9) if rng.random() < .5 else rng.uniform(1/(2*q), 1)
        J = np.zeros_like(y); w = np.exp(-k*h); g = phi
        inc = h*(g[:-1]+w*g[1:])/2
        acc = 0.
        for m in range(len(y)-2, -1, -1): acc = inc[m]+w*acc; J[m] = acc
        phi = np.exp(D-k*(Y-y))+J
        bound = (8*q)**(l-i+1)*(np.exp(al*y)+np.exp(D-al*(Y-y))); worst = max(worst, np.max(phi/bound))
    print('Step 4: q=%4.0f  max |phi_i|/bound = %.3f (must be <= 1); e^{D-alpha(Y-y0)} = %.3f' % (q, worst, np.exp(D-al*(Y-y0))))
