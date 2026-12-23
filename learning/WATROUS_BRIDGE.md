# From quantum state discrimination to the finite-clock receiver

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The author's freely readable manuscript supplies the relevant parts of Chapter 3. [Author's book page](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information) · [Chapter 3 manuscript](https://jhwatrous.github.io/TQI.3.pdf)

| Read in Watrous | Use in this project |
| --- | --- |
| [§3.1.1, Theorem 3.4, p. 128](https://jhwatrous.github.io/TQI.3.pdf#page=5) | Obtain the minimum binary error from the trace norm and the attaining projective measurement from the sign of the state difference. |
| [§3.2.1, Proposition 3.13, p. 142](https://jhwatrous.github.io/TQI.3.pdf#page=19) | Express the squared fidelity of a pure state against a mixed state as its acceptance probability in a projection onto the pure vector. |
| [§3.2.3, Theorem 3.33, p. 161](https://jhwatrous.github.io/TQI.3.pdf#page=38) | Compare that acceptance probability with the optimal binary error and identify the exponential rate. |

## Apply the binary test inside a charge sector

Watrous writes the prior probability as $`\lambda`$. Here the priors are equal. The span and mean-energy results use $`\lambda`$ for the limiting budget per signal. The book's density operators become the normalized pair $`\lvert v_s\rangle\langle v_s\rvert`$ and $`D_s`$ at a given total charge $`s`$, with $`q_s`$ the common probability of that sector. Reading the charge leaves the prior odds at one to one.

The step that selects these state pairs comes from the physical model. A matrix element between charges $`s`$ and $`s'`$ picks up the factor $`e^{i\theta(s-s')}`$ under a common phase rotation. Averaging over one period removes it unless the charges agree. Every allowed measurement already commutes with total charge, so its statistics agree before and after this averaging. A clock of charge $`j`$ lets signal strings of weight $`k`$ share a sector whenever $`k+j=s`$.

Let $`d_{s,k}`$ be the conditional probability of one signal word of weight $`k`$ given sector $`s`$. Under the coherent label the word has amplitude $`\sqrt{d_{s,k}}`$ in the aligned phase convention. Under the dephased label its probability is still $`d_{s,k}`$, and $`D_s`$ is diagonal in that basis. The Holevo–Helstrom theorem gives the conditional Bayes error

```math
e_s=\frac12\left(1-\frac12
\bigl\lVert \lvert v_s\rangle\langle v_s\rvert-D_s\bigr\rVert_1\right).
```

Here $`\lVert A\rVert_1`$ is the sum of the singular values. The extra factor of one half makes it a trace distance. Both the exact sign projector and the simpler projector onto $`\lvert v_s\rangle`$ act within the sector, so both are allowed by the charge restriction. [Charge model](../science/model.md) · [Finite receiver](../science/receiver.md)

## Relate fidelity to the error exponent

Watrous uses root fidelity $`F`$. Its square in sector $`s`$ is the collision probability $`c_s=\sum_k b_kd_{s,k}^2`$, where $`b_k=\binom{n}{k}`$ counts the words of weight $`k`$. This is the chance that two independent words drawn from the same conditional law agree. The coherent-vector projection accepts the coherent label with certainty and accepts the dephased label with probability $`c_s`$. Applying the upper bound on trace distance from Theorem 3.33 gives

```math
e_s\ \ge\ \frac{1-\sqrt{1-c_s}}2\ \ge\ \frac{c_s}{4}.
```

The projection itself achieves $`c_s/2`$ under equal priors. Average with weights $`q_s`$ to sandwich optimal error between $`E_{n,L}(w)/4`$ and $`E_{n,L}(w)/2`$, where $`E_{n,L}(w)=\sum_s q_s c_s`$. On the scale $`-\log(\mathrm{error})/n`$, the constants contribute terms that vanish as the number of signals grows.

After this reduction, the problem is to choose the clock charge probabilities. The block decomposition, clock optimization and span threshold require the model's binomial sector weights, a converse uniform over clock profiles, and a broad clock construction. [Worked example](WORKED_EXAMPLE.md) · [Span threshold](../science/threshold.md) · [Finite-ratio frontier](../science/frontier.md)

## Price the clock's support and its coherent tail separately

The same fidelity sandwich justifies the [charge-leakage theorem](../science/clock_leakage.md). If the clock mostly occupies charge $`j_0`$, keep just this term in the collision sum to lower-bound the Bayes error. The sector probability contains the ordinary signal charge probability plus at most the leakage allowance; the method of types then determines the reliability cost of an exponentially small tail. The matching construction is one coherent vector, not a probabilistic switch between two clock states.

For a mixed clock, purification into a neutral auxiliary degeneracy leaves its charge distribution unchanged. Giving the receiver access to that purification can only improve its discrimination task: measurements on the original clock are still allowed by ignoring the auxiliary. This verifies why the pure-vector converse bounds the mixed-input problem too. Interpret the vanishing-variance example using the trace distance between two pure vectors; tiny absolute state distance does not fix the exponent of an already exponentially small error.


## Test a mixed coherent hypothesis after relative-phase noise

The [relative-phase alignment theorem](../science/phase_alignment.md) uses the same binary decision of Theorem 3.4, but its coherent alternative is now a mixture over phase offsets. The pure-vector fidelity argument is not applicable unchanged. Instead form a Gaussian-weighted average ket $`v_a`$ by multiplying each coherent vector by $`e^{-ia\delta}`$ before averaging. Cauchy–Schwarz gives $`\rho_\sigma\succeq v_a v_a^\dagger`$. This is a positive-operator bound, not a measurement of the phase draw.

Use Watrous's binary effect and its complement to split $`v_a`$ into two pieces. The weighted norm of their sum bounds the combined two decision errors from below. The resulting finite witness distinguishes the ordinary binomial charge distribution centered at $`p`$ from the tilted law centered at $`p_2`$. Their different Gaussian-filtered rates force an exponent deficit at positive inverse-batch-size variance.

The attaining receiver replaces the rank-one aligned-state projector by a subspace with a small number of basis excitations. When lifted into total-charge sectors, the span theorem's broad clock distorts the ideal likelihood only by multiplicative subexponential factors. These are the additional steps beyond the textbook's general binary-state discrimination tools.

## Beyond the exponent at fixed mean

The [mean-energy theorem](../science/mean_energy.md) allows infinitely many clock charges. At fixed total charge there are still at most $`2^n`$ populated word vectors. Apply the same finite-dimensional results in each block, then average using the common charge probabilities.

To obtain the [exact coefficient](../science/fixed_mean.md), go back to Theorem 3.4. For each fixed positive sector, the largest conditional diagonal entry tends to zero along competitive clock sequences. The positive eigenvalue equation then makes the conditional optimum asymptotic to half the collision probability. At total charge zero the alternatives coincide. This refinement is what permits a coefficient comparison after the exponential rate and the power of the batch size have both been removed.
