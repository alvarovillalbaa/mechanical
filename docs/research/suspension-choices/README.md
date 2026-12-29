# When does the suspension choice change?

## Questions and order

1. Does wider road coverage change the preferred damper when each search has the same number of evaluations?
2. Does the preference survive a grid extending beyond the prior boundary?
3. How sensitive is the ranking to alternative tyre models on measured road inputs?

## Hypotheses

Road coverage may influence the selected damping more than varying the tyre coefficients on the original grid. A reversal at equal computational cost or on an extended grid would challenge that interpretation.

## Reasoning

The [second evaluator](../../../evaluation/README.md) used different numbers of score evaluations. The [ME-02 findings](../../findings.md) also place the chosen damper at the edge of the tested grid. Both features could explain the observed difference.

## Method

Keep the existing [protocol](../../../evaluation/protocol.json) and [results](../../../evaluation/result.json) intact. Propose a separate comparison with equal budgets, fixed scoring and common challenges. Record whether each choice is interior or at a boundary before introducing new tyre assumptions.

## Evidence and status

The [earlier study](../../findings.md) changed the preferred damping when the road grid expanded. The independent check supports that ordering within its model. Matched budgets and measured inputs remain untested here.

[Sources](../../../SOURCES.md) · [Open checks](../../../GAPS.md)
