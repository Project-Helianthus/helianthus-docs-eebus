---
canonical_source: "Project-Helianthus/helianthus-docs-eebus:api/_candidate/eebus-remote-sources-v1.md"
owner_domain: "api"
license: "AGPL-3.0-only"
publication_status: "candidate"
claim_status: "evidence-backed"
source_class: "derived_inference"
evidence_ids: "EV-20260711-001"
hypothesis_status: "draft"
falsifier: "A trusted remote's watt-hour stays in watt-hours, a percent stays above 1, a consumption sample is stored negative, an unpaired remote is treated as trusted, or two units are joined without identification evidence or the operator's certification."
stable_navigation: "false"
search: "false"
sitemap: "false"
versioned_bundle: "false"
release_bundle: "false"
candidate_output: "true"
candidate_output_path: "api/_candidate/eebus-remote-sources-v1.md"
---

# Candidate remote eeBUS sources v1

## Status

This page states how a remote eeBUS device is a source: the actor this node
takes, the values it reads, and when the remote is the same asset as a native
one. Candidate status is the maturity level of this page. It is not a
condition on implementing or publishing the rule. The node's own entity role
stays CEM.

## Actors and use cases

The node takes the client actor below with every remote whose SHIP trust is
established (SHIP 1.0.1 section 13.4.4). A remote that is not paired is shown
with its SHIP state and has no trusted data flow.

| use case and version | actor this node takes | remote actor |
| --- | --- | --- |
| Monitoring of Grid Connection Point 1.0.0 | Monitoring Appliance | Grid Connection Point |
| Monitoring of Power Consumption 1.0.0 | Monitoring Appliance | Monitored Unit |
| EVSE Commissioning and Configuration 1.0.1 | CEM; discovery string `CEM` (section 3.2.2.1) | EVSE |
| EV Commissioning and Configuration 1.0.1 | CEM; discovery string `CEM` (section 3.2.2.1) | EV |
| EV Charging Electricity Measurement 1.0.1 | Energy Guard; discovery string `CEM` (section 3.2.2.1) | EV |
| EV State of Charge 1.0.0 RC1 | Monitoring Appliance; discovery string `MonitoringAppliance` (section 3.2.2.1) | EV |
| Visualization of Aggregated Photovoltaic Data 1.0.0 RC1 | Visualization Appliance; discovery string `VisualizationAppliance` (section 3.2.1.1) | PV System (`PVSystem`) |
| Visualization of Aggregated Battery Data 1.0.0 RC1 | Visualization Appliance; discovery string `VisualizationAppliance` (section 3.2.1.1) | Battery System (`BatterySystem`) |

For a trusted remote the node also takes the client actor of every command use
case the normative source record lists that the remote offers. The specification's own
mandatory, recommended or optional marking is the only selector. The node's
entity role remains CEM.

| command use case and version | client actor this node takes | remote server |
| --- | --- | --- |
| Limitation of Power Consumption 1.0.0 | Energy Guard | Controllable System |
| Limitation of Power Production 1.0.0 | Energy Guard | Controllable System |
| Coordinated EV Charging 1.0.1 | Energy Guard or Energy Broker, as that scenario names | EV |
| EV Charging Summary 1.0.1 | Energy Broker | EVSE |
| Optimization of Self-Consumption During EV Charging 1.0.1b | CEM | EV |
| Overload Protection by EV Charging Current Curtailment 1.0.1b | Energy Guard | EV |
| Incentive-Table based power consumption management 1.0.0 RC3 | CEM | Energy Consumer |
| Time of Use Tariff 1.0.0 | Energy Broker or Transmission Broker | CEM |
| Power Demand Forecast 1.0.0 | Energy Broker or Transmission Broker | CEM |
| Power Envelope 1.0.0 | Transmission Broker | CEM |
| Optimization of Self Consumption by Heat Pump Compressor Flexibility 1.0.0 | CEM | Compressor |
| Control of Battery 1.0.0 | CEM | Inverter |

## Coordinated EV Charging writes

The CEVC 1.0.1 document is dated 2019-07-01 on its cover. The
EEBUS catalog lists the revision under August 2021. Its runtime scenario 2
requires support for partial deletion from `timeSeriesListData` using
`timeSeriesId` and `timeSeriesSlotId` (§3.4.2). SPINE Protocol 1.3.0
§5.3.4.7.1 combines the selectors. When both select an identified slot,
the deletion affects that slot and preserves other slots and series. An
unfiltered write has a different scope. The representation of the remaining
parent after the final slot is removed is outside this contract. The SPINE
Resources 1.3.0 `TimeSeriesDataType` schema permits a record with no
`timeSeriesSlot` elements. The schema alone does not determine the receiver
state after deletion.

In curve data, CEVC Table 8 gives an omitted `timeSeriesSlotId` the
effective value zero. Preserve the native omission as evidence. CEVC
Table 7 bounds each series by its supplied `slotCountMax`. The table lists
1024 as a reference value. Table 10 describes the tariff limits on slots,
tiers, boundaries and incentives.

Group members in one restricted command stay in one requested operation.
Under SPINE Protocol 1.3.0 §5.3.4.2, a receiver executes a restricted write
only when it can complete it. A command may carry both a delete and a
partial filter. It applies the delete first. These rules describe receiver
admission and mutation order. Physical rollback and cross-device atomicity
are outside this contract.

Scenario 3 selects the incentive table by `tariffId`. CEVC Tables 9 and 11
permit interval lists without slot IDs when `slotIdSupport` is false or
omitted. With no slot IDs, an addressed tariff carries its interval list as
a whole. SPINE Resources 1.3.0 §§3.4.2.6 and 4.3.14.4.3 define optional
identifiers and forbid mixing numbered and unnumbered entries within an
incentive table. Switching between those forms replaces the list. An
unnumbered interval remains unnumbered in evidence and readback.

CEVC Table 11 requires nonoverlapping intervals and an end for the final
interval and for each interval followed by a gap. It permits other ends to
be omitted. Keep each explicit boundary distinct from its effective bound.
SPINE Resources 1.3.0 §4.3.14.4.3 describes when an omitted tier boundary
uses the adjacent tier's endpoint or represents an open end. Omission does
not delete a tier or establish a synthetic interval ID. See the [EEBUS
specification catalog](https://www.eebus.org/specifications/).

## Values

A watt-hour becomes joule: 1 Wh is 3600 J. A percent becomes a ratio from 0 to
1: 50 percent is 0.5. Grid active power follows the use case: consumption is
positive and production is negative when `positiveEnergyDirection` is `consume`
(Monitoring of Grid Connection Point 1.0.0; Monitoring of Power Consumption
1.0.0 [MPC-001]). Voltage is not signed by that energy direction. A read is
the direction of every measurement below. A write is declared only for a
command use case whose own clause marks the element changeable.

| use case | value | SemReg element | subject | unit conversion (Wh to J, percent to ratio 0–1) | sign rule |
| --- | --- | --- | --- | --- | --- |
| Monitoring of Grid Connection Point 1.0.0 | PV feed-in power limitation factor, `pvCurtailmentLimitFactor` | `infrastructure.limit.pv_curtailment_factor` | `resource.grid_connection` | percent to ratio | 0 to 100 percent |
| Monitoring of Grid Connection Point 1.0.0 | total active power, scope `acPowerTotal` | `infrastructure.power.pcc` | `resource.grid_connection` | watt | positive consumption |
| Monitoring of Grid Connection Point 1.0.0 | grid consumed energy, scope `gridConsumption` | `infrastructure.energy.import` | `resource.meter` | 1 Wh is 3600 J | import only; feed-in does not reduce it |
| Monitoring of Grid Connection Point 1.0.0 | grid feed-in energy, scope `gridFeedIn` | `infrastructure.energy.export` | `resource.meter` | 1 Wh is 3600 J | feed-in only; import does not reduce it |
| EV Charging Electricity Measurement 1.0.1 | phase active power, scope `acPower` | `evse.ac.active_power` | `resource.phase` | watt | consumption positive |
| EV Charging Electricity Measurement 1.0.1 | phase current, scope `acCurrent` | `evse.ac.current` | `resource.phase` | ampere | consumption positive |
| EV Charging Electricity Measurement 1.0.1 | charged energy, scope `charge` | `evse.energy.session` | `resource.charging_session` | 1 Wh is 3600 J | not an energy-direction sign |

For MGCP Scenario 1 [MGCP-011], qualify the addressed DeviceConfiguration
server on the paired Grid Connection Point end of the current SHIP connection.
The key description supplies `pvCurtailmentLimitFactor`, `scaledNumber` and
`pct`. The value must have the described key ID and come from that same
server feature. Accept the initial READ reply and later NOTIFY values, retaining
their source time and original decimal precision before converting percent to
ratio. The descriptor, data and communication requirements are in
[MGCP 1.0.0](https://www.eebus.org/specifications-media/) §3.2.2.2.2.1
(Table 23), §3.2.2.2.2.2 and §3.4.1.
MGCP 1.0.0 §3.2.2.1.1 allows both `GridConnectionPointOfPremises`
and a `CEM` entity in the declared `GridConnectionPoint` role. Preserve
the CEM entity address and rank its copied values as relayed. Treat its
source as a separate observation until identity evidence associates it
with the actual grid connection.

Values with no SemReg element yet stay native in the eebusreg namespace. They
are still converted when a later element is added, and they are not invented
here: Monitoring of Power Consumption totals and phase powers other than the
EVSE phase row; EV state of
charge and state of health (50 percent is 0.5) and travel range; the
aggregated photovoltaic and aggregated battery visualization values; incentive
costs and durations; and every command-use-case limit, failsafe, setpoint and
heartbeat that has no element on this page.

## Direction of aggregate PV and battery observations

The Visualization Appliance reads from the PV System in VAPD and the Battery
System in VABD. The system actor owns the aggregate. Its observations do not
identify a particular inverter or battery pack.

The [EEBUS source revisions][source-ledger] require knowing the applicable
convention (both use cases §2.6). VAPD 1.0.0 RC1 scenarios 2 and 3 use the
consumption-positive solution (§§3.4.2.4 and 3.4.3.4, Tables 7–8 and 15,
VAPD-004). VABD 1.0.0 RC1 scenarios 1–3 use it (§§3.4.1.4, 3.4.2.4 and
3.4.3.4, Tables 6–8 and 14, VABD-005). In these solutions the Electrical
Connection description identifies an AC supply with `powerSupplyType=ac` and
`positiveEnergyDirection=consume`. If the matched connection description is
present and omits the direction, the receiver reads it as `consume` by the
[SPINE Resources 1.3.0 Electrical Connection rule][spine-connection] (Table 63).
Preserve whether the direction was explicit or came from that default. An
explicit direction other than `consume` falls outside this documented
solution and remains native evidence.
The specifications describe other solutions as possible, so a scenario
announcement alone does not establish its sign convention. VAPD scenario 1
uses the generator convention for the nominal peak-power value (§3.4.1.4
and Table 6).

| Server actor and scenario | Reading | Direction evidence |
| --- | --- | --- |
| PV System 1 | Nominal peak power in W | Device Configuration key `peakPowerOfPvSystem`; no connection direction |
| PV System 2 | AC total power in W | Measurement linked to the AC connection |
| PV System 3 | AC total yield in Wh | Measurement linked to the AC connection |
| Battery System 1 | Aggregate charging/discharging power in W | Measurement linked to the AC connection |
| Battery System 2 | Cumulative charged energy in Wh | Measurement linked to the AC connection |
| Battery System 3 | Cumulative discharged energy in Wh | Measurement linked to the AC connection |
| Battery System 4 | Latest state of charge in percent | Measurement; no connection direction |

For each direction-bearing row, match the use case, actor, announced scenario
and Measurement description in the same addressed remote entity and active
connection session as the observation. On that entity, the Electrical
Connection parameter row references the measurement by `measurementId`. The
connection row in that Electrical Connection feature has the same
`electricalConnectionId` as the parameter row. Preserve the native feature
addresses and measurement, connection and parameter identifiers. A connection
row from a different feature or session, or a parameter tied to a different
measurement, cannot supply direction. An absent, conflicting or unmatched
association leaves the sign unqualified and the signed native reading
available.

The following examples use the consumption-positive solution. Keep the signed
input in native evidence when projecting a magnitude for a directional counter.
The semantic owner separately defines the destination IDs and accepted domains.

| Observation | Matching connection evidence | Interpretation |
| --- | --- | --- |
| VAPD scenario 3, yield −2 Wh | Parameter for this measurement references an AC connection marked `consume` | Production magnitude 2 Wh, or 7200 J |
| VABD scenario 3, discharge −3 Wh | Parameter for this measurement references an AC connection marked `consume` | Discharge magnitude 3 Wh, or 10800 J |
| VABD scenario 2, charge +4 Wh | Parameter for this measurement references an AC connection marked `consume` | Charged energy 4 Wh, or 14400 J |
| VAPD scenario 3, yield −2 Wh | Only a different connection is marked `consume` | Native −2 Wh; direction unqualified |
| VABD scenario 3, discharge −3 Wh | Matching AC description is present and omits direction | Default `consume`; discharge magnitude 3 Wh, or 10800 J |
| VABD scenario 3, discharge −3 Wh | Matching connection description is absent | Native −3 Wh; direction unqualified |

## Identity

A remote unit is its own asset. It is a contributor source of the native asset
only when matching identification evidence, such as the SKI a vendor gateway
exposes, or the operator's certification says so. Nothing else joins them. A
remote with no such proof stays a separate asset. An unpaired remote is shown
with its reported SHIP state and supplies no trusted data flow.

## Links to resources of another driver

The operator can name an entity of a paired device as the same thing as a
resource of another driver. The flag `-eebus-remote-links` takes a
comma-separated list; the runtime configuration member is `RemoteLinks`.
Each entry has one of two forms:

- `ski/entity-address:resource` links the entity;
- `ski/entity-address/phase:resource` links one phase of the entity.

`ski` is the SKI of the paired device. `entity-address` is decimal numbers
joined by dots, such as `1` or `1.2`. `phase` is one of `a`, `b`, `c`, `ab`,
`bc`, `ac`, `abc`, `neutral`, `ground` or `none`. `resource` is the identity
of the resource; it stands last because it can contain colons. A resource has
at most one link. An entry with another form or phase, and a second link to
the same resource, are refused.

A link takes effect together with an observation grant of the host for the
same resource. The eeBUS values are then a second source on that resource,
with the priority and freshness policy of the grant, and the linked entity has
no resource of its own. A fact that the grant does not name is not published
there. A link supplies values only: settings and operations of the eeBUS unit,
such as current limits, are not offered while it is linked. The level that is
supplied follows the kind of the linked resource. Charging sessions, and a
level of a linked entity that no link names, are not published.

Without the grant the entity keeps its own resources, also when only one of
several links of that entity lacks it. A grant without a link changes nothing.
Removing a link restores the own resources of the entity. After a restart that
adds a link, the retained own resources of the entity remain until the device
has reported again. An equal manufacturer name and serial number does not join
two units.

When the paired device disconnects, its contribution is withdrawn. With a
grant priority above the owner's, the source of the grant still keeps the
leading place and SemReg substitutes no lower source. A lower grant priority
keeps the owner's value authoritative during an outage.

The pairing status and the operator status report under `remote_links` the
state of the links, with a reason for each link or grant that is not in
effect.

| state | meaning |
| --- | --- |
| `linked` | the values are published on the resource; a reason says when the grant does not name every observed fact |
| `waiting` | link and grant exist and the values are not in effect: the owner does not offer the resource, the entity reports no level or several levels of its kind, the level is shared with an entity that is not linked, or the host did not accept the observation |
| `not_granted` | no observation grant names the linked resource, or the host offers no observation grants |
| `not_linked` | another link of the entity has no grant, or a grant names a resource that no link names |
| `level_not_linked` | the entity is linked and no link names this level |

## Unchanged surfaces

This page does not change the output pages, the normative source record, or
the inbound heating mapping.

## Vectors

| id | use case, actor and feature | synthetic input | expected outcome | clause |
| --- | --- | --- | --- | --- |
| `wh_to_joule` | EV Charging Electricity Measurement 1.0.1, Energy Guard, Measurement `charge` | 1 Wh | 3600 J | EV Charging Electricity Measurement 1.0.1 |
| `percent_to_ratio` | EV State of Charge 1.0.0 RC1, Monitoring Appliance, Measurement `stateOfCharge` | 50 percent | 0.5 | EV State of Charge 1.0.0 RC1 |
| `grid_curtailment_ratio` | MGCP 1.0.0, Grid Connection Point, DeviceConfiguration `pvCurtailmentLimitFactor` | same feature and key described as a scaled number in percent, reply or notification with 61.25 | exact 0.6125 on the grid connection | MGCP 1.0.0 [MGCP-011], Table 23 and §3.4.1 |
| `grid_consumption_positive` | Monitoring of Grid Connection Point 1.0.0, Monitoring Appliance, Measurement `acPowerTotal` | consumption sample, `positiveEnergyDirection` consume | stored positive consumption | Monitoring of Grid Connection Point 1.0.0 |
| `grid_production_negative` | Monitoring of Power Consumption 1.0.0, Monitoring Appliance, Measurement `acPowerTotal` | production sample | stored negative production | Monitoring of Power Consumption 1.0.0 [MPC-001] |
| `identity_without_proof` | remote unit, no feature | no identification evidence | separate asset | a remote stays its own asset without proof |
| `identity_with_proof` | remote unit, no feature | matching identification or the operator's certification | contributor of that native asset | identification evidence or the operator's certification |
| `unpaired_remote` | remote unit, no feature | SHIP trust is not established | reported SHIP state and no trusted data flow | SHIP 1.0.1 section 13.4.4 |
| `trusted_command_client` | Limitation of Power Consumption 1.0.0, Energy Guard, LoadControl | a trusted remote offers the use case | Energy Guard client with the specification M/R/O | Limitation of Power Consumption 1.0.0 |

## Open points

Where a listed value has no SemReg element yet, the element stays unknown.
Flexible Load / Smart Heater DHW and the Smart Grid Ready conditions use cases
are unavailable, and nothing on this page is taken from them.

[source-ledger]: ../../protocols/eebus-normative-source-ledger.md
[spine-connection]: ../../protocols/spine-resources-1.3.0.md
