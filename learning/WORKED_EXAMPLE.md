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
