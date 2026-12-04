#!/usr/bin/env python3
"""Generates assets/logo.svg: a module lattice (ML-KEM's math) clipped to a shield, with a keyhole."""
import math, os
W = H = 512
cx, cy = 256, 262
def shield(t=1.0):
    # shield outline as a path, scaled by t around the center
    pts = [(-150, -170), (150, -170), (150, -10), (0, 190), (-150, -10)]
    p = lambda x, y: "%.1f %.1f" % (cx + x * t, cy + y * t)
    return ("M %s L %s L %s C %s %s %s C %s %s %s Z" % (
        p(*pts[0]), p(*pts[1]), p(*pts[2]), p(150, 90), p(60, 160), p(*pts[3]), p(-60, 160), p(-150, 90), p(*pts[4])))
dots, lines = [], []
step = 34
basis = [(step, 0), (step * 0.5, step * math.sqrt(3) / 2)]  # hexagonal lattice basis
nodes = {}
for i in range(-9, 10):
    for j in range(-9, 10):
        x = cx + i * basis[0][0] + j * basis[1][0]
        y = cy + j * basis[1][1]
        nodes[(i, j)] = (x, y)
for (i, j), (x, y) in nodes.items():
    for di, dj in ((1, 0), (0, 1), (-1, 1)):
        if (i + di, j + dj) in nodes:
            x2, y2 = nodes[(i + di, j + dj)]
            lines.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x, y, x2, y2))
    r = 3.2 + 2.2 * math.cos(i * 0.9 + j * 0.6) ** 2
    dots.append('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % (x, y, r))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="post-quantum-encryption logo">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset="1" stop-color="#141a33"/></linearGradient>
    <linearGradient id="ink" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5eead4"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>
    <clipPath id="s"><path d="{shield(1.0)}"/></clipPath>
  </defs>
  <rect width="{W}" height="{H}" rx="96" fill="url(#bg)"/>
  <g clip-path="url(#s)">
    <g stroke="url(#ink)" stroke-width="1.4" opacity="0.45">{"".join(lines)}</g>
    <g fill="url(#ink)">{"".join(dots)}</g>
  </g>
  <path d="{shield(1.0)}" fill="none" stroke="url(#ink)" stroke-width="10" stroke-linejoin="round"/>
  <g fill="#0b1020" stroke="url(#ink)" stroke-width="8">
    <circle cx="{cx}" cy="{cy - 22}" r="38"/>
    <path d="M {cx - 20} {cy + 4} L {cx + 20} {cy + 4} L {cx + 30} {cy + 92} L {cx - 30} {cy + 92} Z" stroke-linejoin="round"/>
  </g>
  <rect x="{cx - 21}" y="{cy - 4}" width="42" height="16" fill="#0b1020"/>
</svg>
'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.svg"), "w").write(svg)
