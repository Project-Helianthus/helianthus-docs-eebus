---
canonical_source: "Project-Helianthus/helianthus-docs-eebus:api/_candidate/eebus-output-binding-contract-v1.md"
owner_domain: "api"
license: "AGPL-3.0-only"
publication_status: "candidate"
claim_status: "evidence-backed"
source_class: "derived_inference"
evidence_ids: "EV-20260711-001"
hypothesis_status: "draft"
falsifier: "A reviewed eeBUS output composes a SPINE entity from an index, or admits an operation because a capability is visible in a lens result, and the owning check accepts that output."
stable_navigation: "false"
search: "false"
sitemap: "false"
versioned_bundle: "false"
release_bundle: "false"
candidate_output: "true"
candidate_output_path: "api/_candidate/eebus-output-binding-contract-v1.md"
---

# Candidate eeBUS output-binding contract v1

## Status and scope

This page is the public candidate for an eeBUS output binding. It names the
input lens, which resources become SPINE entities, which elements become
features, which operations are admitted, how an entity address persists, what
loss is declared, and when a use case's element is explicit absence.

Candidate describes this page's maturity. Implementation, support declarations,
and publication of the binding follow their own contracts and evidence. This page
stays in the candidate collection, outside stable navigation, search, the
sitemap, and versioned and release bundles.

The native diagnosis mapping below cites the applicable use-case and SPINE
clauses. The binding rules cite identifiers of the common semantic contract.

Issue
[helianthus-docs-eebus#179](https://github.com/Project-Helianthus/helianthus-docs-eebus/issues/179).
The graph contract is owned by
[helianthus-docs-semantic#67](https://github.com/Project-Helianthus/helianthus-docs-semantic/issues/67).
This page does not decide that contract. The public text is
[the graph contract](https://github.com/Project-Helianthus/helianthus-docs-semantic/blob/main/api/v1/graph.md).

## Evidence class

Proven. The common semantic contract publishes the rule identifiers cited
below: CUT, ENT, TRV, LRS, SUM, API, PTL, TGT, CID and NTV, together with the
authority identifiers AUT-1 and AUT-3 that LRS-5 checks. `EV-20260711-001` is
the ownership record. It supports the publication boundary only.

Hypothesis. The binding rules in the sections below are this candidate's
application of those identifiers to an eeBUS output. No implementation in this
repository has exercised them.

Unknown. Other native use-case requirements remain unspecified here. A lens
that would carry both equipment composition and medium `electrical` is not
admitted here.

None of these classes is a device qualification.

## Ownership

- docs-semantic owns resources, elements, planes, lenses and the graph rules.
  This page admits no lens, plane, element or relation.
- This repository owns this public candidate.
- The native registry owns entity, feature and use-case records on the inbound
  side. This page does not change those records.
- A later runtime that composes an output consumes this candidate. This page
  does not claim that runtime.

## Input lens

The named input lenses are `lens.equipment_composition` and `lens.installation_hierarchy`, both read on the one retained captured cut.

The target report accounts for both lenses read on the one retained captured cut
(TGT-1). SemanticInput `RetrieveLens` reads each of them. The retrieval starts at one device resource (ENT-1). The seeded root
kinds include inverter, battery, battery pack, charging station,
meter and generic equipment. Those names are families. A listing of resources
is discovery, and it is not the entity tree (ENT-2). A heating or grid resource
promoted through the installation hierarchy reaches the output.

The same-cut input also reads `lens.energy_flow` with an explicit EntryResource
on the EVSE for the energy-only phase fact and scoped SumMembers. The approved
physical and energy EVSE to connector to phase contains relations appear in
that lens. The member sum stays a `SumMembers` read of the same captured cut.

The report cites one served cut. Parts of two cuts are not combined into one
output (CUT-1). A partial cut stays partial and is not repaired by invented
entities. An empty lens result is no device and no invented entity (LRS-6).

## Entities

One resource in the lens result is one SPINE entity (CID-1).

Ordinary parent and child entities come from a `contains` instance cited in this target's own report, and an EV entity is nested under its EVSE through `evse.relation.evse_connector` and `evse.relation.connector_vehicle` of the same cut. Same cut means both links carry one cut identifier. The two relation names alone do not admit the nesting, and a record that cites those links from two cuts is rejected. The containing resource is the parent. The contained
resource is the child. The cited instance is qualified, coherent, and in a
plane of the named lens (TRV-1, LRS-1, LRS-2, TGT-2). An instance that is not
coherent is not a current edge. There is no direct EVSE-to-vehicle `contains`
relation. The ordinary `contains` rule stays for every other nesting.

An entity composed from an index is rejected. An index is list position, name
order, or address order. A name and an address are rejected by the same rule
as an index.

A resource the traversal did not reach is not an entity. A frontier stop is
not filled in (TRV-6). A path through the result is not an entity identifier
(TRV-8).

## Features and electrical context

An element becomes a feature when this report cites that element on the
entity's resource (LRS-1, TGT-2).
A feature value key is the resource identifier, the element definition, and the qualifier dimension values.
CID-2 names that key.

Electrical context is medium `electrical` on a cited element, and it is never
taken from a second lens. Medium `electrical` is the energy-flow reading of
the common contract. This target retrieves both lenses on the one retained captured cut (TGT-1). A
native typed surface does not supply the medium (NTV-1). A thermal value of a heating zone, hot water or system outdoor sensor is a feature value of its SemReg element in kelvin.

A sum is not an entity and not a feature. This output computes no sum (SUM-1).
The EVSE total is read from SemReg's member sum of the same captured cut and is
marked derived. Monitoring of Power Consumption 1.0.0 section 3.2.2.2.3.3
Table 25 requires valueSource and admits calculatedValue for the derived acPowerTotal.

## EV phase-limit binding

The EV uses one LoadControl server address for OPEV allocated current and
OSCEV recommended current. SPINE Protocol 1.3.0 §7.3.1 permits separate
client bindings on a feature. OPEV and OSCEV 1.0.1b §3.4.1.1 each allow
one writer for the data within their scenario. Keeping one feature address
preserves clients that discover the EV server by entity, type and role.

OPEV §3.2.2.1 distinguishes a dedicated `EnergyGuard` from a combined
`CEM` in use-case discovery. Both use a CEM entity. The server records
each admitted client's role for the life of its binding. One dedicated
Energy Guard may write the OPEV allocation. One CEM may write the OSCEV
recommendation. The CEM may also write the allocation while no dedicated
Energy Guard is bound. Unbinding or disconnecting the Guard restores the
combined CEM route without removing the CEM binding.

Each accepted write uses the operation of its scenario and the current
admitted phase owner. The native approval deadline bounds the dispatch.
A peer acknowledgment preserves the committed values until a later
owner publication supplies new values.

## EV actor diagnosis

The EV is the receiving `DeviceDiagnosis` client. It distinguishes the OSCEV
CEM, CEVC Energy Guard and CEVC Energy Broker by use case and peer role.
OSCEV discovery uses `CEM` (§3.2.2.1). CEVC discovery uses `EnergyGuard`
and `EnergyBroker` for separate CEM entities and `CEM` for a shared entity
(§§3.2.2.1, 3.2.3.1). A shared entity can serve both CEVC roles. The EV
attributes each diagnosis value to the role from which it was received.
See [Actors and use cases](eebus-remote-sources-v1.md#actors-and-use-cases).

The installation associates each committed vehicle and coordination role with
an authenticated SHIP peer and the exact remote SPINE entity path. SHIP trust
authenticates the peer. The current announcement on the selected entity
identifies its matching role, use case, version and supported scenario. Both
are required to select the readable `DeviceDiagnosis` server. Neither trust nor
discovery supplies the vehicle association. A shared CEM entity can be selected
explicitly for both CEVC roles. Each vehicle has its own selected peer for
each role, even when two vehicles select the same peer.

The local EV client reads the available diagnosis functions and subscribes on
the selected connection, including when that role has no write binding. CEVC
§§3.3.2–3.3.4 specify discovery, binding and subscription separately. Attribute a
reply or notification only to the addressed local EV, current peer connection
and selected server feature. After disconnect or replacement, observations
from the predecessor connection cannot qualify for the successor. Retain the
native payload and its timestamp form. Publishing observations on an existing
semantic resource uses the [semantic publication authority contract][authority].

[authority]: https://github.com/Project-Helianthus/helianthus-docs-semantic/issues/348

OSCEV means Optimization of Self-Consumption During EV Charging 1.0.1b.
CEVC means Coordinated EV Charging 1.0.1. The
[normative source ledger](../../protocols/eebus-normative-source-ledger.md)
records both revisions. SPINE references below are to
[SPINE Resource Specification 1.3.0](../../protocols/spine-resources-1.3.0.md).
M and O are the use-case marks for mandatory and optional fields. The
generic SPINE containers allow individual fields to be absent (Annex A.2.9).

| Scenario | Receiving actor | Emitting peer | Native function and fields | Missing-value behavior | Clauses |
| --- | --- | --- | --- | --- | --- |
| OSCEV 2, availability | EV | CEM | `deviceDiagnosisHeartbeatData` carries creation time `timestamp` (M, `AbsoluteOrRelativeTimeType`, a union of `xs:dateTime` and `xs:duration`), `heartbeatCounter` (M, `xs:unsignedLong`) and `heartbeatTimeout` (M, `xs:duration`, at most 4 seconds). | An omitted field supplies no value for that field. Without a timeout value the reply supplies no advertised period. An overdue heartbeat concerns CEM availability and supplies no diagnosis code. | OSCEV §2.3.2, Tables 10 and 13, §§3.4.2.2–3.4.2.3 [OSCEV-005, OSCEV-006]. SPINE §§3.10.2.3, 4.3.8.5, 5.3.9.3.2 and A.2.9. |
| OSCEV 3, error state | EV | CEM | `deviceDiagnosisStateData` carries `operatingState` (M, `DeviceDiagnosisOperatingStateType`, with `normalOperation` and `failure` listed) and `lastErrorCode` (O, `LastErrorCodeType`). | An omitted state supplies no new state. An omitted code is allowed and supplies no error code, including when the state is `failure`. | OSCEV §2.3.3, Tables 11 and 14, §§3.4.3.2–3.4.3.3 [OSCEV-007, OSCEV-008]. SPINE §§4.3.8.4, 5.3.9.2.2 and A.2.9. |
| CEVC 7, error state | EV | Energy Guard | `deviceDiagnosisStateData` carries `operatingState` (M, `DeviceDiagnosisOperatingStateType`, with `normalOperation` and `failure` listed) and `lastErrorCode` (M, `LastErrorCodeType`). | An omitted field supplies no new value. A state-only readback leaves the mandatory Guard code missing from that readback. | CEVC §2.4.7, Tables 12 and 16, §§3.4.7.2–3.4.7.3 [CEVC-051, CEVC-052]. SPINE §§4.3.8.4, 5.3.9.2.2 and A.2.9. |
| CEVC 8, error state | EV | Energy Broker | `deviceDiagnosisStateData` carries `operatingState` (M, `DeviceDiagnosisOperatingStateType`, with `normalOperation` and `failure` listed) and `lastErrorCode` (M, `LastErrorCodeType`). | An omitted field supplies no new value. A state-only readback leaves the mandatory Broker code missing from that readback. | CEVC §2.4.8, Tables 12 and 22, §§3.4.8.2–3.4.8.3 [CEVC-053, CEVC-054]. SPINE §§4.3.8.4, 5.3.9.2.2 and A.2.9. |

SPINE represents `operatingState` as a string from the operating-state
enumeration or its extension type. `lastErrorCode` holds the most recent
error code as a string (`LastErrorCodeType` restricts `xs:string`). The peer
should retain that code even after `operatingState` returns to
`normalOperation`. Table 44
calls the state `operationState`, while Table 199 and Annex A.2.9 identify
the field as `operatingState`. The string should fit within 128 characters.
If it is longer, the sender must account for possible truncation to 128
characters by the receiver. The cited clauses leave the code vocabulary,
any no-error sentinel and retention across restart unspecified. A returned
`operatingState` alone supplies no code. An omitted code in a partial
notification supplies no replacement for the code previously received from
that role. SPINE §§4.3.8.4.3 (Table 44), 5.3.9.2.2 (Table 199) and A.2.9.

The EV reads the relevant function on each (re)connection and receives
subscribed notifications during runtime. The initial reply can be
incomplete, with remaining fields arriving during runtime. OSCEV scenarios
2 and 3 typically start on connection. CEVC scenarios 7 and 8 must trigger
as soon as their respective peer has an error. The CEVC 60-second bound
applies to the Guard and Broker heartbeats in scenarios 5 and 6, respectively
(§§2.4.5–2.4.6, Tables 15 and 21 [CEVC-045–CEVC-050]). CEVC Table 13
labels the EV heartbeat container `deviceDiagnosisStateData`. Its timing
rule and the two server tables identify `deviceDiagnosisHeartbeatData`.
A CEVC heartbeat timeout makes that peer's data potentially stale.
The sender increments the counter after each advertised period and sends
a heartbeat to subscribed clients at least once per period. A read leaves
both the counter and period unchanged (SPINE §4.3.8.5.3, Table 47).
Neither heartbeat bound supplies a deadline for receiving a diagnosis code.

OSCEV Table 11 labels the EV's `DeviceDiagnosis_FailureState`
specialization as scenario 2. Section 2.3.3, the CEM's Table 14 and the
message exchange in §3.4.3 place error-state diagnosis in scenario 3.
The mapping above follows those three references.

## Operations

An operation is admitted only through that resource's own capability. The
capability is that resource's own qualified capability, and the admission
chain is the kernel chain (AUT-3, LRS-5). Admission reads no lens result
(LRS-5, AUT-1).

Visibility of a capability is not admission. An operation admitted from
visibility alone is rejected. A controls relation does not admit an operation
on the controlled resource (AUT-3).

## Identity persistence

The persisted entity address is keyed by the resource identifier alone. The
entity-address key does not contain an address, an ordinal, a cut identifier,
a traversal path, or a plane. It does not contain an asset identifier (CID-1,
CID-2, CID-5, TRV-8).

The same resource identifier keeps the same entity address (CID-3). A
different resource identifier does not reuse that address. Replacing the
stored address for an existing resource identifier is rejected. The address is
an opaque token allocated for that resource identifier. It is not derived from
list position, a name, or an address order.

## Declared loss

A merge of two resources into one entity is declared loss in this target's own
report. Flattening a qualifier dimension, a frontier tail, and a partial cut
are declared loss of the same target (CID-4, TGT-3, TRV-6, CUT-4). A loss
names this target, `eebus-output`. A loss that does not name this target is
rejected. A loss does not decide membership (TGT-5).

The loss kinds are `merged_resources`, `flattened_qualifier`, `frontier` and
`partial_cut`.

## Explicit absence

An element a use case requires, cited as absent in this report, is explicit
absence and not a feature.
Where the report cites neither the element nor an absence, the element stays unknown and is not a feature.
LRS-3 is that rule. Unknown is not written as absence. Absence is not written as a feature. This page does
not invent the missing element.

## Unchanged surfaces

This candidate adds no GraphQL field and no MCP tool (API-1). The existing
semantic reads stay one answer on GraphQL and on MCP (API-2). This output
does not read through the Portal catalog (PTL-5).

The inbound contracts, the MCP wire schemas and the API surface freeze stay as
they are. No alias, compatibility shim or migration step is added. No contract
version is raised.

## Vectors

These rows are the contract's own vectors. `rejected` and `admitted` are the
outcomes of the rules above.

| Case | Given | Outcome |
| --- | --- | --- |
| `entity_from_index` | basis `index`, with the contains flags set | rejected |
| `operation_from_visibility` | capability visible in the lens result, without the resource's own qualified capability | rejected |
| `entity_from_cited_contains` | one qualified coherent in-plane `contains` instance cited in this report | admitted |
| `operation_through_own_capability` | the resource's own qualified capability, with lens visibility ignored | admitted |
| `ev_under_evse_two_links` | both links carry one cut identifier, cited, coherent, in plane, qualified | admitted |
| `ev_under_evse_link_missing` | one of those two links missing | rejected |
| `ev_under_evse_two_cuts` | `evse.relation.evse_connector` and `evse.relation.connector_vehicle` from two cuts | rejected |

## Promotion decision

Decision: **remain candidate**.

The page states the binding before an implementation exists. Source-specific
accuracy stays with the native owner's review. Promotion into a stable channel
is a later step of the publication procedure.
