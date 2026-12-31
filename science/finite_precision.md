# Sharp finite-copy recognition law at fixed positive contamination

In the [pure-source model](model.md), this is a one-test decision about an unknown clean pure state; the training source emits IID copies of an arbitrary mixed state containing that pure state with known fraction $`a`$. No extra source access, controlled unknown preparation, inversion, purification, QRAM, or free classical description is used in the learner.

## Theorem

Let $`d\ge2`$, $`N\ge0`$, and fix $`0 \lt a \lt 1`$. Let $`R_N^Q(d,a)`$ denote the minimax expected error of an arbitrary joint binary POVM on $`N`$ training copies of $`\rho=a|\psi\rangle\langle\psi|+(1-a)\sigma`$ and one clean test from either $` |\psi\rangle\langle\psi|`$ or $`I_d/d`$, with equal priors. Then
```math
R_N^Q(d,a)=\Theta_a\!\left(\max\left\{(N+1)^{-1/3},d^{-1/2}\right\}\right).
```
Constants depend on the fixed $`a`$ only and are uniform in $`N,d`$. In particular, if $`d\ge C_a\varepsilon^{-2}`$ and $`\varepsilon`$ is sufficiently small at fixed $`a`$, the optimal training copy complexity for total risk at most $`\varepsilon`$ is $`\Theta_a(\varepsilon^{-3})`$. It is a total risk statement, not a bound on the approach to the exact finite-dimensional ambiguity floor to arbitrarily small additive tolerance.

The [clean flat-rank classification theorem at rank one](https://github.com/GoGoKo699/Quantum-Classification-Rank-Limits/blob/38d4ac0643ce1c70dde6bf916aafa92c48dba6f0/science/quantum_precision.md#7-checks-and-consequences) gives the clean $`a=1`$ case the coherent risk $`1/(2d)+(1-1/d)/(2(N+1))`$; the theorem deliberately excludes both endpoint $`a=1`$ and a uniform joint limit $`a\to1`$. It establishes that any fixed nonzero training contamination changes the precision exponent from inverse-linear to inverse-cubic copy complexity in the indicated large-dimension regimes.

## Upper bound: one known collective observable

Write $`P=|\psi\rangle\langle\psi|`$. The promise $`\rho\succeq aP`$ is equivalent to
```math
\sum_{j:\lambda_j \gt 0}\frac{p_j}{\lambda_j}\le\frac1a,
\qquad p_j=|\langle j|\psi\rangle|^2,\quad
\rho=\sum_j\lambda_j|j\rangle\langle j|.
```
Positive-test weight on zero eigenspaces is zero. Store all $`N\ge1`$ specimens until the test. With $`S_i`$ the known SWAP of training register $`i`$ with the test, measure the spectral projector of
```math
X_N=\frac1N\sum_{i=1}^N S_i
```
onto eigenvalues at least the prescribed threshold $`t=\max\{N^{-1/3},d^{-1/2}\}`$. Output the positive class on this outcome; no branch is discarded. The swaps commute with the joint eigenbasis phase rotations of all systems. Hence the effect induced on the test, when the training registers are in $`\rho^{\otimes N}`$, is diagonal in the chosen eigenbasis, and its response to $`P`$ is its weighted response to the test eigenvectors with probabilities $`p_j`$.

For an eigenvector test $`|j\rangle`$, the swap trace identity gives
```math
\mathbb E_j S_i=\lambda_j,\qquad
\mathbb E_j(S_iS_k)=\lambda_j^2\quad(i\ne k),\qquad S_i^2=I.
```
Indeed $`S_iS_k`$ is a three-cycle and its trace against the three product registers is $`\mathrm{Tr}(\rho^2|j\rangle\langle j|)`$. Both ordered products yield the same value. Therefore the outcome of the **one joint spectral measurement**, not independent individual swap tests, satisfies
```math
\mathbb E_j X_N=\lambda_j,\qquad
\mathrm{Var}_j(X_N)=\frac{1-\lambda_j^2}{N}\le\frac1N.
```
Positive-test probability on $`\lambda_j \lt 2t`$ is at most $`2t/a`$. On $`\lambda_j\ge2t`$ Chebyshev bounds the miss probability by $`4/(N\lambda_j^2)`$; summing with $`p_j`$ and using $`1/\lambda_j\le1/(2t)`$ on this set bounds the missed mass by $`2/(aNt)`$. Thus
```math
p_{\rm miss}\le\frac{2t}{a}+\frac{2}{aNt}.
```
For the maximally mixed negative test, at most $`2/t`$ eigenvalues exceed or equal $`t/2`$, so that part contributes at most $`2/(dt)`$. Every remaining eigenvalue is at distance at least $`t/2`$ from the acceptance threshold, hence its false-positive probability is at most $`4/(Nt^2)`$. Consequently
```math
p_{\rm false}\le\frac{2}{dt}+\frac{4}{Nt^2}.
```
This proves $`R_N^Q\le\min\{1/2,(2/a+3)t\}`$ since $`Nt^3\ge1`$, $`dt^2\ge1`$, and $`0 \lt t\le1`$. $`N=0`$ gives risk $`1/2`$.

### Explicit implementation, separately charged

The observable is known, not $`\rho`$-dependent, and its spectral projector can be measured by any standard synthesis of that observable. One concrete implementation uses $`J=NX_N`$, an integer-spectrum sum of star transpositions (difference of the central transposition sums of the symmetric groups on $`N+1`$ and $`N`$ systems). The eigenvalues are Young-diagram added-box contents and lie in $`[-N,N]`$, by the same Schur–Weyl identity reconstructed in the pinned companion Q1.

Let $`M=2^{\lceil\log_2(2N+1)\rceil}`$ and run coherent phase estimation of $`e^{2\pi iJ/M}`$ on the stored training systems and the test, using the $`\log_2 M`$ control bits to recover signed integer $`J`$. Compare the result with $`\lceil Nt\rceil`$. This uses no additional training samples. To avoid treating the exponential of the known swap sum as free, simulate each controlled power with a first-order product formula of controlled partial swaps. For time $`s=2\pi 2^k/M`$ and $`m`$ equal slices, the sum of the pairwise commutator operator norms is at most $`N(N-1)`$ because each norm is at most two, so the standard bounded-Hermitian product-formula operator error is bounded by $`s^2N(N-1)/(2m)`$. The sum of the squared phase-estimation evolution times is bounded by an absolute constant. Choose $`m=O(N^2/\delta)`$ (and at least one slice) to ensure the final binary-decision probability changes by at most $`O(\delta)`$ via circuit telescoping. The cost is $`O(N^3\log(N+2)/\delta)`$ controlled partial-swap gates before finite synthesis; each known partial swap expands into controlled full register swaps and a variable phase rotation using a scratch eigenvalue bit, returned clean. With $`n=\lceil\log_2d\rceil`$, a full register SWAP uses $`O(n)`$ gates (known controlled-SWAP decomposition), and arbitrary known phase rotations can be synthesized to a separately budgeted precision. This charges $`Nn`$ stored training qubits, the test's $`n`$ qubits, $`O(\log(N+2))`$ phase/control work and every source preparation. For $`\delta\lesssim t`$ the asymptotic risk is unchanged. No optimal gate count, lower gate bound, hardware advantage, or physical source noise tolerance is claimed.

## Lower bound: a weak unknown high-rank component and unbalanced Bayes risk

Fix $`s=(1-a)/2`$, $`v=1-s=(1+a)/2`$, and
```math
\kappa_a=\min\left\{\frac1{16},\frac{s}{2}\left(\frac1a-\frac1v\right)\right\} \gt 0.
```
In dimension $`d=D+1`$ with known direction $`|0\rangle`$, let $`Q`$ be an unknown Haar-uniform rank-$`r`$ projector on its $`D`$-dimensional complement. Choose $`b=\kappa_a/r`$, and
```math
\rho_Q=v|0\rangle\langle0|+sQ/r,\qquad
|\psi_\phi\rangle=\sqrt{1-b}|0\rangle+\sqrt b|\phi\rangle,
```
where $`|\phi\rangle`$ is a Haar-uniform unit vector in $`\mathrm{im}Q`$, including its relative phase. The precise compatibility condition on this pure state is
```math
\langle\psi_\phi|\rho_Q^{-1}|\psi_\phi\rangle
=(1-b)/v+br/s
\le1/v+\kappa_a/s\le1/a.
```
The inverse is on the support. Thus $`\rho_Q\succeq a|\psi_\phi\rangle\langle\psi_\phi|`$, and the implied contaminant is positive with trace one for every $`Q,\phi`$. Training copies do not depend on $`\phi`$. In a lower-bound prior, average over $`\phi`$ after fixing $`Q`$; the positive test becomes $`(1-b)|0\rangle\langle0|+bQ/r`$, the negative test remains $`I_d/d`$. Off-diagonal terms cancel exactly because the relative phase is uniform. A lower bound on averaged risk is a lower bound on minimax risk; this prior is not extra randomness supplied to the protocol.

Grant the learner $`N`$ clean samples $`Q/r`$ on the complementary space, a stronger experiment: it can synthesize $`\rho_Q^{\otimes N}`$ by independently replacing each clean copy with $`|0\rangle`$ with probability $`v`$. Thus lower-bounding the optimal risk even with this grant suffices for the original contaminated model. In the tail block of the test, whose weights are $`b`$ under the positive class and $`w=D/d\ge1/2`$ under the negative class, the normalized averaged hypotheses are
```math
H_+=A_{N+1},\quad H_0=A_N\otimes I_D/D,
\qquad A_k=\mathbb E_Q[(Q/r)^{\otimes k}].
```
The full block diagonal decision admits an optimal weighted Helstrom measurement separately in each test block. Discard the nonnegative error contribution of the $`|0\rangle`$ block, but do not postselect or renormalize the claimed risk: tail misses each retain their original probability weight $`b/2`$.

The rank-$`r`$ Haar moment calculation from [Quantum Classification Rank Limits, Q1](https://github.com/GoGoKo699/Quantum-Classification-Rank-Limits/blob/38d4ac0643ce1c70dde6bf916aafa92c48dba6f0/science/exact_classifier.md#3-hook-content-ratio-and-the-likelihood-operator) yields, on the support of $`H_0`$, mutually commuting hypotheses with likelihood
```math
L(J)=\frac{D}{r}\frac{r+J}{D+J},\quad J=\sum_{i=1}^N S_i,\quad J\succeq-rI\ \text{on this support}.
```
This is inherited for the clean-tail comparison, not a novel likelihood identity. Since $`r\le D/2`$, $`L(J)\le2(1+J/r)`$. Optimal weighted Bayes acceptance includes only events with $`L\ge w/b\ge r/(2\kappa_a)`$, so under $`H_+`$
```math
\begin{aligned}
\Pr_+(\mathrm{accept})&
\le\Pr_+\{r+J\ge r^2/(4\kappa_a)\}\\
&\le4\kappa_a(1/r+N/r^3).
\end{aligned}
```
Here $`\mathbb E_+J=N/r`$ follows from the direct permutation trace $`\mathrm{Tr}[(Q/r)^2]=1/r`$; Markov applies to $`r+J\ge0`$. Taking $`r=\lceil(N+1)^{1/3}\rceil`$ ensures $`N\le r^3`$; with $`\kappa_a\le1/16`$, the acceptance probability is at most $`1/2`$. Every learner has risk at least $`b/4=\kappa_a/(4r)`$, so at dimensions $`d\ge2r+1`$ this is $`\Omega_a((N+1)^{-1/3})`$.

**Dimension regime.** The [exact unlimited-training floor](precision_floor.md#fixed-clean-fraction-and-growing-dimension) is $`\Omega_a(d^{-1/2})`$ for all $`d\ge2`$ at fixed $`a \lt 1`$ (positive asymptotic coefficient and strictly positive total risk at every finite dimension). It bounds every finite-copy learner as well. When $`d \lt 2r+1`$, $`d\le2r`$ and $`r\le2(N+1)^{1/3}`$, so $`d^{-1/2}\ge\frac12(N+1)^{-1/6}\ge\frac12(N+1)^{-1/3}`$. Thus this same ambiguity floor covers all smaller dimensions and completes the uniform lower law. Alternatively, the tail construction with known $`Q`$ directly gives error at least $`\min\{b,r/d\}/2`$, and taking $`r`$ on the order of $`\sqrt{\kappa_a d}`$ proves the floor at sufficiently large $`d`$, while the oracle bound covers bounded dimensions. No exchange of the infinite-copy and high-dimension limits is needed.

## Interpretation and scope

The weak unknown tail has total clean-test weight of order $`1/r`$. Its support rank $`r`$ amplifies the likelihood threshold caused by the rare tail positive class. The prior's tail test requires a likelihood ratio of order $`r`$, and its mean clean-tail swap exposure is $`N/r`$; this is the origin of the cubic obstruction. Neither clean classification's inverse-linear precision law nor the exact contamination floor by itself establishes this finite-sample mechanism. The upper construction accepts large empirical swap content rather than the sign of the swap sum used for the noiseless flat-rank task.

The theorem is analytic and all-joint-measurement. Classical compilation is not assigned a matching exponent; its clean-pure lower bound still applies, and the quantum law also lower bounds it by inclusion. A precision law uniform in changing $`a`$, arbitrary clean rank, contaminated test, non-IID contamination, multiple reusable tests, hardware faults, or exact approach to the finite-dimensional floor is not claimed.

## Attribution and finite verification

The rank-$`r`$ Haar likelihood and the star-transposition content spectrum are inherited from [the clean flat-rank Q1 proof](https://github.com/GoGoKo699/Quantum-Classification-Rank-Limits/blob/38d4ac0643ce1c70dde6bf916aafa92c48dba6f0/science/exact_classifier.md). The finite decision here uses a positive threshold rather than the sign of the swap sum, and the converse uses an unequal-weight tail created by compatible pure targets. The [related-work account](../references/related_work.md#finite-copy-precision-at-fixed-contamination) describes the distinction from existing template learning and copy-based Helstrom constructions.

Run `python verification/check_finite_precision.py` to independently reconstruct explicit swaps on small tensor spaces, validate phase-averaged compatible sources and check weighted branch probabilities from integer representation dimensions. The checks supplement the analytic proof; they do not establish the theorem by numerical sampling.

## How clean must training become?

When the contaminant fraction h tends to zero, the excess scale in total recognition risk is min(h², h max(N^(−1/3), d^(−1/2))) on top of the clean order. The inverse-cubic regime therefore has a moving boundary. See the [derivation and assumptions](vanishing-contamination.md).
