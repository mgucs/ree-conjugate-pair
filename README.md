# A conjugate pair for regularized relative entropy of entanglement

**Unverified research draft · 18 December 2026 · Timofey (mgucs)**

[Read the paper (PDF)](REE-conjugate-pair.pdf) · [Read the argument in Markdown](proof.md) · [Run the single-copy checks](checks.py)

Does the regularized relative entropy of entanglement with respect to separable states add on two different inputs? This note proposes a counterexample involving a rank-three state of two qutrits and its entrywise complex conjugate.

$$
E_{R,\mathrm{SEP}}^\infty(\rho\otimes\bar\rho)
=\log 3 < 2E_{R,\mathrm{SEP}}^\infty(\rho).
$$

The pair is evaluated across $BB' : CC'$, grouping the copies held by each laboratory. All logarithms are natural. The exact state and the main estimate appear on page 1.

## Where to start a review

The critical question is whether a single positive exponent in equation (1) works for **every** block length, allowing each laboratory to entangle all its copies. Strict inequalities at individual lengths alone would leave the limiting rate unresolved.

| Sections | What to check |
| --- | --- |
| 1 | Upper bound on the cost of the conjugate pair |
| 2–4 | Passage from a regularized bound to a two-copy test and the tree estimate |
| 5–6 | Weyl convolution, order of limits and concentration on a short list |
| 7–11 | From lists to affine spaces and the proposed strict exponential loss |

Corrections are welcome in [Issues](https://github.com/mgucs/ree-conjugate-pair/issues). Please identify the section or equation and the step in question.

## Reproduce the numerical checks

With Python 3 and NumPy installed, run the script with assertions enabled.

```sh
python3 checks.py
```

Expected squared Weyl expectations, rounded to 12 decimal places

```text
(0, 1) 0.249999250001
(1, 0) 0.249999816987
(1, 1) 0.250000250000
(1, 2) 0.250000683012
```

The script checks the projector, marginals, basis transformation and four Weyl lines for one copy. It cannot certify the asymptotic claim. AI tools assisted extensively with the argument and exposition. Independent verification is pending. No Lean formalization is included.

## Background

- [Agentic Information Theory problem statement](https://www.gokhanmergen.com/agentic-information-theory/problems/regularized-relative-entropy-entanglement-additivity.html)
- [Cross-state additivity bounds and discussion of conjugate pairs](https://github.com/gokhanmergen/agentic-information-theory/tree/main/paper/regularized-ree-additivity-bounds)
