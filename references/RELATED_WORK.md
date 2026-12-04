# Related work

## Symmetry in quantum hypothesis testing

Hiai, Mosonyi and Hayashi study error exponents when measurements are restricted by a group action. Their Example 6.2 uses circle symmetry to give a pure-versus-invariant example in which the symmetric error exponent is smaller than it is for unrestricted testing. They establish the relevance of twirling and charge sectors to this problem. Their example uses an equatorial pure hypothesis and a diagonal hypothesis with different populations in general. Here the hypotheses share the same populations and a disposable aligned clock supplies the only asymmetric auxiliary resource. The result characterizes how its charge span restores the ideal rate. [Primary source](https://arxiv.org/abs/0904.0704)

The unrestricted asymptotic benchmark is a pure-state specialization of the quantum Chernoff bound. The [threshold proof](../science/threshold.md) also obtains this benchmark directly from a projection and the fidelity bound. The [receiver](../science/receiver.md) uses Holevo–Helstrom discrimination and the Fuchs–van de Graaf inequality in each finite sector. The selected anchor locates these results in one reference. [Quantum Chernoff bound](https://arxiv.org/abs/quant-ph/0610027) · [Watrous, Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

Ahmadi, Jennings and Rudolph formulate measurement restrictions and reference apparatuses using the Wigner–Araki–Yanase theorem and the resource theory of asymmetry. Their finite-reference discrimination model gives relevant context for the adjacent-clock coherence sum and sine profile. The many-copy frontier here is a different optimization in which the outcome is mandatory and the full symmetric error exponent is charged. [Primary source](https://doi.org/10.1088/1367-2630/15/1/013057)

Bartlett, Rudolph and Spekkens describe how phase references, group twirls, and superselection rules lead to relational measurements. Bartlett, Rudolph, Spekkens and Turner study reference degradation under repeated measurements. In the present model a single reference may be consumed by a collective test of an entire batch. [Reference frames and superselection](https://arxiv.org/abs/quant-ph/0610030) · [Reference degradation](https://arxiv.org/abs/quant-ph/0602069)

## Related reference tasks

[Finite-Phase-Reference-Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff) treats two pure phase labels, growing batches at fixed charge span, and conditional return of the reference. It supplies closely related sector methods and reaches polynomial error laws. The present diagonal alternative has no private phase label. It gives a positive unassisted exponent whose restoration by a growing clock requires a new bound.

[Quantum-Heralded-Phase-Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference) studies conclusive phase labels and reuse, starting with a fixed signal count and a growing ladder. [Quantum-Coherence-Reuse](https://github.com/GoGoKo699/Quantum-Coherence-Reuse) measures the mean energy of a reference used to prepare coherent outputs with product-state return in trace distance. [Loss-Limited-Quantum-Phase-Reference](https://github.com/GoGoKo699/Loss-Limited-Quantum-Phase-Reference) quantifies single-signal local Fisher information after reference loss. The pure-versus-dephased exponent separates the present clock resource from the phase-label, state-preparation and estimation settings.

The new comparison concerns the threshold in charge span, the rate at finite span per copy, and its sharp approach to the unrestricted exponent. These claims use the same basic symmetry and state discrimination tools alongside the collision program and the [Bellman equation](../science/bellman.md).
