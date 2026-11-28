#!/usr/bin/env python3
"""Certificate: the Jensen-Shannon divergence is NOT inherited by Chernoff pairs (NOTE.md, section 6).

Signed measure nu = sum_i c_i delta_{x_i}, x_i = e^{t_i}, t = (-8, -5, 1, 8), c = (-0.1042, 0.2924, -0.3958, 0.2076).
Every inequality below is decided either in exact rational arithmetic or by mpmath interval arithmetic (iv),
whose operations are outward-rounded; the split points are exact dyadic or rational numbers.
  (a) sum c_i = 0                                            (exact rationals);
  (b) F(s) = sum c_i x_i^s < 0 for all s in [-1, 0)  (s = u - 1, u in (0,1)):
      (b1) on [-1, -1/64]: interval arithmetic on 4000 boxes with exact dyadic endpoints;
      (b2) on [-1/40, 0): Taylor at 0. F(0) = 0 and F'(0) = sum c_i t_i > 0 (exact), and an interval upper bound
           B >= sup |F''| on [-1/40, 0] with F'(0) - B/80 > 0, so F(s) <= s (F'(0) - |s| B / 2) < 0.
      The two ranges overlap ([-1/40, -1/64]), so together they cover [-1, 0).
  (c) J = sum c_i f'(x_i) < 0 for f the JS generator, f'(x) = (1/2) log(2x/(1+x))   (interval arithmetic).
By Step 1 of NOTE.md, (a)-(c) give an admissible 6-point configuration whose Chernoff pair does not minimise JS.
"""
from fractions import Fraction as Fr
from mpmath import iv, mpf, nstr

iv.dps = 40
t = [-8, -5, 1, 8]
c = [Fr('-0.1042'), Fr('0.2924'), Fr('-0.3958'), Fr('0.2076')]

# (a)
assert sum(c) == 0
print("(a) sum c = 0 (exact)")

ci = [iv.mpf(x.numerator) / x.denominator for x in c]  # enclosures of the exact rationals


def F_iv(lo, hi):
    s = iv.mpf([lo, hi])
    return sum(cc * iv.exp(s * tt) for cc, tt in zip(ci, t))


# (b1) boxes [-1 + k h, -1 + (k+1) h], h = (63/64)/4000 = 63/256000; endpoints are exact rationals, enclosed by iv
A, B1, M = Fr(-1), Fr(-1, 64), 4000
h = (B1 - A) / M
worst = None
for k in range(M):
    lo, hi = A + k * h, A + (k + 1) * h
    lo_iv = iv.mpf(lo.numerator) / lo.denominator
    hi_iv = iv.mpf(hi.numerator) / hi.denominator
    v = F_iv(lo_iv.a, hi_iv.b)  # widen outward to the enclosures' ends
    assert v.b < 0, (lo, hi, v)
    worst = v.b if worst is None or v.b > worst else worst
print("(b1) F < 0 on [-1, -1/64]; largest box upper bound:", nstr(mpf(worst), 6))

# (b2) Taylor on [-1/40, 0]
Fp = sum(x * y for x, y in zip(c, t))  # F'(0), exact
assert Fp > 0
r = iv.mpf(1) / 40
Bnd = sum(abs(cc) * tt * tt * iv.exp(r * abs(tt)) for cc, tt in zip(ci, t))  # >= sup |F''| on [-1/40, 0]
margin = iv.mpf(Fp.numerator) / Fp.denominator - Bnd / 80  # F'(0) - (1/40) * B / 2
assert margin.a > 0
print("(b2) F'(0) =", Fp, "> 0; sup|F''| on [-1/40, 0] <=", nstr(mpf(Bnd.b), 8),
      "; F'(0) - B/80 >=", nstr(mpf(margin.a), 6), "> 0, so F < 0 on [-1/40, 0)")

# (c)
J = sum(cc * iv.log(2 * iv.exp(tt) / (1 + iv.exp(tt))) / 2 for cc, tt in zip(ci, t))
assert J.b < 0
print("(c) sum c f'_JS(x) in [", nstr(mpf(J.a), 10), ",", nstr(mpf(J.b), 10), "] < 0")
print("CERTIFIED")
