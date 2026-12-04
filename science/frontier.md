# The exponent at a fixed clock span per signal

Let $P_{\mathrm e}^*(n,L)$ be the minimum symmetric Bayes error for $n$ signals and a disposable clock of charge span at most $L$. The signal excitation probability is $p$. We take $0\lt p\lt 1/2$ throughout. For $1/2\lt p\lt 1$, reverse the signal labels and the clock ladder, which relabels the total charge $s$ as $n+L-s$ and replaces $p$ by $1-p$. The balanced and deterministic cases are given in the [threshold proof](threshold.md).

The [sector receiver](receiver.md) gives a test which accepts the coherent hypothesis with certainty on coherent input. Its false-positive probability on dephased input is $E_{n,L}(w)$, where $w$ is the clock's charge distribution. Define

```math
F(n,L)=\min_w E_{n,L}(w).
```

The sector formula is a convex optimization over the probability simplex. Each summand is a sum of squares in $w$ divided by a nonnegative linear form in $w$. A summand is at most its denominator because the conditional collision probability is at most one. This gives its continuous extension by zero at a vanishing denominator. The receiver bounds give

```math
\frac14 F(n,L)\le P_{\mathrm e}^*(n,L)\le\frac12 F(n,L).
```

Thus $F(n,L)$ has the same exponent as the optimal two-sided test. It also has a direct operational meaning. In every sector of positive probability, a test with zero false negatives must accept the coherent sector vector with probability one. The acceptance operator therefore dominates its rank-one projector, which minimizes the false-positive probability in that sector. Optimizing the clock proves that $F(n,L)$ is the optimal false-positive probability subject to zero false negatives.

## Existence and concavity

Two independent tests on signal blocks of sizes $n$ and $m$, using pure clocks of spans $L$ and $M$, give a test that accepts the coherent hypothesis only if both blocks accept. The conditional probabilities are phase-independent because each test conserves charge. The joint clock has span at most $L+M$ and can be represented by one vector per occupied charge sector. This gives

```math
F(n+m,L+M)\le F(n,L)F(m,M).
```

Adding allowed charge levels can only decrease $F$. Since $\lfloor\lambda(n+m)\rfloor\ge\lfloor\lambda n\rfloor+\lfloor\lambda m\rfloor$, the sequence $-\log F(n,\lfloor\lambda n\rfloor)$ is superadditive. It is bounded above by $nC_\infty$, where $C_\infty=-\log[(1-p)^2+p^2]$. For example, the sector formula expresses $E_{n,L}(w)$ as the average of $\sum_x\Pr(X=x\mid S)^2$, where $X$ is the input signal word and $S$ is the total charge. Convexity of the square bounds that average below by $\sum_x\Pr(X=x)^2=e^{-nC_\infty}$. Fekete's lemma gives

```math
C(\lambda)=\lim_{n\to\infty}-\frac1n\log P_{\mathrm e}^*(n,\lfloor\lambda n\rfloor)=\sup_{n\ge1}-\frac1n\log F(n,\lfloor\lambda n\rfloor).
```

The function $C$ is nondecreasing and concave. For concavity, choose finite batches whose normalized rates approach $C(\lambda_1)$ and $C(\lambda_2)$, with $\lambda_1\lt \lambda_2$. Repeat those batches independently. Choose ratios of block counts for which the fraction of signals of the first kind approaches $t$ from above. Their total span per signal is at most $t\lambda_1+(1-t)\lambda_2$, while the rates of the two batches combine in their signal fractions. Taking those fractions to $t$ and the original rates to the two suprema proves concavity.

## Endpoints and strict improvement

The [threshold proof](threshold.md) gives $C(0)=-\log(1-p)$ and the unrestricted rate $C_\infty$. The [Bellman characterization](bellman.md) proves that $C(\lambda)\lt C_\infty$ at every finite $\lambda$ and $C(\lambda)\to C_\infty$ as $\lambda\to\infty$. Concavity then implies strict increase. If $C$ had equal values at two distinct finite points, its subsequent secant slopes would be nonpositive. Monotonicity would make it constant thereafter, contradicting its strictly larger limit.

Concavity gives continuity for $\lambda\gt 0$. At zero, keep the all-zero signal word in the sector formula and apply Cauchy–Schwarz over $S\le L$. The clock charge is nonnegative, so $\Pr(S\le L)\le\Pr(K\le L)$ for $K\sim\mathrm{Binomial}(n,p)$. This gives

```math
F(n,L)\ge \frac{(1-p)^{2n}}{\Pr(K\le L)}.
```

For $0\le\lambda\lt p$, the binomial lower-tail bound gives $`C(\lambda)\le -2\log(1-p)-D(\lambda\|p)`$. Its limit as $\lambda\downarrow0$ is $C(0)$, which proves right-continuity. Monotonicity and continuity now extend the limit formula to any integer sequence with $L_n/n\to\lambda\lt \infty$. If $L_n/n\to\infty$, monotonicity gives a limiting lower bound of $C(\lambda)$ for every finite $\lambda$. The unrestricted upper bound then gives a limit of $C_\infty$.
