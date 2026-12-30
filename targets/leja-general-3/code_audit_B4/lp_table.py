# Curated by Paata Ivanisvili
# Largest e for which the static condition (N_e) holds at z with A = Gamma minus B(z,rho) (LP, see lp_static.py). 0.000 means: below 0.007.
from lp_static import *
E = lambda deg: np.exp(1j*np.radians(deg))
star = lambda degs: [(0j, E(g)) for g in degs]
def line(name, S, v, u, ds=(2.0**-2, 2.0**-4, 2.0**-6, 2.0**-8)):
    r = [emax(cells(S, v+d*u, d/4, 10), v+d*u, d/4) for d in ds]; q = [emax(cells(S, v, d, 10), v, d) for d in ds]
    print(f'{name:34s} z at distance d from the corner, rho=d/4:', ' '.join(f'{x:.3f}' for x in r), '| z = corner, rho=d:', ' '.join(f'{x:.3f}' for x in q), flush=True)
print('d = 1/4, 1/16, 1/64, 1/256')
L = [0j, 2+0j, 2+1j, 1+1j, 1+2j, 2j]
line('square (convex corner)', poly([0j, 1+0j, 1+1j, 1j]), 0j, 1.0)
line('triangle, corner of 11 degrees', poly([0j, 1+0j, .5+.1j]), 0j, 1.0)
line('two segments, angle 60 degrees', star([0, 60]), 0j, 1.0)
line('L-shape, re-entrant corner', poly(L), 1+1j, 1.0)
line('T, z on the bar', star([0, 180, 270]), 0j, 1.0)
line('T, z on the stem', star([0, 180, 270]), 0j, E(270))
line('cross', star([0, 90, 180, 270]), 0j, 1.0)
line('5-star', star([0, 72, 144, 216, 288]), 0j, 1.0)
print('circle with a gap of the fraction eta of its length, z = centre, rho = 1/2:')
for eta in (.4, .3, .2, .1, .05):
    P = np.exp(2j*np.pi*(eta/2+(1-eta)*np.linspace(0, 1, 241))); C = cells(poly(P, False), 0j, .5, 24); print(f'  eta={eta}: e_max={emax(C, 0j, .5, n=9):.4f}, 3 eta^2={3*eta**2:.4f}', flush=True)
