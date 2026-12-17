# The charge-leakage reliability frontier

The [span theorem](threshold.md) prices the highest and lowest populated charges, not the probability that the clock occupies another charge, its charge variance, or the entropy of its coherence. Keep the [same experiment](model.md): fixed biased signals, equal priors, one independent disposable clock aligned with the common unknown phase, and ideal charge-conserving joint readout with a mandatory binary answer.

## Charge leakage and the optimal rate

Require the supplied clock to occupy one charge $`j_0`$ with probability at least $`1-\epsilon_n`$, with $`0\lt\epsilon_n\le 1/2`$ eventually. The designer may choose the charge. Let the leakage allowance have logarithmic rate

```math
\gamma=\lim_{n\to\infty}-\frac1n\log\epsilon_n.
```

This limit may be zero, a positive constant, or infinity. For fixed $`0\lt p\lt 1/2`$, define the single-word cost, binary relative entropy and two benchmark rates

```math
A(x)=-x\log p-(1-x)\log(1-p),\qquad
D_1(x)=D(x\|p),
```

```math
C_0=-\log(1-p),\qquad z=(1-p)^2+p^2,\qquad
C_\infty=-\log z.
```

Let $`P_e^*(n,L_n;\epsilon_n)`$ optimize the original Bayes risk over all supplied clocks satisfying this additional constraint. If $`L_n/n\to\infty`$, its exact symmetric error exponent is

```math
\boxed{
\lim_{n\to\infty}-\frac1n\log P_e^*(n,L_n;\epsilon_n)
=C_\gamma=\min_{0\le x\le1}
\left[A(x)+(D_1(x)-\gamma)_+\right].
}
```

The rate $`C_\gamma`$ is an upper bound on the limiting achievable reliability for **every** span sequence. The construction below uses at most $`n^2`$ charge span, or the smaller allowed width $`L_n`$ if that width is still superlinear. This includes arbitrary mixed clocks and charge degeneracies. When leakage vanishes exactly, the clock occupies just one charge and the unassisted benchmark applies.

Use $`p_2=p^2/z`$ and $`\gamma_2=D_1(p_2)`$. The rate has three regions:

```math
C_\gamma=
\begin{cases}
C_\infty-\gamma,&0\le\gamma\le\gamma_2,\\
A(x_\gamma),&\gamma_2\lt\gamma\lt C_0,\\
C_0,&\gamma\ge C_0,
\end{cases}
```

where $`x_\gamma\in(0,p)`$ solves $`D_1(x_\gamma)=\gamma`$. On $`[0,p]`$ the function $`D_1`$ decreases from $`C_0`$ to zero, while $`A`$ strictly increases. For $`\gamma\lt C_0`$, on the portion where $`D_1(x)\ge\gamma`$ the objective is $`A+D_1-\gamma`$. Its unconstrained minimum occurs at $`p_2`$. On the other portion the objective is $`A`$, whose minimum is at $`x_\gamma`$. Points above $`p`$ do not improve on the value at $`p`$. The endpoints agree since $`A(p_2)+D_1(p_2)=C_\infty`$, and $`D_1(0)=A(0)=C_0`$. For infinite $`\gamma`$, the positive part is zero everywhere.

## Uniform converse

Write $`a_k=p^k(1-p)^{n-k}`$ for the probability of one signal word of weight $`k`$, $`b_k=\binom nk`$ for its multiplicity, and $`P_k=b_k a_k`$. With pure clock probabilities $`w`$, the [sector collision formula](receiver.md#exponent-optimal-projection) and fidelity sandwich give

```math
\frac14 E(w)\le P_e(w)\le\frac12 E(w),\qquad
E(w)=\sum_{k,j:\,q_{k+j}>0}
\frac{b_k a_k^2 w_j^2}{q_{k+j}},\qquad
q_s=\sum_{h=0}^n P_h w_{s-h}.
```

Keep just the dominant charge $`j_0`$. Since $`w_{j_0}\ge1-\epsilon_n`$ and the probabilities $`P_h`$ are at most one,

```math
q_{j_0+k}\le P_k+\epsilon_n,\qquad
E(w)\ge (1-\epsilon_n)^2
\sum_{k=0}^n\frac{b_k a_k^2}{P_k+\epsilon_n}.
```

For a mixed clock, give the receiver a purification in an additional neutral ancillary system. The pure clock has exactly the original charge probabilities and span. Ignoring that ancilla remains an allowed receiver action, so the optimum error with the purification is a lower bound on the original optimum. The pure-clock converse therefore also holds for mixed clocks.

For $`x=k/n`$, the binomial type estimates give

```math
a_k=e^{-nA(x)},\qquad
(n+1)^{-1}e^{-nD_1(x)}\le P_k\le e^{-nD_1(x)}.
```

Set $`\gamma_n=-\log(\epsilon_n)/n`$. Replacing $`P_k+\epsilon_n`$ by the larger of its two terms costs at most a factor of two. The type bounds and the sum over $`n+1`$ terms each cost at most polynomial factors. Thus the negative log of the lower bound on $`E(w)`$, divided by $`n`$, equals the minimum of $`A(x)+(D_1(x)-\gamma_n)_+`$ over the grid $`x=k/n`$, up to $`O_p(\log(n+1)/n)`$. The grid minimum converges to $`C_\gamma`$ by continuity, including at zero and infinite $`\gamma`$. All estimates hold uniformly over the allowed clock profiles. The constant fidelity comparison transfers the reliability converse to the symmetric optimum.

## Coherent Gaussian tails attain the bound

Let $`M=\min(L_n,n^2)`$ and $`j_0=\lfloor M/2\rfloor`$. The [Gaussian construction](threshold.md#a-gaussian-clock-attains-the-unrestricted-exponent) has probabilities

```math
v_j=\frac{\exp[-(j-j_0)^2/(2M)]}
{\sum_{i=0}^M\exp[-(i-j_0)^2/(2M)]},\qquad
0\le j\le M.
```

Since $`M/n\to\infty`$, its collision cost satisfies $`E(v)=\exp[-nC_\infty+o(n)]`$. Rounding the center by one unit does not change that proof. Also

```math
q^v_{j_0+k}\ge\min_{|j-j_0|\le n}v_j
\ge\frac{\exp[-n^2/(2M)]}{M+1}
=\exp[-o(n)]\qquad(0\le k\le n).
```

For large $`n`$ all the positions in this minimum are within the clock interval, and all $`P_h`$ sum to one. Form the modified law

```math
w_j=(1-\epsilon_n)\mathbf 1_{j=j_0}+\epsilon_n v_j.
```

Prepare **one pure clock** with amplitudes $`\sqrt{w_j}`$, multiplied by the common orientation phase $`e^{ij\phi}`$. It has leakage $`\epsilon_n(1-v_{j_0})\le\epsilon_n`$. The original charge-sector projector can use this clock: it accepts coherent inputs with certainty and counts every run. The joint clock spectrum, including its tiny nonzero coherent amplitudes, is supplied in the stated contract.

For $`q^w_s=(1-\epsilon_n)P_{s-j_0}+\epsilon_n q^v_s`$, use the inequality $`(u+v)^2\le2(u^2+v^2)`$ in the numerator of the collision sum, and lower-bound each denominator of the Gaussian-tail term by $`\epsilon_n q^v_s`$. This gives

```math
E(w)\le
2(1-\epsilon_n)^2\sum_{k=0}^n
\frac{b_k a_k^2}
{(1-\epsilon_n)P_k+\epsilon_n q^v_{j_0+k}}
+2\epsilon_n E(v).
```

The denominator in the first term is at least $`\exp[-n\min(D_1(k/n),\gamma_n)-o(n)]`$ uniformly over $`k`$. The type-sum estimate now shows a rate at least $`C_\gamma`$. The second term has rate $`C_\infty+\gamma`$ (infinite when $`\gamma`$ is infinite), no smaller than $`C_\gamma`$. The converse therefore gives equality.

A classical lottery between a charge eigenstate (probability $`1-\epsilon_n`$) and a pure Gaussian reference (probability $`\epsilon_n`$) is not this construction. For any allowed measurement its conditional error on the first component is at least the unassisted optimum. Thus its total error is at least $`1-\epsilon_n`$ times the unassisted optimum, even if the lottery outcome is supplied. The coherent amplitude connecting the dominant charge and the tail, rather than a rare classical branch, is what allows the exponent improvement.

## Vanishing asymmetry versus large span

In particular, choose $`\epsilon_n=e^{-\sqrt n}`$ and a clock span $`M=n^2`$. The exponent is unchanged from the unrestricted rate because $`\gamma=0`$. For the pure clock vector $`c`$ with charge observable $`Q`$,

```math
\frac12\left\|
|c\rangle\langle c|-|j_0\rangle\langle j_0|
\right\|_1\le\sqrt{\epsilon_n},
\qquad
\operatorname{Var}(Q)\le\mathbb E[(Q-j_0)^2]\le M^2\epsilon_n.
```

Its phase-shift SLD quantum Fisher information, equal to four times its charge variance for a pure state, vanishes. Its relative entropy of charge asymmetry, which is just the entropy of its charge distribution for a pure clock, obeys

```math
H(w)\le h_2(\epsilon_n)+\epsilon_n\log M\longrightarrow0.
```

Here $`h_2`$ is the binary entropy in nats; the bound follows by conditioning on whether the charge differs from $`j_0`$. In fact, each of these quantities and each fixed positive moment about $`j_0`$ vanishes faster than every inverse polynomial. The occupied charge span nevertheless grows superlinearly, as the [threshold theorem](threshold.md) requires to attain the full exponent. The mean charge above the lowest occupied charge need not be small: the center can be far from that lower endpoint.

The three-region law measures when an exponentially small tail stops recovering the optimal rate; it is not a claim of preparation robustness at fixed precision. Absolute error continuity is consistent with a change of exponential rate when both errors are already exponentially small. The pure-clock construction consumes its reference and requires coherent access to very small amplitudes; it supplies no vanishing-energy-stock, native control-cost, or reference-reuse guarantee. For balanced signals the unassisted rate is already unrestricted; for the opposite bias reverse the charge labels. The optimal joint law at finite span per copy and positive leakage exponent is not determined here.

[Related work](../references/RELATED_WORK.md#infinitesimal-reference-frames-and-charge-leakage) · [Finite checks](../verification/README.md#charge-leakage-frontier)
