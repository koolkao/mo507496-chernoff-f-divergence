# Which f-divergences do Chernoff least-favourable pairs minimise? An exact characterisation (MathOverflow 507496)

**Status: preliminary: paper proof; reviewed by three AI models, not by human referees (Claude Fable: CORRECT;
Astra 6.2 and Gemini 4 Neon: CORRECT WITH FIXES, all applied in v0.2.0; see `reviews/`); JS counterexample
certified by exact rationals and interval arithmetic; no Lean.**

## Credits first

- **The question** is MathOverflow [507496](https://mathoverflow.net/questions/507496) (January 2026): if one pair
  of distributions maximises every Chernoff affinity over two convex uncertainty classes, must it minimise every
  f-divergence?
- **The answer NO is due to Gökhan Gül**, [arXiv:2606.10977](https://arxiv.org/abs/2606.10977) (June 2026),
  with a 3-point counterexample using a hinge divergence. His open problem asks which *configurations* make the
  implication hold for all f; that question remains open. We answer the dual question: which *f* are minimised
  by Chernoff pairs in *every* configuration.
- **The "if" half of our theorem is folklore:** for u ∈ (0,1) the α-divergence of order u is
  (1 − D_u)/(u(1 − u)) (Gül, [arXiv:2602.08174](https://arxiv.org/abs/2602.08174), Property 7; Liese–Vajda 2006;
  van Erven–Harremoës 2014), and KL in either direction is its limit at u → 0 or 1.
- **The method of the "only if" half follows A. Müller** (Adv. Appl. Probab. 29 (1997) 414–428,
  doi:[10.2307/1428010](https://doi.org/10.2307/1428010), Theorems 3.7 and 5.5), whose Theorem 5.5 is
  originally due to Reuter and Riedrich (1981). Our duality and compactness steps are a finite-dimensional,
  derivative-level version of his argument.

**New, as far as we have searched:** the "only if" half (in particular its first-order realisation step) and hence the exact characterisation below, the list of
named divergences that are *not* inherited, and the necessary condition that t ↦ f′(eᵗ) be concave. We have
**not yet read** Torgersen, *Comparison of Statistical Experiments* (1991), Liese–Miescke, *Statistical Decision
Theory* (2008), or Reuter–Riedrich (1981) itself; the novelty claim is provisional until we have.

## The result in plain terms

Take two disjoint, convex, weakly compact sets of probability distributions on a common space 𝒢₀ and 𝒢₁, with all likelihood ratios
g₁/g₀ between fixed positive bounds (a g₀ ≤ g₁ ≤ b g₀, so the supports agree). Call a pair (Ĝ₀, Ĝ₁) a **Chernoff pair** if it maximises the Chernoff
affinity D_u = ∫ g₁^u g₀^{1−u} for **every** u ∈ (0,1) at once. Call a convex f with f(1) = 0 **inherited** if,
in every such configuration, every Chernoff pair also minimises the f-divergence D_f = ∫ f(g₁/g₀) g₀.

**Theorem.** f is inherited if and only if

  f(x) = β(x − 1) + ∫_{[0,1]} φ_u(x) ρ(du)

for some real β and some finite positive measure ρ on [0,1], where φ_u is the α-divergence generator of order u
(φ₀ and φ₁ give the two Kullback–Leibler divergences). Equivalently: f is twice differentiable and
x² f″(x) = ∫_{[0,1]} x^u ρ(du).

In words: **the inherited divergences are exactly the positive mixtures of α-divergences with α ∈ [0,1],
including both KL directions, plus an irrelevant linear term.** Nothing else survives.

### Inherited

- KL(G₁‖G₀) and KL(G₀‖G₁)
- squared Hellinger distance
- every α-divergence (power divergence) of order α ∈ [0,1]
- every positive mixture of these (e.g. symmetrised KL)
- (not f-divergences, but also inherited: Rényi divergences of order in (0,1), which are monotone in a single D_u)

### Not inherited

- Pearson χ² and Neyman χ² (x² f″ grows too fast at ∞, respectively at 0); explicit 5-point counterexample for χ²
- total variation and every hinge (x − c)₊ with c ≥ 1 (f is not C¹), which recovers Gül's answer
- Jensen–Shannon (explicit 6-point counterexample, certified by interval arithmetic)
- triangular discrimination / Le Cam divergence (x² f″ is bounded but not constant)
- any f for which t ↦ f′(eᵗ) is not concave

## Files

- [`NOTE.md`](NOTE.md): the full statement and proof, the counterexamples, and the literature searched.
- `code/js_certificate_507496.py` → `code/js_certificate_507496.out`: the Jensen–Shannon certificate (exact
  rationals and mpmath interval arithmetic; prints `CERTIFIED`).
- `code/chkJS.py` → `code/chkJS.out`: an earlier, informal floating-point and interval re-check of the same
  measure (its grid maximum includes s = 0, where F = 0; its first |F″| line ignores the exponential factors and
  the second is the correct bound). Not part of the certificate.
- `code/lp2.py` → `code/lp2.out`: the linear program that found the support of the Jensen–Shannon test measure.
  The LP optimum only satisfies the constraints on its grid; the certified coefficients were chosen by hand near
  it (NOTE.md §6).
- `code/lp507496.py` → `code/lp507496.out`: exploratory LPs for Jensen–Shannon and triangular discrimination on
  grids (not a certificate; it also writes `lpJS_c.npy`, which is not tracked).
- `reviews/`: the three AI-model reviews, the exact review prompt, and our responses (`reviews/RESPONSES.md`).

## How to check

Python 3 with `mpmath` (certificate), and `numpy` and `scipy` (LPs). Each script takes under 2 seconds:

```
cd code
python3 js_certificate_507496.py   # ends with CERTIFIED
python3 chkJS.py
python3 lp2.py
python3 lp507496.py
```

Outputs were produced with Python 3.13, mpmath 1.3.0, numpy 2.4.6 and scipy 1.18.0.

## How to cite

See [`CITATION.cff`](CITATION.cff). Ming-Chih Kao (Stanford University), *Which f-divergences do Chernoff
least-favourable pairs minimise? An exact characterisation (MathOverflow 507496)*, version 0.2.0, 2026.

The text and code were written by Claude Code agents directed by the author, who is responsible for the work.

## License

Apache License 2.0; see [`LICENSE`](LICENSE).
