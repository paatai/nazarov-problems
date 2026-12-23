# Curated by Paata Ivanisvili
"""Profiles used in check_lines.py and check_lines_large.py: function, Lipschitz constant, radius of the support."""
import numpy as np


def cone(x, y): return np.clip(1.5 - np.hypot(x, y), 0, 1)                                   # L = 1, A = 1.5
def star(x, y): return np.clip(1.4 - np.hypot(x, y) * (1 + .5 * np.cos(3 * np.arctan2(y, x))), 0, 1)  # not concave; A = 2.8
def steps(x, y):                                                                              # terraces: level sets with long flat parts
    d = np.maximum(np.abs(x), np.abs(y))
    return np.clip(sum(np.clip((1.5 - .25 * i - d) * 8, 0, 1) for i in range(4)) / 4, 0, 1)
def flat(x, y):                                                                               # exponentially flat at the edge of the support
    r = np.hypot(x, y)
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        return np.where(r <= .5, 1.0, np.where(r >= 1.5, 0.0, np.exp(-np.where(r > .5, (r - .5), 0) ** 2 / np.where(r < 1.5, (1.5 - r), 1) * 2)))


FS = {"cone": (cone, 1.0, 1.5), "star": (star, 3.0, 2.8), "steps": (steps, 2.0, 2.13), "flat": (flat, 4.0, 1.5)}
