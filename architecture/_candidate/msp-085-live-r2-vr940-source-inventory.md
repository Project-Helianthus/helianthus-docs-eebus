---
canonical_source: "Project-Helianthus/helianthus-docs-eebus:architecture/_candidate/msp-085-live-r2-vr940-source-inventory.md"
owner_domain: "architecture"
license: "AGPL-3.0-only"
publication_status: "candidate"
claim_status: "evidence-backed"
source_class: "observed_runtime"
evidence_ids: "EV-20260811-002"
hypothesis_status: "draft"
falsifier: "A repeated owner-authorized raw read changes a candidate's descriptor, field identity, declared constraint, operation-mode relation, or overrun relation."
stable_navigation: "false"
search: "false"
sitemap: "false"
versioned_bundle: "false"
release_bundle: "false"
---

# Candidate VR940f M7 Source Inventory V1

## Scope

This page owns the eeBUS protocol identity for 18 candidate-bound VR940f
sources. It does not own terminal history, semantic paths, cross-protocol
comparators, campaign rules, or promotion decisions. The gateway must bind each
native selector from private operator evidence and compare the observed source
with this closed inventory. A private campaign may not substitute a descriptor,
field, unit, declared step, enum map, or boolean relation.

The inventory creates no V2, alias, compatibility surface, mutation, GraphQL,
Portal, Home Assistant entity, command route, semantic freshness policy, or
source precedence. Here, declared cross-protocol leaves are promoted and exposed by
default. The checked-in profile promotes every declared leaf and no check fails
on a promoted count. A live coexistence or capture result is a recorded
verification level (run, not run, result) that conditions nothing.

## Inbound heating mapping

The same mapping is declared on the device page. A selector is bound from the
published specification and runtime identification, never from private
installation evidence. Any number of rooms and zones is supported. The n-th
room by entity address and the n-th heating zone by entity address are each
zone n on the native typed surface. Slot labels stay local to their bundle and
are not that ordering.

| use-case value | SPINE feature and scope | SemReg element | subject | conversion to kelvin or SI | GraphQL field 0.6 filled |
| --- | --- | --- | --- | --- | --- |
| hot-water temperature | Measurement, scope `dhwTemperature` (Monitoring of DHW Temperature 1.0.0 scenario 1) | `thermal.measurement.dhw_temperature` | `resource.domestic_hot_water` | Celsius plus 273.15 is kelvin | `Dhw.currentTempC` |
| hot-water setpoint | Setpoint, scope `dhwTemperature` (Configuration of DHW Temperature 1.0.0 scenario 1; read and write) | `thermal.setpoint.dhw_temperature_setpoint` | `resource.domestic_hot_water` | Celsius plus 273.15 is kelvin | `Dhw.targetTempC` |
| one-time hot-water charge | HVAC overrun `oneTimeDhw` (Configuration of DHW System Function 1.0.0 scenarios 2 and 3; read, and write of active or inactive) | `thermal.overrun.one_time_dhw` | `resource.thermal_system` | symbol; not a temperature | not filled |
| outdoor temperature | Measurement, scope `outsideAirTemperature` (Monitoring of Outdoor Temperature 1.0.0 scenario 1) | `thermal.measurement.outdoor_air_temperature` | `resource.thermal_system` | Celsius plus 273.15 is kelvin | `SystemState.outdoorTemperature` |
| room temperature, zone n | Measurement, scope `roomAirTemperature` (Monitoring of Room Temperature 1.0.0 scenario 1) | `thermal.measurement.air_temperature` | `resource.zone` | Celsius plus 273.15 is kelvin | `ZoneState.currentTempC` |
| room setpoint, zone n | Setpoint, scope `roomAirTemperature` (Configuration of Room Heating Temperature 1.0.0 scenario 1; read and write) | `thermal.setpoint.temperature_setpoint` | `resource.zone` | Celsius plus 273.15 is kelvin | `ZoneConfig.targetTempC` |
| room mode, zone n | HVAC `currentOperationModeId` of the heating system function (Configuration of Room Heating System Function 1.0.0 scenario 1; read, and write when the device allows the change) | `thermal.mode.zone` | `resource.zone` | symbol | `ZoneConfig.operatingMode` |

The hot-water mode has the SemReg element `thermal.mode.dhw` on
`resource.domestic_hot_water`, and the driver publishes it from the current
operation mode of the DHW system function (Monitoring of DHW System Function
1.0.0 scenario 1): `auto`, `eco`, `manual`, `off`, `on`, `timed` or
`vacation`. The mode-changeable flag is published as the read member
`mode_changeable` of the `eebusreg` namespace, on the node of the entity that
serves it. Gateway brand and vendor and zone names are read members of the same
namespace.

## Native Selector Boundary

Every `selector_binding: exact_from_private_capture` records the peer, service,
SPINE device address, entity address, feature address, runtime epoch, and
connection generation in owner-local evidence. Those native values are not
portable constants and are excluded from this shareable page. The selector used
for the mapping is bound from the published specification and runtime
identification. Entity slots distinguish separately captured sources without
publishing their native addresses.

An entity slot names one bundle: the sources read from one captured entity.
Slot labels are local to their bundle. A slot label is never an identity, an
anchor or an ordinal to join on. A consumer must not derive a display name, a
zone number or a pairing from a slot label. Relations between bundles exist
only where [Observed Relations](#observed-relations) states them with native
evidence.

## Closed Inventory

The following YAML document is the canonical protocol-owned inventory. Decimal
values use `number * 10^scale`. Numeric source entries bind the exact
descriptor, unit, and protocol-declared constraints. A platform comparator may
consume those facts, but its tolerance and conversion policy are not defined
here.

```yaml
contract: helianthus.eebus.vr940f-m7-source-inventory.v1
schema_version: 1
target_model: VR940f
selector_binding: exact_from_private_capture
decimal_rule: number_times_ten_to_scale
sources:
  - candidate_id: m7-candidate-0005
    entity_slot: dhw_circuit
    entity_type: DHWCircuit
    feature_type: Measurement
    feature_role: server
    description_function: measurementDescriptionListData
    constraints_function: measurementConstraintsListData
    value_function: measurementListData
    field_path: measurementData[measurementId=0].value
    descriptor:
      measurement_id: 0
      commodity_type: domesticHotWater
      measurement_type: temperature
      scope_type: dhwTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: 0, scale: -6}
      maximum: {number: 99, scale: 0}
      step: {number: 1, scale: 0}
  - candidate_id: m7-candidate-0006
    entity_slot: dhw_circuit
    entity_type: DHWCircuit
    feature_type: Setpoint
    feature_role: server
    description_function: setpointDescriptionListData
    constraints_function: setpointConstraintsListData
    value_function: setpointListData
    field_path: setpointData[setpointId=1].value
    descriptor:
      measurement_id: 0
      setpoint_id: 1
      setpoint_type: valueAbsolute
      scope_type: dhwTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: 35, scale: 0}
      maximum: {number: 7, scale: 1}
      step: {number: 1, scale: 0}
  - candidate_id: m7-candidate-0007
    entity_slot: dhw_circuit
    entity_type: DHWCircuit
    feature_type: HVAC
    feature_role: server
    description_functions:
      - hvacSystemFunctionDescriptionListData
      - hvacOperationModeDescriptionListData
      - hvacSystemFunctionOperationModeRelationListData
    value_function: hvacSystemFunctionListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].currentOperationModeId
    descriptor:
      system_function_id: 0
      system_function_type: dhw
    unit: null
    exact_mapping:
      0: auto
      1: "on"
      2: "off"
  - candidate_id: m7-candidate-0008
    source_classification: EEBUS_NATIVE_CAPABILITY
    entity_slot: dhw_circuit
    entity_type: DHWCircuit
    feature_type: HVAC
    feature_role: server
    description_function: hvacSystemFunctionDescriptionListData
    value_function: hvacSystemFunctionListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].isOperationModeIdChangeable
    descriptor:
      system_function_id: 0
      system_function_type: dhw
    unit: null
    exact_mapping: {false: false, true: true}
  - candidate_id: m7-candidate-0009
    entity_slot: dhw_circuit
    entity_type: DHWCircuit
    feature_type: HVAC
    feature_role: server
    description_functions:
      - hvacSystemFunctionDescriptionListData
      - hvacOverrunDescriptionListData
    value_functions:
      - hvacSystemFunctionListData
      - hvacOverrunListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].isOverrunActive
    descriptor:
      system_function_id: 0
      system_function_type: dhw
      overrun_id: 0
      overrun_type: oneTimeDhw
      affected_system_function_ids: [0]
    unit: null
    exact_mapping:
      false: false
      true: true
  - candidate_id: m7-candidate-0010
    entity_slot: zone_1_room
    entity_type: HVACRoom
    feature_type: Measurement
    feature_role: server
    description_function: measurementDescriptionListData
    constraints_function: measurementConstraintsListData
    value_function: measurementListData
    field_path: measurementData[measurementId=0].value
    descriptor:
      measurement_id: 0
      commodity_type: air
      measurement_type: temperature
      scope_type: roomAirTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: 0, scale: -6}
      maximum: {number: 6, scale: 1}
      step: {number: 5, scale: -1}
  - candidate_id: m7-candidate-0011
    entity_slot: zone_1_room
    entity_type: HVACRoom
    feature_type: Setpoint
    feature_role: server
    description_function: setpointDescriptionListData
    constraints_function: setpointConstraintsListData
    value_function: setpointListData
    field_path: setpointData[setpointId=1].value
    descriptor:
      measurement_id: 0
      setpoint_id: 1
      setpoint_type: valueAbsolute
      scope_type: roomAirTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: 5, scale: 0}
      maximum: {number: 3, scale: 1}
      step: {number: 5, scale: -1}
  - candidate_id: m7-candidate-0012
    entity_slot: zone_1_room
    entity_type: HVACRoom
    feature_type: HVAC
    feature_role: server
    description_functions:
      - hvacSystemFunctionDescriptionListData
      - hvacOperationModeDescriptionListData
      - hvacSystemFunctionOperationModeRelationListData
    value_function: hvacSystemFunctionListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].currentOperationModeId
    descriptor:
      system_function_id: 0
      system_function_type: heating
    unit: null
    exact_mapping: {0: auto, 1: "on", 2: "off"}
  - candidate_id: m7-candidate-0013
    source_classification: EEBUS_NATIVE_CAPABILITY
    entity_slot: zone_1_room
    entity_type: HVACRoom
    feature_type: HVAC
    feature_role: server
    description_function: hvacSystemFunctionDescriptionListData
    value_function: hvacSystemFunctionListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].isOperationModeIdChangeable
    descriptor:
      system_function_id: 0
      system_function_type: heating
    unit: null
    exact_mapping: {false: false, true: true}
  - candidate_id: m7-candidate-0014
    entity_slot: zone_2_room
    entity_type: HVACRoom
    feature_type: Measurement
    feature_role: server
    description_function: measurementDescriptionListData
    constraints_function: measurementConstraintsListData
    value_function: measurementListData
    field_path: measurementData[measurementId=0].value
    descriptor:
      measurement_id: 0
      commodity_type: air
      measurement_type: temperature
      scope_type: roomAirTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: 0, scale: -6}
      maximum: {number: 6, scale: 1}
      step: {number: 5, scale: -1}
  - candidate_id: m7-candidate-0015
    entity_slot: zone_2_room
    entity_type: HVACRoom
    feature_type: Setpoint
    feature_role: server
    description_function: setpointDescriptionListData
    constraints_function: setpointConstraintsListData
    value_function: setpointListData
    field_path: setpointData[setpointId=1].value
    descriptor:
      measurement_id: 0
      setpoint_id: 1
      setpoint_type: valueAbsolute
      scope_type: roomAirTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: 5, scale: 0}
      maximum: {number: 3, scale: 1}
      step: {number: 5, scale: -1}
  - candidate_id: m7-candidate-0016
    entity_slot: zone_2_room
    entity_type: HVACRoom
    feature_type: HVAC
    feature_role: server
    description_functions:
      - hvacSystemFunctionDescriptionListData
      - hvacOperationModeDescriptionListData
      - hvacSystemFunctionOperationModeRelationListData
    value_function: hvacSystemFunctionListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].currentOperationModeId
    descriptor:
      system_function_id: 0
      system_function_type: heating
    unit: null
    exact_mapping: {0: auto, 1: "on", 2: "off"}
  - candidate_id: m7-candidate-0017
    source_classification: EEBUS_NATIVE_CAPABILITY
    entity_slot: zone_2_room
    entity_type: HVACRoom
    feature_type: HVAC
    feature_role: server
    description_function: hvacSystemFunctionDescriptionListData
    value_function: hvacSystemFunctionListData
    field_path: hvacSystemFunctionData[systemFunctionId=0].isOperationModeIdChangeable
    descriptor:
      system_function_id: 0
      system_function_type: heating
    unit: null
    exact_mapping: {false: false, true: true}
  - candidate_id: m7-candidate-0018
    entity_slot: outside_sensor
    entity_type: TemperatureSensor
    feature_type: Measurement
    feature_role: server
    description_function: measurementDescriptionListData
    constraints_function: measurementConstraintsListData
    value_function: measurementListData
    field_path: measurementData[measurementId=0].value
    descriptor:
      measurement_id: 0
      commodity_type: air
      measurement_type: temperature
      scope_type: outsideAirTemperature
      unit: degC
    unit: degC
    declared_constraints:
      minimum: {number: -6, scale: 1}
      maximum: {number: 8, scale: 1}
      step: {number: 5, scale: -1}
  - candidate_id: m7-candidate-0019
    source_classification: EEBUS_NATIVE_METADATA
    entity_slot: device_information
    entity_type: DeviceInformation
    feature_type: DeviceClassification
    feature_role: server
    value_function: deviceClassificationManufacturerData
    field_path: brandName
    descriptor: {classification_scope: device_information}
    unit: null
  - candidate_id: m7-candidate-0020
    source_classification: EEBUS_NATIVE_METADATA
    entity_slot: device_information
    entity_type: DeviceInformation
    feature_type: DeviceClassification
    feature_role: server
    value_function: deviceClassificationManufacturerData
    field_path: vendorName
    descriptor: {classification_scope: device_information}
    unit: null
  - candidate_id: m7-candidate-0021
    source_classification: EEBUS_NATIVE_METADATA
    entity_slot: zone_1
    entity_type: HeatingZone
    feature_type: DeviceClassification
    feature_role: server
    value_function: deviceClassificationUserData
    field_path: userLabel
    descriptor: {classification_scope: heating_zone}
    unit: null
  - candidate_id: m7-candidate-0022
    source_classification: EEBUS_NATIVE_METADATA
    entity_slot: zone_2
    entity_type: HeatingZone
    feature_type: DeviceClassification
    feature_role: server
    value_function: deviceClassificationUserData
    field_path: userLabel
    descriptor: {classification_scope: heating_zone}
    unit: null
```

## Observed Relations

For each bundle, the following YAML document states three relations: zone to
room, circuit to system function, and setpoint to measurement. Each is either
an observed relation with the native field that carries it, or
`none_observed`. The source profiles above and the evidence record behind them
are unchanged; every cited candidate belongs to the bundle that cites it.

```yaml
slot_label_scope: bundle_local
bundles:
  dhw_circuit:
    zone_to_room: none_observed
    circuit_to_system_function:
      status: observed
      system_function: {system_function_id: 0, system_function_type: dhw}
      evidence: [m7-candidate-0007, m7-candidate-0008, m7-candidate-0009]
      native_basis: hvacSystemFunctionDescriptionListData.systemFunctionType
    setpoint_to_measurement:
      status: observed
      from: m7-candidate-0006
      to: m7-candidate-0005
      native_basis: setpointDescriptionListData.measurementId
  zone_1_room:
    zone_to_room: none_observed
    circuit_to_system_function: none_observed
    setpoint_to_measurement:
      status: observed
      from: m7-candidate-0011
      to: m7-candidate-0010
      native_basis: setpointDescriptionListData.measurementId
  zone_2_room:
    zone_to_room: none_observed
    circuit_to_system_function: none_observed
    setpoint_to_measurement:
      status: observed
      from: m7-candidate-0015
      to: m7-candidate-0014
      native_basis: setpointDescriptionListData.measurementId
  outside_sensor:
    zone_to_room: none_observed
    circuit_to_system_function: none_observed
    setpoint_to_measurement: none_observed
  device_information:
    zone_to_room: none_observed
    circuit_to_system_function: none_observed
    setpoint_to_measurement: none_observed
  zone_1:
    zone_to_room: none_observed
    circuit_to_system_function: none_observed
    setpoint_to_measurement: none_observed
  zone_2:
    zone_to_room: none_observed
    circuit_to_system_function: none_observed
    setpoint_to_measurement: none_observed
```

The observed relations rest on these native fields:

- **Setpoint to measurement.** Each absolute setpoint's
  `setpointDescriptionListData` entry carries `measurementId` `0`, and the
  same bundle's `Measurement` feature describes measurement id `0`. The
  reference, not the shared scope type, is the evidence. The DHW, first-room
  and second-room bundles each hold one such pair.
- **Circuit to system function.** The `DHWCircuit` bundle's own `HVAC` feature
  describes system function id `0` with type `dhw`, and its overrun `0`
  affects that system function. The room bundles' `HVAC` features describe a
  `heating` system function of the room entity itself; no circuit entity is
  in those bundles, so no circuit relation is observed there. A system
  function id is local to the feature that describes it: the `dhw` function
  `0` and each `heating` function `0` are different functions.
- **Zone to room.** The published evidence holds no native link between a
  `HeatingZone` entity and an `HVACRoom` entity. `zone_1` and `zone_1_room`
  are two bundles with no observed relation between them, and the same holds
  for `zone_2` and `zone_2_room`.

Similar names, shared digits and ordinal position are never a basis for a
relation. `none_observed` is not an absence statement: for a consumer the
relation stays unknown. Whether a zone-to-room relation is natively
observable, and for which scope, is a question for a later owner-authorized
read; until then a zone and a room stay two resources with no relation.

## Source Ownership

The inventory contains exactly the 18 source references `0005` through `0022`.
Seven sources (`0008`, `0013`, `0017`, `0019`-`0022`) carry a local
`source_classification` because their typed capability or metadata fields are
directly inspectable without a second protocol. This classification does not
define a comparator, restart rule, semantic path, or promotion outcome.

Terminal provenance, cross-protocol comparator ownership, semantic paths,
fallback identity, campaign assembly, and promotion decisions remain in
`helianthus-docs`. The serialized companion is
[`helianthus-docs-ebus#419`](https://github.com/Project-Helianthus/helianthus-docs-ebus/pull/419).
It binds this inventory's exact PR head until this source PR is squash-merged,
then must be repinned to the resulting full merge commit before it can merge.

## Evidence And Redaction

[`EV-20260811-002`](../../evidence/EV-20260811-002.md) records the owner-local
reads used to assemble this inventory. Public evidence may retain the
descriptor, function, field, unit, constraint and relation values above.
It must not retain peer SKI, SHIP ID, service id, device/entity/feature native
selectors, network coordinates, read tokens, private keys, PEM private
material, trust-store bytes, or a reverse map for redacted selectors.

The shareable
[`EV-20260811-002 source manifest`](../../evidence/manifests/EV-20260811-002-source-manifest.json)
binds the private raw-artifact digests, an owner validation result, and the
canonical hash of every source profile without disclosing native selectors or
observed values.

The existing single-leaf
[outdoor-temperature evidence profile](msp-085-live-r2-outdoor-temperature-promotion-evidence.md)
remains the detailed capture contract for candidate `m7-candidate-0018`. This
inventory does not weaken or replace it.
