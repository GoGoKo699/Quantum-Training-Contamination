# How clean must training become?

[Overview](../README.md) · [Starting result](finite_precision.md) · [Finite check](../verification/check_vanishing_contamination.py)

Use the [one-test model](model.md) with N ≥ 1, dimension d ≥ 2 and known clean fraction 1−h, where 0 ≤ h ≤ 1/4. Set u = max(N^(−1/3),d^(−1/2)). Uniformly, the minimax expected total error is of order

    1/N + 1/d + min(h²,h u).

This compares total risks up to constants. It does not subtract the exact clean optimum. In large dimension the contamination first matters near h = N^(−1/2), whereas the weak high-rank mechanism takes over only near h = N^(−1/3).

## The negative test rarely adds a large box outside row one

Use the [star-swap measurement](finite_precision.md) with content J and accept for J ≥ Nt. The training density has eigenvalues λ₁ ≥ λ₂ ≥ … with λ₁ ≥ 1−h. In its eigenbasis the clean test has probabilities pᵢ satisfying sum pᵢ/λᵢ ≤ 1/(1−h), omitting zero eigenvalues. Subtracting one leaves a sum of nonnegative terms pᵢ(1−λᵢ)/λᵢ bounded by h/(1−h). On the tail λᵢ ≤ h, so the sum of pᵢ/λᵢ there is at most h/(1−h)² ≤ 2h.

For the maximally mixed test, condition on the training Young shape λ of size N with first row length l. Under ordinary Plancherel growth the weight of adding a box of content c to form shape ν is f(ν)/[(N+1) f(λ)], where f counts standard tableaux. Its second moment of c is N. Indeed in the regular representation restrict the trace to the central shape projector of the first N slots. In J² all unequal transposition products move slot N+1 and have zero such trace. The diagonal terms give N. Branching gives exactly the displayed weights in that trace.

For a maximally mixed d-level test the weights are multiplied by 1+c/d. This follows by tracing the new shape projector over the last slot. The result on the old shape is scalar by unitary and permutation symmetry, and the ratio of unitary dimensions divided by d gives the formula by hook-content, including a zero for a forbidden extra row. This is the same branching convention as the [finite-copy likelihood](finite_precision.md).

The first-row Plancherel weight is at least 1/(l+1). In the hook formula only the first-row hooks increase by one, and their old lengths are at least l,l−1,…,1. Its content is l. The remaining second moment is at most N−l+1. Moreover E(N−l) ≤ Nh. The sector with j occurrences of the leading eigenvector is symmetric on those j positions and only admits shapes with first row at least j by restriction to those positions.

When l ≥ N/2 the first-row weight under the mixed test is at most (N/l²)(1+l/d). Smaller l has exponentially small probability by the binomial tail of the leading count. Bounding the other accepted weights by their remaining second moment gives false alarm at most a constant times

    1/N + 1/d + (Nh+1) [1/(Nt)² + 1/(dNt)].

## Threshold and matching examples

If u ≥ 1/4 or h ≤ u, take t = 1/2. The leading miss costs O(1/N) by the swap variance, and the tail mass is at most 2h². This suffices also when u ≥ 1/4 since then h ≤ u. Otherwise take t = u. The low tail with λᵢ ≤ 2u costs at most 4hu. For larger eigenvalues the miss costs at most 4/(Nλᵢ²) conditionally, hence O(h/(Nu)) on the tail. The leading miss is O(1/N). Substituting t in the false alarm bound proves the upper order.

Clean training is allowed, giving the baseline. For h > 0 use the [hidden-subspace prior](finite_precision.md) with s = h/2, v = 1−s and weak test weight b = c h²/r, c a small absolute constant. Compatibility follows from 1/(1−h)−1/v ≥ h/2. With r the ceiling of h√d, averaging the hidden tail direction gives error at least half of min(b,r/d) even when its subspace is disclosed. This gives the dimension term up to constants. This choice never exceeds d−1.

For the copy term take r the ceiling of h N^(1/3). It suffices to treat d ≥ N^(2/3), since otherwise the dimension result dominates. For bounded d the clean baseline suffices, and otherwise r ≤ (d−1)/2. Reveal which training copies land in the tail. Their number M is binomial with mean Nh/2. Conditioning on M leaves M clean flat-rank specimens. The [weighted likelihood bound](finite_precision.md) bounds the averaged positive tail acceptance of the optimal Bayes rule by

    4c h² (1/r + E M/r³) ≤ 1/2

for sufficiently small c. Tail misses cost at least b/4. Taking the larger obstruction proves the stated law. Revealing all N clean tail samples instead would lose the dependence on h.
