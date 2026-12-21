# A charge-sector receiver

The same unknown phase rotates every signal and the clock. The receiver's effects commute with total charge, so only the common phase-twirled states affect its outcome probabilities. Condition on a sector of total charge $s$ with $q_s\gt 0$. For every signal word $x$ of weight $k$, there is an occupied clock vector at charge $s-k$ whenever $w_{s-k}\gt 0$. The conditional dephased state has diagonal entries

```math
d_{s,k}=\frac{a_k w_{s-k}}{q_s}.
```

Each entry has multiplicity $b_k$. The conditional coherent state is pure and its amplitudes are the positive square roots of those same entries in the template phase convention. A charge-sector phase common to all terms disappears from the density matrix.

## Exact finite error

Write $v$ for the conditional coherent vector and $D$ for the diagonal matrix of the corresponding $d$ entries. The difference is $vv^\dagger-D$. It has trace zero and at most one positive eigenvalue, since its quadratic form restricted to the orthogonal complement of $v$ is nonpositive. If there are at least two positive entries then the difference is nonzero, so it has exactly one positive eigenvalue. Denote it by $r_s$. The eigenvector equation gives

```math
\sum_{k:\,d_{s,k}>0}\frac{b_k d_{s,k}}{r_s+d_{s,k}}=1.
```

The left side is continuous and strictly decreasing for $r_s\geq0$, starts at the number of positive diagonal entries, and tends to zero. The one-entry sector has $r_s=0$ directly. Equal priors remain equal conditional on the sector, so the Holevo–Helstrom theorem gives the exact finite error for the clock law $w$:

```math
P_e(n,L;w)=\frac12\sum_s q_s(1-r_s).
```

A measurement of total charge followed by the conditional Helstrom measurement attains this error. Each conditional effect acts within the measured sector.

## Exponent-optimal projection

The simpler receiver accepts the coherent hypothesis precisely when the projection onto its conditional pure vector succeeds. It has zero probability of rejecting a coherent input. Its false-positive probability is

```math
E_{n,L}(w)=\sum_{s:\,q_s>0}\frac{\sum_k b_k a_k^2 w_{s-k}^2}{q_s}.
```

This is the average collision probability of the complete signal word given the total charge, including the multiplicity of words with the same signal charge. Any POVM effect accepting the coherent state with certainty must have eigenvalue one on that vector in each occupied sector. Positivity then bounds it below by the sector projector. Thus the projector minimizes false positives among receivers with zero coherent rejection.

For a fixed clock, the projection receiver has equal-prior error $E_{n,L}(w)/2$. In each sector, the squared fidelity between the pure state and the diagonal alternative is the collision probability. The trace-distance upper bound by the square root of one minus this overlap gives a sector Bayes error at least one quarter of the collision probability. Averaging yields

```math
\frac14 E_{n,L}(w)\leq P_e(n,L;w)\leq\frac12 E_{n,L}(w).
```

Minimizing over profiles preserves both inequalities. This constant factor is sufficient for the error exponent and also gives certified bounds on the optimal finite Bayes error.

## Implementing the projector

After measuring $s$, reverse a preparation of the coherent sector vector and test the resulting fixed basis state. The preparation can be expressed using charge-conserving two-level rotations. For $m$ unassigned signal bits with residual charge $R$, set $Z_{0,R}=w_R$ and use the recurrence

```math
Z_{m,R}=(1-p)Z_{m-1,R}+pZ_{m-1,R-1}.
```

The branch probabilities for the next bit are proportional to $(1-p)Z_{m-1,R}$ and $pZ_{m-1,R-1}$. To implement such a rotation, a canonical residual basis state can park excess excitations in the rightmost remaining bits and put the other excitations in the clock. The choice of next bit then either moves one clock excitation to that bit or moves a parked excitation from the other remaining bits. If only one branch is feasible it is already determined. Updating the residual count and uncomputing it with neutral ancillary storage preserves total charge. The recurrence gives $O(n(n+L))$ possible pairs of bit position and residual charge, so it supplies a polynomial list of controlled rotations in that model. This accounting treats a selectively addressed conserving two-level rotation as a primitive. Decomposition into hardware-native gates and finite angle precision are additional costs.

## One copy

In a sector with two possible signal charges, the contribution to the Helstrom trace distance is the magnitude of the off-diagonal amplitude. Thus for $n=1$ the clock-dependent term is proportional to $\sum_{j=0}^{L-1}\sqrt{w_j w_{j+1}}$. Its maximum is the largest eigenvalue of the path adjacency divided by two. The optimal amplitudes are proportional to $\sin(\pi(j+1)/(L+2))$, giving

```math
P_e^\star(1,L)=\frac{1-\sqrt{p(1-p)}\cos(\pi/(L+2))}{2}.
```

The fixed-span [frontier](frontier.md) addresses growing batches rather than this one-copy optimum.

The pure-vector and secular formulas above assume perfect relative phase alignment. With Gaussian batch-common mismatch the coherent hypothesis is mixed inside each sector; the [alignment theorem](phase_alignment.md) constructs its own subspace receiver and converse rather than using the aligned pure-state fidelity sandwich unchanged.
