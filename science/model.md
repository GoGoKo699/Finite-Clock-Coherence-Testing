# Signal, clock, and readout contract

Fix a known number $0\lt p\lt 1$ and two signal levels of charges 0 and 1. The source samples the two hypotheses with equal prior probabilities. Under the coherent hypothesis it supplies $n$ copies of

```math
|\psi_{p,\phi}\rangle=\sqrt{1-p}\,|0\rangle+e^{i\phi}\sqrt p\,|1\rangle.
```

Under the dephased hypothesis it supplies $n$ copies of the diagonal state with populations $1-p,p$. The phase $\phi$ is common across the coherent batch. Physically, one can use the logical levels corresponding to two same-gap qubits both in their ground state or both in their excited state, with the pair gap used as the charge unit. Both hypotheses then have the same single-qubit populations, which are thermal for a suitable positive inverse temperature at $p\lt 1/2$.

The same source supplies one independent clock with known preparation, charge values in an integer interval of span at most $L$, and the same common orientation $\phi$. In the pure ladder representation, the amplitude at charge $j$ has modulus $\sqrt{w_j}$ and phase $j\phi$ in a suitable phase convention. The distribution $w$ is extended by zero off $0,\ldots,L$. Shifting every clock charge by a common offset preserves the sector statistics and span. With a fixed physical ground it changes the mean energy. A known fixed relative phase can be corrected by a charge-diagonal unitary. Independent randomization of the clock phase removes its value in this task. The span, mean-energy and charge-leakage theorems use exact relative alignment. The separate [relative-phase alignment theorem](phase_alignment.md) relaxes it under one hidden Gaussian relative offset per entire coherent batch.

The receiver may perform any joint binary POVM commuting with the total signal-plus-clock charge. Invariant auxiliary systems, coherent processing of the given signals and feedforward are allowed within this description. The clock can be consumed. The receiver always decides and both errors count in the Bayes risk. The reference state may depend on $n,L,p$, and it is independent of the hypothesis. The theorem allows arbitrary clock degeneracies at each charge and mixed states.

For a fixed joint POVM, the success probability is linear in the clock state. Optimizing success over the measurement gives a convex function of that state. A mixture therefore attains no larger success than a suitable pure constituent in the same charge interval. For projection measurements with zero coherent rejection, each pure constituent of a feasible mixture also has zero coherent rejection and at least one has no larger false-positive probability. A pure state occupies one vector per occupied clock charge, so a charge-preserving isometry reduces the populated clock space to a nondegenerate ladder. Diagonal phases can be absorbed into these vectors.

## Notation and cost

For a binary word of weight $k$, its diagonal probability is $a_k=p^k(1-p)^{n-k}$. Write $b_k=\binom nk$ and $q_s=\sum_k b_k a_k w_{s-k}$. Equivalently, draw $K$ binomial with parameters $n,p$, draw the independent clock charge $J$ with law $w$, and let the common sector label be $S=K+J$. The quantity $q_s$ is its probability under either hypothesis.

The optimum equal-prior Bayes error is denoted by $P_e^\star(n,L)$. All logarithms are natural. The exponent refers to $-n^{-1}\log P_e^\star(n,L)$, and $L$ is the maximal difference of populated integer charges in units of the signal gap. Gate synthesis, locality, clock preparation and physical runtime require separate accounting.

It suffices to prove the biased theorems for $0\lt p\lt 1/2$. Reversing the signal labels and reflecting the clock around its allowed midpoint reflect the total-charge sectors and map $p$ to $1-p$. At $p=0,1$ the hypotheses coincide. The balanced case is covered by the [threshold proof](threshold.md).

## Mean above a fixed ground

The [mean-energy model](mean_energy.md) replaces the span cap by a nonnegative integer ladder with $`\mathbb E J\le E_n`$. Here the infimum is over all clock states on this ladder, including states with infinite support. Reversing the ladder need not preserve this constraint. A pure constituent of a feasible mixture might exceed the budget, so the converse uses purification in a neutral auxiliary system instead. It preserves the clock's charge law and every original measurement remains available by ignoring the auxiliary.

## Optional charge-leakage budget

The [charge-leakage frontier](clock_leakage.md) adds the requirement that one clock charge, chosen as part of the clock design, has probability at least $`1-\epsilon_n`$, with $`0\lt\epsilon_n\le1/2`$. All supplied charge sectors, including the small coherent tail, still count toward span. The optimum under this added restriction has a separate reliability law; the span-only optimum above imposes no such restriction.
