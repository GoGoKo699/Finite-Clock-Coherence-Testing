# Mean energy and the direction of the bias

How far above the ground must an aligned clock sit? Put its ground at zero and allow all integer charges $`J\ge0`$ with $`\mathbb E J\le E_n`$, in units of one signal gap. There is no span cap. All other [aligned testing assumptions](model.md) stay in force, including equal priors, independent dephasing under the alternative and a mandatory decision. Denote the infimum Bayes error by $`P_n^\star(E_n)`$. Energy here is the initial mean of the supplied clock. Preparation, gate precision, work consumption and clock return are separate costs.

## Mean energy theorem

Write $`Z=(1-p)^2+p^2`$ and $`C_\infty=-\log Z`$. Rates are limits of $`-n^{-1}\log P_n^\star(E_n)`$.

- **Ground level more likely**, $`0\lt p\lt 1/2`$. If $`E_n/n\to\lambda`$, the rate equals the [span rate](bellman.md) at that same ratio, including zero and infinity. Full reliability holds exactly when $`E_n/n\to\infty`$. A [fixed mean](fixed_mean.md) still changes the error by an exact power of the batch size.
- **Excited level more likely**, $`1/2\lt p\lt1`$. Full reliability holds exactly when $`-\log\min(1,E_n)=o(n)`$, with $`-\log 0=\infty`$. Even a budget tending to zero as $`e^{-\sqrt n}`$ suffices.
- At $`p=1/2`$ no clock is needed for the full exponent. At zero budget the clock is confined to charge zero, giving the [unassisted rate](threshold.md#sublinear-span) for every bias.

To see the direction, compare $`p`$ with $`p_2=p^2/Z`$. Squaring word probabilities moves the typical signal weight toward the more likely level. Within a fixed total charge, compensating a signal weight below the ordinary mean requires access to **lower** clock charges. For the opposite bias, the compensating clock charges lie **above** the dominant one. A clock concentrated near its ground with a small coherent tail can reach those higher charges.

## A scalar formula

For the rest of this section let $`p\lt1/2`$, $`p_1=p`$, and define for $`t\ge0`$

```math
\begin{aligned}
Z_i(t)&=1-p_i+p_i e^{-t},\\
A(t)&=\log\frac{Z_2(t)}{Z_1(t)},\\
b(t)&=\sum_{\ell\ge1}2^{-\ell}A(2^\ell t).
\end{aligned}
```

The common deficit of the span and mean rates from $`C_\infty`$ is

```math
r(x)=\sup_{t\ge0}\{b(t)-tx\}.
```

Here $`x`$ is the budget per signal. Put $`B=\log((1-p)/Z)`$. Then $`0\le A\le B`$, so truncating after $`m`$ terms changes the supremum by at most $`B2^{-m}`$. At zero budget $`r(0)=B`$. For positive $`x`$ it suffices to search $`0\le t\le B/x`$.

### A finite converse from clock moments

Let $`P_i(k)`$ be the binomial mass for $`n,p_i`$, and $`q_s=\sum_k P_1(k)w_{s-k}`$ for clock probabilities $`w`$, zero at negative indices. A neutral purification preserves their mean and can only help the receiver. For a pure clock the [sector argument](receiver.md#exponent-optimal-projection) applies also to countably many charges, since each populated sector uses at most one clock vector per signal word and all contributions are nonnegative.

Divide the projection false positive by $`Z^n`$ to get

```math
R=\sum_{s,k}\frac{P_2(k)w_{s-k}^2}{q_s}.
```

Omit sectors with $`q_s=0`$. The optimal Bayes error for this pure clock lies between $`Z^n R/4`$ and $`Z^n R/2`$. For $`M(t)=\mathbb E e^{-tJ}`$, summing $`P_2(k)w_{s-k}e^{-t(s+k)}`$ gives $`M(t) Z_2(2t)^n`$. Cauchy–Schwarz bounds its square by $`R`$ times

```math
\begin{aligned}
&\sum_{s,k}P_2(k)q_s e^{-2t(s+k)}\\
&=M(2t) Z_1(2t)^n Z_2(2t)^n .
\end{aligned}
```

The second sum includes every $`k`$ from zero to $`n`$, even if $`w_{s-k}=0`$. Thus

```math
R\ge e^{nA(2t)}\frac{M(t)^2}{M(2t)} .
```

Take logs, apply at $`2^{\ell-1}t`$, multiply by $`2^{-\ell}`$ and sum to $`m`$. The terminal term $`-2^{-m}\log M(2^m t)`$ is nonnegative. Dropping it and taking the limit gives

```math
\log R\ge n b(t)+\log M(t).
```

Jensen gives $`\log M(t)\ge-tE_n`$, so the optimal error is at least $`Z^n e^{n r(E_n/n)}/4`$. This controls all high-charge tails without a cutoff.

### Why a bounded ladder matches the converse

We show that $`r`$ restricted to any interval $`[0,\lambda]`$ is its [Bellman fixed point](bellman.md#contraction-formula). The key is that the optimizing clock need only compensate toward lower charges.

Let $`D_i(h)=D(h\|p_i)`$ on $`[0,1]`$, extended by infinity elsewhere. Extend $`r`$ by infinity on negative arguments. It is convex, nonincreasing and continuous on the half-line, including zero by testing a fixed large $`t`$ in its supremum. Write $`u_i=p_i e^{-t}/Z_i(t)`$. Then $`A^\prime=u_1-u_2\gt0`$. The second derivative $`u_2(1-u_2)-u_1(1-u_1)`$ is negative because both tilted populations are below one half. Thus $`b`$ is increasing, continuous and concave. In particular

```math
\inf_{x\ge0}\{r(x)+tx\}=b(t).
```

For $`t\gt0`$ take $`x`$ equal to a supporting slope of $`b`$ there. At zero use $`r(x)\to0`$ as $`x\to\infty`$, since the supremum can be restricted to $`[0,B/x]`$.

Define $`S(y)=\min_h[D_1(h)+r(y-h)]`$. This function is closed and convex by compactness of the signal interval and joint convexity. It is nonincreasing on $`y\ge0`$. For slope $`-t`$ its best affine lower bound has intercept $`b(t)-\log Z_1(t)`$, by minimizing separately over the two arguments and using $`\min_h[D_i(h)+th]=-\log Z_i(t)`$. Recovering a closed convex function from its supporting lines gives

```math
S(y)=\sup_{t\ge0}
\{b(t)-\log Z_1(t)-ty\}.
```

Maximize $`S(j+k)-D_2(k)`$ over $`0\le k\le1`$. The two suprema commute, giving

```math
\begin{aligned}
&\sup_{t\ge0}\{b(t)+A(t)-tj\}\\
&=2r(j)
\end{aligned}
```

by $`b(t)+A(t)=2b(t/2)`$. This is the Bellman equation without an upper clock boundary.

For fixed $`j`$ let $`h(k)`$ minimize the expression defining $`S(j+k)`$. Strict convexity of $`D_1`$ gives uniqueness and continuity follows by compactness and the continuous variation of the feasible interval. Every $`h(k)\ge k`$ leaves clock charge at most $`j`$. If instead $`h(k)\lt k`$, continuity and $`h(0)\ge0`$ give a $`k_0\le k`$ with $`h(k_0)=k_0`$. Use the feasible choice $`h=k`$ at $`k`$. Its value, including the outer subtraction, is

```math
r(j)+B-k\log((1-p)/p).
```

It is at most the original value at $`k_0`$. Restricting to $`h\ge k`$ therefore leaves the outer maximum unchanged. So does imposing any clock ceiling $`\lambda\ge j`$, which is a weaker restriction.

Uniqueness of the fixed point now gives deficit $`\min_{[0,\lambda]}r=r(\lambda)`$. At finite ratio use the [grid clocks](bellman.md#reduction-from-sector-testing) on charges $`0,\ldots,\lfloor E_n\rfloor`$, which necessarily meet the mean budget. At superlinear mean use the [truncated Gaussian](threshold.md#a-gaussian-clock-attains-the-unrestricted-exponent). The strict positive deficit at every finite ratio excludes any bounded-ratio subsequence for full reliability.

## When the excited level is more likely

Keep the same binomial notation, now with $`p\gt1/2`$ and $`p_2\gt p`$. Let $`v_j=(1-e^{-1/n})e^{-j/n}`$ on $`j\ge0`$. Its mean is at most $`n`$. Choose $`\delta=\min(1,E_n/n)`$ and prepare one pure clock with charge probabilities

```math
w_j=(1-\delta)\mathbf{1}_{j=0}+\delta v_j .
```

Under the stated full-rate condition, $`\delta>0`$ eventually and $`-\log\delta=o(n)`$. Let $`m=\lfloor np\rfloor`$. For $`k\le m`$ use $`q_{j+k}\ge P_1(k)w_j`$. The logarithm of $`P_2(k)/P_1(k)`$ increases linearly with $`k`$ and at $`np`$ equals $`-nD(p\|p_2)`$. The contribution to $`R`$ is at most $`(n+1)e^{-nD(p\|p_2)}`$.

For $`k\gt m`$ use the term at signal charge $`m`$ instead. Since $`v_{j+k-m}\ge v_j/e`$ and $`P_1(m)\ge c_p/\sqrt n`$ by Stirling's formula, the remaining contribution is at most

```math
\frac{e\sqrt n}{c_p\delta}
\sum_{j\ge0}\frac{w_j^2}{v_j}
\le \frac{e\sqrt n}{c_p\delta v_0}.
```

The last inequality follows by convexity in $`w`$. This is subexponential, so the sector projector reaches $`C_\infty`$. A finite version conditions the clock on $`J\le n^3`$. This lowers its mean and changes either input in trace distance by at most $`e^{-n^2/2}`$, from the square root of the discarded probability. Compressing the original effects to the retained ladder preserves charge conservation.

Conversely, if the full-rate condition fails, on some subsequence $`E_n\le e^{-cn}`$ with $`c>0`$. Then $`w_0\ge1-E_n`$. The [leakage converse](clock_leakage.md#uniform-converse) applies with allowance $`e^{-cn}`$ and bias $`1-p`$. To see this directly, keep the $`j=0`$ term and bound $`q_k\le P_1(k)+e^{-cn}`$, then relabel the signal weights $`k\mapsto n-k`$ inside the sum. No reflection of the physical ladder is needed. This gives a strict deficit.

[Fixed budgets and exact coefficients](fixed_mean.md) · [Numerical checks](../verification/README.md#mean-energy) · [Related work](../references/RELATED_WORK.md#mean-energy-of-a-reference)
