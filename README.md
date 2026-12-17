<p align="center">
  <img src="assets/tao-glyph-black.svg" alt="Tao — canonical glyph of the Riemann Conjecture" width="200">
</p>

<h1 align="center">TAO — the canonical symbol for the Riemann Conjecture</h1>

<p align="center"><b>Edward Rudy Westerneng</b> · <a href="https://westerneng.org">westerneng.org</a> · <a href="https://rwesterneng.github.io/tao-riemann/">live specification</a> · v1.1, December 2026</p>

---

**Tao** is the double‑barred $\pi$: the canonical glyph of the Riemann Conjecture, the assertion that every nontrivial zero $\rho$ of the zeta function satisfies $\operatorname{Re}\rho=\tfrac12$.

$$\textbf{Tao}:\qquad \zeta(\rho)=0,\ \ 0<\operatorname{Re}\rho<1\ \Longrightarrow\ \operatorname{Re}\rho=\tfrac12 .$$

The glyph is built from the structure it names:

| Element | Meaning |
|---|---|
| **$\pi$ root** | the prime‑counting function $\pi(x)$ of Riemann's 1859 memoir *Über die Anzahl der Primzahlen unter einer gegebenen Größe* |
| **Double crossbar** | the full spectral period $2\pi$ that normalises every Fourier, Mellin and Poisson step, and the two directions of the reflection $s\leftrightarrow 1-s$ |
| **Two pillars** | the boundaries $\operatorname{Re}(s)=0$ and $\operatorname{Re}(s)=1$ of the critical strip, framing the axis $\operatorname{Re}(s)=\tfrac12$ |
| **Gate (torii) form** | the threshold uniting arithmetic (primes), harmonic analysis (zeros) and spectral physics (Hermitian operators, GUE universality) |

## Status

On 20 November 2026 Levent Alpöge released a proof of the Riemann Hypothesis, and of the Generalised Riemann Hypothesis for Dirichlet $L$-functions, formalised in Lean and found with Claude ([announcement](https://alpo.ge/remark.pdf)). The [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certified the statement and the proof on 21 November 2026, and [Andrew Sutherland (MIT)](https://math.mit.edu/~drew/grh/) independently verified the exported proof. On 25 November 2026 Luke Sernau, with colleagues at Anthropic and Claude, released a shorter Lean proof of the same statements ([checked by M. Rubinstein](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)). The Riemann Conjecture is therefore a theorem. Tao is its canonical symbol and unified notation, recording the critical-line symmetry the theorem establishes; the notation clarifies the structure and does not replace the proof.

## The theory in $2\pi$ form

$$\zeta(2n)=(-1)^{n+1}\frac{B_{2n}}{2\,(2n)!}(2\pi)^{2n}$$

$$\zeta(s)=2\,(2\pi)^{s-1}\sin\!\left(\frac{\pi s}{2}\right)\Gamma(1-s)\,\zeta(1-s)$$

$$\xi(s)=\tfrac12 s(s-1)\pi^{-s/2}\Gamma\!\left(\tfrac s2\right)\zeta(s)=\xi(1-s)$$

$$N(T)=\frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78+S(T)+O\!\left(\tfrac1T\right)$$

$$\psi(x)=x-\sum_\rho\frac{x^\rho}{\rho}-\log 2\pi-\tfrac12\log\!\left(1-x^{-2}\right)$$

Full monograph: **[PAPER.md](PAPER.md)** · LaTeX source: [paper/tao_riemann_conjecture.tex](paper/tao_riemann_conjecture.tex) · PDF: [paper/tao_riemann_conjecture.pdf](paper/tao_riemann_conjecture.pdf)

## Verified numerics

```bash
pip install -r requirements.txt
python3 verify_zeta.py          # ~3 min; exit code 0 when every check passes
```

Highlights from the reference run (mpmath 1.4.1, 40 digits):

```text
  [PASS] n=1: zeta(2) = 1.644934066848226436472415  rel.err=0.0
  [PASS] n=6: zeta(12) = 1.000246086553308048298638  rel.err=0.0
  [PASS] rho_1  = 1/2 + i 14.13472514173469379  |zeta(rho)|=3.41e-41
  [PASS] rho_2  = 1/2 + i 21.022039638771554993  |zeta(rho)|=1.05e-40
  [PASS] rho_20 = 1/2 + i 77.144840068874805373  |zeta(rho)|=5.08e-40
  [PASS] T=1000  N(T)=649  main term=648.61624  N-main=0.3838 (< log T = 6.908)
  mean unfolded spacing          = 1.0000  (GUE/Poisson normalisation: 1)
  fraction of spacings < 0.25    = 0.0070  (GUE surmise: 0.0161, Poisson: 0.2212)
  Kolmogorov-Smirnov vs GUE      = 0.0432
  Kolmogorov-Smirnov vs Poisson  = 0.3224
RESULT: ALL CHECKS PASSED
```

51 checks: Euler's evaluation for $n=1,\dots,6$; the functional equation and $\xi(s)=\xi(1-s)$ at eight complex points to relative error below $10^{-39}$; the first 20 zeros on $\operatorname{Re}(s)=\tfrac12$ with $|\zeta(\rho)|<10^{-38}$; Riemann–von Mangoldt at $T=50,\dots,1000$; and GUE level repulsion across the first 1000 zeros. Full output: [PAPER.md §8](PAPER.md#8-numerical-verification).

## Using the glyph

* In prose: *under Tao*, *assuming Tao* (for statements from the conditional literature, now unconditional). For the Generalised Riemann Hypothesis for an $L$‑function $L$: Tao$(L)$.
* LaTeX: copy `assets/tao-glyph-black.pdf` next to your source and add

```latex
\usepackage{graphicx}
\newcommand{\Tao}{\ensuremath{\vcenter{\hbox{\includegraphics[height=1.75ex]{tao-glyph-black.pdf}}}}}
```

* Artwork: [assets/tao-glyph-black.svg](assets/tao-glyph-black.svg) · [assets/tao-glyph-green.svg](assets/tao-glyph-green.svg) · 2048 px PNGs alongside.

## Repository

| Path | Contents |
|---|---|
| `PAPER.md` | the monograph |
| `paper/` | LaTeX source and compiled PDF |
| `verify_zeta.py` | mpmath verification suite |
| `assets/` | glyph in SVG, PNG and PDF |
| `docs/` | the terminal specification page ([live](https://rwesterneng.github.io/tao-riemann/)) |

## License

Code (`verify_zeta.py`, `docs/`): MIT. Text, paper and the Tao glyph artwork: CC BY 4.0. See [LICENSE](LICENSE).
