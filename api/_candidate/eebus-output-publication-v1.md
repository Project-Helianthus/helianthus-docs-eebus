---
canonical_source: "Project-Helianthus/helianthus-docs-eebus:api/_candidate/eebus-output-publication-v1.md"
owner_domain: "api"
license: "AGPL-3.0-only"
publication_status: "candidate"
claim_status: "evidence-backed"
source_class: "derived_inference"
evidence_ids: "EV-20260711-001"
hypothesis_status: "draft"
falsifier: "A reviewed eeBUS output withholds a lens-admitted heating, battery, grid-connection or meter resource, merges a meter into the grid connection, or converts a watt limit with other active phases or another voltage order than its Writes section, or refuses it for a missing voltage, and the owning check accepts that output."
stable_navigation: "false"
search: "false"
sitemap: "false"
versioned_bundle: "false"
release_bundle: "false"
candidate_output: "true"
candidate_output_path: "api/_candidate/eebus-output-publication-v1.md"
---

# Candidate eeBUS output publication v1

## Status and scope

This page is the 0.7 publication rule for an eeBUS output. It states which
resources are published and which use cases are announced. It does not add a
lens, an element, or a switch.

The output is active when the eeBUS runtime is already enabled.
There is no new switch.

Candidate describes this page's maturity. The publication rule can be implemented
and applied while this page remains in the candidate collection. The page stays
outside stable navigation, search, the sitemap, and versioned and release bundles.

Protocol text stays in `protocols/`. This page cites lens identifiers from
[the output-binding contract](eebus-output-binding-contract-v1.md).

Issue
[helianthus-docs-eebus#186](https://github.com/Project-Helianthus/helianthus-docs-eebus/issues/186).
Issue
[helianthus-docs-eebus#189](https://github.com/Project-Helianthus/helianthus-docs-eebus/issues/189).

## Power-limit timer dispatch

The [candidate runtime change](https://github.com/Project-Helianthus/helianthus-eebusreg/pull/332)
routes power-limit timer transitions through the same retained setting owner as
a peer write. When a previously applied limit expires, the output requests a
release. On heartbeat loss, it requests the configured failsafe limit. A
transition out of failsafe can release a setting the runtime owns. Timer expiry
does not require another peer message. LPC v1.0 §2.3.2 and Table 1 describe
these protocol transitions for consumption.
[EEBUS LPC v1.0](https://www.eebus.org/wp-content/uploads/2023/04/EEBus_UC_TS_LimitationOfPowerConsumption_V1.0.0_public.pdf)

For production, the candidate uses the existing LPP state machine and wire
sign convention.

Inbound SPINE limit writes keep their finite approval deadline. The local
timer path uses the setting owner's cancellable in-process invocation and the
current retained input to check owner identity. It creates no invocation
deadline from an eeBUS protocol timer. If the owner was not contacted, the
desired transition can be carried to a replacement input for the same owner.
If contact may have occurred, the request is not automatically repeated.
Synthetic owner tests exercise dispatch and cancellation. Physical application
and readback are unverified.

## Evidence class

Proven. Discovery follows SHIP 1.0.1 §7, and the SPINE device type follows SPINE Resource Specification 1.3.0 Table 353 or SPINE Protocol Specification 1.3.0 §7.1.1.1.
That discovery page is the SHIP and SPINE overview already published in this
repository.
`EV-20260711-001` supports the publication boundary only.

Hypothesis. The actor selection and the announcement rule are this candidate.
No implementation in this repository has exercised them.

Unknown. The mandatory elements of the use cases other than the vehicle use cases are not enumerated on this page.
Whether a trusted remote already announces Energy Guard is not known here.

None of these classes is a device qualification.

## Published resources

Publish every lens-admitted inverter, PV string, charger, battery, heating, grid-connection and meter resource.
A heating resource is published.
A battery resource is published.
A lens-admitted resource is one entity of this output (CID-1).
A meter resource is its own SubMeterElectricity entity beside the grid connection and is never merged into it.
The EVSE total is the SemReg member sum of one cut and is marked derived.
The node serves the heartbeat Limitation of Power Production V1.0.0 [LPP-031] defines.
The EVSE operating state is a declared mapping from the EVSE statuses.

A charger resource is the EVSE entity. A thermal value of a heating zone, hot water or system outdoor sensor is a feature value of its SemReg element in kelvin.

An input-dimension fact is not a string (CID-4).
A PV String entity is a child of the Inverter only through a cited contains instance (TRV-1).

Admitted inverter elements are inverter AC measurements, apparent power, reactive power, line-to-line voltage, energy, temperature and operating state.
`pv.operation.set_active_power_limit` is admitted in watts.
String-dimension DC quantities are admitted.
Inverter apparent power, inverter reactive power and line-to-line voltage are admitted.
The admitted charger operation is `evse.operation.set_allocated_current`.
Canonical units are SI.

## Advertisement and entities

SHIP 1.0.1 §7 prints no fixed number of advertisements.
The SPINE device type is a standard type of SPINE Resource Specification 1.3.0 Table 353 or a vendor-specific type matching SPINE Protocol Specification 1.3.0 §7.1.1.1.
A second advertisement that meets SHIP 1.0.1 §7 is accepted.
A second service that meets SHIP 1.0.1 §7 is accepted.
The node keeps one CEM entity.
The published entities include Inverter, a PV String child of that Inverter, EVSE, Battery, heating, the grid connection and a distinct meter.
Where a use-case clause prints no device type for the role this node takes, that device type stays unknown.

A use case that forbids that device type is not announced, and the loss names the prohibition.

## Actors this node takes

The actor Inverter of Monitoring of Inverter V1.0.0 is taken on entity type Inverter.
The actor PV String of Monitoring of PV String V1.0.0 RC4 is taken when a cited PV String sits beneath its inverter and PV hierarchy and has admitted DC power, current, and voltage values.
The actor Inverter is the Controllable System of Limitation of Power Production V1.0.0.
The actor EVSE of EVSE Commissioning and Configuration V1.0.1 is taken.
The actor EVSE is the Monitored Unit of Monitoring of Power Consumption V1.0.0.
The actor Inverter is the Monitored Unit of Monitoring of Power Consumption V1.0.0.
The actor Battery of Monitoring of Battery V1.0.0 is taken.
The HVAC monitoring actors of HVAC Temperature V1.0.0 and HVAC System Function V1.0.0 are taken.
The read-only temperature path announces scenario 1 of Monitoring of Room Temperature, Monitoring of DHW Temperature and Monitoring of Outdoor Temperature V1.0.0 on the corresponding HVACRoom, DHWCircuit and OutdoorTemperatureSensor actors.
The room uses its own admitted room air temperature within the heating circuit or zone hierarchy. The DHW circuit and outdoor sensor use their own admitted temperature observations. Each measurement is converted from kelvin to degrees Celsius for SPINE.
When a cut is partial or lists omitted sources, a reading absent from that cut retains its prior value. An explicit unknown, or absence in a complete cut with no omitted sources, removes the temperature announcement and records the missing element where the entity is still admitted. The temperature path announces only its read-only temperature use case.
The DHWCircuit actor announces scenario 1 of Monitoring of DHW System Function V1.0.0 independently of its temperature announcement.
The circuit's admitted `thermal.mode.dhw_supported` set must provide at least two of `auto`, `on`, `off` and `eco`. Its admitted `thermal.mode.dhw` must select exactly one of those supported modes. Both elements belong to that circuit's `thermal.dimension.dhw` scope.
The read-only HVAC feature publishes the function and mode descriptions, the supported-mode relation and the current operation mode. This follows Monitoring of DHW System Function V1.0.0 §2.3.1.1 and §3.2.2.2, tables 9–12.
A partial cut that omits an element retains its last admitted value. Explicit invalidation or loss in a complete covered cut withdraws mode monitoring if the required state can no longer be filled.
The same DHWCircuit adds scenario 2 when scenario 1 still qualifies and an observed `thermal.dhw.one_time_overrun` belongs to that exact circuit. The HVAC feature reads a `oneTimeDhw` overrun linked to the circuit's system-function ID and exposes the function's overrun-active flag. Loss of that observation withdraws scenario 2 and its values while qualified mode monitoring continues. Peers have read-only access.
An eligible live `finished` transition is notified once using the same overrun ID. It requires the same source binding, generation and clock epoch as the preceding admitted observation. A captured, resynced, stale or already delivered observation does not issue a completion notification. After a normal finish, an addressed read returns `inactive` without a second inactive notification.
This follows Monitoring of DHW System Function V1.0.0 §2.3.2 and DHW Circuit tables 12–14. The [thermal semantic pack](https://github.com/Project-Helianthus/helianthus-docs-semantic/blob/12f0ffd926fc8712d559ce7903d0bddd5fcd1443/api/v1/packs/thermal-hvac-v1.md#one-time-dhw-overrun-scope) owns the exact circuit observation.
The HVACRoom actor can also announce scenario 1 of Monitoring of Room Heating System Function V1.0.0 and Monitoring of Room Cooling System Function V1.0.0 independently. It uses the room's own `thermal.room.mode_zone` and `thermal.room.mode_zone_cooling` selected modes with their corresponding `_supported` lists at `thermal.dimension.room`.
Each function needs at least two admitted supported modes and a current mode in its supported list. A room with both qualified functions exposes them through the same HVAC feature with separate function and mode references. This follows the respective V1.0.0 specifications §2.3.1.1 and §3.2.2.2, tables 8–11.
A partial cut with the room's parent evidence omitted can update the existing room's observations without changing its address. An explicit conflict between parents does not qualify monitoring beneath one of them.
Losing a qualified function withdraws that function's announcement and values. The other room function and the room temperature follow their own admitted evidence. DHW overrun remains outside scenario 1.

The actor Grid Connection Point of Monitoring of Grid Connection Point V1.0.0 is taken.
The actor EVSE is the Controllable System of Limitation of Power Consumption V1.0.0.
A heat-pump terminal unit takes the Controllable System actor for the addressed LPC peer limit path described below.

The local CEM takes Energy Guard of a limitation use case only while no trusted remote already announces Energy Guard for that use case.
The CEM entity is never the Controllable System of one device.
The CEM entity is never the Monitored Unit.
A CEM-located Controllable System represents every device that CEM controls, not the CEM's own power.

GridGuard is not an entity of this node.

### Configure room heating mode

The same HVACRoom uses its existing HVAC feature and heating function ID for Configuration of Room Heating System Function V1.0.0, scenario 1. The room must have a fresh observed mode, at least two supported modes from `auto`, `on`, `off` and `eco`, and exactly one current route to `thermal.room.operation_set_zone_mode` on that room. Only the heating function's current mode is changeable. Configuration is withdrawn when the room loses its route or qualifying modes. Qualified monitoring continues with the remaining observations.

An addressed HVAC client writes one selected mode to the heating function in a SPINE partial write without selectors or elements. The scenario discourages binding and does not require it. The driver dispatches the same room's setting with the original native approval deadline. Unknown modes, cooling and loss of the route are rejected. The result acknowledges the owner's response. The published mode changes when the owner supplies a new observation.

This follows Configuration of Room Heating System Function V1.0.0 §2.3.1, §3.4.1 and Tables 7–13. Managed serving coverage is tracked in [eeBUS registry #362](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/362).

### Configure room cooling mode

Configuration of Room Cooling System Function V1.0.0, scenario 1, uses the room's existing cooling HVAC function and mode IDs. It requires the fresh observed `thermal.room.mode_zone_cooling`, its admitted supported modes, and exactly one current room-specific route to `thermal.room.operation_set_zone_cooling_mode`. Two to four supported modes come from `auto`, `on`, `off` and `eco`. The heating function retains its own route and write access.

An addressed HVAC client sends a partial write without selectors or elements and selects one of the cooling function's supported modes. This scenario discourages SPINE binding and does not require it. The original native approval deadline bounds the dispatch, and owner observations supply the read value. Loss of the cooling route or its qualifying modes withdraws cooling configuration. Qualified monitoring and any admitted heating configuration remain available.

This follows Configuration of Room Cooling System Function V1.0.0 §2.3.1, §3.4.1 and Tables 7–13. Managed serving coverage is tracked in [eeBUS registry #364](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/364).

### Configure room heating temperature

Configuration of Room Heating Temperature V1.0.0, scenario 1, uses the room's
Setpoint and HVAC server features. Setpoint descriptions, constraints and
values use the same `setpointId` for one room. The HVAC
`hvacSystemFunctionSetpointRelationListData` identifies that room's heating
function and supported operation mode, and refers to the setpoint IDs from the
Setpoint feature. A number recurs independently on another room. The
relationship describes the offered setpoints. It does not expose the device's
current `auto` selection.

A room offers one to four setpoints and at least two operation modes. If the
room supports `auto`, it relates that mode to one to four setpoints. Offered
`on` and `eco` modes each relate to exactly one. An offered `off` mode can
have zero or one. Several modes can reference the same setpoint. A complete
relationship requires all mandatory lists and references to agree for the same
room and heating function. If a necessary reference is lost or unresolved,
withdraw the affected configuration until it qualifies again.

Each setpoint has its own minimum and maximum. The room provides a step size
when it supports discrete increments and rounds values that do not match an
advertised step. An addressed partial write selects one existing `setpointId`
and carries the new scaled value in `setpointListData`. The client subscribes
to the relevant server features. Scenario 1 discourages binding. Publish the
observed setpoint value separately from the write result, including when
the device reports a rounded value.

Source is CRHT V1.0.0 §2.3.1, §3.4.1 and Tables 6–10, identified in the
[eeBUS normative source ledger](../../protocols/eebus-normative-source-ledger.md).
The [semantic contract](https://github.com/Project-Helianthus/helianthus-docs-semantic/blob/main/api/v1/packs/thermal-hvac-v1.md#room-heating-setpoint-identity)
defines the generic addressed setpoint and effect. Managed serving coverage is
tracked in [eeBUS registry #227](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/227).

### Configure room cooling temperature

Configuration of Room Cooling Temperature V1.0.0, scenario 1, uses the room's
Setpoint and HVAC server features. The HVAC
`hvacSystemFunctionSetpointRelationListData` identifies the cooling function
and operation-mode IDs that Monitoring of Room Cooling System Function
publishes for that room. Its setpoint references resolve within the room's
Setpoint feature. A room has at most one server feature of each of these
types, so both heating and cooling configuration use the same features when
available. A setpoint ID identifies one record within that Setpoint feature.

Cooling uses the [same setpoint and mode cardinalities](#configure-room-heating-temperature)
as heating. The Setpoint description uses `roomAirTemperature` and the
measurement ID from Monitoring of Room Temperature, if present. Where that
use case is absent, the room assigns the measurement ID. The offered
`auto` setpoints do not indicate which one the room has selected.

The Configuration Appliance discovers the relevant addresses and subscribes
to the Setpoint and HVAC server features. Scenario 1 discourages binding.
The client can read the descriptions, constraints, values and mode
relationships. A partial write addresses one existing cooling setpoint by
`setpointId` and supplies both the value number and scale. The room reports
the observed value separately from the write result and rounds according to
its advertised step when one applies. Loss of a required observation,
relationship or current owner route withdraws cooling configuration while
remaining qualified functions stay available.

Source is CRCT V1.0.0 §2.3.1, §3.4.1 and Tables 6–10, identified in the
[eeBUS normative source ledger](../../protocols/eebus-normative-source-ledger.md).
Managed serving coverage is tracked in
[eeBUS registry #227](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/227).

### Configure DHW temperature

Configuration of DHW Temperature V1.0.0, scenario 1, uses the Setpoint and
HVAC servers on the exact DHW Circuit. Descriptions, constraints and values
use the circuit's Setpoint record IDs. The HVAC
`hvacSystemFunctionSetpointRelationListData` links those records to
the DHW function and operation modes from Monitoring of DHW System Function.
A DHW circuit uses the [same setpoint and mode cardinalities](#configure-room-heating-temperature)
as a heating room. A shared record can be offered in multiple modes.
The observed relationship does not expose the selected `auto` setpoint.

The Setpoint description uses `dhwTemperature`. Its measurement ID matches
Monitoring of DHW Temperature when the circuit publishes that use case.
Otherwise the circuit assigns the measurement ID. The Configuration
Appliance discovers the circuit's features and subscribes to both
relevant servers. Scenario 1 discourages binding.

The client reads the descriptions, constraints, values and mode relationships.
A partial write addresses one existing `setpointId` and supplies the value
number and scale. Each record supplies its minimum and maximum. The circuit
provides a step when it supports discrete increments and rounds to that step
when needed. A write acknowledgement does not change the observed value.
If the circuit loses a necessary relationship or current owner route, withdraw
the affected configuration. The circuit's other qualified functions retain
their own coverage.

Source is CDT V1.0.0 §2.3.1, §2.4.1, §3.4.1 and Tables 6–10, identified in the
[eeBUS normative source ledger](../../protocols/eebus-normative-source-ledger.md).
Managed serving coverage is tracked in
[eeBUS registry #227](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/227).

### Configure DHW system function

Configuration of DHW System Function V1.0.0 uses the HVAC server on the
addressed DHW Circuit. A DHW Circuit that offers the use case supports at
least one of scenario 1 (set operation mode) and scenario 2 (start one-time
loading). Scenario 3 (stop one-time loading) is optional for the circuit.
For the Configuration Appliance, scenarios 1 and 2 are mandatory and
scenario 3 is recommended.

Scenario 1 exposes the `dhw` system function, two to four supported operation
modes drawn from `auto`, `on`, `off` and `eco`, and their relation to that
function. A partial write addresses its `systemFunctionId` and carries an
existing related `currentOperationModeId` in `hvacSystemFunctionListData`.
The circuit exposes `isOperationModeIdChangeable` as true where scenario 1
is offered.

Scenarios 2 and 3 use the circuit's described `oneTimeDhw` overrun and
relate it to the affected DHW system function. A partial write addresses
that `overrunId` in `hvacOverrunListData` and requests `active` to start or
`inactive` to stop. `running` and `finished` are observed states. The server
may notify `finished` immediately after completion and then changes the
status to `inactive`. A write result is distinct from the observed mode or
overrun status. The server also exposes the affected function's
`isOverrunActive` flag while it serves either loading scenario.

The Configuration Appliance discovers the relevant addresses and subscribes
to the HVAC server. Each scenario discourages binding. Configuration of DHW
Temperature, if offered, uses the same DHW Circuit. Monitoring of DHW System
Function may also be offered on that entity.

Source is CDSF V1.0.0 Table 1, §2.4, Tables 8–14 and §3.4, identified in the
[eeBUS normative source ledger](../../protocols/eebus-normative-source-ledger.md).
Managed serving coverage is tracked in
[eeBUS registry #227](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/227).

## Announcement and loss

A use case is announced only when every mandatory scenario can be served from admitted elements of that resource.
Otherwise the use case is not announced, and the loss names each missing element.
Where a mandatory element is cited as absent, the loss names it (LRS-3, TGT-3).
A partial resource stays partial. Missing elements are not invented.
Both limitation use cases of a charger or an inverter also need a failsafe limit from one of the sources under [Failsafe values](#failsafe-values).

Limitation of Power Consumption V1.0.0 is announced on the EVSE entity when the allocated-current operation is admitted for that resource and the host accepts limits, and the node serves the heartbeat Limitation of Power Consumption V1.0.0 [LPC-031] defines; each scenario keeps the specification's own mandatory, recommended or optional marking.
The heat-pump candidate uses the existing LPC facade for addressed peer writes.
Its terminal unit is selected by the composition lens and identified from its own promoted `thermal.configuration.ac_type` in the thermal lens on the same cut.
With runtime output enabled and no overlap, the unit announces LPC when its own qualified capability admits `energy.operation.set_consumption_limit` and exactly one setting route matches that capability (LRS-5, AUT-3).
A missing or ambiguous route reports `heating consumption-limit operation unknown` on the eeBUS output and marks any previous announcement unavailable.
This candidate describes the addressed limit path. Heat-pump timer-controller and full LPC scenario coverage are outside its scope.

An EV actor is announced when the SemReg elements its use case requires are present.
The node presents the EV actor of each charging use case wherever SemReg has its elements.
Overload protection, self-consumption during charging, and charging electricity measurement name the actor EV.

Two overlapping writes are the existing conflict loss.

## Writes

A mapped write is published only where that resource's own capability admits the operation (LRS-5, AUT-3).
A production-limit write is mapped only through `pv.operation.set_active_power_limit` when that operation is admitted for that resource.
A production-limit write is not mapped to the system export operation.
A consumption-limit write is active power.

An addressed LPC scenario 1 peer write from Energy Guard uses the route's typed active power in watts, activation state and optional duration.
An absent duration stays absent.
The native SPINE write approval deadline bounds both dispatch and the host operation.
The binding declines writes with a missing or elapsed approval deadline.

The only admitted charger write is allocated current.
A consumption-limit write on the EVSE entity is applied through `evse.operation.set_allocated_current`.
Amperes = the limit in watts / the sum of the phase voltages of the active phases, rounded down to a whole ampere and capped at the station's configured current where the station publishes one.

A phase carries current while its measured current is above zero.
The active phases are the phases that have carried current in the charging session; with none yet, every phase with a voltage.
Where the charging station publishes no connection state, carried phases are counted from the moment the consumption limit became effective.
A phase that a car draws on for the first time joins the active phases with its measurement, so a draw above the limit lasts at most one conversion cycle.

Each active phase takes the first voltage of this order:

1. the measured voltage of the charging station;
2. the measured voltage of the one other source for these phases;
3. the nominal voltage of the use case, 230 V (IEC 60038), marked as declared.

The one other source is a source other than the charging station that measures the voltage of these phases; with no such source, or with more than one, the order goes on to the nominal voltage.
A voltage reading of zero or less is not a measured voltage.
A nominal voltage is not a measured phase voltage.
So every phase of the connector has a voltage, and a missing voltage is no reason for a negative acknowledgement.

Example: a one-phase car rests on a three-phase charger after it drew on one phase in this charging session; a limit of 3000 W keeps the current of one phase, 3000 / (1 × 230), rounded down to 13 A at 230 V.
Before any phase has carried current, all three phases of that charger are active: 3000 / (3 × 230) gives 4 A, below 6 A, and charging pauses.

While a consumption limit is effective, the allocated current is recomputed from each new measurement of phase current, measured voltage or configured current.
The lowest current is the station's published minimum charging current, otherwise the highest vehicle minimum current of the active phases, otherwise 6 A (IEC 61851-1 Annex A).
A result below the lowest current pauses charging: allocated current 0 A.
A consumption limit is answered with a negative acknowledgement when the charger does not have exactly one connector, and when there is no active phase.
A car that has drawn no current yet is no missing input, since every phase with a voltage then counts.
The effective limit follows section 2.2 of the use case. A deactivated or expired limit releases the charger to the configured current.
Unit conversion is display-only. The watt-to-ampere computation of a consumption limit is a control rule, not a unit conversion.
A production-limit write on the Inverter entity is handed to the host and applied through `pv.operation.set_active_power_limit` in watts, with no conversion. Its effective limit follows the state machine of Limitation of Power Production V1.0.0.

### Failsafe values

A charger and an inverter need a failsafe limit for their limitation use case.
It comes from the first of these sources that the resource has:

1. the failsafe limit that the device publishes;
2. the nominal maximum that the device publishes;
3. for a charger, its configured current on its connector phases at the declared 230 V (IEC 60038);
4. the flag `-eebus-power-limit-fallbacks`, with entries of the form `direction:watts:resource`.

Without any of these sources the resource does not announce the limitation use case, and the loss names the missing value and the flag.
The monitoring use cases of that resource stay.
A failsafe value that the Energy Guard writes is stored and takes the place of the source.
A stored value does not stand in for a missing source.
The failsafe duration minimum starts at 2 hours; a duration that the device publishes within 2 to 24 hours takes its place.

## Vehicle

The driver serves a vehicle as an EV entity nested under its EVSE, with the actor EV.
It publishes these use cases.
M, R and O are the mandatory, recommended and optional marking of a scenario.

| use case | announced version | scenarios |
| --- | --- | --- |
| EV Commissioning and Configuration | 1.0.1 | 1 M connect, 2 M communication standard, 3 M asymmetric charging, 4 R identification, 5 R manufacturer data, 6 R charging power, 7 R sleep mode, 8 M disconnect |
| EV Charging Electricity Measurement | 1.0.1 | 1 R current per phase, 2 O active power per phase, 3 O session energy |
| EV State of Charge | 1.0.0 RC1 | 1 M state of charge, 2 O battery capacity, 3 O state of health, 4 O travel range |
| Overload Protection by EV Charging Current Curtailment | 1.0.1 | 1 M allocated current per phase, 2 M Energy Guard heartbeat, 3 M Energy Guard diagnosis |
| Optimization of Self-Consumption During EV Charging | 1.0.1 | 1 M recommended current per phase, 2 M CEM heartbeat, 3 M CEM diagnosis |
| Coordinated EV Charging | 1.0.1 | 1 R energy demand, 2 M maximum-power curve, 3 M incentive table, 4 M charging plan, 5 M Energy Guard heartbeat, 6 M Energy Broker heartbeat, 7 M Energy Guard diagnosis, 8 M Energy Broker diagnosis |

A vehicle use case is announced when every mandatory scenario can be served.
EV Charging Electricity Measurement has no mandatory scenario and is announced when at least one scenario can be served.
Electricity measurement, overload protection, self-consumption and coordinated charging are withdrawn when they no longer qualify.

A manager reads these values of the car:

| value | SemReg element | published as |
| --- | --- | --- |
| communication standard | `evse.session.communication_standard` | device configuration key |
| asymmetric charging | `evse.session.asymmetric_charging` | boolean device configuration key |
| identification | `evse.vehicle.identifier` | EUI-48 or EUI-64 identification |
| manufacturer data | `evse.evcc.*` | device classification manufacturer data |
| minimum, maximum and standby charging power | `evse.vehicle.minimum_power`, `evse.vehicle.maximum_power`, `evse.vehicle.standby_power` | W; the minimum is needed for scenario 6 |
| sleep mode | `evse.vehicle.sleep` | operating state, normal operation or standby |
| current and active power per phase | `evse.ac.current`, `evse.ac.active_power` | A and W; current also needs `evse.ac.connected_phases` |
| session energy | `evse.energy.session` | Wh, from joules |
| state of charge and state of health | `evse.vehicle.state_of_charge`, `evse.vehicle.state_of_health` | percent, from a ratio |
| battery capacity | `evse.vehicle.battery_capacity` | Wh, from joules |
| travel range | `evse.vehicle.travel_range` | m |

The communication standard is published as `iec61851` for IEC 61851, `iso15118-2ed1` for ISO 15118-2 and `iso15118-2ed2` for ISO 15118-20.
A vehicle that communicates by ISO 15118-2 or ISO 15118-20 stays announced.
A fact that is explicitly unknown clears the published value; an omitted fact keeps it.

## Cited revisions

The cited transport revision is SHIP 1.0.1.
The cited data-model revision is SPINE 1.3.0.
SHIP 1.1.0 is recorded as a later revision and is not the revision this node declares.
The recorded revisions declare the mappings.

The cited use-case revisions are Monitoring of Inverter V1.0.0, Monitoring of
PV String V1.0.0 RC4, EVSE Commissioning and Configuration V1.0.1, Limitation
of Power Production V1.0.0, Limitation of Power Consumption V1.0.0 and
Monitoring of Power Consumption V1.0.0.

## Value mapping

Monitoring of PV String uses the string-scoped `pv.string.power`, `pv.string.current` and `pv.string.voltage` observations. Power and current are non-negative production magnitudes in SemReg. Under the passive sign convention in MPS V1.0.0 RC4 §2.6.1, the native power and current values are negative for production. The same conversion applies to the string's admitted production energy, with joules converted to watt-hours. Voltage keeps its direction-independent value. A DC input is outside this string scope.

A partial cut or a cut that lists omitted sources retains previously admitted readings when they are absent from the observations it carries. Explicitly unavailable observations, and absent observations in a complete cut with full source coverage, clear prior values. The native use case is withdrawn when a mandatory power, current, or voltage value is unavailable.

The three heating temperature rows give the outbound SPINE unit and conversion from the canonical SemReg quantity.

| SemReg element | SPINE feature | scope | unit | conversion |
| --- | --- | --- | --- | --- |
| inverter AC active power | Measurement | acPowerTotal | W | none |
| inverter apparent power | Measurement | acPowerApparentTotal | VA | none; non-negative (Monitoring of Inverter 1.0.0) |
| inverter reactive power | Measurement | acPowerReactiveTotal | var | none |
| line-to-line voltage | Measurement | acVoltage phase-to-phase | V | none; voltage is not an energy-direction sign (Monitoring of Power Consumption 1.0.0) |
| `pv.string.power` | Measurement | dcPower | W | negate the production magnitude |
| `pv.string.current` | Measurement | dcCurrent | A | negate the production magnitude |
| `pv.string.voltage` | Measurement | dcVoltage | V | none |
| `pv.dc.energy` at string scope | Measurement | dcEnergy | Wh | divide the production magnitude in joules by 3600 and negate |
| `thermal.room.measurement_air_temperature` | Measurement | roomAirTemperature | degC | kelvin to degrees Celsius |
| `thermal.measurement.dhw_temperature` | Measurement | dhwTemperature | degC | kelvin to degrees Celsius |
| `thermal.measurement.outdoor_air_temperature` | Measurement | outsideAirTemperature | degC | kelvin to degrees Celsius |
| battery state of charge | Measurement | state of charge | ratio 0-1 | percent to ratio |
| grid active power | Measurement | acPowerTotal | W | positive sample is consumption where positiveEnergyDirection is consume |
| meter energy | Measurement | acEnergyConsumed | J | Wh to J, 1 Wh is 3600 J |
| EVSE total active power | Measurement | acPowerTotal | W | SemReg member sum of one cut, marked derived; valueSource admits calculatedValue (Monitoring of Power Consumption 1.0.0 section 3.2.2.2.3.3 Table 25) |

Monitoring of Grid Connection Point 1.0.0 scenarios, Monitoring Appliance then Grid Connection Point: 1 O/O, 2 R/M, 3 O/M, 4 O/M, 5 O/R, 6 O/O, 7 O/O. Each scenario keeps the specification's own mandatory, recommended or optional marking.

## Vectors

These rows are the contract's own vectors. The outcome column is the rule above.

| Case | Given | Outcome |
| --- | --- | --- |
| `heating_resource` | family heating, lens admitted, runtime enabled | published |
| `battery_resource` | family battery, lens admitted, runtime enabled | published |
| `inverter_resource` | family inverter, lens admitted, runtime enabled | published |
| `pv_string_resource` | family pv string, child of the inverter, lens admitted | published |
| `pv_string_missing_current` | PV String has DC power and voltage, current unavailable | not_announced |
| `charger_resource` | family charger, lens admitted, runtime enabled | published |
| `grid_connection_resource` | family grid connection, lens admitted, runtime enabled | published |
| `meter_resource` | family meter, lens admitted, runtime enabled | published |
| `grid_and_meter_one_cut` | grid connection and meter of one cut, meter distinct | both_published |
| `service_name_other` | service name other than ship | rejected |
| `instance_name_over_63` | instance name over 63 bytes | rejected |
| `mandatory_txt_missing` | a mandatory TXT key is missing | rejected |
| `txtvers_other` | txtvers other than 1 | rejected |
| `txt_record_over_400` | TXT record over 400 bytes | rejected |
| `ship_id_not_unique` | id that is not unique | rejected |
| `device_type_inverter` | standard device type Inverter | accepted |
| `device_type_vendor` | vendor-specific type matching the protocol pattern | accepted |
| `device_type_vendor_rejected` | vendor-specific type that does not match the pattern | rejected |
| `announcement_without_txt_type` | announcement without the optional TXT type | accepted |
| `extra_optional_key` | a permitted additional optional key within 400 bytes | accepted |
| `instance_renamed_same_id` | instance renamed after a collision with the same SHIP id | accepted |
| `second_advertisement_meets_section_7` | a second advertisement that meets section 7 | accepted |
| `second_service_meets_section_7` | a second service that meets section 7 | accepted |
| `cem_controllable_system` | CEM entity as Controllable System of one device | rejected |
| `inverter_controllable_system` | Inverter entity as Controllable System | taken |
| `inverter_monitored_unit` | Monitored Unit of Monitoring of Power Consumption on an Inverter | taken |
| `evse_monitored_unit` | Monitored Unit of Monitoring of Power Consumption on an EVSE | taken |
| `watt_limit_as_current` | consumption limit in watts through allocated current | converted |
| `watt_limit_below_minimum` | consumption limit in watts that computes below 6 A | paused |
| `watt_limit_without_voltage` | 3000 W limit, one phase carries current, neither the station nor one other source gives a measured voltage: converted with the nominal 230 V, marked as declared, to 13 A | converted |
| `watt_limit_without_countable_phase` | consumption limit in watts, the connector has no phase, so there is no active phase | refused |
| `watt_limit_resting_single_phase` | 3000 W limit, a one-phase car rests on a three-phase charger that measures 230 V, one phase has carried current in the charging session: 13 A | converted |
| `watt_limit_before_first_current` | 3000 W limit, no phase has carried current in the charging session, three phases measure 230 V: 4 A is below 6 A | paused |
| `watt_limit_other_source_voltage` | 3000 W limit, one phase has carried current, the station publishes no voltage, the one other source measures 200 V: 15 A | converted |
| `production_limit_write` | admitted production limit in watts | applied |
| `failsafe_from_device` | charger with a device failsafe limit, a nominal maximum, a configured current and a fallback | device |
| `failsafe_from_nominal_maximum` | charger without a device failsafe limit, with a nominal maximum, a configured current and a fallback | nominal_maximum |
| `failsafe_from_configured_current` | charger with a configured current on three connector phases and a fallback, nothing above them | configured_current |
| `failsafe_from_fallback_flag` | charger with only an `-eebus-power-limit-fallbacks` entry | fallback_flag |
| `failsafe_without_source` | charger without any source | not_announced |
| `production_failsafe_without_source` | inverter without a device value or a fallback, a configured charging current being no source of a production limit | not_announced |

## Heat-pump LPC routing examples

The independent host replay verifies the admitted heat-pump LPC path and propagation of the native approval deadline to the setting owner. The missing-route and elapsed-deadline rows describe the binding contract. [Independent host replay](https://github.com/Project-Helianthus/helianthus-eebusreg/pull/339)

| Case | Input | Expected result |
| --- | --- | --- |
| `heat_pump_consumption_limit` | promoted heat-pump AC type in the same cut, qualified own capability, one matching route | announced |
| `heat_pump_limit_without_route` | missing or ambiguous route | unavailable with an operation loss |
| `heat_pump_limit_deadline_elapsed` | missing or elapsed native write approval deadline | refused before dispatch |

## Unchanged surfaces

No semantic element is added.
No contract version is raised.
The output-binding contract, the inbound pages and the frozen API reference
stay as they are. No alias, compatibility shim or migration step is added.

## Promotion decision

Decision: **remain candidate**.

The page states the publication rule before an implementation exists.
Promotion into a stable channel is a later step of the publication procedure.
