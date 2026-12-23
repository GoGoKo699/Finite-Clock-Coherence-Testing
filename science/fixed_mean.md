# The staircase at fixed mean energy

Take the [mean-energy model](mean_energy.md) with $`0\lt p\lt 1/2`$ and a **fixed** cap $`E\ge0`$. The unassisted exponent survives at every such budget. At finer resolution, each complete signal gap of clock energy buys an additional inverse square root of the batch size.

Set $`m=\lfloor E\rfloor`$, $`c=m+1-E`$, $`\rho=p/(1-p)`$ and

```math
A=\frac1{1-\rho},\qquad
H_j=\frac{j!\, A^{j+1}}{\rho^j}.
```

The optimal equal-prior error satisfies

```math
P_n^\star(E)\sim K(1-p)^n n^{-m/2},
```

where $`K=cA/2`$ for $`m=0`$ and $`K=c\sqrt{A H_m}`$ for $`m\ge1`$. The fractional part of the budget changes the coefficient. This limit is pointwise in $`E`$ and need not approximate a budget moving toward an integer with $`n`$.

## Three occupied charges suffice

For $`m\ge1`$ put $`x=c\sqrt{H_m/A}`$. Use a pure aligned clock with the following probabilities for all sufficiently large $`n`$.

```math
\begin{aligned}
w_0&=x n^{-m/2},\\
w_m&=c-w_0,\\
w_{m+1}&=1-c .
\end{aligned}
```

Its mean is $`E-mw_0`$. For $`m=0`$, take $`w_0=c`$, $`w_1=1-c`$ instead and write $`x=c`$. Use the [coherent-vector projector](receiver.md#exponent-optimal-projection).

Divide the false-positive probability by $`(1-p)^n`$. Its term at signal weight $`k`$ and clock charge $`j`$ is

```math
T_{k,j}=\frac{\binom nk\rho^{2k} w_j^2}{Q_{k+j}},
```

with $`Q_s=q_s/(1-p)^n`$ given by

```math
Q_s=\sum_{a=0}^s\binom n{s-a}\rho^{s-a}w_a
```

and out-of-range binomial coefficients set to zero. At fixed $`s`$, the $`a=0`$ term dominates, giving

```math
n^{m/2-s} Q_s\to x\rho^s/s!.
```

For fixed $`k`$, the scaled term $`n^{m/2}T_{k,0}`$ tends to $`x\rho^k`$. For $`m\ge1`$ the term with $`j=m`$ on the same scale tends to

```math
\frac{c^2}{x}\rho^{k-m}\frac{(k+m)!}{k!}.
```

The term at $`m+1`$ vanishes. To justify summing, for $`k\le n/2`$ keep the $`a=0`$ denominator term. For each fixed occupied $`j`$ and sufficiently large $`n`$,

```math
\frac{\binom nk}{\binom n{k+j}}
\le C_j(1+k)^j n^{-j}.
```

Since $`w_j^2=O(n^{j-m})`$, the scaled terms are bounded by a constant times $`\rho^k(1+k)^j`$. For $`k\gt n/2`$, use the $`a=j`$ term to obtain $`T_{k,j}\le\rho^k w_j`$, negligible even after scaling. The sum of the factorial series without $`c^2/x`$ is $`H_m`$ by the binomial series. The equal-prior error contributes one half of the false positive. Its scaled limit is $`xA/2`$ for $`m=0`$, and otherwise

```math
\frac12\left(xA+\frac{c^2H_m}{x}\right).
```

The chosen $`x`$ minimizes this expression.

## Why arbitrary tails cannot improve the coefficient

Take any sequence with bounded scaled Bayes error. As in the [moment converse](mean_energy.md#a-finite-converse-from-clock-moments), it suffices to bound the best pure-clock error with the given charge law. The projection sandwich gives $`R=O(e^{nB}n^{-m/2})`$ in that notation. At $`t=(\log n)/2`$ we have $`0\le B-b(t)=O(1/n)`$, since the first argument of the series is $`\log n`$ and $`B-A(u)=O(e^{-u})`$ for the log ratio $`A(u)`$ used there. The moment bound therefore yields

```math
\sum_{j\ge0} w_j n^{-j/2}=O(n^{-m/2}).
```

In particular $`w_j=O(n^{(j-m)/2})`$. For $`j\lt m`$ these weights vanish. The mean constraint gives $`c\le\sum_{j=0}^m (m+1-j)w_j`$, so $`w_m\ge c-o(1)`$.

Pass to a subsequence with $`n^{m/2}w_0\to x`$ and $`w_m\to y\ge c`$, taking a subsequence realizing the lower limit first. The scaled formula for $`Q_s`$ still holds at every fixed $`s`$, because each term with $`a\ge1`$ after scaling is $`O(n^{-a/2})`$. For $`m=0`$, $`x=y\ge c`$. For $`m\ge1`$, $`x=0`$ would make $`n^{m/2}T_{0,m}`$ unbounded, contradicting the projection sandwich.

A constant-factor fidelity bound alone cannot determine the coefficient. In a fixed sector $`s\ge1`$, each conditional diagonal entry $`d_i`$ is $`\rho^{s-a}w_a/Q_s`$ for a word paired with charge $`a\le s`$. Therefore $`\max_i d_i=O(n^{-s/2})`$. Write $`1-\delta_s`$ for the trace distance in this sector. The [secular equation](receiver.md#exact-finite-error) gives

```math
\begin{aligned}
\delta_s&=\sum_i\frac{d_i^2}{1-\delta_s+d_i}\\
&\ge\frac{\sum_i d_i^2}{1+\max_i d_i}.
\end{aligned}
```

Thus the conditional Bayes error $`\delta_s/2`$ agrees with the projection error to relative $`o(1)`$. At $`s=0`$ both errors are exactly one half.

Now retain just $`j=0`$ and, if distinct, $`j=m`$ in each fixed sector's collision sum. Sum first over a finite number of sectors, take the lower limit, then let the cutoff increase. Nonnegativity gives the preceding scaled error expression with $`y`$ replacing $`c`$ for $`m\ge1`$. Minimizing over $`x\gt0`$ and using $`y\ge c`$ proves the matching lower bound. For $`m=0`$ the single retained contribution gives $`xA/2\ge cA/2`$.

[Worked example](../learning/WORKED_EXAMPLE.md#half-a-gap-and-a-whole-gap) · [Finite checks](../verification/README.md#mean-energy)
