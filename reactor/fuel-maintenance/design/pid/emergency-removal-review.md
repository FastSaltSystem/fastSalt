# Empty Core — emergency use review

**Design proposal for review only.** Emergency use of Empty Core remains under review with no approved emergency procedure or assigned safety credit. The proposed indication does not command valves or establish shutdown.

## Proposed function

The assumed starting state is **Maintain Operation**, with fuel in the core and the maintenance storage compartments indicated empty. An empty indication allows for some residual inventory. It does not establish available capacity.

The owner proposes evaluating the bulk core-to-storage transfer concept for emergency removal. The [original source](fuel-maintenance.toml) calls that transfer “Remove fuel” in `owner_states.remove_fuel`. [Sheet 3](outputs/current/FS-FM-003.svg) calls it **Empty Core**. The separate **Remove Fuel** row describes a metered withdrawal from R1/R2. Sheet 4 records emergency use as a review question under Empty Core.

## Proposed evidence of transfer

The proposal pairs two observations for each corresponding circuit. Both observations need review against the capabilities of the instruments on [Sheet 4](outputs/current/FS-FM-004.svg).

| Observation the owner wants | What remains unresolved |
| --- | --- |
| Sustained gas indication at the transfer-line high point | US reports local liquid presence, absence or unknown. Its ability to identify gas reliably has not been demonstrated. Signal loss is unknown. A local reading cannot establish how much fuel remains in the core. |
| The receiving compartment contains the expected quantity of fuel | LT measures level. The relationship between level and received inventory, including starting inventory and measurement uncertainty, remains unverified. |

Agreement between the two observations is a candidate indication for assessment. It does not establish that the transfer is complete, that the core is empty or that the reactor is shut down. Missing, conflicting or invalid readings leave the assessment inconclusive.

## Questions for the safety review

- What evidence would distinguish a completed transfer from a partial or interrupted one? How would the assessment account for different outcomes among the 18 circuits?
- Can the instruments support the proposed interpretation under the emergency conditions being considered?
- What independent evidence establishes the remaining core inventory, shutdown margin and continued cooling of the core and stored fuel?

Initiation, termination, response to failed or conflicting indications, and the subsequent safe state remain unresolved. No hold duration, target level, automatic transition to Maintain Storage or operator response is assigned here.

The [IAEA guidance on operating procedures](https://nucleus.iaea.org/sites/nss-oui/Published%20Collections/m_ab77e0b2-8414-43bb-b9f9-93e6acf32133/m_ab77e0b2-8414-43bb-b9f9-93e6acf32133__5_0.Html) describes the separate plant-specific verification and validation work needed for operating procedures.
