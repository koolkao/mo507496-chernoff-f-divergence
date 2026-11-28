# Reviews and responses

All three reviews are by AI models, not human referees. Each model received the full texts and was told not to use
tools.

- `referee-fable.md`: Claude Fable, on the pre-release draft of the proof (before v0.1.0). Verdict **CORRECT**,
  with cosmetic fixes and one wrong literature pointer. All were applied in v0.1.0.
- `prepub-astra-6.2.md` and `prepub-gemini-4-neon.md`: Astra 6.2 (codex, read-only) and Gemini 4 Neon (agy, plan
  mode), on the v0.1.0 package. `prepub-prompt.md` is the exact prompt with the files they saw. Both verdicts are
  **CORRECT WITH FIXES**. Both reviewers confirm every proof step, every formula and the remarks.

## Responses (applied in v0.2.0)

| # | Point (raised by) | Response |
| --- | --- | --- |
| 1 | The certificate's Taylor step (b2) and the JS sign (c) used ordinary mpf, not intervals. The (b1)/(b2) split at −0.02 was not exact in binary. Dead code; badly formatted output (Astra, Gemini) | Fixed. `code/js_certificate_507496.py` now decides every inequality in exact rationals or outward-rounded `mpmath.iv`. (b1) covers [−1, −1/64] on boxes with exact rational endpoints. (b2) covers [−1/40, 0) with an interval bound on F″. The ranges overlap. (c) is an interval enclosure. A hand proof of (c) (Astra's) is in NOTE.md §6. Re-run: CERTIFIED. |
| 2 | The claim that the JS coefficients are the `lp2.py` optimum rounded to 4 decimals is false: the optimum rounds to (−0.1056, 0.2954, −0.3944, 0.2046) (Astra, Gemini) | Correct, and the text is fixed. The LP supplied the support only. The LP optimum is slightly positive between its grid points (max ≈ 6·10⁻⁶ on a fine grid), so the coefficients were chosen by hand near it to get a strict margin, and how they were derived was not recorded. NOTE.md §6 and README now say this. The certificate does not depend on it. |
| 3 | Make the setting precise: a g₀ ≤ g₁ ≤ b g₀ μ-a.e. (common support); the sample space varies with the configuration; the topology for "weakly compact" (Astra, Gemini) | Done in NOTE.md §1. We also note that the topology plays no role in the proofs. |
| 4 | Gül's §VII.B asks which *configurations* force all f; we answer which *f* hold in all configurations. The subtitle overstated this (Astra, Gemini) | Subtitle, §0, README and .zenodo.json now state the distinction and say that Gül's question remains open. |
| 5 | "every hinge" needs c ≥ 1 for f(1) = 0. For c = 0 the hinge is affine and is inherited (Astra, Gemini) | README, CITATION.cff and .zenodo.json now say c ≥ 1, as NOTE.md already did. |
| 6 | Say that the "referees" are AI models (Gemini, Astra) | Done in every status line. |
| 7 | Step 3: add f′₋ = f′₊ explicitly (Astra, Gemini) | Added. |
| 8 | Conventions: Hellinger normalisation; Cressie–Read λ = u − 1; log-convexity of M only for ρ ≠ 0 (Gemini, Astra) | Added in NOTE.md §§1–2. |
| 9 | Novelty: for the global order the maximal generator follows fairly directly from Müller Thm 3.7, and the genuinely new step is the first-order realisation (Gemini) | We agree and added this to §0. The novelty claim now names Step 1. |
| 10 | Check the Shaked–Shanthikumar theorem numbers (Gemini) | They are the numbers Müller (1997) gives for the 1994 edition. They are now attributed "as Müller notes". We have not checked that book. |
| 11 | CITATION.cff: missing pages and arXiv identifier; README said "compact" (Gemini) | Fixed. |
| 12 | `chkJS.py` prints a grid maximum that includes s = 0, and its first F″ line ignores the exponentials (Astra, Gemini) | It is an informal earlier check, left unchanged. README now says this and that it is not part of the certificate. |
| 13 | Classical precedent (Torgersen 1991, Le Cam 1986, Strasser 1985, Liese–Miescke 2008, Müller–Stoyan 2002) | Neither reviewer knows a source that states the characterisation (Gemini: about 75–80% confident for comparison-of-experiments books, 85–90% for stochastic orders). We still have not read these books, and the novelty claim stays provisional (NOTE.md §7). |
