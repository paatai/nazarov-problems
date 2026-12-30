# Curated by Paata Ivanisvili
# Lemma 8.1: why h > -infinity on a dense set is needed.  Model: a half-plane with an infinite channel at its boundary,
# that is h = -infinity on an interval and h = const outside (the line u = c_0+1 is moved to infinity).  Up to a rotation
# and a scaling the conformal map of the upper half-plane is the integral of sqrt(z^2-1)/z; the end of the channel
# corresponds to z = 0.  Re G is the coordinate across the channel (the coordinate v of the lemma, up to the sign and the
# scaling).  It jumps at the point 0 by the width of the channel (pi here), so v is not continuous.
import numpy as np
def G(z, n=20000):
    t = (np.arange(n)+.5)/n; w = 2j+(z-2j)*t                 # straight path from 2i to z in the upper half-plane
    return (z-2j)*(np.sqrt(w-1)*np.sqrt(w+1)/w).mean()
for x in (-1.5, -1.0, -.5, -.1, -.01, .01, .1, .5, 1.0, 1.5):
    g = G(x+1e-7j); print('x = %6.2f   across the channel %8.4f   along it %8.4f' % (x, g.real, g.imag))
print('jump at 0: %.4f (width of the channel: %.4f)' % ((G(1e-3+1e-7j)-G(-1e-3+1e-7j)).real, np.pi))
