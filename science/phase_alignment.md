# Relative-phase alignment threshold

A clock with sufficiently wide charge support restores the ideal error exponent only if it is aligned sufficiently accurately with the source. This is a separate requirement from the [clock's span](threshold.md) or [charge leakage](clock_leakage.md).

Use the [same signal and readout contract](model.md), with one change. Under the coherent hypothesis all $`n`$ signals share orientation $`\phi+\delta`$, while the supplied clock has orientation $`\phi`$. The independent hidden relative offset $`\delta`$ is one real Gaussian draw of mean zero and variance $`\sigma_n^2`$, used for the whole batch; phases are read modulo $`2\pi`$. It is redrawn between batches, not between individual signals. The variance is known and the receiver gets no side information about the draw. The dephased hypothesis is unchanged. A deterministic known offset can instead be corrected. This model describes an uncertain relative orientation, not independent depolarization of the individual signals.

Denote by $`P_{e,\sigma}^\star(n,L_n)`$ the optimum equal-prior error over supplied clocks of charge span at most $`L_n`$ and allowed receivers. There is no additional leakage constraint in this optimization. Fix $`0\lt p\lt 1/2`$, and write

```math
Z=(1-p)^2+p^2,\quad p_2=p^2/Z,\quad
C_0=-\log(1-p),\quad C_\infty=-\log Z.
```

## Main result

The unrestricted, perfectly aligned exponent is recovered exactly when **both** resources meet their respective thresholds:

```math
\lim_{n\to\infty}-\frac{1}{n}\log P_{e,\sigma}^\star(n,L_n)
=C_\infty
\quad\Longleftrightarrow\quad
\frac{L_n}{n}\to\infty,\quad n\sigma_n^2\to0.
```

In particular, the standard deviation of the relative phase must be $`o(n^{-1/2})`$; increasing the clock's span cannot replace this alignment requirement. If $`n\sigma_n^2\to\infty`$, the optimal exponent is $`C_0`$ for **any** clock-span sequence, even when the receiver is given a perfect shared classical orientation. This includes any fixed positive Gaussian variance, however small.

For every finite positive critical limit $`\lambda=\lim_n n\sigma_n^2`$, there is a strict deficit even with an ideal clock. With binary relative entropy $`D(x\|p)`$ in nats, define

```math
J_u(\lambda,t)=\min_{0\le x\le1}
\{D(x\|u)+\lambda(x-t)^2\}.
```

Then for any allowed clock sequence,

```math
\limsup_{n\to\infty}-\frac1n\log P_{e,\sigma}^\star(n,L_n)
\le C_\infty-J_p(\lambda,p_2)
\lt C_\infty.
```

The critical deficit bound does not identify the exact critical-rate function. When span is superlinear, a constructive critical-regime lower bound is given [below](#a-constructive-bound-at-the-critical-scale). At $`p=1/2`$ the clock-free exponent is already the ideal rate $`\log 2`$ for any relative phase law of this form. Reverse the charge labels for $`p\gt1/2`$.

## Ideal-reference converse

Give the receiver knowledge of the clock's orientation and remove its charge constraint. At this known phase convention, the alternative and null signal states are

```math
\rho_\sigma=\mathbb E_\delta
\lvert\psi_{p,\delta}\rangle^{\otimes n}
\langle\psi_{p,\delta}\rvert^{\otimes n},
\qquad B=\tau^{\otimes n},\qquad
\tau=\mathrm{diag}(1-p,p).
```

The supplied clock has the same state under both hypotheses and is independent of $`\delta`$ and of the signals in this convention. Any measurement using that clock defines an unrestricted signal effect. Thus the ideal-reference optimum is a lower bound on the error with any finite quantum clock, including mixed clocks, charge degeneracies and ancillary processing.

The coherent input has a symmetric Dicke expansion. Write $`\lvert D_k\rangle`$ for the equal superposition of all words with weight $`k`$, $`a_k=p^k(1-p)^{n-k}`$, $`b_k=\binom nk`$, and $`P_k=b_k a_k`$. For any integer $`a`$ define the vector

```math
v_a=\mathbb E_\delta\left[e^{-ia\delta}
\lvert\psi_{p,\delta}\rangle^{\otimes n}\right]
=\sum_{k=0}^n\sqrt{P_k}\,
e^{-\sigma_n^2(k-a)^2/2}\lvert D_k\rangle .
```

It need not be normalized. The integer choice makes the phase weight single-valued on the circle. Since the weight has absolute value one, Cauchy–Schwarz against every vector gives $`\rho_\sigma\succeq v_a v_a^\dagger`$. This is not a hypothetical postselection: it is an operator lower bound on the actual mixture.

For brevity set $`v=v_a`$ and $`q=\lVert v\rVert^2`$. For any effect $`0\preceq E\preceq I`$ accepting the coherent hypothesis, the error is at least

```math
\frac12\bigl(\langle v\rvert(I-E)\lvert v\rangle
+\mathrm{Tr}(BE)\bigr).
```

Decompose $`v=Ev+(I-E)v`$ and use the squared-norm triangle inequality in the norm weighted by $`B`$. Positivity, $`E^2\preceq E`$ and $`(I-E)^2\preceq I-E`$ give

```math
\begin{aligned}
\langle v\rvert B\lvert v\rangle
&\le 2\langle v\rvert EBE\lvert v\rangle
+2\langle v\rvert(I-E)B(I-E)\lvert v\rangle\\
&\le 2q\,\mathrm{Tr}(BE)
+2\lVert B\rVert_\infty\,
\langle v\rvert(I-E)\lvert v\rangle.
\end{aligned}
```

The first inequality uses $`\lVert x+y\rVert^2\le2\lVert x\rVert^2+2\lVert y\rVert^2`$. For the second, $`v v^\dagger\preceq q I`$ bounds the first term by $`q\,\mathrm{Tr}(BE^2)`$, and $`B\preceq\lVert B\rVert_\infty I`$ bounds the second. Taking the optimum over effects yields the useful finite witness

```math
\boxed{P_{e,\sigma}^\star(n,L_n)\ge
\frac{\langle v_a\rvert B\lvert v_a\rangle}
{4\max\{\lVert v_a\rVert^2,(1-p)^n\}}.}
```

The numerator and denominator depend only on two different binomial laws:

```math
\begin{aligned}
q&=\sum_k P_k e^{-\sigma_n^2(k-a)^2},\\
\langle v_a\rvert B\lvert v_a\rangle
&=Z^n\sum_k \binom nk p_2^k(1-p_2)^{n-k}
e^{-\sigma_n^2(k-a)^2}.
\end{aligned}
```

The operator norm of $`B`$ is $`(1-p)^n`$. The different centers $`p,p_2`$ are the key: relative jitter filters the typical signal charge and the tilted charge controlling the ideal error differently.

### Strict loss at every positive critical variance

If $`n\sigma_n^2\to\lambda\in(0,\infty)`$, take $`a`$ nearest to $`nt`$ for any fixed $`0\le t\le p`$. The uniform binary-type estimates used in the [leakage proof](clock_leakage.md#uniform-converse) give

```math
q=e^{-nJ_p(\lambda,t)+o(n)},\qquad
\langle v_a\rvert B\lvert v_a\rangle
=e^{-n[C_\infty+J_{p_2}(\lambda,t)]+o(n)}.
```

Since $`J_p(\lambda,t)\le D(t\|p)\le C_0`$ in that range, the denominator's exponent is $`J_p(\lambda,t)`$. Thus the more general converse is

```math
\limsup_{n\to\infty}-\frac1n\log P_{e,\sigma}^\star(n,L_n)
\le C_\infty+J_{p_2}(\lambda,t)-J_p(\lambda,t).
```

In particular, choose $`t=p_2`$. There $`J_{p_2}(\lambda,p_2)=0`$, and $`J_p(\lambda,p_2)\gt0`$: the two nonnegative terms of the continuous minimand cannot both vanish, since $`p_2\ne p`$, and the domain is compact. This proves the asserted strict deficit for every positive finite critical limit. The finite witness is essential: simply taking the pure-state fidelity bound for the mixed phase ensemble does not give this deficit.

More independent Gaussian phase noise can be implemented by a further randomized phase rotation of the signals, which preserves total charge and leaves the null unchanged. Consequently the optimum error is nondecreasing in variance, also when the clock design is optimized. On any subsequence satisfying $`n\sigma_n^2\ge\lambda_0\gt0`$, compare to variance $`\lambda_0/n`$ to obtain the same strict deficit for the subsequence. Hence recovery of the ideal rate requires $`n\sigma_n^2\to0`$. The [span converse](threshold.md#a-strict-deficit-at-every-bounded-span-per-copy) continues to apply, because adding jitter to an aligned test cannot improve it.

### Collapse to the clock-free exponent

When $`n\sigma_n^2\to\infty`$, choose $`a=0`$. The numerator of the finite witness is at least $`(1-p)^{2n}`$, from its $`k=0`$ term. For any fixed positive $`\lambda_0`$, eventually

```math
q\le\sum_k P_k e^{-\lambda_0 k^2/n}
=e^{-nJ_p(\lambda_0,0)+o(n)}.
```

As $`\lambda_0\to\infty`$, $`J_p(\lambda_0,0)\to D(0\|p)=C_0`$: evaluating at zero shows the upper bound, and every minimizing sequence must have $`x\to0`$ by boundedness of $`\lambda_0 x^2`$. The witness therefore bounds the limsup rate by $`2C_0-J_p(\lambda_0,0)`$ for every fixed $`\lambda_0`$, hence by $`C_0`$.

Ignore the clock and measure signal charge and then the projector onto the Dicke vector in that charge sector. Any common signal phase is only a scalar within a sector, so the projector has zero coherent rejection for every offset, while under the null its acceptance is $`\sum_k a_k`$. Its error exponent is $`C_0`$, proving equality in the collapse regime. The same argument attains the ideal exponent when $`p=1/2`$ for every jitter variance.

## Achieving the full exponent with a noisy relative phase

We first design a measurement with a known, ideal clock orientation and then implement it in the finite charge sectors without sacrificing the exponent.

Fix a constant $`A\gt C_\infty`$. With an ideal clock orientation use the single-signal orthonormal basis $`\{\lvert\psi_{p,0}\rangle,\lvert\psi_{p,0}^\perp\rangle\}`$. The probability of finding the second basis state under the coherent hypothesis with offset $`\delta`$ is

```math
Q(\delta)=4p(1-p)\sin^2(\delta/2)
\le p(1-p)\delta^2.
```

Accept the coherent hypothesis when a projection onto the subspace with at most $`r_n`$ occurrences of the second basis state succeeds. Because the coherent hypothesis lies in the symmetric subspace, we can use its symmetric part $`S_n`$ of dimension $`r_n+1`$ instead, with the same coherent acceptance and no larger dephased acceptance. Write $`\Pi_n`$ for this symmetric projector.

Suppose $`n\sigma_n^2\to0`$. At nonzero variance put $`d_n=\sqrt{2An\sigma_n^2}`$, which vanishes, and $`u_n=p(1-p)d_n^2`$. The Gaussian tail outside $`|\delta|\le d_n`$ has probability at most $`2e^{-An}`$. Inside this interval the count of second-basis outcomes is binomial with parameter at most $`u_n\to0`$. Choose, for all sufficiently large $`n`$ with $`u_n\gt0`$,

```math
r_n=\left\lceil n\,[\log(1/u_n)]^{-1/2}\right\rceil .
```

Then $`r_n/n\to0`$ and the binomial upper-tail bound at fraction $`r_n/n`$ has exponent at least

```math
D(r_n/n\|u_n)\ge
(r_n/n)\log(1/u_n)-h(r_n/n)\to\infty,
```

where $`h(x)=-x\log x-(1-x)\log(1-x)`$. A zero variance needs just $`r_n=0`$. Thus averaging over hidden offsets gives coherent rejection at most $`e^{-An+o(n)}`$.

Under the null the full local-basis count is binomial with parameter $`1-Z`$, so the coherent-accepting subspace has false acceptance at most

```math
\mathrm{Tr}(B\Pi_n)
\le\sum_{j=0}^{r_n}\binom nj Z^{n-j}(1-Z)^j
=e^{-nC_\infty+o(n)} .
```

To see the rate without an approximation to the optimal measurement, note that the summation uses only $`e^{o(n)}`$ basis words because $`r_n=o(n)`$, and $`1-Z\le Z`$. The $`j=0`$ term achieves the displayed exponent for the full-subspace expression. This construction allows exponentially rare mismatches and exponentially small error without demanding exponentially small phase standard deviation.

### Implementing the projection with a finite charge span

Use the broad truncated Gaussian clock of the [span theorem](threshold.md#a-gaussian-clock-attains-the-unrestricted-exponent). Set $`M=\min(L_n,n^2)`$, assume $`M/n\to\infty`$, and choose the pure clock amplitudes $`\sqrt{w_j}`$ on charges $`0,\ldots,M`$, with $`w_j`$ proportional to $`\exp[-(j-M/2)^2/(2M)]`$.

Measure total charge $`s`$. In a sector with the full range of signal weights present, identify a word of weight $`k`$ with that word and the clock vector at charge $`s-k`$. This identification is only within the sector. Let $`R_s`$ be the positive diagonal matrix multiplying each word of weight $`k`$ by $`\sqrt{w_{s-k}}`$. The conditional coherent vector for a given offset is exactly

```math
\frac{R_s\lvert\psi_{p,\delta}\rangle^{\otimes n}}{\sqrt{q_s}},
\qquad q_s=\mathrm{Tr}(R_s B R_s),
```

and the null is $`R_s B R_s/q_s`$. The common probability $`q_s`$ is independent of $`\delta`$. Choose the accepting projector to be the orthogonal projector onto the image $`R_s S_n`$, not the unweighted ideal-clock subspace.

Fix a constant $`T`$ with $`T^2/2\gt A`$. Call a sector central if $`|s-M/2|\le T\sqrt{nM}+n`$. The proof in the span theorem shows uniformly on these sectors that all $`0\le k\le n`$ have a populated clock position and the ratio of largest to smallest clock weights is $`e^{o(n)}`$. Indeed its logarithm is $`O(n\sqrt{n/M}+n^2/M)=o(n)`$. The complement has total probability at most $`e^{-(T^2/2+o(1))n}`$ under either hypothesis, since $`s=J+K`$ with $`0\le K\le n`$. Return the dephased label in these rare sectors.

For completeness let $`d_{\max},d_{\min}`$ denote the largest and smallest diagonal entries of $`R_s`$ and $`\kappa_s=d_{\max}/d_{\min}=e^{o(n)}`$. The distance of $`R_s x`$ to $`R_s S_n`$ is at most $`\lVert R_s\rVert_\infty`$ times the distance of $`x`$ to $`S_n`$. After normalization the coherent rejection is at most $`\kappa_s^2`$ times the ideal-clock rejection, since $`q_s\ge d_{\min}^2`$.

For the null, take an orthonormal column matrix $`V`$ spanning $`S_n`$, so $`\Pi_n=VV^\dagger`$. The accepting projector is

```math
\Pi_s=R_s V(V^\dagger R_s^2 V)^{-1}V^\dagger R_s
\preceq d_{\min}^{-2} R_s\Pi_n R_s.
```

This is just the projector formula for a full-column-rank matrix; the inverse exists because $`R_s`$ is strictly positive. The null commutes with $`R_s`$, and its conditional acceptance is therefore bounded by

```math
\frac{\mathrm{Tr}(R_s B R_s\Pi_s)}{q_s}
\le\frac{\mathrm{Tr}(B R_s^4\Pi_n)}{q_s d_{\min}^2}
\le\kappa_s^4\mathrm{Tr}(B\Pi_n).
```

These are multiplicative, subexponential penalties, not additive trace-distance errors that could overwhelm an exponentially small Bayes error. Average over the central sectors and include the exponentially rare tail. The receiver reaches error at most $`e^{-nC_\infty+o(n)}`$ under the same invariant finite-span contract. All projectors act entirely inside the measured total-charge sector; no physical phase reference other than the supplied clock is used. Together with the perfectly aligned unrestricted upper bound on reliability, this proves sufficiency of the two thresholds.

## A constructive bound at the critical scale

At a fixed positive finite limit $`\lambda=\lim_n n\sigma_n^2`$, use the same subspace and charge-sector construction, with $`r_n=\lfloor rn\rfloor`$ for a fixed fraction $`r`$. Select $`0\lt d\lt\pi`$ such that $`u=4p(1-p)\sin^2(d/2)\lt r\lt1-Z`$. At superlinear span the achieved reliability is bounded below by

```math
\liminf_{n\to\infty}-\frac1n\log P_{e,\sigma}^\star(n,L_n)
\ge \max\left\{C_0,\ 
\min\left(\frac{d^2}{2\lambda},D(r\|u),D(r\|1-Z)\right)\right\}.
```

The three terms respectively control Gaussian tail, coherent rejection in the permitted interval, and the null's lower binomial tail. The separate clock-free receiver gives $`C_0`$. The broad clock and tail-window constant can again be chosen with all sector penalties subexponential and tail exponent larger than the displayed bound. Optimize over admissible $`d,r`$ if desired. This expression is an achievable bound, not a solution for the exact critical exponent. It approaches $`C_\infty`$ as $`\lambda\downarrow0`$: take $`d\to0`$ sufficiently slowly compared with $`\sqrt\lambda`$, then $`r\to0`$ sufficiently slowly compared with $`1/\log(1/u)`$.

## Interpretation and reproducibility

The span requirement concerns available differences of integer charge. The alignment requirement concerns the distribution of a single relative offset between the source and that supplied clock. They cannot substitute for one another. A fixed bias $`p\ne 1/2`$ is essential to the deficit proof: the mismatch filters the ordinary and tilted binomial charges differently. The result does not model independent phase errors on each signal, adversarial bounded offsets, known offsets, or reference reuse. It is independent of the separate leakage constraint: simultaneously optimizing leakage and alignment is not asserted here.

The receiver is an explicit charge-sector projector, but native gate synthesis, control accuracy, calibration cost and clock preparation remain additional resources. The [finite verifier](../verification/README.md#relative-phase-alignment) uses the exact Gaussian characteristic function, including finite sector probabilities, to check the finite witness and constructive projector bounds without extrapolating numerical exponents into a proof.

[Related work and scope](../references/RELATED_WORK.md#relative-phase-alignment) · [Model](model.md) · [Charge leakage](clock_leakage.md)
