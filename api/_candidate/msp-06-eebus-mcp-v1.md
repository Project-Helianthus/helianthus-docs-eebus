---
canonical_source: "Project-Helianthus/helianthus-docs-eebus:api/_candidate/msp-06-eebus-mcp-v1.md"
owner_domain: "api"
license: "AGPL-3.0-only"
publication_status: "candidate"
claim_status: "evidence-backed"
source_class: "derived_inference"
evidence_ids: "EV-20260711-001"
hypothesis_status: "draft"
falsifier: "The driver registers a different member set, or accepts an argument, returns a result or reports an error code that this page does not state."
candidate_output: "true"
stable_navigation: "false"
search: "false"
sitemap: "false"
versioned_bundle: "false"
release_bundle: "false"
candidate_output_path: "api/_candidate/msp-06-eebus-mcp-v1.md"
---

# Candidate eeBUS Driver Methods

## Candidate Boundary

This page describes the members that the eeBUS driver of
[`helianthus-eebusreg`](https://github.com/Project-Helianthus/helianthus-eebusreg/tree/main/driver)
registers in its native namespace `eebusreg`: 26 methods and three read
attributes. The member list is the one in
[`driver/testdata/operator_namespace.json`](https://github.com/Project-Helianthus/helianthus-eebusreg/blob/main/driver/testdata/operator_namespace.json).
It is tracked by
[issue 174](https://github.com/Project-Helianthus/helianthus-docs-eebus/issues/174).

It is a candidate contract. It makes no eeBUS protocol claim and no runtime
deployment claim, and all publication channels are disabled.

## Member Key

A member is addressed by four strings:

| Key | Value |
| --- | --- |
| `namespace` | `eebusreg` |
| `instance` | the eeBUS driver instance, for example `eebus.primary` |
| `node` | the instance node, for example `installations/lab/instances/eebusreg/eebus.primary` |
| `local` | the method or attribute name from the tables below |

All members have the scope `instance`. The installation part of `node` differs
per host; `driver_namespaces_list` returns it as `root`.

## Calling A Method

### MCP

A method is called with the tool `driver_method_call`. It takes `key` (the
member key) and `input`, which is the base64 encoding of the JSON argument
document. A method without required arguments accepts an omitted or empty
`input`.

```json
{
  "key": {
    "namespace": "eebusreg",
    "instance": "eebus.primary",
    "node": "installations/lab/instances/eebusreg/eebus.primary",
    "local": "partners"
  },
  "input": "eyJ2aWV3IjoidHJ1c3RlZCJ9"
}
```

The `input` above is `{"view":"trusted"}`. The result has two optional fields:
`native`, the base64 encoding of the method's JSON reply, and `error`, the
error code or text. A failed call can carry both.

### GraphQL

The driver namespace field is `eebusreg_call`. It takes `key`
(`member_key_input`) and `input`, again the base64 encoding of the JSON
argument document, and returns a `tree_method_result` whose `native` and
`error` fields have the meaning given above.

```graphql
mutation {
  eebusreg_call(
    key: {
      namespace: "eebusreg"
      instance: "eebus.primary"
      node: "installations/lab/instances/eebusreg/eebus.primary"
      local: "partners"
    }
    input: "eyJ2aWV3IjoidHJ1c3RlZCJ9"
  ) {
    native
    error
  }
}
```

### Read Attributes

The three attributes are read, not called: `driver_member_get` with the member
key in MCP, `eebusreg_read` with the member key in GraphQL.

## Caller Boundary

The driver distinguishes two callers. The **owner** is a request that arrives on
the owner-only operator socket that the driver factory serves
(`Factory.ServeOperator`): the socket is mode `0600` in a mode `0700`
directory, and the peer must have the same effective user. Every other caller is
**ordinary**. No argument, header or principal selects the boundary. The field
profiles of the two callers are set by the
[raw operator and redaction amendment](msp-068-raw-operator-redaction-amendment.md).

| Members | Ordinary caller | Owner |
| --- | --- | --- |
| Three read attributes | served | served |
| `status`, `partners`, `spine` | served | served |
| The nine pairing methods | served | served |
| The nine runtime reads | redacted rows, `mask_tier=redacted`, `auth_scope=eebus.public.read` | raw rows, `mask_tier=raw`, `auth_scope=eebus.raw.read` |
| The five raw feature methods | `permission_denied` | served |

`driver_method_call` and `eebusreg_call` carry no owner mark of their own, so
this page treats a call through them as ordinary. That a host forwards them to
the owner socket is not established here.

## Member Inventory

| Member | Kind | Arguments | Group |
| --- | --- | --- | --- |
| `remotes` | attribute | none | read attribute |
| `sources` | attribute | none | read attribute |
| `pairing_status` | attribute | none | read attribute |
| `status` | method | none | administration read |
| `partners` | method | `view` | administration read |
| `spine` | method | `partner_id`, `request` and paging fields | administration read |
| `open_pairing_window` | method | `duration_ns` | pairing |
| `close_pairing_window` | method | none | pairing |
| `select` | method | `ski` | pairing |
| `connect` | method | `selection_id` or `ski` | pairing |
| `connect_with_pin` | method | `selection_id` or `ski`, and `pin` | pairing |
| `confirm` | method | `ski` | pairing |
| `cancel` | method | `ski` | pairing |
| `retry_trusted` | method | `partner_id` or `ski` | pairing |
| `untrust` | method | `partner_id` or `ski` | pairing |
| `runtime_status_get` | method | optional `evidence_ref` | runtime read |
| `services_list` | method | optional `evidence_ref` | runtime read |
| `services_get` | method | `id_digest`, optional `evidence_ref` | runtime read |
| `sessions_list` | method | optional `evidence_ref` | runtime read |
| `sessions_get` | method | `id_digest`, optional `evidence_ref` | runtime read |
| `topology_get` | method | optional `evidence_ref` | runtime read |
| `pairing_status_get` | method | optional `evidence_ref` | runtime read |
| `snapshot_capture` | method | none | runtime read |
| `snapshot_drop` | method | `snapshot_ref` | runtime read |
| `features_get` | method | `target` | raw feature |
| `features_data_get` | method | `targets`, optional `timeout_ms` | raw feature |
| `features_data_set` | method | write request | raw feature |
| `mutations_get` | method | `mutation_ref` | raw feature |
| `mutations_rollback` | method | `mutation_ref`, `idempotency_key` | raw feature |

## Read Attributes

| Attribute | Value |
| --- | --- |
| `remotes` | array of `{ski, ship_state, pairing_state}` |
| `sources` | array of `{ski, path, priority, generation, value, observed_at, availability, stopped, declared, authoritative}` |
| `pairing_status` | `{status, reason, backoffs}` |

`ship_state` is `unknown` when the runtime reports none. In `sources`, `value`
is a string, `observed_at` is omitted when unknown, and `availability` is
`available`, `stale` or `withdrawn`. In `pairing_status`, `reason` is an
[administration error code](#administration-error-codes) and `backoffs` is an
array of `{ski, deadline}`; both are omitted when there is nothing to report.
An attribute read that fails reports the failure of the read itself.

## Administration Reads

`status`, `partners` and `spine` reply with one envelope:

| Field | Value |
| --- | --- |
| `contract` | `helianthus.eebus.operator-admin.v1` |
| `request_id` | random request identifier |
| `state_revision` | administration state revision, `0` on a failed request |
| `data` | the method result |
| `error` | `null` or `{code}` |

The method error equals `error.code`. Input is at most 4096 bytes; unknown
fields and trailing data are refused with `invalid_request`.

### `status`

No arguments. `data` holds `readiness`, `status`, `pairing_window`,
`pairing_window_deadline`, `register`, `listener`, `discovery`,
`trusted_count`, `connected_count`, `discovered_count`, `candidate_count`,
optional `degraded_code` and optional `active_action`
(`action_id`, `kind`, `state`, `outcome`, `retryable`, `expiry`). A terminal
`active_action` is reported once.

| Field | Values |
| --- | --- |
| `status` | `DISABLED`, `PAIRING_CLOSED`, `OPEN_EMPTY`, `CANDIDATE_PENDING`, `TRANSIENT_TRUSTED`, `COMMITTING` |
| `pairing_window` | `open`, `closed` |
| `register` | `enabled`, `disabled`, `fault`, `unknown` |
| `listener` | `ready`, `unavailable`, `unknown` |
| `discovery` | `empty`, `valid`, `invalid`, `terminal` |

`readiness` holds `process_readiness`, `eebus_readiness` (`READY`, `DISABLED`,
`STARTING` or `DEGRADED`) and, when degraded, `eebus_degraded_reason`:
`CONFIGURATION_INVALID`, `LOCAL_IDENTITY_UNAVAILABLE`, `LISTENER_UNAVAILABLE`,
`RUNTIME_FACTORY_UNAVAILABLE`, `ADMIN_BOUNDARY_UNAVAILABLE`,
`RESOURCE_IDENTITY_UNAVAILABLE` or `UNKNOWN_STARTUP_FAILURE`.

A terminal action outcome is `connection_completed`, `attempt_timeout`,
`disconnected`, `trust_denied`, `unknown_state`, `pin_required`,
`pin_optional`, `pin_busy`, `pin_rejected`, `pin_unavailable` or
`pin_protocol_error`.

Errors: `invalid_request`; `admin_boundary_unavailable`, with `readiness` still
in `data`, when the instance is not administered; an
[administration error code](#administration-error-codes) from the runtime.

### `partners`

`view` is `trusted`, `connected`, `discovered` or `candidate`. `data` is
`{partners}`. A row holds `view`, `remote_ski` and `last_seen`, and per view:

| View | Further fields |
| --- | --- |
| `trusted` | `partner_id`, `remote_ship_id`, `trust_state` |
| `connected` | `partner_id`, `remote_ship_id`, `endpoint`, `trust_state`, `connection_state` |
| `discovered` | `observation_id`, `brand`, `device_type`, `model`, `endpoint`, `observation_revision` |
| `candidate` | `candidate_state`, `candidate_expires_at` |

Empty text fields are omitted; time fields are written even when they hold the
zero time. `partner_id` and `observation_id` are random capability identifiers.
They are valid for two minutes and only within the state revision that issued
them. At most 128 of one kind and 512 in total are held.

Errors: `invalid_request` for another `view`; `admin_boundary_unavailable` when
not administered, when more than one candidate exists or when an identifier
limit is reached; an administration error code from the runtime.

### `spine`

`partner_id` comes from the `connected` view. `request` selects the page:

| `request` | Required | Refused |
| --- | --- | --- |
| `root` | `partner_id` | `snapshot_id`, `parent_node_id`, `cursor` |
| `children` | `partner_id`, `snapshot_id`, `parent_node_id` | `cursor` |
| `continue` | `partner_id`, `snapshot_id`, `cursor` | none; a `parent_node_id` must match the cursor |

An empty string is not a value. `data` is `{snapshot_id, snapshot_hash,
parent_node_id, nodes, next_cursor}`, and a node is `{node_id, parent_node_id,
kind, sort_key, payload}` with `kind` one of `device`, `entity`, `feature`,
`use_case_claim` or `opaque`. A page holds at most eight nodes. A snapshot
lives two minutes; at most 32 snapshots and 256 cursors are held, and a cursor
is used once.

Errors: `invalid_request`, `admin_boundary_unavailable`, `snapshot_expired`,
`disconnected`, `spine_topology_unavailable`.

## Pairing Methods

The arguments come from one closed object. An unknown field or malformed JSON
fails with the error text `pairing request is invalid` and no reply body.

| Method | Required | Optional |
| --- | --- | --- |
| `open_pairing_window` | `duration_ns`, greater than zero and at most five minutes | `idempotency_key`, `expected_state_revision` |
| `close_pairing_window` | none | `idempotency_key`, `expected_state_revision` |
| `select` | `ski` | `observation_id`, `idempotency_key`, `expected_state_revision` |
| `connect` | `selection_id` or `ski` | `idempotency_key`, `expected_state_revision` |
| `connect_with_pin` | `selection_id` or `ski`; `pin` | `idempotency_key`, `expected_state_revision` |
| `confirm` | `ski` | `idempotency_key`, `expected_state_revision` |
| `cancel` | `ski` | `idempotency_key`, `expected_state_revision` |
| `retry_trusted` | `partner_id` or `ski` | `idempotency_key`, `expected_state_revision` |
| `untrust` | `partner_id` or `ski` | `idempotency_key`, `expected_state_revision` |

A call that names a capability identifier (`observation_id`, `selection_id` or
`partner_id`) must also carry `idempotency_key` and a nonzero
`expected_state_revision`, else it fails with `invalid_request`. An absent or
zero revision otherwise means the current one.

An `idempotency_key` has 1 to 128 bytes, no leading or trailing space and no
line break or NUL. A repeated key with the same request returns the earlier
result with `replayed: true` for two minutes; with another request it fails
with `idempotency_conflict`. At most 128 replays are held.

`select` with an `observation_id` requires `ski` as 40 lowercase hexadecimal
characters; without it, `ski` is looked up in the discovered view. `connect`
and `connect_with_pin` without a `selection_id` use the selection remembered
for `ski` by an earlier `select`. A `ski` sent beside a capability identifier
must match it, else `identity_mismatch`.

`pin` is a JSON string of 8 to 16 hexadecimal characters. It is never returned.
`untrust` also withdraws the remote's sources and monitoring.

### Results

A successful reply holds the fields that apply among `state_revision`,
`outcome`, `replayed`, `action_id` (the two connect methods) and `selection_id`
(`select`). A failure with an administration code replies `{code}` and reports
the same code as the method error.

### Errors

Every pairing method can report an
[administration error code](#administration-error-codes);
`admin_boundary_unavailable` when the instance is not administered. The
following failures are error texts without a reply body:

| Error text | Methods |
| --- | --- |
| `pairing request is invalid` | all |
| `discovered partner is absent` | `select` |
| `selection is absent` | `connect`, `connect_with_pin` |
| `pin is required` | `connect_with_pin` |
| `candidate is absent` | `confirm`, `cancel` |
| `trusted partner is absent` | `retry_trusted`, `untrust` |

A stale identifier is reported as `observation_stale` (`observation_id`,
`selection_id`) or `snapshot_expired` (`partner_id`). A repeated connect key
whose first call is still running waits for it, and reports `attempt_timeout`
if the caller's context ends first.

## Administration Error Codes

`admin_boundary_unavailable`, `unauthenticated`, `forbidden`, `csrf_rejected`,
`invalid_request`, `state_conflict`, `snapshot_expired`,
`idempotency_conflict`, `pairing_closed`, `observation_stale`,
`identity_mismatch`, `association_incomplete`, `candidate_expired`,
`candidate_busy`, `trust_denied`, `listener_unavailable`,
`discovery_unavailable`, `attempt_timeout`, `disconnected`, `backoff_active`,
`terminal_quarantine`, `persistence_failure`, `pin_required`, `pin_optional`,
`pin_busy`, `pin_rejected`, `pin_unavailable`, `pin_protocol_error` and
`unknown_state`. `spine` also reports `spine_topology_unavailable`.

## Runtime Reads

The nine runtime reads take a JSON object whose values are all strings. Empty
input is allowed where nothing is required. A duplicate or unknown argument
fails with `invalid_argument`.

| Method | Arguments | `data` |
| --- | --- | --- |
| `runtime_status_get` | optional `evidence_ref` | `{state, degradation}` |
| `services_list` | optional `evidence_ref` | `{services}` |
| `services_get` | `id_digest`; optional `evidence_ref` | one service row |
| `sessions_list` | optional `evidence_ref` | `{sessions}` |
| `sessions_get` | `id_digest`; optional `evidence_ref` | one session row |
| `topology_get` | optional `evidence_ref` | topology |
| `pairing_status_get` | optional `evidence_ref` | `{pairing}` |
| `snapshot_capture` | none | `{snapshot_ref, expires_at, snapshot_content_hash, evidence_refs, snapshot}` |
| `snapshot_drop` | `snapshot_ref` | `{status}`: `dropped` or `already_gone` |

`id_digest` is a 43-character base64url token or `sha256:` followed by 64
lowercase hexadecimal characters. `snapshot_ref` and `evidence_ref` are
43-character base64url tokens.

Each live read takes one runtime snapshot and reports runtime observations
only. An allowlist, a protected identity, a durable SHIP ID or an open
registration window alone produces no service, session, pairing or topology
row.

### Reply Envelope

| Field | Value |
| --- | --- |
| `meta.contract` | `{name: "helianthus-eebus-mcp", major: 1, minor: 0}` |
| `meta.tool` | operation identifier: `eebus_v1_` followed by the method name |
| `meta.scope` | the read's scope |
| `meta.mask_tier`, `meta.auth_scope` | set by the [caller boundary](#caller-boundary) |
| `meta.mode` | `live` or `evidence` |
| `meta.data_timestamp` | observation time |
| `meta.data_hash` | `sha256:` and 64 lowercase hexadecimal characters |
| `meta.runtime` | `{state, degradation: {reason, since}}` |
| `data` | the result, `null` on failure |
| `error` | `null` or `{code, message, retriable, source_layer}` |

`meta.tool` identifies the operation inside the contract. It is not the name of
a callable tool. The method error equals `error.code`, and the reply body is
still returned.

### Rows

| Row | Ordinary caller | Owner |
| --- | --- | --- |
| Service | `id`, `kind`, `visible`, `paired` | `id_digest`, `ski`, `ship_id`, `kind`, `visible`, `paired`, `name`, `identifier`, `brand`, `type`, `model`, `secondary_digest`, `opaque` |
| Session | `id`, `remote`, `state`, `since` | `id_digest`, `id`, `remote_ski`, `state`, `since`, `opaque` |
| Pairing | redacted pairing state | `remote_ski`, `state`, `since` |
| Topology | `devices` with `entities`, `features` and `usecase_claims` | `devices`, `entities`, `features`, `use_cases`, `opaque` |

Fields that are unavailable are omitted. Ordinary identities are pseudonyms:
HMAC-SHA-256 values under a key that lives only as long as the process.

### Captures And References

`snapshot_capture` fixes one snapshot and returns `evidence_refs`:
`runtime_status_ref`, `services_list_ref`, `services_get_ref`,
`sessions_list_ref`, `sessions_get_ref`, `topology_ref` and
`pairing_status_ref`. A read that receives its own reference as `evidence_ref`
answers from the capture in `evidence` mode.

| Condition | Result |
| --- | --- |
| Reference used with another method or caller boundary | `permission_denied` |
| `snapshot_ref` used as `evidence_ref` | `permission_denied` |
| Unknown reference | `not_found` |
| Reference of a dropped or expired capture | `snapshot_gone` |
| `snapshot_drop` of an unknown root or of an evidence reference | `already_gone` |
| `snapshot_drop` across the caller boundary | `permission_denied` |

### Limits

| Limit | Value |
| --- | --- |
| Live read timeout | 3 seconds |
| Concurrent live reads per caller boundary | 8 |
| Rows per collection | 16384 |
| Capture lifetime | 5 minutes |
| Dropped-capture tombstone lifetime | 5 minutes |
| Active captures per caller boundary | 32 |
| Dropped captures remembered per caller boundary | 256 |

### Errors

| Code | Message | Retriable | Source layer |
| --- | --- | --- | --- |
| `invalid_argument` | `invalid argument` | `false` | `mcp` |
| `not_found` | `not found` | `false` | `mcp` |
| `permission_denied` | `permission denied` | `false` | `policy` |
| `backend_unavailable` | `eeBUS runtime unavailable` | `true` | `eebusruntime` |
| `timeout` | `eeBUS runtime request timed out` | `true` | `eebusruntime` |
| `snapshot_gone` | `snapshot no longer available` | `false` | `snapshot-store` |
| `quota_exceeded` | `snapshot quota exceeded` | `true` | `snapshot-store` |
| `contract_violation` | `eeBUS MCP contract violation` | `false` | `mcp` |

### Hash View

`meta.data_hash` is SHA-256 over the RFC 8785/JCS serialization of `contract`,
`tool`, `scope`, `mask_tier`, `auth_scope`, `mode`, `data_timestamp`,
`runtime_state`, `degradation`, `data` and `error`. For `snapshot_capture` it
leaves out `data.snapshot_ref`, `data.expires_at`, `data.evidence_refs` and
`data.snapshot.meta.captured_at`.

## Raw Feature Methods

`features_get`, `features_data_get`, `features_data_set`, `mutations_get` and
`mutations_rollback` are served to the owner only. Their request, data and error
shapes, CAS rules and rollback rules are the
[raw feature contract](msp-0625-raw-feature-acquisition.md).

| Method | Request | Auth scope |
| --- | --- | --- |
| `features_get` | `{target}` | `eebus.raw.read` |
| `features_data_get` | `{targets, timeout_ms}`: 1 to 16 targets, timeout at most 30000 | `eebus.raw.read` |
| `features_data_set` | `{target, value, read_token, expected_current, idempotency_key, mode, probe_ttl_seconds, constraints_override}` | `eebus.raw.write` |
| `mutations_get` | `{mutation_ref}` | `eebus.raw.read` |
| `mutations_rollback` | `{mutation_ref, idempotency_key}` | `eebus.raw.write` |

The reply is `{meta, request, data, error}` with `meta.contract` equal to
`helianthus.eebus.raw-feature-runtime.v1`, `meta.mask_tier` equal to `raw`, and
`meta.tool` holding the contract's operation identifier. `error` is
`{code, message, retriable, source_layer, details}`, and the method error
equals `error.code`. A request outside the closed shape fails with
`invalid_argument` for every caller; a well-formed request from an ordinary
caller fails with `permission_denied`.

Error codes: `permission_denied`, `invalid_argument`, `unsupported_operation`,
`partial_operation_forbidden`, `constraints_unknown`, `constraint_failure`,
`stale_read_token`, `cas_mismatch`, `runtime_epoch_mismatch`,
`connection_generation_mismatch`, `idempotency_conflict`, `writer_busy`,
`disconnected`, `timeout`, `cancelled`, `remote_error`, `typed_empty`,
`decode_error`, `partial_result`, `outcome_unknown`, `conflict`,
`rollback_failed`, `no_effect`, `not_found`, `secret_detected` and `internal`.
Only `features_data_get` with `partial_result` carries both `data` and `error`.

## Not Established

- Whether a host connects `driver_method_call` or `eebusreg_call` to the owner
  boundary. Without that connection the owner rows and the five raw feature
  methods are reachable only through the driver's owner socket.
- This page does not list the value sets of `trust_state`, `connection_state`
  and `candidate_state`.
- An MCP tool named `eebusreg_call` is not established. In MCP the call is the
  generic `driver_method_call`; `eebusreg_call` is the GraphQL field.
