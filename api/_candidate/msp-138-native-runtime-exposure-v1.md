---
canonical_source: "Project-Helianthus/helianthus-docs-eebus:api/_candidate/msp-138-native-runtime-exposure-v1.md"
owner_domain: "api"
license: "AGPL-3.0-only"
publication_status: "candidate"
claim_status: "evidence-backed"
source_class: "derived_inference"
evidence_ids: "EV-20260711-001"
hypothesis_status: "draft"
falsifier: "A reviewed implementation replaces an implemented native runtime value with a digest-only, redacted, sanitized, or semantic-only projection."
candidate_output: "true"
stable_navigation: "false"
search: "false"
sitemap: "false"
versioned_bundle: "false"
release_bundle: "false"
candidate_output_path: "api/_candidate/msp-138-native-runtime-exposure-v1.md"
---

# Candidate Native eeBUS Runtime Exposure v1

This successor contract defines the active direction for static and runtime
eeBUS boundaries. It supersedes the runtime redaction requirements in the
historical MSP-06, MSP-036, MSP-068, and related HA-wiring candidates without
rewriting their frozen publication records.

The following byte-frozen historical candidates remain available as records,
but their runtime redaction rules are superseded by MSP-138:

- `api/_candidate/msp-06-eebus-mcp-v1.md`
- `api/_candidate/raw-snapshot-view-v1.md`
- `api/_candidate/msp-068-raw-operator-redaction-amendment.md`
- `architecture/_candidate/ha-addon-runtime-wiring.md`

## Native Preservation Boundary

When an implementation has a value, its static/runtime API and MCP boundary
preserve implemented native payloads, identifiers, raw frames, registers, configuration,
and other protocol data. Each value carries its available protocol version,
observation context, and source context. A boundary must not replace a native
value with a digest, hash-only reference, redaction marker, sanitized value, or
semantic substitute.

The API must not select, erase, or rewrite native data merely because it is
sensitive, unknown, candidate-only, or associated with a mutating protocol
operation. Missing data is reported as unavailable with its available native
error/context; it is never fabricated from another observation.

Semantic promotion is a separate step that selects what is promoted. A
semantic consumer may choose qualified facts, but it does not redefine, remove,
or become the only path to the native record.

## Runtime And Action Boundary

Reading or returning a supported native value does not itself authorize a live
operation. Hardware writes, credentials, deployment, and real I/O retain
action-time operator confirmation. Implementations may construct commands and
exercise fake or replay executors without that confirmation, provided they do
not contact a real device.

Opaque handles for a pending mutation or an action capability remain capability
objects, not replacements for protocol-native observations. They may remain
non-forgeable while the associated native data stays available.

## Managed factory bind configuration

The eeBUS driver's `Factory.BindFlags` registers the existing eeBUS launch
flags on a host-provided flag set. The host calls the returned closure after
parsing and assigns the managed instance key. Each flag binding retains its own
options. An instance may alternatively supply opaque options to the same
factory's `Plan` method.

The `interfaces`, `subnets`, and `listen_port` options select the native
listen address. An enabled instance requires one explicit interface, at least
one valid subnet, an absolute state root, closed pairing, and a nonzero port.
IPv4-mapped interface addresses become IPv4. An IPv6 link-local address carries
the selected interface zone. The factory considers the union of configured
prefixes and requires one distinct eligible address. Direct native
`Interface` and `ListenAddress` options remain available to concrete callers.

A disabled instance with inert options performs no interface lookup and opens
no listener. The existing certificate, private-key, and trust-store path flags
are parsed so the factory can reject legacy credential paths during Plan.
The operator MCP socket remains gateway-owned.

An enabled managed peer completes startup after the initial native runtime
snapshot is available to pairing. Cancellation or shutdown ends an attempt
that is still waiting for that snapshot.

The source for the flag spellings, precedence and address selection is the
[Gateway donor revision](https://github.com/Project-Helianthus/helianthus-gateway/tree/37f18bba/cmd/gateway).
The [native owner issue](https://github.com/Project-Helianthus/helianthus-eebusreg/issues/267)
records the move. Gateway deployment depends on its separate managed-driver cutover.

## Operator Socket Location

Nothing but the eeBUS store may live in the state root, so the owner-only
AF_UNIX operator MCP socket lives beside it at
`<state-root>-operator/operator-mcp.sock` (`/data/eebus-operator/operator-mcp.sock`
in the Home Assistant add-on), and the gateway removes once at start a stale
`operator-mcp.sock` that an earlier build left in the state root. The frozen
MSP-06 page, its raw schema `operator_socket` constant and the MSP-068 amendment
describe the earlier location, `/data/eebus/operator-mcp.sock` inside the state
root; the directory and socket modes and the peer-credential proof they describe
are unchanged.

The gateway flag `-eebus-operator-socket-dir` selects an explicit directory,
which must be absolute, outside the state root, and short enough that the full
`<directory>/operator-mcp.sock` path fits the platform AF_UNIX socket-path limit;
an invalid or unusable explicit directory fails gateway startup. If the default
path is too long or its parent cannot be created, the gateway uses a bounded,
private per-instance directory under the temporary directory (under `/tmp` if
the temporary-directory path leaves insufficient room); if that fallback cannot
be served, the gateway continues without the operator endpoint and eeBUS
readiness is degraded with `admin_boundary_unavailable`.

The deployment must not alias the state root through a symlink or bind mount
that makes another path the same directory: socket exclusion relies on path
construction, and an aliased state root makes the eeBUS store refuse the foreign
entry. Fallback and start failures are reported by category only, without paths.

## Public Repository Boundary

The sole redaction boundary is publication into a public repository. Documents,
fixtures, tests, PR text, and examples use synthetic fixtures and must not
contain an operator's actual captures, identifiers, credentials, endpoints,
trust-store material, or lab data. This publication rule does not require a
runtime/API/MCP projection to suppress an implemented native value.

## Migration

The frozen `api/eebusruntime-v1/` publication record remains historical and
byte-identical. Successor implementation work updates its own versioned native
contract in `helianthus-eebusreg`, then updates gateway and consumer bindings
through their normal docs gates. No semantic registry, DriverManager, or
gateway rewrite is implied by this documentation change.
