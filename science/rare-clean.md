# When clean training becomes rare

In the [pure-source model](model.md) with N ≥ 1 and d ≥ 2, uniformly over 0 < a ≤ 1/2, the total minimax risk has order

    min(1, max((Na²)^(−1/3), (da)^(−1/2))).

The [fixed-fraction theorem](finite_precision.md) lets its constants depend on a. Here they are absolute. The clean fraction is known and the arbitrary contamination is confined to the independent training copies.

## Retune the observable

Denote the inner maximum by u. If u ≥ 1 guess randomly. Otherwise measure the same average of N training–test swaps at threshold t=au. The eigenvector variance calculation gives miss probability at most 2t/a + 2/(aNt), and false acceptance at most 2/(dt)+4/(Nt²). Since Na²u³ and dau² are at least one these are O(u). This is one joint spectral measurement and stores the training. Use the [controlled-swap implementation](finite_precision.md) with simulation error of order u for the same order of total risk.

## Match both penalties

In the [tail prior](finite_precision.md) take s=1/4, v=3/4, κ=1/(32a), b=κ/r. Use ranks r ≥ κ. The test vector puts mass b on a random direction in a hidden rank-r subspace Q of the complement of a fixed vector and the remainder on that fixed vector. The training mixture has weights s and v on Q/r and the fixed vector respectively. Compatibility follows from 1/v+κ/s ≤ 1/a.

If ad ≤ 1 use training I/d for arbitrary pure sources. The Haar average of the two tests is identical. Otherwise take r=ceil(√(d/a)/4). This is between κ and d−1, and the known-Q tail error is at least min(b,r/d)/2, giving Ω((ad)^(−1/2)). Indeed the phase-averaged positive tail is bQ/r and the negative density is I/d.

For the training penalty put m=max(1/a,(N/a)^(1/3)) and r=ceil m. If d ≥ 2r+1, grant N pure-subspace samples of Q/r. The same likelihood bound on weighted Bayes acceptance as in the fixed-fraction proof is 4κ(1/r+N/r³) ≤ 1/4 under the positive tail. Thus the risk is at least 3b/8, of order 1/(am). For d ≤ 2r the dimension penalty already bounds this scale since ad ≤ 4am and am ≥ 1. Granting extra knowledge or cleaner samples only helps the decoder. Both priors charge the original one test with equal class probabilities.

For example, halving a at fixed small target risk quadruples the sample scale and doubles the required dimension scale. The theorem gives orders and leaves the exact constant at the boundary open.

[Run the finite check](../verification/check_rare_clean.py) · [Project home](../README.md)
