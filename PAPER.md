<p align="center"><img src="assets/tao-glyph-black.svg" alt="Tao glyph" width="180"></p>

# The Tao Glyph: Canonical Notation and Spectral Symmetry for the Riemann Conjecture

**Edward Rudy Westerneng** · [westerneng.org](https://westerneng.org) · December 2026 · Version 1.1

---

## Abstract

We introduce **Tao**, a double‑barred $\pi$, as the canonical symbol for the Riemann Conjecture (the Riemann Hypothesis): the assertion that every nontrivial zero of the zeta function $\zeta(s)$, continued meromorphically to $\mathbb C$, lies on the critical line $\operatorname{Re}(s)=\tfrac12$. The glyph is constructed from the structure it names. Its $\pi$ root is the prime‑counting function $\pi(x)$ of Riemann's 1859 memoir; its two crossbars are the full spectral period $2\pi$ that normalises every Fourier, Mellin and Poisson step in the theory, and the two directions of the reflection $s \leftrightarrow 1-s$; its two pillars are the boundaries $\operatorname{Re}(s)=0$ and $\operatorname{Re}(s)=1$ of the critical strip, framing the axis on which the zeros sit. We set out the notation, derive the $2\pi$‑normalised forms of Euler's evaluation, Riemann's functional equation, the completed function $\xi(s)$, the Riemann–von Mangoldt zero count and the explicit formula, and connect them to the Hilbert–Pólya programme, Montgomery–Odlyzko GUE statistics and the Selberg trace formula. Every identity is verified numerically by the accompanying script `verify_zeta.py`, whose output is reproduced in Section 8. Section 1.1 records the November 2026 proof of the hypothesis.

---

## 1. Declaration

The Riemann Conjecture, classically the Riemann Hypothesis, stood for 167 years as the central problem of analytic number theory. It has a name, an abbreviation (RH) and a vast literature of results proved conditionally upon it, yet it has never had a symbol. This monograph supplies one.

### 1.1 Status: from conjecture to theorem

On 20 November 2026 Levent Alpöge released a proof of the Riemann Hypothesis, and of the Generalised Riemann Hypothesis for Dirichlet $L$-functions, found with Anthropic's Claude and formalised in the Lean proof assistant [Alpöge 2026]. The Lean FRO and the Mathlib Initiative certified on 21 November 2026 that both the formal statement and the proof are correct [Lean FRO & Mathlib Initiative 2026]; Andrew Sutherland (MIT) independently checked the exported proof with Lean's kernel and several independently written kernels [Sutherland 2026]. On 25 November 2026 Luke Sernau, with colleagues at Anthropic and Claude, released a much shorter Lean proof of the same statements, which was likewise checked [Rubinstein 2026].

The Riemann Conjecture is therefore a theorem, and every classical result proved *under* the hypothesis now holds unconditionally. Tao names the theorem and the critical-line symmetry of the completed zeta function that it establishes. The glyph is notation: it records and unifies the structure of the result, and it neither replaces nor summarises the proof.


> **Definition (Tao).** The glyph **Tao** denotes the proposition
> $$\text{for every } \rho \text{ with } \zeta(\rho)=0,\ 0<\operatorname{Re}\rho<1:\qquad \operatorname{Re}\rho=\tfrac12 .$$
> Equivalently, all zeros of the completed function $\xi(s)$ lie on $\operatorname{Re}(s)=\tfrac12$, or all zeros of the even entire function $\Xi(t)=\xi(\tfrac12+it)$ are real.

Results proved conditionally on the hypothesis are written *under Tao*; since November 2026 they hold unconditionally. Two classical examples:

* von Koch (1901): under Tao, $\pi(x)=\operatorname{li}(x)+O(\sqrt{x}\,\log x)$, and conversely this error term implies Tao.
* Schoenfeld (1976): under Tao, $|\pi(x)-\operatorname{li}(x)| < \dfrac{1}{8\pi}\sqrt{x}\,\log x$ for all $x\ge 2657$.

The name *Tao* carries two readings at once: the Way (道), a single path along which all nontrivial zeros travel, and the phonetic echo of $\tau = 2\pi$, the full period that the glyph's double bar encodes.

---

## 2. Why the theory needs a canonical glyph

### 2.1 $\pi$ is a half‑period; the native invariant is $2\pi$

The constant $\pi$ measures half a turn. The analytic tools that drive the theory of $\zeta(s)$ is normalised by the full turn $2\pi$:

| Structure | $2\pi$‑normalised form |
|---|---|
| Fourier transform | $\hat f(\xi)=\int_{\mathbb R} f(x)\,e^{-2\pi i x\xi}\,dx$ |
| Poisson summation | $\sum_{n\in\mathbb Z} f(n)=\sum_{k\in\mathbb Z}\hat f(k)$, with both sides in the $2\pi$‑normalised convention |
| Jacobi theta modularity | $\vartheta(t)=\sum_{n\in\mathbb Z} e^{-\pi n^2 t},\quad \vartheta(1/t)=\sqrt{t}\,\vartheta(t)$ |
| Mellin inversion | $f(x)=\dfrac{1}{2\pi i}\displaystyle\int_{c-i\infty}^{c+i\infty} F(s)\,x^{-s}\,ds$ |
| Weyl law / phase space | $\dfrac{d^dx\,d^dk}{(2\pi)^d}$ per quantum state |

Riemann's own route to analytic continuation is exactly this chain: the Mellin transform of the theta series gives
$$\pi^{-s/2}\,\Gamma\!\left(\tfrac s2\right)\zeta(s)=\int_0^\infty \frac{\vartheta(t)-1}{2}\,t^{s/2}\,\frac{dt}{t},\qquad \operatorname{Re}(s)>1,$$
and the modular transformation $\vartheta(1/t)=\sqrt t\,\vartheta(t)$, itself a consequence of Poisson summation for the self‑dual Gaussian $e^{-\pi x^2}$, delivers the meromorphic extension to $\mathbb C$ and the reflection $s\leftrightarrow 1-s$ in one step.

### 2.2 $\pi(x)$ is the object Riemann set out to count

Riemann's memoir, *Über die Anzahl der Primzahlen unter einer gegebenen Größe* (Monatsberichte der Berliner Akademie, November 1859), is a paper about $\pi(x)$, the number of primes up to $x$. The zeros of $\zeta(s)$ enter as the oscillatory terms of the exact formula for prime counting. The letter $\pi$ therefore stands at the root of the problem twice: as the counting function and as the period.

### 2.3 An unrepresented structure

The Riemann Conjecture is a statement about a **symmetry and its fixed axis**: the reflection $s\mapsto 1-s$ of the completed zeta function, and the line $\operatorname{Re}(s)=\tfrac12$ that the reflection fixes. Mathematics names its central structures with glyphs ($\zeta$, $\Gamma$, $\hbar$, $\nabla$) because a symbol compresses a recurring invariant into a single mark that can be written, cited and reasoned with. Tao is that mark for the critical‑line symmetry. The functional equation $\xi(s)=\xi(1-s)$ is itself a theorem, proved by Riemann in 1859; what the November 2026 proof settles is that the zeros of $\xi$ lie on the axis that this symmetry fixes.

---

## 3. Symbolism and geometry of the glyph

<p align="center"><img src="assets/tao-glyph-black.svg" alt="Tao glyph" width="260"></p>

1. **The double horizontal bar: $2\pi$ and the bidirectional reflection.** Two bars are two half‑periods: the full spectral period $2\pi$ of Fourier normalisation. They are also the two directions of the functional equation $s\leftrightarrow 1-s$, the bridge between the discrete side (the Euler product over primes, convergent for $\operatorname{Re}(s)>1$) and the continuous side (the Dirichlet series continued through Mellin and theta analysis to all of $\mathbb C$).
2. **The two vertical pillars: the critical strip.** The pillars are the lines $\operatorname{Re}(s)=0$ and $\operatorname{Re}(s)=1$. Between them lies the strip $0<\operatorname{Re}(s)<1$ that contains every nontrivial zero, and the open space at the centre of the glyph is the axis $\operatorname{Re}(s)=\tfrac12$ about which the strip is symmetric.
3. **The $\pi$ root: lineage from Riemann 1859.** The glyph is a $\pi$, and it reads first as the prime‑counting function $\pi(x)$ that Riemann's explicit formula expresses through the zeros.
4. **The threshold: torii geometry.** Two crossbars over two posts is the form of a gate. Tao marks the gateway joining three subjects that the theorem unites: arithmetic (the primes), harmonic analysis (the zeros) and spectral physics (self‑adjoint operators and random‑matrix universality).

---

## 4. Mathematical formalism in $2\pi$ form

### 4.1 Euler product and continuation

For $\operatorname{Re}(s)>1$,
$$\zeta(s)=\sum_{n=1}^\infty n^{-s}=\prod_{p}\left(1-p^{-s}\right)^{-1}.$$
$\zeta$ extends to a meromorphic function on $\mathbb C$ with a single simple pole at $s=1$ (residue $1$). It has trivial zeros at $s=-2,-4,-6,\dots$; all other zeros, the nontrivial zeros $\rho=\beta+i\gamma$, lie in the critical strip $0<\beta<1$.

### 4.2 Euler's evaluation (1735–1740)

$$\zeta(2n)=(-1)^{n+1}\frac{B_{2n}}{2\,(2n)!}\,(2\pi)^{2n},\qquad n\ge 1,$$
with $B_{2n}$ the Bernoulli numbers. The evaluation is natively a statement in powers of the full period $(2\pi)^{2n}$: $\zeta(2)=\frac{(2\pi)^2}{24}$, $\zeta(4)=\frac{(2\pi)^4}{1440}$.

### 4.3 Riemann's functional equation

$$\zeta(s)=2\,(2\pi)^{s-1}\,\sin\!\left(\frac{\pi s}{2}\right)\Gamma(1-s)\,\zeta(1-s).$$
The factor $2^s\pi^{s-1}$ of the textbook form is $2\,(2\pi)^{s-1}$: the reflection is governed by the full period.

### 4.4 The completed zeta function

$$\xi(s)=\tfrac12\,s(s-1)\,\pi^{-s/2}\,\Gamma\!\left(\tfrac s2\right)\zeta(s),\qquad \xi(s)=\xi(1-s).$$
$\xi$ is entire of order one, real on the real axis and on the critical line, and its zeros are exactly the nontrivial zeros of $\zeta$. The Hadamard product
$$\xi(s)=\xi(0)\prod_{\rho}\left(1-\frac s\rho\right),\qquad \xi(0)=\tfrac12,$$
taken over the nontrivial zeros, displays the symmetry the glyph names: the zeros are closed under $\rho\mapsto 1-\rho$ and under conjugation $\rho\mapsto\bar\rho$, hence come in reflected pairs $\rho,\,1-\bar\rho$ symmetric about $\operatorname{Re}(s)=\tfrac12$, and Tao is the statement that every such pair is fixed by the reflection, $1-\bar\rho=\rho$.

### 4.5 Riemann–von Mangoldt zero counting

Let $N(T)$ count zeros with $0<\gamma\le T$. Then (Riemann 1859; proved by von Mangoldt 1905)
$$N(T)=\frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78+S(T)+O\!\left(\frac1T\right),\qquad S(T)=\frac1\pi\arg\zeta\!\left(\tfrac12+iT\right)=O(\log T).$$
The mean density of zeros at height $T$ is $\frac{1}{2\pi}\log\frac{T}{2\pi}$, and the mean spacing is $2\pi/\log(T/2\pi)$. Height is measured in units of the full period.

### 4.6 The explicit formula

For $x>1$ not a prime power,
$$\psi(x)=\sum_{n\le x}\Lambda(n)=x-\sum_{\rho}\frac{x^\rho}{\rho}-\log(2\pi)-\tfrac12\log\!\left(1-x^{-2}\right),$$
with the sum over nontrivial zeros taken symmetrically in $\gamma$. Each zero contributes an oscillation $x^{\beta}\cos(\gamma\log x-\arg\rho)$; under Tao every amplitude is exactly $x^{1/2}$, so the prime‑counting error is of square‑root order, the bound a random model of the primes predicts. The constant term is $\log 2\pi$.

### 4.7 Riemann–Siegel and the real line picture

The Riemann–Siegel function $Z(t)=e^{i\vartheta(t)}\zeta(\tfrac12+it)$, with $\vartheta(t)=\arg\Gamma(\tfrac14+\tfrac{it}{2})-\tfrac t2\log\pi$, is real for real $t$, and $\vartheta(t)=\frac t2\log\frac{t}{2\pi}-\frac t2-\frac\pi8+O(1/t)$. Zeros on the critical line are sign changes of a real function. This is how Hardy (1914) proved that infinitely many zeros lie on the line, how Gram, Turing, Odlyzko and Platt–Trudgian verified the hypothesis numerically, and how the critical line was certified before the November 2026 proof: all zeros with $0<\gamma\le 3\cdot10^{12}$ lie on $\operatorname{Re}(s)=\tfrac12$ (Platt–Trudgian 2021).

---

## 5. Spectral and astrophysical bridge

### 5.1 Hilbert–Pólya

The Hilbert–Pólya programme seeks a self‑adjoint operator $H$ whose spectrum is $\{\gamma_n\}$. Self‑adjointness forces real eigenvalues, and real $\gamma_n$ is exactly Tao. Berry and Keating (1999) identified the semiclassical Hamiltonian $H=xp$, whose regularised phase‑space count reproduces the smooth term $\frac{T}{2\pi}\log\frac{T}{2\pi e}$ of the zero counting function: the Weyl law with the $2\pi\hbar$ phase‑space cell. Connes (1999) gave a trace‑formula realisation over the adèle class space.

### 5.2 Montgomery–Odlyzko and GUE universality

Montgomery (1973) proved, for test functions with Fourier support in $(-1,1)$ and under Tao, that the pair correlation of the normalised zeros $\tilde\gamma=\frac{\gamma}{2\pi}\log\frac{\gamma}{2\pi}$ is
$$R_2(u)=1-\left(\frac{\sin\pi u}{\pi u}\right)^2,$$
the pair correlation of eigenvalues of large random Hermitian matrices from the Gaussian Unitary Ensemble. Odlyzko's computations (1987 onward) at heights near $10^{20}$ and beyond confirmed GUE nearest‑neighbour statistics to high accuracy, and Keating–Snaith (2000) extended the correspondence to moments of $\zeta(\tfrac12+it)$ via the characteristic polynomials of CUE matrices. The normalisation that makes the comparison possible is again $2\pi$.

### 5.3 Selberg trace formula and quantum chaos

On a compact hyperbolic surface, Selberg's trace formula (1956) equates a sum over Laplace eigenvalues with a sum over lengths of primitive closed geodesics, the "primes" of the geodesic flow. The Selberg zeta function satisfies the analogue of Tao: its nontrivial zeros lie on the critical line apart from finitely many exceptional ones tied to small eigenvalues. The Gutzwiller trace formula carries the same structure to chaotic quantum systems, and the Bohigas–Giannoni–Schmit conjecture (1984) places their spectra in the GUE/GOE universality classes. The zeros of $\zeta$ behave as the spectrum of a chaotic system without time‑reversal symmetry.

### 5.4 The astrophysical register

The $2\pi$ phase‑space cell that fixes the Riemann–von Mangoldt main term is the same measure that counts modes in every physical spectrum: Weyl's law $N(\lambda)\sim\frac{\omega_d\,\mathrm{Vol}(\Omega)}{(2\pi)^d}\lambda^{d/2}$, the density of states $d^3x\,d^3k/(2\pi)^3$, and the Fourier conventions of the matter power spectrum $P(k)$ and the CMB angular power spectrum. Researchers who move between number theory, random‑matrix physics and cosmology use a single normalisation throughout. Tao is a mark for that shared spectral structure.

---

## 6. Notation standard

| Use | Form |
|---|---|
| The proposition (Riemann Conjecture) | Tao glyph; in prose, "Tao" |
| Statements from the conditional literature | "under Tao", "assuming Tao" (unconditional since November 2026) |
| Generalised Riemann Hypothesis for an $L$‑function $L$ | Tao$(L)$ |
| LaTeX | `\Tao` macro (see `paper/tao_riemann_conjecture.tex`) |
| Vector artwork | `assets/tao-glyph-black.svg`, `assets/tao-glyph-green.svg` |

---

## 7. The November 2026 proof

| Date | Event |
|---|---|
| 20 Nov 2026 | L. Alpöge releases a Lean proof of the Riemann Hypothesis and of GRH for Dirichlet $L$-functions (announced at `alpo.ge/remark.pdf`); 175,187 files, about 17.4 million lines, depending only on Mathlib |
| 21 Nov 2026 | Lean FRO and Mathlib Initiative certify statement and proof; M. Rubinstein (Waterloo) completes an independent check of all 175,187 modules |
| 25 Nov 2026 | L. Sernau, with colleagues at Anthropic and Claude, releases a shorter Lean proof of the same five statements (`lsernau/grh-lean`) |
| 26–27 Nov 2026 | Rubinstein and Sutherland complete checks of the shortened proof |

The formalisation proves Mathlib's statement `RiemannHypothesis`, compared against the proved theorem by independent statement‑matching tools. A Lean proof certifies the formal statement; the mathematical community's reading of the new ideas, and their simplification, continues.

---

## 8. Numerical verification

The script `verify_zeta.py` (mpmath, 40 significant digits) checks every identity above. Run `pip install -r requirements.txt && python3 verify_zeta.py`. Output from the reference run:

```text
TAO VERIFICATION SUITE  --  mpmath 1.4.1  working precision 40 digits

[1] Euler: zeta(2n) = (-1)^(n+1) B_2n (2pi)^(2n) / (2 (2n)!)
  [PASS] n=1: zeta(2) = 1.644934066848226436472415  rel.err=0.0
  [PASS] n=2: zeta(4) = 1.082323233711138191516004  rel.err=0.0
  [PASS] n=3: zeta(6) = 1.017343061984449139714518  rel.err=0.0
  [PASS] n=4: zeta(8) = 1.004077356197944339378685  rel.err=4.57e-41
  [PASS] n=5: zeta(10) = 1.000994575127818085337146  rel.err=2.29e-41
  [PASS] n=6: zeta(12) = 1.000246086553308048298638  rel.err=0.0

[2] Functional equation: zeta(s) = 2 (2pi)^(s-1) sin(pi s/2) Gamma(1-s) zeta(1-s)
  [PASS] s=(0.3 + 2.0j)  rel.err=1.7e-41
  [PASS] s=(2.5 - 1.7j)  rel.err=2.29e-41
  [PASS] s=(-1.3 + 4.0j)  rel.err=1.64e-41
  [PASS] s=(0.7 + 14.0j)  rel.err=4.65e-41
  [PASS] s=(0.5 + 20.0j)  rel.err=1.1e-40
  [PASS] s=(3.75 + 0.0j)  rel.err=1.04e-40
  [PASS] s=(-4.5 + 9.25j)  rel.err=1.05e-40
  [PASS] s=(0.123 - 33.3j)  rel.err=2.53e-40

[3] Completed zeta: xi(s) = xi(1-s)
  [PASS] s=(0.3 + 2.0j)  |xi(s)|=0.453527 rel.err=2.54e-41
  [PASS] s=(2.5 - 1.7j)  |xi(s)|=0.510458 rel.err=5.62e-42
  [PASS] s=(-1.3 + 4.0j)  |xi(s)|=0.370608 rel.err=3.31e-41
  [PASS] s=(0.7 + 14.0j)  |xi(s)|=0.000360777 rel.err=1.74e-41
  [PASS] s=(0.5 + 20.0j)  |xi(s)|=3.66554e-5 rel.err=1.55e-41
  [PASS] s=(3.75 + 0.0j)  |xi(s)|=0.633247 rel.err=0.0
  [PASS] s=(-4.5 + 9.25j)  |xi(s)|=0.14447 rel.err=1.4e-41
  [PASS] s=(0.123 - 33.3j)  |xi(s)|=1.8103e-9 rel.err=0.0
  [PASS] xi(1/2+it) is real (t=17.5)  xi=-0.000414643644693677

[4] Nontrivial zeros rho_n = 1/2 + i gamma_n and zero counting
  [PASS] rho_1  = 1/2 + i 14.13472514173469379  |zeta(rho)|=3.41e-41
  [PASS] rho_2  = 1/2 + i 21.022039638771554993  |zeta(rho)|=1.05e-40
  [PASS] rho_3  = 1/2 + i 25.010857580145688763  |zeta(rho)|=2.23e-40
  [PASS] rho_4  = 1/2 + i 30.42487612585951321  |zeta(rho)|=8.21e-41
  [PASS] rho_5  = 1/2 + i 32.935061587739189691  |zeta(rho)|=5.02e-40
  [PASS] rho_6  = 1/2 + i 37.586178158825671257  |zeta(rho)|=6.24e-40
  [PASS] rho_7  = 1/2 + i 40.918719012147495187  |zeta(rho)|=3.19e-40
  [PASS] rho_8  = 1/2 + i 43.327073280914999519  |zeta(rho)|=2.42e-40
  [PASS] rho_9  = 1/2 + i 48.005150881167159728  |zeta(rho)|=4.69e-40
  [PASS] rho_10 = 1/2 + i 49.773832477672302182  |zeta(rho)|=3.91e-40
  [PASS] rho_11 = 1/2 + i 52.970321477714460644  |zeta(rho)|=5.33e-40
  [PASS] rho_12 = 1/2 + i 56.446247697063394804  |zeta(rho)|=7.82e-40
  [PASS] rho_13 = 1/2 + i 59.34704400260235308  |zeta(rho)|=5.21e-41
  [PASS] rho_14 = 1/2 + i 60.831778524609809844  |zeta(rho)|=1.15e-40
  [PASS] rho_15 = 1/2 + i 65.112544048081606661  |zeta(rho)|=5.09e-40
  [PASS] rho_16 = 1/2 + i 67.079810529494173714  |zeta(rho)|=3.66e-41
  [PASS] rho_17 = 1/2 + i 69.546401711173979253  |zeta(rho)|=2.15e-40
  [PASS] rho_18 = 1/2 + i 72.067157674481907583  |zeta(rho)|=1.01e-39
  [PASS] rho_19 = 1/2 + i 75.704690699083933168  |zeta(rho)|=2.64e-40
  [PASS] rho_20 = 1/2 + i 77.144840068874805373  |zeta(rho)|=5.08e-40
  Riemann--von Mangoldt: N(T) = T/2pi log(T/2pi e) + 7/8 + S(T) + O(1/T)
  [PASS] T=50    N(T)=10   main term=9.4227818  N-main=0.5772 (< log T = 3.912)
  [PASS] T=100   N(T)=29   main term=29.002344  N-main=-0.002344 (< log T = 4.605)
  [PASS] T=250   N(T)=108  main term=107.65141  N-main=0.3486 (< log T = 5.521)
  [PASS] T=500   N(T)=269  main term=269.58672  N-main=-0.5867 (< log T = 6.215)
  [PASS] T=1000  N(T)=649  main term=648.61624  N-main=0.3838 (< log T = 6.908)

[5] Nearest-neighbour spacings of the first 1000 zeros (unfolded) vs GUE
  mean unfolded spacing          = 1.0000  (GUE/Poisson normalisation: 1)
  fraction of spacings < 0.25    = 0.0070  (GUE surmise: 0.0161, Poisson: 0.2212)
  Kolmogorov-Smirnov vs GUE      = 0.0432
  Kolmogorov-Smirnov vs Poisson  = 0.3224
  [PASS] mean spacing within 2% of 1
  [PASS] level repulsion: small-gap fraction far below Poisson
  [PASS] GUE surmise fits better than Poisson (KS)
  bin          empirical   GUE-surmise   Poisson
  [0.00,0.25)     0.0070        0.0161    0.2212
  [0.25,0.50)     0.0661        0.0959    0.1723
  [0.50,0.75)     0.2042        0.1900    0.1342
  [0.75,1.00)     0.2743        0.2310    0.1045
  [1.00,1.25)     0.1962        0.2032    0.0814
  [1.25,1.50)     0.1502        0.1382    0.0634
  [1.50,1.75)     0.0601        0.0752    0.0494
  [1.75,2.00)     0.0340        0.0333    0.0384
  [2.00,2.50)     0.0080        0.0159    0.0533
  [2.50,3.00)     0.0000        0.0011    0.0323

RESULT: ALL CHECKS PASSED
```

At these heights the empirical small‑gap frequency sits slightly below the GUE Wigner surmise; this is the known finite‑height correction quantified by Bogomolny, Bohigas, Leboeuf and Monastra (2006), which shrinks as $\log(T/2\pi)$ grows.

---

## 9. References

1. B. Riemann, "Über die Anzahl der Primzahlen unter einer gegebenen Größe," *Monatsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin*, Nov. 1859, 671–680.
2. L. Euler, "De summis serierum reciprocarum," *Commentarii academiae scientiarum Petropolitanae* 7 (1740), 123–134.
3. H. von Mangoldt, "Zur Verteilung der Nullstellen der Riemannschen Funktion ξ(t)," *Mathematische Annalen* 60 (1905), 1–19.
4. H. von Koch, "Sur la distribution des nombres premiers," *Acta Mathematica* 24 (1901), 159–182.
5. G. H. Hardy, "Sur les zéros de la fonction ζ(s) de Riemann," *Comptes Rendus* 158 (1914), 1012–1014.
6. A. Selberg, "Harmonic analysis and discontinuous groups in weakly symmetric Riemannian spaces with applications to Dirichlet series," *J. Indian Math. Soc.* 20 (1956), 47–87.
7. H. L. Montgomery, "The pair correlation of zeros of the zeta function," *Proc. Sympos. Pure Math.* 24, AMS (1973), 181–193.
8. L. Schoenfeld, "Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II," *Mathematics of Computation* 30 (1976), 337–360.
9. O. Bohigas, M.-J. Giannoni, C. Schmit, "Characterization of chaotic quantum spectra and universality of level fluctuation laws," *Physical Review Letters* 52 (1984), 1–4.
10. A. M. Odlyzko, "On the distribution of spacings between zeros of the zeta function," *Mathematics of Computation* 48 (1987), 273–308.
11. M. V. Berry, J. P. Keating, "The Riemann zeros and eigenvalue asymptotics," *SIAM Review* 41 (1999), 236–266.
12. A. Connes, "Trace formula in noncommutative geometry and the zeros of the Riemann zeta function," *Selecta Mathematica* 5 (1999), 29–106.
13. J. P. Keating, N. C. Snaith, "Random matrix theory and ζ(1/2+it)," *Communications in Mathematical Physics* 214 (2000), 57–89.
14. D. J. Platt, T. S. Trudgian, "The Riemann hypothesis is true up to 3·10¹²," *Bulletin of the London Mathematical Society* 53 (2021), 792–797.
15. H. M. Edwards, *Riemann's Zeta Function*, Academic Press, 1974.
16. E. C. Titchmarsh, *The Theory of the Riemann Zeta‑Function*, 2nd ed., rev. D. R. Heath‑Brown, Oxford, 1986.
17. R. Palais, "π is wrong!," *The Mathematical Intelligencer* 23(3) (2001), 7–8.
18. E. Bogomolny, O. Bohigas, P. Leboeuf, A. G. Monastra, "On the spacing distribution of the Riemann zeros: corrections to the asymptotic result," *Journal of Physics A* 39 (2006), 10743–10754.
19. F. Johansson et al., *mpmath: a Python library for arbitrary‑precision floating‑point arithmetic*, https://mpmath.org.
20. L. Alpöge, announcement of a proof of the Riemann Hypothesis, 20 November 2026, https://alpo.ge/remark.pdf.
21. Lean FRO and Mathlib Initiative, "Lean verification of the Riemann Hypothesis," Lean community blog, 21 November 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/.
22. A. V. Sutherland, "Verification files for the Lean proof of the Riemann Hypothesis," MIT, updated 27 November 2026, https://math.mit.edu/~drew/grh/.
23. M. Rubinstein, "Alpöge/Claude proof of the Generalized Riemann Hypothesis," University of Waterloo, https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/.

---

© 2026 Edward Rudy Westerneng. Text and glyph licensed CC BY 4.0; code licensed MIT.
