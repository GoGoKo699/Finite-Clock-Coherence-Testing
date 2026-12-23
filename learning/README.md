# Learn the finite-clock coherence test

Imagine receiving several two-level systems. They were either prepared with a common phase or dephased independently. A count of the excited systems has the same distribution in both cases, but interference between strings with the same excitation count can distinguish them. A finite clock lets more strings interfere by supplying the charge difference.

| Start here | What you will learn |
| --- | --- |
| [One signal and one clock](WORKED_EXAMPLE.md) | Calculate the outcome probabilities of a charge-preserving test by hand. |
| [Watrous bridge](WATROUS_BRIDGE.md) | Apply binary state discrimination and pure-state fidelity inside charge sectors. |
| [Thirty milestones](MILESTONES.md) | Follow the argument from preparation and readout to the span, energy, leakage and relative-phase alignment thresholds. |
| [Scientific account](../science/README.md) | Read the exact finite receiver, the asymptotic theorem and its proofs. |

The [threshold proof](../science/threshold.md) explains why a fixed multiple of the signal count leaves a strict gap for biased signals. The [frontier](../science/frontier.md) and [Bellman characterization](../science/bellman.md) determine how that gap depends on the multiple.

The [mean-energy theorem](../science/mean_energy.md) fixes the ground and asks how many gaps the clock can afford on average. Compare the two bias directions, then [calculate the effect of half a gap](WORKED_EXAMPLE.md#half-a-gap-and-a-whole-gap). The [staircase proof](../science/fixed_mean.md) explains why exact sector errors matter beyond the exponent.

The [charge-leakage theorem](../science/clock_leakage.md) asks a different question: how small can the weight outside one charge be while retaining a reliable test? Compare its coherent-tail construction with a classical lottery and distinguish support from variance and mean energy.

The [alignment theorem](../science/phase_alignment.md) relaxes the exact source-clock phase promise. The rank-one witness handles a mixed coherent hypothesis, and the constructive receiver accepts a controlled band of excitations in the aligned signal basis using only joint charge sectors.
