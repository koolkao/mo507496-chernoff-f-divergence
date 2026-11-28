#!/usr/bin/env python3
"""Certificate: Jensen-Shannon divergence is NOT inherited by Chernoff pairs (MO 507496 characterisation).

Signed measure nu = sum_i c_i delta_{x_i}, x_i = e^{t_i}, t = (-8, -5, 1, 8), c = (-0.1042, 0.2924, -0.3958, 0.2076).
Checks (exact rationals / mpmath interval arithmetic):
  (a) sum c_i = 0;
  (b) F(s) = sum c_i x_i^s < 0 for all s in [-1, 0)  (s = u - 1, u in (0,1));
      [-1, -0.02]: interval arithmetic on 4000 boxes; [-0.02, 0): Taylor, F(0)=0, F'(0)>0, |F''| bound;
  (c) sum c_i f'(x_i) < 0 for f = JS generator, f'(x) = (1/2) log(2x/(1+x)).
By Step 1 of the note, (a)-(c) give an admissible 6-point configuration whose Chernoff pair does not minimise JS.
"""
from fractions import Fraction as Fr
from mpmath import mp, iv, mpf, exp, log
mp.dps = 40; iv.dps = 40
t = [-8, -5, 1, 8]
c = [Fr('-0.1042'), Fr('0.2924'), Fr('-0.3958'), Fr('0.2076')]
assert sum(c) == 0; print("(a) sum c = 0 (exact)")
ci = [iv.mpf(str(float(x))) if False else iv.mpf(x.numerator) / x.denominator for x in c]
def F_iv(a, b):
    s = iv.mpf([a, b]); return sum(cc * iv.exp(s * tt) for cc, tt in zip(ci, t))
a0, b0, M = mpf(-1), mpf('-0.02'), 4000
worst = None
for k in range(M):
    lo = a0 + (b0 - a0) * k / M; hi = a0 + (b0 - a0) * (k + 1) / M
    v = F_iv(lo, hi); assert v.b < 0, (lo, hi, v)
    worst = v.b if worst is None or v.b > worst else worst
print("(b1) F < 0 on [-1,-0.02]; max upper bound over boxes:", mp.nstr(worst, 6))
Fp = sum(x * y for x, y in zip(c, t))               # F'(0) exact rational
F2 = sum(abs(mpf(x.numerator) / x.denominator) * y * y * exp(mpf('0.02') * abs(y)) for x, y in zip(c, t))
assert Fp > 0 and mpf(Fp.numerator) / Fp.denominator - F2 / 2 * mpf('0.02') > 0
print("(b2) F'(0) =", Fp, "> 0, sup|F''| on [-0.02,0] <=", mp.nstr(F2, 6),
      "=> F(s) <= s(F'(0) - |s| sup|F''|/2) < 0 on [-0.02,0)")
fp = lambda x: log(2 * x / (1 + x)) / 2
J = sum((mpf(x.numerator) / x.denominator) * fp(exp(y)) for x, y in zip(c, t))
assert J < 0; print("(c) sum c f'_JS(x) =", mp.nstr(J, 10), "< 0")
print("CERTIFIED")
