# Reproduce the finite checks

The analytical scientific account supplies the proofs. This suite tests the
scalar formula against an independently formulated minimax problem and checks
the physical contamination witnesses. It does not establish external novelty,
an asymptotic theorem by simulation, or a finite-copy quantum advantage.

Use Python 3.12 or later with the pinned numerical dependencies:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The command writes [results.json](results.json), including the actual Python,
NumPy and SciPy versions, fixed random seed, errors and tested parameter values.
Successful execution prints `"status": "passed"` and exits with code zero.
Run `python3 verification/check_floor.py` separately to write the more focused
`floor_results.json` report.

## Checks along the circuit route

The [learner circuit](../science/learner_circuit.md) uses the existing finite-copy construction. The circuit checks can be run on their own:

```bash
python3 verification/check_circuit.py
```

| Circuit ingredient | Existing check | What it establishes on the tested instances |
|---|---|---|
| Controlled interaction with one stored specimen | Exact controlled-SWAP dilation compared with the intended evolution | The first-order identity and finite quadratic error on inputs entangled with an untouched reference |
| Positive phase-estimation evolution | Fresh-copy composition with the negative physical step sign | The intended control-relative phase and the stated finite hybrid-error bound |
| Phase-register readout | Direct Fourier probabilities with signed-phase unwrapping and clipping | Normalization and the single-round tail bound on the tested phase grid |
| Classical median and cutoff | Repeated-round acceptance probabilities | Rejection below the lower band edge and acceptance above the upper edge, including both endpoints |

These checks exercise the controlled dilation and spectral filter. The known-gate decomposition and arbitrary-input guarantees are explained in [the resource account](../science/resources.md#a-finite-circuit-over-known-gates) and [the finite-copy proof](../science/finite_copy.md). The suite does not simulate every elementary gate of the full allocated training circuit.

## What is checked

- **A separate fixed-spectrum optimization.** A linear program minimizes total
  variation over every target-amplitude distribution compatible with an
  arbitrary training spectrum. Its constraints use the rank-one compatibility
  condition, rather than the proposed root or least-favorable spectrum.
- **A classifier for the full compatibility continuum.** For arbitrary spectra,
  the code independently enumerates every vertex of the simplex intersected
  with the harmonic halfspace. A second linear program constructs a diagonal
  decision effect against all vertices. Linearity extends its guarantee to the
  full polytope; arbitrary phases do not affect this diagonal effect. Interior
  compatible pure targets are exercised as additional numerical checks.
- **An attaining contamination family.** The claimed least-favorable spectrum
  reaches the scalar risk in the first LP. Several actual phase-orbit targets
  have positive semidefinite residual `rho - a P`, the correct trace, and a
  normalized contaminating density matrix whenever `a < 1`.
- **A commuting comparator.** A separate eigenvector minimax LP verifies the
  flat-spectrum witnesses for the commuting-contaminant benchmark. The general
  contamination floor is at least this restricted benchmark.
- **Endpoints and limiting order.** The suite covers clean training, the fully
  unidentifiable threshold, the two-coordinate closed form when applicable,
  and the stated limit with contamination fixed before dimension grows. It
  does not reinterpret that ordered limit as a joint precision-dimension law.
- **Coherent controlled simulation.** An exact controlled-swap dilation acts on
  a test entangled with an untouched reference. Its first derivative and finite
  output states are compared with the intended controlled evolution. A sign
  reversal is deliberately checked to ensure the inputs detect relative
  control-branch phases. Fresh-copy composition is also checked using the
  negative step sign required for positive phase-estimation evolution.
- **The finite phase-estimation filter.** Direct Fourier probabilities test
  signed-phase unwrapping, clipping, single-round tails, and the repeated-median
  acceptance bounds at both sides of the cutoff band.
- **The shared learning route.** Source checks require exactly 30 ordered
  milestone headings, nonempty stated fields, the declared 12/18 phase split,
  and dependencies pointing only to earlier milestones. Required shared pages
  must exist; known personal coaching/learner-record filenames must be absent.
  These checks do not grade understanding targets or establish scientific
  correctness. Local link/fence checks and actual hosted mathematical review
  remain separate.

The checks use dimensions up to 11 for the matrix and continuum-LP comparisons;
the scalar limit evaluation reaches dimension one million. Positive-semidefinite
and LP comparisons use an absolute tolerance of `3e-8`. The seeded spectra are
finite examples, so passing them cannot certify the universal worst case.

The runner also checks local Markdown file and heading links, plus balanced
code fences. These checks do not inspect the hosting renderer. The exact-law
[figure and generator](figures/README.md) have a separate optional plotting
dependency and an explicit ordered-limit caption.
The controlled-channel tests use dimensions two and three and an entangled
two-dimensional reference. They check consequential phase conventions; the
analytical proof supplies the diamond-norm guarantee for arbitrary references.

## Checks for the sister results

The [rank and contamination comparison](../science/flat_rank_training.md) uses the existing clean verification above. The [joint finite-instance suite](https://github.com/GoGoKo699/Collective-Quantum-Programming/blob/main/verification/check_contamination.py) checks the shared-density construction, the balanced recognition risk, and its contrast with reference-stable reflection programming.

## Sharp finite-copy precision

Run `python verification/check_finite_precision.py`. The check constructs the sum of star swaps on explicit tensor spaces, verifies the exact conditional mean and variance using complex density matrices, tests dephasing of the test under the induced effect, and checks compatible pure-state witnesses with their common contaminated training density. The second block calculates the exact dimension-based branch probabilities and weighted Bayes risk using integer hook-content formulas. It checks the rare-tail likelihood and Markov bound for representative budgets, ranks and dimensions, including zero copies.

The script does not model gate or storage noise, verify global priority, or prove the asymptotic theorem. See [finite-copy precision](../science/finite_precision.md) for the analytical scope.

## vanishing-contamination

[Proof](../science/vanishing-contamination.md) · [Script](check_vanishing_contamination.py)

Three biased training qudits with spectrum (.8,.1,.07,.03), a fourth maximally mixed test, and star swaps defined by literal tensor-factor exchanges. Simultaneously resolve the training central swap sum and the star by diagonalizing a separating linear combination on 256 basis strings. Read conditional spectral masses by trace, without branching formulas. A 1e-10 allowance exceeds eigensolver and trace rounding against unit-spaced eigenvalues. An earlier trial using biased word insertion gave different probabilities. It was invalid because a last uniform letter after biased letters need not implement the quantum conditional trace. For example an initially constant smallest letter would force row addition by ordinary word insertion. Direct spectral traces replace that reference.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_vanishing_contamination.py
```

Expected output follows.

```text
(3,) 3 0.4375
(3,) -1 0.5625
(2, 1) 2 0.5625
(2, 1) 0 0.25
(2, 1) -2 0.1875
(1, 1, 1) 1 0.9375
(1, 1, 1) -3 0.0625
```

Checks finite branching. The theorem concerns order of total risk and does not identify a difference from the exact clean optimum.
