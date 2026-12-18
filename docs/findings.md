# When does uncertainty change the preferred car design?

Road coverage changed the suspension choice. Adding tyre variants left the choice unchanged on this grid. Independent calculations retained that ordering and exposed the cost of more cooling flow.

[Independent evaluation](../evaluation/README.md) recomputes suspension response by inverse equilibrium and cooling by exact thermal propagation. Across 48 additional conditions the denser road design scored 1.881 against 2.382 for the sparse choice and 2.066 for the fixed reference. Across 36 cooling cases a higher fixed flow reduced violations from 36 to eight, with 27 times the modeled pump work. These are exploratory checks after seeing the initial results. The vehicle studies have no F1 calibration, regulatory assessment or physical qualification.

## ME-01 · Tyre identification

**24 → 1** retained force laws out of 75. Six extra readings narrowed the model set while alternative-law error grew from 396.46 to 475.66 N. Four public example files contained only zero rows. The benchmark therefore used generated forces.

Coefficient uncertainty does not cover an incorrect force law. No measured tyre fit was possible. Collect force, slip and load together and score alternative models before choosing manoeuvres.

[Report](https://github.com/alvarovillalbaa/tyre-mechanics/blob/50a812aa5dfb9e4be707c1e97b99d98262c7936f/studies/ME-01/README.md) · [Reference](https://github.com/alvarovillalbaa/tyre-mechanics/blob/50a812aa5dfb9e4be707c1e97b99d98262c7936f/studies/ME-01/reference/README.md) · [PR](https://github.com/alvarovillalbaa/tyre-mechanics/pull/1)

## ME-02 · Passive suspension

**22.06%** lower worst score on 60 extra challenges. The original optimization lost to the fixed reference. A denser road grid changed damping from 1,100 to 2,600 N·s/m at 28 kN/m. Expanding one tyre assumption to 24 models left both choices unchanged.

The chosen damper sits at the grid edge. A second calculation over 48 conditions supports the direction only within this model. Equalize computational budgets and test measured roads with a transient tyre formulation.

[Report](https://github.com/alvarovillalbaa/suspension-dynamics/blob/19c0d6da7839dd9fc0e5771ae09bf36d10578430/studies/ME-02/README.md) · [Followup](https://github.com/alvarovillalbaa/suspension-dynamics/blob/19c0d6da7839dd9fc0e5771ae09bf36d10578430/studies/ME-02/followup/README.md) · [PR](https://github.com/alvarovillalbaa/suspension-dynamics/pull/1)

## ME-03 · Aerodynamics and chassis

**0.048 mm** dynamic response error. A 45 ms lag cut mean absolute peak axle response error from 0.227 mm. Improved prediction did not change the setup selection.

Synthetic heave and pitch response without a calibrated racing vehicle or full aerodynamic model. Measure phase across ride height and frequency and test whether setup rankings change.

[Report](https://github.com/alvarovillalbaa/aero-chassis/blob/a4f310202b10759f7e0fc255e585374393ca1d3c/studies/ME-03/README.md) · [PR](https://github.com/alvarovillalbaa/aero-chassis/pull/1)

## ME-04 · Cooling and pump work

**16 → 5** thermal violations in 16 cases. Higher selected flow reduced violations but multiplied modeled pump work by 27. The separate 36-case evaluation still found eight violations.

A two-branch model with assumed heat and contact. Geometry choices require pressure and temperature measurements. Compare variable flow against the fixed setting at equal temperature compliance.

[Report](https://github.com/alvarovillalbaa/vehicle-thermal-systems/blob/f2ec3bb776c7f7e508fce8e2e742621dee86c1e0/studies/ME-04/README.md) · [PR](https://github.com/alvarovillalbaa/vehicle-thermal-systems/pull/1)

## ME-05 · Lightweight components

**17 mm** width selected by both methods. Preserving load phase and using independent peaks selected the same width at fixed area. The experiment found no geometry advantage for the richer history.

A cantilever and assumed damage law cannot establish component life. Use measured joint loads, material fatigue scatter and an independent mesh.

[Report](https://github.com/alvarovillalbaa/lightweight-structures/blob/9998c57a152df667d08a83523405eb78f0a73a0e/studies/ME-05/README.md) · [PR](https://github.com/alvarovillalbaa/lightweight-structures/pull/1)

## ME-06 · Braking and regeneration

**20 / 48** full blending cases meeting demand. Friction alone met 30 requests. Neither blend sustained full service in any of 16 dropout cases. Full blending recovered 57.23 versus 35.61 kJ with reserve limiting on 20 jointly successful cases.

Equal-speed prescribed events omit full vehicle stability, wear and road validation. Include measured actuator delay and maintain equal deceleration before ranking recovery.

[Report](https://github.com/alvarovillalbaa/regenerative-braking/blob/762662ba4a4917617d4047c58c343a89f6b8f302/studies/ME-06/README.md) · [PR](https://github.com/alvarovillalbaa/regenerative-braking/pull/1)

## ME-07 · Rotating machinery

**12 / 24** cases with critical speed in band. Both search rules chose the same support. Worst displacement grew from 30.36 to 61.88 µm under held-out conditions despite minimizing response.

Single-mode displacement cannot resolve bearing alignment, losses or service life. Constrain critical-speed separation and test flexible supports on independent vibration data.

[Report](https://github.com/alvarovillalbaa/rotating-machinery/blob/5e72de5cdf178d2fb563bdbb6b3a75e5c8d7ec78/studies/ME-07/README.md) · [PR](https://github.com/alvarovillalbaa/rotating-machinery/pull/1)

## ME-08 · Hybrid powertrains

**3.69%** modeled highway fuel saving with regeneration. On EPA schedules both selection rules picked 30 kW and tied at equal final battery energy. The fuel difference came from regeneration. The earlier synthetic cycles selected 40 kW.

Public speed traces drive an assumed vehicle with offline scheduling. The mild and severe screens have different demands. Evaluate a causal controller and measured efficiency maps with identical terminal charge.

[Report](https://github.com/alvarovillalbaa/hybrid-powertrains/blob/5f9f14a37180b069bf7a3f8d7de3173c178b8f14/studies/ME-08/README.md) · [Cycles](https://github.com/alvarovillalbaa/hybrid-powertrains/blob/5f9f14a37180b069bf7a3f8d7de3173c178b8f14/studies/ME-08/cycles/README.md) · [PR](https://github.com/alvarovillalbaa/hybrid-powertrains/pull/1)

## ME-09 · Energy-absorbing structures

**118.69 kN** worst peak within modeled stroke. Staging lowered the peak from 126.67 kN but exhausted stroke in 16 of 54 cases versus 15 for the uniform reference. That trade prevents a safety inference.

Collapse order is imposed and post-stroke response is absent. No occupant or intrusion prediction. Compare a measured force-displacement trace and model residual work after stroke exhaustion.

[Report](https://github.com/alvarovillalbaa/crashworthiness/blob/52cca2745717f13322464f9978bdfde0e57daf96/studies/ME-09/README.md) · [PR](https://github.com/alvarovillalbaa/crashworthiness/pull/1)

## ME-10 · Combustion thermodynamics

**2 / 9** variable-property violations at 11 to 1. The 10 to 1 reference had zero violations. The higher ideal efficiency of the 11 to 1 choice includes infeasible cases.

An ideal air-standard cycle omits chemistry, knock, gas exchange and wall losses. Check the heat-capacity law against reference gas data before adding reaction kinetics.

[Report](https://github.com/alvarovillalbaa/combustion-thermodynamics/blob/7a0a03211f978028e095eadc2f41c4e43b2765d1/studies/ME-10/README.md) · [PR](https://github.com/alvarovillalbaa/combustion-thermodynamics/pull/1)
