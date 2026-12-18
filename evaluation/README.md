# Do broader design searches survive a second evaluator?

Two tests use the published choices without importing the optimizers. The evaluator was written after the original results were known. The challengers are new synthetic combinations, with shared assumptions and no physical measurements.

| System | Baseline | Broader search | Additional work |
| --- | --- | --- | --- |
| Suspension, 48 conditions | Worst score 2.382 with three roads | 1.881 with eight roads | 192 to 512 nominal score slots |
| Parallel cooling, 36 duty conditions | 36 violations | 8 violations | 12 to 24 design simulations |

The independent suspension calculation imposes unit body displacement, propagates the forces back to the road and scales the solution to each input. A continuous acceleration and tyre-load RMS calculation replaces sampled RMS. Refining the grip-deficit quadrature from 120 to 480 phases changed a score by at most 0.000119. The dense choice beat the fixed reference (2.066). Expanding the training set to 24 tyre models multiplied planned evaluation counts by 24 without improving either design. This result is specific to the design grid, load dependence and fixed slip.

The thermal test uses exact exponential temperature changes between duty transitions. Both branches have identical thermal masses, coefficients and initial temperatures. The second branch rises 90% as far as the first, which also fixes the temperature spread. The selected higher flow reduced violations but raised modeled pump work by 27 times at fixed restriction. Failures still reached 48.82 °C.

The counts describe the planned evaluation grid. They are neither elapsed time nor a cost comparison between different physics. The studies do not establish that autonomous optimization outperforms a conventional optimizer. Further work should compare equal-cost road sampling and variable flow under a common temperature constraint.

Run `python3.12 -I -S -B evaluation/run.py --verify` from the coordinator with the suspension and thermal projects alongside it. The [protocol](protocol.json) binds their inputs. The [result](result.json) retains each score and peak temperature.
