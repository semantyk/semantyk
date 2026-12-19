"""Referencia ingenua de E18 (la trampa): retícula hexagonal regular, la mejor sobre rotación, desplazamiento y
escala (búsqueda en rejilla + bisección), recortada al polígono; se toman n puntos de los que caen dentro."""
import numpy as np
from geom import dentro


def hex_pts(a, th, ox, oy, V):
    cx, cy = V.mean(0); R = np.sqrt(((V - [cx, cy]) ** 2).sum(1)).max() + 2 * a
    k = int(R / a) + 2; i, j = np.meshgrid(np.arange(-k, k + 1), np.arange(-k, k + 1))
    x = (i + 0.5 * j) * a; y = j * a * np.sqrt(3) / 2
    c, s = np.cos(th), np.sin(th)
    P = np.c_[(c * x - s * y).ravel() + cx + ox * a, (s * x + c * y).ravel() + cy + oy * a]
    return P[dentro(P, V)]


def mejor_reticula(V, n, nang=24, noff=6):
    area = 0.5 * abs(np.sum(V[:, 0] * np.roll(V[:, 1], -1) - np.roll(V[:, 0], -1) * V[:, 1]))
    a_hex = np.sqrt(2 * area / (np.sqrt(3) * n))
    best = (0, None)
    for th in np.linspace(0, np.pi / 3, nang, endpoint=False):
        for ox in np.linspace(0, 1, noff, endpoint=False):
            for oy in np.linspace(0, 1, noff, endpoint=False):
                lo, hi = 0.3 * a_hex, 1.2 * a_hex
                if len(hex_pts(lo, th, ox, oy, V)) < n: continue
                for _ in range(25):
                    mid = (lo + hi) / 2
                    if len(hex_pts(mid, th, ox, oy, V)) >= n: lo = mid
                    else: hi = mid
                if lo > best[0]: best = (lo, (th, ox, oy))
    a, (th, ox, oy) = best
    return hex_pts(a, th, ox, oy, V)[:n], a
