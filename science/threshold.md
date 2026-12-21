# The clock span needed for the unrestricted exponent

Assume $0\lt p\lt 1/2$, and write $Z=(1-p)^2+p^2$, $p_2=p^2/Z$, and $C_\infty=-\log Z$. The unrestricted projector onto the coherent batch has false-positive probability $Z^n$. The fidelity lower bound used for the sector receiver gives unrestricted Bayes error at least $Z^n/4$, so $C_\infty$ is the unrestricted exponent.

For a sequence of spans $L_n$, the invariant optimum reaches $C_\infty$ if and only if $L_n/n$ tends to infinity. When $L_n=o(n)$ its exponent is $-\log(1-p)$. Here reaching an exponent means convergence of the optimum per-copy negative log error to that value.

## Sublinear span

With a zero-span clock, the coherent projection in each sector tests a Dicke state against a uniform diagonal distribution over the words of the given weight. Its total false-positive probability is $\sum_{k=0}^n a_k$, with exponential rate $-\log(1-p)$.

For an arbitrary allowed clock, keep only the $k=0$ term in the collision sum. The Cauchy–Schwarz inequality gives

```math
E_{n,L}(w)\geq (1-p)^{2n}\sum_{j:\,w_j>0}\frac{w_j^2}{q_j}\geq \frac{(1-p)^{2n}}{\Pr(K\leq L)}.
```

The last bound uses $J\geq0$, so $\Pr(S\leq L)\leq \Pr(K\leq L)$. When $L=o(n)$, the binomial lower tail is $(1-p)^n\exp(o(n))$. For example, the binomial coefficients in a sublinear range are uniformly $\exp(o(n))$, and the term $K=0$ gives the matching exponential lower bound. The [projection error sandwich](receiver.md#exponent-optimal-projection) transfers the result to the optimum Bayes risk.

When $p=1/2$, the zero-span projector has false-positive probability $(n+1)2^{-n}$. Its exponent is already $C_\infty=\log 2$. Charge reversal gives the formulas for $p\gt 1/2$ with $1-p$ taking the role of $p$.

## A strict deficit at every bounded span per copy

Let $k$ be the nearest integer to $np_2$. Retaining this signal charge in the collision expression gives

```math
E_{n,L}(w)\geq b_k a_k^2\,\chi_k,\qquad \chi_k=\sum_{j:\,w_j>0}\frac{w_j^2}{q_{k+j}}.
```

The prefactor is $Z^n$ times the probability of $k$ under a binomial law with parameter $p_2$. It is $Z^n\exp(o(n))$. For $t\gt 0$, apply Cauchy–Schwarz to the weight $\exp(-t(k+j))$ and extend the denominator sum to all total charges. Independence of $K,J$ gives

```math
\chi_k\geq\frac{e^{-2tk}(\mathbb E e^{-tJ})^2}{((1-p)+pe^{-2t})^n\mathbb E e^{-2tJ}}.
```

Define $G(t)=-\log(\mathbb E e^{-tJ})/(nt)$. The numerator function before division by $t$ is concave and vanishes at zero, hence $G$ is nonincreasing, with $0\leq G(t)\leq L/n$. The last bound on $\chi_k$ yields

```math
\frac{\log\chi_k}{n}\geq -2tk/n-\log((1-p)+pe^{-2t})-2t(G(t)-G(2t)).
```

The derivative at $t=0$ of the first two terms tends to $2(p-p_2)\gt 0$. By uniform control of the second derivative in a fixed sufficiently small interval, those two terms exceed $(p-p_2)t$ throughout that interval for all large $n$.

Suppose $L/n\leq\lambda$ for some finite $\lambda$. Choose an integer $N\gt 4\lambda/(p-p_2)$ and pick $N$ consecutive dyadic scales of $t$ within that fixed interval. The sum of the corresponding drops $G(t)-G(2t)$ is at most $\lambda$. At least one drop is at most $(p-p_2)/4$. At that scale the lower bound on $\log\chi_k/n$ exceeds $(p-p_2)t/2$. Since the smallest scale is positive and independent of the clock and $n$, the bound gives a uniform positive deficit below $C_\infty$. It applies along every subsequence with bounded $L_n/n$.

## A Gaussian clock attains the unrestricted exponent

Let $M=\min(L_n,n^2)$, so $M/n$ still tends to infinity. Choose $w_j$ proportional to $\exp(-(j-M/2)^2/(2M))$ for integers from 0 to $M$. Fix a constant $A$ with $A^2/2\gt C_\infty$. In sectors satisfying $|s-M/2|\leq A\sqrt{nM}+n$, all $s-k$ with $0\leq k\leq n$ are valid clock charges for sufficiently large $n$. Across these charges, the logarithm of the maximum-to-minimum ratio of the clock weights is

```math
O\big(n\sqrt{n/M}+n^2/M\big)=o(n).
```

Accordingly the conditional probability of every signal word is its original diagonal probability times at most $\exp(o(n))$, uniformly across the central sectors. Their average collision contribution is at most $Z^n\exp(o(n))$. Every sector outside this range requires $|J-M/2|\gt A\sqrt{nM}$. Its total probability is at most $\exp(-(A^2/2+o(1))n)$ from the Gaussian weights and $M\leq n^2$. Collision probabilities are at most one, so these sectors do not affect the exponent. The projector attains $C_\infty$.

The [linear-span frontier](frontier.md) locates all finite ratios between these two endpoints. The [Bellman analysis](bellman.md) gives the finite-ratio exponent and the rate at which it approaches $C_\infty$.

The [charge-leakage frontier](clock_leakage.md) shows that a Gaussian charge law can also be used as a small, coherent tail of an almost charge-eigenstate clock. It determines the optimal exponent under a separate bound on charge leakage, without removing the superlinear span requirement for the full biased-signal exponent.

The span criterion assumes perfect relative alignment. The [alignment theorem](phase_alignment.md) gives the independent Gaussian mismatch threshold and extends the broad clock construction to a different, higher-rank sector projector.
