# gemini (426 s)

### 1. Soundness (`NOTE.md`)

The main theorem is **true** and the proof is **sound**, with two minor technical precision gaps in §1 (setting) and one compressed step in §5 (Step 3):

- **Setting (`NOTE.md` §1, lines 35–48):**
  1. *"likelihood ratio $L = g_1/g_0$ ... takes values in one fixed interval $[a,b] \subset (0,\infty)$"* leaves $0/0$ undefined on $\{g_0 = g_1 = 0\}$. State it as $a g_0 \le g_1 \le b g_0$ $\mu$-a.e. (equivalently $G_1 \sim G_0$ and $a \le dG_1/dG_0 \le b$ $G_0$-a.e.), which also implies all measures in $\mathcal{G}_0 \cup \mathcal{G}_1$ are mutually equivalent.
  2. *"weakly compact"* is stated without equipping the underlying sample space $\Omega$ with a topology (only a $\sigma$-finite measure $\mu$ is introduced). Specify a topological/Polish space $\Omega$ with its Borel $\sigma$-algebra (or weak compactness in $\mathcal{M}_1(\Omega)$ for topological $\Omega$).

- **Generators and Theorem equivalence (`NOTE.md` §1, lines 53–64; §2, lines 68–75):**
  Verified. For $u \in (0,1)$, $\varphi_u'(x) = (1 - x^{u-1})/(1-u) = \psi_u(x)$ and $\varphi_u''(x) = x^{u-2}$, matching $u = 0$ ($\varphi_0(x) = x - 1 - \log x$, $\psi_0(x) = 1 - x^{-1}$, $D_{\varphi_0}(G_0,G_1) = \mathrm{KL}(G_0\|G_1)$) and $u = 1$ ($\varphi_1(x) = x\log x - x + 1$, $\psi_1(x) = \log x$, $D_{\varphi_1}(G_0,G_1) = \mathrm{KL}(G_1\|G_0)$). Joint continuity of $\varphi_u, \psi_u$ on $[0,1]\times(0,\infty)$ follows from the integral formulas. Equivalence between the integral representation for $f$ and $f \in C^2(0,\infty)$ with $x^2 f''(x) = \int_{[0,1]} x^u \rho(du)$ (given $f(1)=0$) holds by dominated convergence and Fubini on compact subintervals of $(0,\infty)$.

- **"If" direction (`NOTE.md` §4, lines 105–116):**
  Verified. $\beta(L-1)$ is bounded (hence $G_0$-integrable with mean $0$); $\varphi_u \ge 0$ is jointly continuous in $(u,x)$ hence jointly measurable in $(u,\omega)$, so Tonelli/Fubini applies. For $u \in (0,1)$, $D_{\varphi_u} = (1 - D_u)/(u(1-u))$ is strictly decreasing in $D_u$. For $u \in \{0,1\}$, joint continuity on compact $[0,1] \times [a,b]$ gives uniform convergence $\varphi_v \to \varphi_u$ on $[a,b]$ as $v \to u$, so minimality passes to the limit. Integrating over $\rho \ge 0$ completes the proof.

- **Step 1 — Realisation (`NOTE.md` §5, lines 124–140):**
  Verified.
  - Solving $p_{k+1} + p_{k+2} = 1 - k\eta$ and $\frac{1}{2}p_{k+1} + 2p_{k+2} = 1 - \eta\sum_{i=1}^k x_i$ gives $p_{k+1} \to 2/3 > 0$, $p_{k+2} \to 1/3 > 0$ as $\eta \to 0^+$, so $P > 0$ is a probability vector with $\sum p_i x_i = 1$.
  - $Q^0_i = p_i x_i > 0$ and $Q^1 = Q^0 + \varepsilon c > 0$ (for small $\varepsilon > 0$) are probability vectors because $\sum p_i x_i = 1$ and $\sum c_i = 0$.
  - On the finite discrete space $\{1,\dots,k+2\}$, $\mathcal{G}_0 = \{P\}$ and $\mathcal{G}_1 = [Q^0, Q^1]$ are convex and weakly compact; all likelihood ratios $L_t(i) = x_i + t\varepsilon c_i/p_i$ lie in $[\min_i \min(x_i, Q^1_i/p_i), \max_i \max(x_i, Q^1_i/p_i)] \subset (0,\infty)$; and $\mathcal{G}_0 \cap \mathcal{G}_1 = \emptyset$ because $L_t(k+1) = 1/2 \neq 1$ for all $t \in [0,1]$.
  - For each $u \in (0,1)$, $t \mapsto D_u(P, Q_t) = \sum_i p_i (x_i + t\varepsilon c_i/p_i)^u$ is concave on $[0,1]$ and differentiable at $0$ with derivative $u\varepsilon \sum_{i=1}^k c_i x_i^{u-1} \le 0$, so $D_u(P, Q_t) \le D_u(P, Q^0)$ for all $t \in [0,1]$; since $\mathcal{G}_0 = \{P\}$, $(P, Q^0)$ is a Chernoff pair.
  - At $t = 0$, the auxiliary terms $i \in \{k+1, k+2\}$ are constant ($c_i = 0$, so $1/2, 2 \in S$ is not needed), and for $i \le k$, $x_i \in S$ gives right derivative $\varepsilon \sum_{i=1}^k c_i f'(x_i) \ge 0$.
  - The 3-point midpoint-concavity remark (lines 142–145) is also exact: $\sum c_i x_i^s = e^{as}(2 - 2\cosh(hs)) \le 0$ for all $s \in \mathbb{R}$.

- **Step 2 — Finite duality (`NOTE.md` §5, lines 147–163):**
  Verified. With $|F| \ge 2$, the quotient $\mathbb{R}^F/\mathbb{R}\mathbf{1}$ is finite-dimensional, $G = \{[\psi_u|_F] : u \in [0,1]\}$ is compact, hence $\operatorname{conv}(G)$ is compact; the quotient linear functional $v \mapsto v(\max F) - v(\min F)$ is bounded below on $G$ (and hence on $\operatorname{conv}(G)$) by $\min_u (\psi_u(\max F) - \psi_u(\min F)) > 0$, so $0 \notin \operatorname{conv}(G)$ and $\operatorname{cone}(G)$ is closed, making its preimage $K_F$ closed. For $\sum \nu = 0$ and $u \in (0,1)$, $\sum \nu \psi_u = -(1-u)^{-1}\sum \nu x^{u-1}$, and continuity in $u$ gives the endpoints $u \in \{0,1\}$, so $K_F^* = N_F$. By the bipolar theorem, $f'|_F \in (K_F^*)^* = K_F$. (Minor note: $\rho_F$ is already finitely supported by the definition of conic hull; Carathéodory bounds its support size by $|F|-1$.)

- **Step 3 — Compactness (`NOTE.md` §5, lines 165–179):**
  Verified. Since $x_1 < x_2$ are in $S$ and $\min_u(\psi_u(x_2) - \psi_u(x_1)) > 0$, both $\rho_{F_n}[0,1]$ and $|\gamma_{F_n}|$ are uniformly bounded, so a weakly convergent subsequence $\rho_{F_n} \to \rho$ and $\gamma_{F_n} \to \gamma$ exists on compact $[0,1]$. For every $x \in D$, $f'(x) = H(x) := \gamma + \int \psi_u(x)\rho(du)$, and $H$ is continuous on $(0,\infty)$ by uniform continuity of $(u,x) \mapsto \psi_u(x)$ on compact subsets. Right-continuity of $f'_+$ extends $f'_+ = H$ from dense $D$ to all of $(0,\infty)$. Because $f$ is convex, $f'_-(x) = \lim_{y\uparrow x} f'_+(y) = \lim_{y\uparrow x} H(y) = H(x) = f'_+(x)$ (worth adding this half-line explicitly), giving $f \in C^1(0,\infty)$ with $f' = H$, and Fubini on compact $[1,x]$ (or $[x,1]$) yields $f(x) = \gamma(x-1) + \int_{[0,1]} \varphi_u(x)\rho(du)$.

---

### 2. Statement Faithfulness

- **Match to MO 507496 / Gül `arXiv:2606.10977`:**
  The definitions of *admissible configuration*, *Chernoff pair*, and *inherited* faithfully capture the robust-testing setup of MO 507496 and Gül (convex, weakly compact, disjoint uncertainty classes with uniformly bounded likelihood ratios; Chernoff affinities $D_u$ for $u \in (0,1)$).
  **However**, there is a framing mismatch with Gül's §VII.B open problem:
  - `NOTE.md` subtitle (line 3) says *"answering the question left open after MathOverflow 507496"*, and `README.md` (line 10) says *"Gül left open the question of characterising when the implication holds"*.
  - Yet `NOTE.md` §0 (line 15) itself notes that Gül's §VII.B posed the characterisation *"in terms of the set of likelihood ratios"* — i.e., **which configurations $(\mathcal{G}_0,\mathcal{G}_1)$** force Chernoff pairs to minimise *all* $f$-divergences (generalising Gül's 2-point theorem). That configuration-level question remains open; `NOTE.md` answers the **dual** question (**which $f$-divergences** are inherited across all admissible configurations). The subtitle, §0, and `README.md` should state this distinction explicitly.

- **Hypotheses (vacuous/junk check):**
  None are vacuous or junk:
  - *Disjointness* rules out the degenerate case $\mathcal{G}_0 \cap \mathcal{G}_1 \neq \emptyset$ (where any common $P$ trivially achieves $D_u = 1$ and $D_f = 0$), and strengthens the "only if" half.
  - *Convexity and weak compactness* match standard robust-testing hypotheses and strengthen the "only if" half (which even works with $\mathcal{G}_0$ a singleton and $\mathcal{G}_1$ a segment on a finite space).
  - *Bounded likelihood ratios $L \in [a,b] \subset (0,\infty)$* ensures all $D_f$ are finite, gives uniform convergence at $u \in \{0,1\}$ in §4, and strengthens the "only if" half.
  - *$f(1) = 0$* is a harmless normalisation (shifting $f$ by a constant shifts $D_f$ by the same constant).

---

### 3. Consequences, Formulas, Remarks, and Rényi Claim

- **§2 Remarks (lines 77–84):** All three are correct.
  1. $\rho$ is unique because $M(z) = \int_{[0,1]} e^{uz}\rho(du)$ is entire, so $M(t)$ ($t \in \mathbb{R}$) determines the characteristic function $M(i\xi)$ of $\rho$; and $f''(x) = x^{-2}M(\log x)$ is real-analytic on $(0,\infty)$, hence so is $f$.
  2. $M(t) = \int_{[0,1]} e^{ut}\rho(du)$ is log-convex by Hölder, non-decreasing since $u \ge 0$, and $e^{-t}M(t) = \int_{[0,1]} e^{(u-1)t}\rho(du)$ is non-increasing since $u \le 1$.
  3. $\frac{d}{dt} f'(e^t) = e^t f''(e^t) = e^{-t}M(t)$ is non-increasing (equivalently each $t \mapsto \psi_u(e^t)$ has second derivative $(u-1)e^{(u-1)t} \le 0$ for $u \in [0,1]$), so $t \mapsto f'(e^t)$ is concave.

- **§3 Inherited list (lines 88–97):**
  - $\mathrm{KL}(G_1\|G_0)$ ($\rho = \delta_1$), $\mathrm{KL}(G_0\|G_1)$ ($\rho = \delta_0$), symmetrised KL ($\rho = \delta_0 + \delta_1$), and $\alpha$-divergences of order $\alpha \in [0,1]$ ($\rho = c\,\delta_\alpha$) are all correct.
  - **Minor convention notes:**
    - `NOTE.md` §1 (line 63) says $\varphi_{1/2}(x) = 2(\sqrt{x}-1)^2$ is *"twice the squared-Hellinger generator"* — this holds for $H^2 = \int (\sqrt{g_1}-\sqrt{g_0})^2 d\mu$; under the common $H^2 = \frac{1}{2}\int (\sqrt{g_1}-\sqrt{g_0})^2 d\mu$ normalisation it is four times. Worth stating the convention.
    - `NOTE.md` §1 (line 63) and §3 (line 92) equate $\alpha$-divergence order $\alpha = u \in [0,1]$ with *"Cressie–Read power divergence"*; in Cressie–Read (1984) the parameter is shifted ($\lambda = u - 1 \in [-1,0]$). Worth a brief parenthetical to prevent confusion.
  - **Rényi claim (lines 96–97):** Correct. For $\alpha \in (0,1)$, $R_\alpha(G_1\|G_0) = (\alpha - 1)^{-1}\log D_\alpha(G_0,G_1)$ has $(\alpha - 1)^{-1} < 0$, so it is strictly decreasing in $D_\alpha$ and hence minimised by every Chernoff pair. (By contrast, for $\alpha > 1$, $R_\alpha$ is strictly increasing in the power divergence of order $\alpha > 1$, so e.g. $R_2 = \log(1 + \chi^2)$ is not inherited.)

- **§3 Not-inherited table (lines 101–113):** Every formula and disproof is correct:
  - **Pearson $\chi^2$:** $f(x) = (x-1)^2 \implies x^2 f''(x) = 2x^2$, which outgrows $\int_{[0,1]} x^u \rho(du) \le \rho[0,1]\max(1,x)$ as $x \to \infty$.
  - **Neyman $\chi^2$:** $f(x) = (x-1)^2/x = x - 2 + x^{-1} \implies f''(x) = 2x^{-3} \implies x^2 f''(x) = 2/x$, unbounded as $x \to 0^+$.
  - **TV and hinges $(x-c)_+$ ($c \ge 1$):** $f(1) = 0$ holds because $c \ge 1$; neither is $C^1$ on $(0,\infty)$, contradicting $f \in C^2$.
  - **Jensen–Shannon:** $f(x) = \frac{1}{2}[x\log(2x/(1+x)) + \log(2/(1+x))] \implies f'(x) = \frac{1}{2}\log(2x/(1+x)) \implies f''(x) = \frac{1}{2x(1+x)} \implies x^2 f''(x) = \frac{x}{2(1+x)}$, bounded and non-constant on $(0,\infty)$. Also $t \mapsto f'(e^t)$ has second derivative $-\frac{e^t}{2(1+e^t)^2} < 0$, confirming §6's statement that it is concave.
  - **Triangular discrimination:** $f(x) = (x-1)^2/(x+1) = x - 3 + 4/(x+1) \implies f''(x) = 8/(x+1)^3 \implies x^2 f''(x) = 8x^2/(x+1)^3$, bounded (range $(0, 32/27]$) and non-constant.
  - **Boundedness argument (lines 111–112):** Correct — if $\int_{[0,1]} x^u \rho(du) \le C$ for all $x > 0$, then for every $\delta > 0$, $x^\delta \rho([\delta,1]) \le C \implies \rho([\delta,1]) = 0$, hence $\rho((0,1]) = 0$ and the integral is constant.

---

### 4. Certificates vs. Claims

- **Pearson $\chi^2$ arithmetic (`NOTE.md` §6, lines 186–188):**
  Exact. With $\nu = -\delta_{1/e} + 2\delta_1 - \delta_e$ and $f'(x) = 2(x-1)$: $\sum c_i = 0$, $\sum c_i x_i^s = 2 - 2\cosh s \le 0$ for all $s \in \mathbb{R}$, and $\sum c_i f'(x_i) = -2(e + e^{-1} - 2) \approx -2.1723 \approx -2.17 < 0$. Realised on $3 + 2 = 5$ points via Step 1.

- **Jensen–Shannon mathematics (`NOTE.md` §6, lines 190–205; `code/js_certificate_507496.py`):**
  The mathematical inequalities for $t = (-8, -5, 1, 8)$ and $c = (-0.1042, 0.2924, -0.3958, 0.2076)$ are **true**:
  - (a) $\sum c_i = (-0.1042 - 0.3958) + (0.2924 + 0.2076) = -0.5 + 0.5 = 0$ exactly.
  - Range: $s = u - 1 \in (-1, 0)$ as $u \in (0,1)$, which is covered by $s \in [-1, 0)$.
  - (b2) Taylor bound: $F(0) = 0$; $F'(0) = (-0.1042)(-8) + (0.2924)(-5) + (-0.3958)(1) + (0.2076)(8) = 0.6366 = 3183/5000 > 0$; on $[-0.02, 0]$, $|F''(s)| \le \sum |c_i| t_i^2 e^{0.02|t_i|} \approx 31.90024 \le 31.91$. For $s \in [-0.02, 0)$, since $s < 0$ and $s^2 = -s|s|$, Taylor's theorem gives $F(s) = s F'(0) + \frac{1}{2} s^2 F''(\xi) \le s(F'(0) - |s|\cdot 31.91/2) \le s(0.6366 - 0.3191) = 0.3175\,s < 0$. Correct.
  - (c) $\sum c_i f'_{\mathrm{JS}}(e^{t_i}) = -\frac{1}{2}\sum c_i \log(1 + e^{-t_i}) \approx -0.2532046365 < 0$. Matches `js_certificate_507496.out`, `chkJS.out`, and `NOTE.md` §6.
  - $F(-0.18) \approx -0.00204$, matching the informal note in `NOTE.md` §6 (though neither `.out` file prints this value — `chkJS.py` takes the max over `[-1, 0]` including `0`, so `chkJS.out` prints `0.0`).

- **Four concrete defects in the certificate code and claims:**
  1. **Parts (b2) and (c) do NOT use interval arithmetic (`code/js_certificate_507496.py`, lines 26–32):** `F2`, the Taylor margin check, and `J` are all evaluated in plain 40-digit floating-point `mpf`, not `mpmath.iv`, despite the docstring and `NOTE.md` §7 claiming certification by exact rationals and interval arithmetic. Switch `F2` and `J` to `iv` and assert `F2_iv.b` satisfies the margin and `J_iv.b < 0`.
  2. **Endpoint precision in (b1) (`code/js_certificate_507496.py`, lines 19–22):** `b0 = mpf('-0.02')` is not exact in binary, and at $k = M - 1$ the computed `hi = a0 + (b0 - a0) * 4000 / 4000` can fall 1 ulp below `b0` (leaving a theoretical $10^{-40}$ gap between the end of (b1) and the start of (b2)). Either use an exact dyadic split point (e.g. `b0 = mpf(-1)/32` or `-1/64`, well inside the root-free radius $0.0399$) and force `hi = b0` on the last box, or overlap the boxes slightly (e.g. split at `-0.02` in (b1) and run (b2) on `[-0.025, 0)`).
  3. **Code cleanliness / output glitch (`code/js_certificate_507496.py`, lines 16 and 24; `.out` line 2):** Line 16 contains dead debug code `iv.mpf(str(float(x))) if False else`. Line 24 passes `worst` (an `ivmpf` returned by `v.b`) to `mp.nstr(worst, 6)`, causing `js_certificate_507496.out` line 2 to print an unformatted 47-digit degenerate interval `[-0.0010356..., -0.0010356...]`.
  4. **False provenance claim about `lp2.py` (`NOTE.md` §6, lines 191–195; `README.md`, line 55):** Both files state that the certified coefficients `(-0.1042, 0.2924, -0.3958, 0.2076)` are the `code/lp2.py` optimum *"rounded ... to four decimals"*. In fact, `code/lp2.out` gives:
     - `-8.0: -0.105582...` (rounds to `-0.1056`, not `-0.1042`),
     - `-5.0:  0.295415...` (rounds to ` 0.2954`, not ` 0.2924`),
     - ` 1.0: -0.394418...` (rounds to `-0.3944`, not `-0.3958`),
     - ` 8.0:  0.204585...` (rounds to ` 0.2046`, not ` 0.2076`).
     The discrepancy is up to $0.0030$ (presumably from manually perturbing the tight LP optimum to open an interior margin $F < 0$ around $s \approx -0.18$). Fix the description in both files (or modify `lp2.py` to solve with a strict negative margin so its rounded output actually matches the certificate).

---

### 5. Credit, Novelty Wording, and Classical Literature

- **Credit to Gül, folklore "if", and Müller (1997) / Reuter–Riedrich (1981):**
  Generally fair, generous, and unusually candid (especially §7's list of unread books and provisional novelty status). Two refinements are needed:
  1. **Gül's §VII.B scope:** As noted in §2 above, clarify in `NOTE.md` (subtitle, §0) and `README.md` that Gül's §VII.B open question asks which *uncertainty/likelihood-ratio configurations* imply all $f$-divergences, whereas this note solves the dual question of which *$f$-divergences* are always inherited.
  2. **Relation to Müller (1997) Thm 3.7:** For the *global* (unconstrained-pair) order on positive random variables with mean 1 ($\mathbb{E}[X^u] \ge \mathbb{E}[Y^u]$ for all $u \in (0,1)$), the characterisation of the maximal generator $\mathcal{F}_{\max} = \{\beta(x-1) + \int_{[0,1]} \varphi_u(x)\rho(du)\}$ is essentially a direct specialisation of Müller (1997), Thm 3.7 / Cor. 3.8. What is genuinely non-trivial beyond Müller is **Step 1**: because $t \mapsto D_u(P, Q_t)$ is *concave*, global dominance $D_u(P, Q^0) \ge D_u(P, Q^1)$ does **not** make $(P, Q^0)$ a Chernoff pair on $\operatorname{conv}\{Q^0, Q^1\}$, so one must pass to the derivative-level cone $K_F$. Framing the novelty around this makes the claim sharper and more accurate.
  3. **Verify Shaked–Shanthikumar section reference (`NOTE.md` §0, line 26; Ref [7]):** Double-check whether the Laplace-transform order maximal-generator theorems are numbered `3.B.1, 3.B.2, 3.B.4` or `3.A.*` in the 1994 edition (in the 2007 Springer 2nd edition *Stochastic Orders*, the Laplace transform order is §5.A).

- **Prior literature check (does the "only if" characterisation already exist?):**
  - **Comparison of experiments — Torgersen (1991), *Comparison of Statistical Experiments* (Ch. 7 on dichotomies/Hellinger transforms); Le Cam (1986), *Asymptotic Methods in Statistical Decision Theory*; Strasser (1985), *Mathematical Theory of Statistics*; Liese–Miescke (2008), *Statistical Decision Theory* (Ch. 1–2):** These treat Hellinger transforms, uniqueness up to Blackwell equivalence, Blackwell dominance $\implies$ Hellinger-transform dominance, and hinge/Bayes-risk representations of $f$-divergences (also Österreicher–Vajda 1993, Liese–Vajda 2006). To my knowledge, none states the maximal cone of $f$-divergences ordered by Hellinger-transform dominance ($x^2 f''(x) = \int_{[0,1]} x^u \rho(du)$), let alone the first-order convex-configuration version. **Confidence: ~75–80%** (checking Torgersen 1991 Ch. 7 and Liese–Miescke 2008 Ch. 1–2 as planned in §7 remains prudent).
  - **Large-sample Blackwell dominance — Mu, Pomatto, Strack, Tamuz (2021), *Econometrica* 89(1), 475–506:** Characterises asymptotic ($n$-copy) Blackwell dominance via strict Rényi-divergence dominance across all $\alpha \in \mathbb{R}$, and notes failure for $n = 1$; does not characterise the inherited $f$-divergence cone. **Confidence: ~95%.**
  - **Stochastic orders — Müller (1997), Müller–Stoyan (2002) (*Comparison Methods for Stochastic Models and Risks*, Ch. 1–2), Shaked–Shanthikumar (1994/2007), Reuter–Riedrich (1981):** The abstract cone-duality principle is Müller (1997) Thm 3.7, and the one-sided Laplace-transform order ($s \in (0,\infty)$, yielding completely monotone derivatives) is Reuter–Riedrich (1981) / Müller (1997) Thm 5.5. I know of no explicit treatment of the fixed-mean bounded-exponent two-sided Laplace order $u \in (0,1)$ (or its robust-testing derivative realisation) in that literature. **Confidence: ~85–90%.**

---

### 6. Inaccuracies and Inconsistencies in `README.md`, `CITATION.cff`, and `.zenodo.json`

1. **`lp2.py` rounding claim** (`README.md` line 55; also `NOTE.md` §6 lines 191–195): Contradicted by `code/lp2.out` (see §4.4 above).
2. **Missing hinge condition $c \ge 1$** (`README.md` line 44; `.zenodo.json` line 11): Both write `every hinge (x − c)₊` without `(c ≥ 1)`. For $0 < c < 1$, $(x - c)_+$ violates $f(1) = 0$; either add `(c ≥ 1)` (as in `NOTE.md` §3) or write `(x − c)₊ − (1 − c)₊`.
3. **Opaque "independent referee (Fable)" / "Astra and Gemini" wording** (`NOTE.md` §7 line 209; `README.md` line 3; `CITATION.cff` line 9; `.zenodo.json` line 11): In a public Zenodo/GitHub record, describing an LLM/internal agent review as *"one independent referee (Fable) found it CORRECT; Astra and Gemini reviews pending"* without disclosing that these are AI/model reviews is misleading to external readers. Clarify that they are AI-agent reviews (or remove the internal codenames) and update the "pending" status before publishing.
4. **Gül's open-problem framing** (`README.md` line 10; `NOTE.md` line 3): Clarify *which divergences* vs. Gül's *which configurations* (see §2).
5. **Minor metadata/consistency polish:**
   - `README.md` line 23 writes `compact` whereas `NOTE.md` §1, `CITATION.cff`, and `.zenodo.json` write `weakly compact`.
   - `CITATION.cff` omits `start`/`end` pages on `Liese–Vajda (2006)` (`4394–4412`) and `van Erven–Harremoës (2014)` (`3797–3820`), and omits `identifiers` on `Gül (arXiv:2602.08174)` despite including them on `Gül (arXiv:2606.10977)`.
   - `NOTE.md` line 5 and `CITATION.cff` line 21 are dated `28 November 2026` (verify this matches the actual release date).
   - `code/lp507496.py` / `.out` are listed in `README.md` line 57 (verify they are present in the repo before release).

---

**Verdict:** **CORRECT WITH FIXES** — fix (1) the false "`lp2.py` rounded to 4 decimals" provenance in `NOTE.md` §6 and `README.md`; (2) `code/js_certificate_507496.py` so parts (b2) and (c) use `mpmath.iv`, the (b1)/(b2) split at `-0.02` is provably gap-free, dead code is removed, and `worst` prints cleanly; (3) measure-theoretic wording in `NOTE.md` §1 ($a g_0 \le g_1 \le b g_0$ $\mu$-a.e., topology for weak compactness) and the one-line $f'_- = f'_+$ justification in Step 3; (4) the scope distinction from Gül's §VII.B configuration-level open question in `NOTE.md` and `README.md`; (5) the missing $c \ge 1$ hinge condition in `README.md` and `.zenodo.json`; and (6) disclosure/cleanup of the "Fable/Astra/Gemini" referee status lines across all four metadata/prose files (plus verifying the Shaked–Shanthikumar §3.B vs §3.A citation and `CITATION.cff` page numbers).

