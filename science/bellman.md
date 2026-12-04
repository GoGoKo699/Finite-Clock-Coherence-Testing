# Computing the optimal exponent

For $0\lt p\lt 1/2$, set

```math
z=(1-p)^2+p^2,\qquad p_2=\frac{p^2}{z},\qquad \Delta=p-p_2\gt 0.
```

The probability $p_2$ comes from squaring the probability of each signal word and normalizing over all words. Write $D_1(x)=D(x\|p)$ and $D_2(x)=D(x\|p_2)$ for the binary relative entropies in natural logarithms, with the usual continuous values at $x=0,1$.

## Contraction formula

For a span ratio $\lambda\ge0$, define an operator on continuous real functions on $[0,\lambda]$ by

```math
[T_\lambda r](j)=\frac12\max_{0\le k\le1}\min_{\substack{0\le h\le1\\0\le j+k-h\le\lambda}}[D_1(h)-D_2(k)+r(j+k-h)].
```

The variable $j$ is the clock charge per signal. At given $j,k$, the total charge per signal is $j+k$. The inner minimization ranges over compatible signal charges $h$ in that same sector. The map is order preserving and contracts the supremum norm by $1/2$. It maps continuous functions to continuous functions because the feasible interval for $h$ varies continuously with $j+k$. It has a unique fixed point $r_\lambda$. The optimal exponent from the [fixed-ratio frontier](frontier.md) is

```math
C(\lambda)=C_\infty-d(\lambda),\qquad C_\infty=-\log z,\qquad d(\lambda)=\min_{0\le j\le\lambda}r_\lambda(j).
```

Iteration of $T_\lambda$ from zero converges to $r_\lambda$. More generally, the supremum-norm error at any iterate $r$ is at most $2\|T_\lambda r-r\|_\infty$. The same error bound holds on a finite grid. A grid iteration takes $O((L+1)(n+1))$ scalar operations by computing the inner minimum once per total charge and reusing it in the outer maximum.

### Reduction from sector testing

The [sector receiver](receiver.md) has false-positive probability $E_{n,L}(w)$. Using $k$ for the signal charge, $s$ for total charge and $b_{i,n}$ for the binomial probability mass with parameters $(n,p)$ or $(n,p_2)$, its expression is

```math
\frac{E_{n,L}(w)}{z^n}=\sum_{s=0}^{n+L}\frac{\sum_k b_{2,n}(k)w_{s-k}^2}{\sum_h b_{1,n}(h)w_{s-h}}.
```

The sums include only feasible charges. A sector with zero denominator contributes zero. The objective is continuous on the entire simplex by the [frontier argument](frontier.md), so positive weights suffice for taking the infimum. Write $w_j=e^{-n u_j}/Z_u$, with $Z_u=\sum_j e^{-n u_j}$ and $\min_j u_j=0$. Define the sector value

```math
B_s(u)=\min_{h:\;0\le h\le n,\;0\le s-h\le L}[D_1(h/n)+u_{s-h}].
```

The largest resulting exponent is

```math
H_{n,L}(u)=\max_{\substack{0\le j\le L\\0\le k\le n}}[B_{j+k}(u)-D_2(k/n)-2u_j].
```

The binomial type bounds place each $b_{i,n}(k)$ between $e^{-nD_i(k/n)}/(n+1)$ and $e^{-nD_i(k/n)}$. Indeed, dividing $b_{i,n}(k)$ by $e^{-nD_i(k/n)}$ gives the probability of $k$ under the binomial law with mean $k$. The outcome $k$ is a mode of that law. Thus the denominator before normalization lies between $e^{-nB_s(u)}/(n+1)$ and $(n+1)e^{-nB_s(u)}$. In the numerator and denominator together, each pair $(j,k)$ gives an exponential term with exponent $n[B_{j+k}(u)-D_2(k/n)-2u_j]$. For a lower bound keep a pair maximizing this expression and use $Z_u\le L+1$. For an upper bound use $Z_u\ge1$ and count the $(L+1)(n+1)$ pairs. The resulting uniform estimate is

```math
\left|\frac1n\log\frac{E_{n,L}(w)}{z^n}-H_{n,L}(u)\right|\le\frac{\log[(L+1)(n+1)^2]}{n}.
```

The grid operator $T_{n,L}$ splits the variables in $H_{n,L}$ in the same order as $T_\lambda$. Explicitly, $2[T_{n,L}u]_j=\max_{0\le k\le n}[B_{j+k}(u)-D_2(k/n)]$. Let $r^*_{n,L}$ be its unique fixed point. The optimization over $u$ has a closed expression because adding a constant $a$ to $u$ adds $a/2$ to $T_{n,L}u$. With $\min_j u_j=0$, the inequality $H_{n,L}(u)\le d$ is equivalent to $g\ge T_{n,L}g$ for $g=u+d$. Monotone iteration from $g$ yields $g\ge r^*_{n,L}$, which implies $d=\min_j g_j\ge\min_j r^*_{n,L,j}$. Conversely, $u=r^*_{n,L}-\min_j r^*_{n,L,j}$ attains $H_{n,L}(u)=\min_j r^*_{n,L,j}$. It follows that

```math
\left|\frac1n\log\frac{F(n,L)}{z^n}-\min_j r^*_{n,L,j}\right|\le\frac{\log[(L+1)(n+1)^2]}{n}.
```

The weights proportional to $e^{-n r^*_{n,L,j}}$ attain this estimate with $F(n,L)$ replaced by their false-positive probability. They give an explicit clock construction at the exponent level. The finite-sample convex optimization in the [frontier proof](frontier.md) can be used to optimize the projection receiver's false-positive probability at an individual $n,L$.

### Grid convergence

For a continuous function $f$, let $\omega_f(\epsilon)$ denote its modulus of continuity. At total charge per signal $x$, write $S_f(x)=\min_h[D_1(h)+f(x-h)]$ with $h\in[\max(0,x-\lambda),\min(1,x)]$. When $x$ moves by at most $\epsilon$, clamp a minimizer to the new interval. Both $h$ and the remaining charge $x-h$ move by at most $\epsilon$. Doing this in both directions gives $\omega_{S_f}(\epsilon)\le\omega_{D_1}(\epsilon)+\omega_f(\epsilon)$. The outer maximum in $T_\lambda$ then gives $\omega_{r_\lambda}(\epsilon)\le\omega_{D_1}(\epsilon)$. The binary relative entropies have modulus $O_p(\epsilon\log(1/\epsilon))$ as $\epsilon\downarrow0$.

Take $\lambda_n=L/n$ and restrict $r_{\lambda_n}$ to the grid $j/n$. At any grid total charge per signal, the endpoints of the inner feasible interval lie on the grid. Rounding a minimizer of the inner problem therefore changes the value by at most $\omega_{D_1}(1/n)+\omega_{r_{\lambda_n}}(1/n)$. Rounding a maximizer of the outer problem changes its continuous value by at most $\omega_{S_{r_{\lambda_n}}}(1/n)+\omega_{D_2}(1/n)$. These bounds and contraction show that the grid fixed point differs from the restricted one by $O_p(\log n/n)$. Taking the minimum over grid positions incurs at most the modulus $\omega_{D_1}(1/n)$ again.

The grid estimate and the factor-two Bayes comparison give a finite-size estimate

```math
-\frac1n\log P_{\mathrm e}^*(n,L)=C_\infty-d(L/n)+O_p\!\left(\frac{\log[(L+1)(n+1)]}{n}\right).
```

To see that $d$ varies continuously with the interval width, identify the positions in two positive-width intervals by $j=\lambda u$ and $j'=\lambda' u$ with $0\le u\le1$. The endpoints of each feasible interval for $h$ move by at most $|\lambda-\lambda'|$. The candidate $h$ can be clamped as above. The clock position, after transporting it back to the original interval, moves by at most $3|\lambda-\lambda'|$. The modulus bounds and contraction give uniform convergence of the transported fixed points as the interval widths approach one another. At zero width, feasibility forces $h=k$ and the fixed point is the constant $\max_k[D_1(k)-D_2(k)]$. On an interval of width $\lambda$, applying $T_\lambda$ to that constant shifts the fixed-point equation by at most $\omega_{D_1}(\lambda)/2$, because every feasible $h$ differs from $k$ by at most $\lambda$. Thus the fixed-point minima are continuous at zero as well. Setting $L=\lfloor\lambda n\rfloor$ now gives the stated formula for $C(\lambda)$.

## How quickly the deficit closes

Let $B=\log[(1-p)/z]\gt 0$. The function $D_1(k)-D_2(k)$ decreases linearly in $k$, with maximum $B$ at zero and negative value at $p$. The zero-width calculation gives $d(0)=B$ and $C(0)=-\log(1-p)$.

For each finite $\lambda$, set $r=r_\lambda$. Evaluating the Bellman maximum at $k=p_2$ at a minimum of $r$ gives $2\min r\ge\min r$, so $d(\lambda)\ge0$. Fix $0\lt \eta\lt \Delta$ and set $a_\eta=\min_{0\le h\le p-\eta}D_1(h)\gt 0$. For any $j$ with $2r(j)\lt a_\eta$, select a minimizer $h$ in the term at $k=p_2$. Its objective is at most $2r(j)$. Because $r$ is nonnegative, this requires $h\gt p-\eta$, and the next position satisfies

```math
j'=j+p_2-h\lt j-(\Delta-\eta),\qquad r(j')\le 2r(j).
```

Starting at a minimum, let $N=\lfloor\lambda/(\Delta-\eta)\rfloor+1$. If $d(\lambda)\lt a_\eta 2^{-N}$, the preceding step can be repeated $N$ times. Its total decrease would take the position outside $[0,\lambda]$. Hence

```math
d(\lambda)\ge a_\eta\,2^{-\lfloor\lambda/(\Delta-\eta)\rfloor-1}\gt 0.
```

For an upper bound, first take $R_0(j)=2B e^{-\alpha_0 j}$ with $\alpha_0=(\log2)/p$. This is a supersolution on any interval. For $j\le p$, choose $h=k$ in all inner problems and use $B+R_0(j)\le2R_0(j)$. For $j\ge p$ and $D_1(k)\le D_2(k)$, the same choice gives at most $R_0(j)$. In the remaining case $k\lt p$, use $h=p$. This shifts the position to the left by at most $p$, so $R_0(j+k-p)\le2R_0(j)$. A supersolution lies above the fixed point by monotone iteration. In particular, $d(\lambda)\le2B e^{-\alpha_0\lambda}$.

To sharpen the upper bound, take $\alpha_0\lt \alpha\lt (\log2)/\Delta$ and choose $0\lt \eta\lt p_2$ with $\alpha(\Delta+\eta)\le\log2$. Use $R_0$ up to a large $j_0\ge p$ and continue with the tail $R(j)=R_0(j_0)e^{-\alpha(j-j_0)}$ for $j\ge j_0$. For $j\le j_0$ the choices for $R_0$ stay at or to the left of the current position. For $j\ge j_0$ and $k\ge p$, use $h=k$. For $p_2-\eta\le k\lt p$, use $h=p$. The position moves left by at most $\Delta+\eta$, so the largest logarithmic slope $\alpha$ bounds the ratio $R(j+k-p)/R(j)$ by two across either part of the profile. For $k\lt p_2-\eta$, use $h=p$ again. Now $D_2(k)$ is bounded below by a positive constant independent of $\lambda$, while $R(j+k-p)\le e^{\alpha p}R(j)$. Choose $j_0$ large enough that $(e^{\alpha p}-2)R_0(j_0)$ is below that relative-entropy bound. Then the inner value is at most $2R(j)$ in this case as well. This proves $R\ge T_\lambda R$ for all $\lambda$, and $d(\lambda)\le O_{p,\alpha}(e^{-\alpha\lambda})$.

Taking $\eta\downarrow0$ in the lower bound and $\alpha\uparrow(\log2)/\Delta$ in the upper bound yields

```math
\lim_{\lambda\to\infty}-\frac{\log d(\lambda)}{\lambda}=\frac{\log2}{p-p_2}.
```

Equivalently, for a small target deficit $\epsilon$, the least asymptotic clock span per signal is $[(p-p_2)/\log2+o(1)]\log(1/\epsilon)$. This is an ordered limit. The sample count goes to infinity at each fixed span ratio before the deficit target goes to zero.
