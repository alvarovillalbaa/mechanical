# Mechanical research

**When does uncertainty change the preferred car design?** Road coverage changed the suspension choice. Adding tyre variants left the choice unchanged on this grid. Independent calculations retained that ordering and exposed the cost of more cooling flow.

[Research questions](docs/research/suspension-choices/README.md) · [References](REFERENCES.md) · [Read the findings](docs/findings.md) · [Results explorer](docs/index.html) · [Versioned sibling manifest](research-workspace.json)

Open the HTML file locally for filtering and comparisons. The catalogue works offline. Linked reports on GitHub point to the reviewed commits.

## How the projects connect

ME-01 supplies tyre scenarios to ME-02. The coordinator independently tests ME-02 and ME-04. ME-03, ME-05 and ME-06 offer the next load, attitude and brake couplings. Connect ME-07 through ME-10 only after reconciling units, duty cycles and assumptions.

[Independent evaluation](evaluation/README.md) recomputes suspension response by inverse equilibrium and cooling by exact thermal propagation. Across 48 additional conditions the denser road design scored 1.881 against 2.382 for the sparse choice and 2.066 for the fixed reference. Across 36 cooling cases a higher fixed flow reduced violations from 36 to eight, with 27 times the modeled pump work. These are exploratory checks after seeing the initial results. The vehicle studies have no F1 calibration, regulatory assessment or physical qualification.

## Reproduce the checks

Place this coordinator and each listed repository in one directory as independent Git checkouts. Use CPython 3.12 from this coordinator. Review the pinned code in a trusted checkout before execution. These commands do not fetch, switch branches, install dependencies or capture new outcomes.

```sh
python3.12 -B field.py inventory
python3.12 -B field.py verify
python3.12 -B field.py replay
python3.12 -B field.py synthesis
python3.12 -E -S -B test_field.py
python3.12 -B catalog.py --verify
```

Append a repository name to `verify` or `replay` for one component. Full replay also runs the field evaluation. `run` is an alias for replay. Inventory is informational. Verification checks the declared files and reports local HEAD separately. Add `--strict` to require the exact Git revision as well. A matching revision does not certify every working file. Preserved local branches can legitimately differ from review branches. For a full release check, use clean sibling checkouts at the manifest revisions.

## Components and integration order

| Owner | Revision | Reviews | Checks |
| --- | --- | --- | --- |
| ME-01 · tyre-mechanics | [50a812aa5d](https://github.com/alvarovillalbaa/tyre-mechanics/tree/50a812aa5dfb9e4be707c1e97b99d98262c7936f) | [#1](https://github.com/alvarovillalbaa/tyre-mechanics/pull/1) | 2 replays |
| ME-02 · suspension-dynamics | [19c0d6da78](https://github.com/alvarovillalbaa/suspension-dynamics/tree/19c0d6da7839dd9fc0e5771ae09bf36d10578430) | [#1](https://github.com/alvarovillalbaa/suspension-dynamics/pull/1) | 2 replays |
| ME-03 · aero-chassis | [a4f310202b](https://github.com/alvarovillalbaa/aero-chassis/tree/a4f310202b10759f7e0fc255e585374393ca1d3c) | [#1](https://github.com/alvarovillalbaa/aero-chassis/pull/1) | 1 replays |
| ME-04 · vehicle-thermal-systems | [f2ec3bb776](https://github.com/alvarovillalbaa/vehicle-thermal-systems/tree/f2ec3bb776c7f7e508fce8e2e742621dee86c1e0) | [#1](https://github.com/alvarovillalbaa/vehicle-thermal-systems/pull/1) | 1 replays |
| ME-05 · lightweight-structures | [9998c57a15](https://github.com/alvarovillalbaa/lightweight-structures/tree/9998c57a152df667d08a83523405eb78f0a73a0e) | [#1](https://github.com/alvarovillalbaa/lightweight-structures/pull/1) | 1 replays |
| ME-06 · regenerative-braking | [762662ba4a](https://github.com/alvarovillalbaa/regenerative-braking/tree/762662ba4a4917617d4047c58c343a89f6b8f302) | [#1](https://github.com/alvarovillalbaa/regenerative-braking/pull/1) | 1 replays |
| ME-07 · rotating-machinery | [5e72de5cdf](https://github.com/alvarovillalbaa/rotating-machinery/tree/5e72de5cdf178d2fb563bdbb6b3a75e5c8d7ec78) | [#1](https://github.com/alvarovillalbaa/rotating-machinery/pull/1) | 1 replays |
| ME-08 · hybrid-powertrains | [5f9f14a371](https://github.com/alvarovillalbaa/hybrid-powertrains/tree/5f9f14a37180b069bf7a3f8d7de3173c178b8f14) | [#1](https://github.com/alvarovillalbaa/hybrid-powertrains/pull/1) | 2 replays |
| ME-09 · crashworthiness | [52cca27457](https://github.com/alvarovillalbaa/crashworthiness/tree/52cca2745717f13322464f9978bdfde0e57daf96) | [#1](https://github.com/alvarovillalbaa/crashworthiness/pull/1) | 1 replays |
| ME-10 · combustion-thermodynamics | [7a0a03211f](https://github.com/alvarovillalbaa/combustion-thermodynamics/tree/7a0a03211f978028e095eadc2f41c4e43b2765d1) | [#1](https://github.com/alvarovillalbaa/combustion-thermodynamics/pull/1) | 1 replays |

Review earlier evidence first where a project has two PRs. Check the downstream base after integrating a parent. Update pins only after reviewing the new evidence. Some older experiments rely on locally held sources. Historical publication records list the scope and any exclusions.

## Updating the field

Retain previous protocols, negative outcomes and first refusals. Add a successor in its owning project, rerun the portable checks, and update the reviewed revision, artifact digests and transfer checks together. Record all changed assumptions in the findings. Edit `docs/results.json` and run `python3.12 -B catalog.py` to regenerate the explorer.
