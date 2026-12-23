# One signal and a two-charge clock

Take one signal with excited-state probability $`p=1/4`$ and a clock in the equally weighted superposition of charges 0 and 1. The clock charge span is one signal gap. Both hypotheses give the same charge probabilities. Conditional interference is the only difference.

| Total charge | Signal and clock basis states | Probability |
| --- | --- | --- |
| 0 | $`\lvert 0,0\rangle`$ | $`3/8`$ |
| 1 | $`\lvert 0,1\rangle`$, $`\lvert 1,0\rangle`$ | $`1/2`$ |
| 2 | $`\lvert 1,1\rangle`$ | $`1/8`$ |

In total charge 1, the coherent hypothesis prepares

```math
\lvert v_1\rangle=\frac{\sqrt 3}{2}\lvert 0,1\rangle+\frac12\lvert 1,0\rangle .
```

The dephased hypothesis gives the mixture with probabilities $`3/4`$ and $`1/4`$ in the same order. Both basis states have the same total charge. Within their span, the receiver can reverse the two-level rotation that prepares $`\lvert v_1\rangle`$ from $`\lvert 0,1\rangle`$, then detect $`\lvert 0,1\rangle`$. In the outer sectors, both hypotheses give the same one-dimensional state.

## Score the projection test

Guess coherent in either outer sector. In the middle sector, guess coherent exactly when its projection succeeds. The coherent hypothesis is accepted on every run. In the dephased middle sector the chance of a false positive is $`(3/4)^2+(1/4)^2=5/8`$. Counting all sectors gives

```math
E_{1,1}(w)=\frac38+\frac12\cdot\frac58+\frac18=\frac{13}{16}.
```

With equal priors this test has error $`13/32`$.

## Score the exact finite optimum

Subtract the dephased density matrix from the coherent matrix in the middle sector. The diagonals cancel and both off-diagonals are $`\sqrt3/4`$. The positive eigenvector is the equally weighted sum of the two basis states. The optimal conditional error in the middle sector is $`1/2-\sqrt3/8`$. The outer sectors have conditional error $`1/2`$, as the hypotheses coincide there. The optimal total error for this clock is $`1/2-\sqrt3/16`$, about 0.392 instead of the projection's 0.406.

With a charge eigenstate as the clock, each sector would hold just one basis word and the two hypotheses would be indistinguishable in this one-signal example. With several signals, distinct strings can share a total charge even with a charge eigenstate. The [receiver proof](../science/receiver.md) turns that observation into the unassisted baseline and the general finite formula.

## Nearly charge-eigenstate clocks at large batch size

Keep the bias $`p=1/4`$. The unrestricted exponent is about 0.470004 and the unassisted one about 0.287682. The [charge-leakage frontier](../science/clock_leakage.md) gives an exponent about 0.430004 when the weight outside one charge decays at rate 0.04, and about 0.339163 when it decays at rate 0.15, provided the occupied span grows superlinearly. A subexponential but vanishing allowance retains 0.470004. These are limiting rates per signal in nats, not one-copy probabilities.

A lottery that supplies a charge eigenstate on most runs cannot achieve this improvement: those runs still have the unassisted discrimination error. The clock for the theorem is a pure superposition with high probability at one charge and a coherent tail over a wide ladder.


## One-copy response to a Gaussian relative offset

Keep the original one-signal, two-charge clock of the first example. Average the coherent signal phase factor over a mean-zero Gaussian of variance $`\sigma^2`$. The central sector's diagonal entries remain 3/4 and 1/4, but each off-diagonal is multiplied by $`e^{-\sigma^2/2}`$. The exact total error for this clock becomes

```math
P_e(1,1;\sigma)=\frac12-\frac{\sqrt3}{16}e^{-\sigma^2/2}.
```

As the relative phase becomes fully random the one-copy error becomes one half. In a large common-phase batch, the corresponding clock-free test still distinguishes coherent from independently dephased signals using interference within each fixed signal-charge sector. The [alignment theorem](../science/phase_alignment.md) shows that fixed Gaussian mismatch destroys only the exponent improvement from the clock, not this baseline distinction.

## Half a gap and a whole gap

Use the aligned model with $`p=1/4`$ and put the physical ground at zero. At a mean budget of half a gap, at least half of the clock probability must occupy the ground. When the signal is also in its ground word the joint sector contains just one basis vector, so the conditional error is one half. This alone forces total error at least $`(3/4)^n/4`$.

The [fixed-mean formula](../science/fixed_mean.md) gives $`\rho=1/3`$ and $`A=3/2`$. Half a gap gives $`m=0`$ and $`c=1/2`$, hence optimal error asymptotic to $`3(3/4)^n/8`$. A whole gap gives $`m=1`$, $`c=1`$ and $`H_1=27/4`$. The optimal error is now asymptotic to

```math
\frac{9}{2\sqrt{2n}}\left(\frac34\right)^n.
```

At one gap the ground probability can shrink as $`3/\sqrt{2n}`$ while the remaining probability sits at charge one. The clock must be in a pure superposition with the source phase. Both budgets give the same exponential rate, but their errors differ by a factor that grows with the batch size.
