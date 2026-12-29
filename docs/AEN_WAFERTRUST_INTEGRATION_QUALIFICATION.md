# AgentBridge — Cross-Product Qualification Plan for AEN and WaferTrust

AgentBridge remains the shared trust foundation. This plan records integration boundaries; it does not change production target restrictions or qualify real-world execution.

## Product responsibilities

- AgentBridge: agent identity, principal/delegation context, policy evaluation, approvals, budgets, operation state, signed evidence and independent verification contracts.
- AEN: financial mandates, provider account references, payment intents, financial lifecycle, C3 ledger, treasury, reconciliation and partner integrations.
- WaferTrust: equipment/site semantics, protocol adapters, device-owner safety envelopes, lab integration and equipment readback.

Do not fork the governance kernel into either product. Integrations must pin a reviewed AgentBridge version and test the exact API/contract.

## Required shared contracts

1. Principal/tenant identity claims with issuer, audience, expiry, scopes and delegation lineage.
2. Signed authorization binds tenant, principal, agent, target, exact parameters, operation ID, policy version, amount/risk and expiry.
3. Monotonic fencing token and destination acknowledgement; gateway-only approval is not destination enforcement.
4. UNKNOWN lifecycle on lost acknowledgement; authoritative readback and reconciliation before retry.
5. Evidence receipt binds request digest, operation, destination, outcome, observer, sequence and previous head.
6. Independent verifier receives trust roots from its operator, not from the untrusted artifact.
7. Key lifecycle: enrollment, rotation, revocation, expiry, recovery and compromise response.
8. Tenant/site isolation and resource limits across ingress, workers, storage, evidence and egress.

## AEN integration acceptance

- AEN derives principal and tenant from verified AgentBridge/OIDC claims, never request JSON.
- Financial mandate and AgentBridge authority must both allow the action.
- Provider event and financial state are reconciled with independently sourced provider evidence.
- AEN C3 journal records accounting treatment; external settlement remains separately evidenced.
- No AgentBridge approval is treated as proof of bank payment finality.

## WaferTrust integration acceptance

- AgentBridge authorizes the operation, but final equipment boundary atomically enforces fencing and unique operation identity.
- WaferTrust validates equipment/site identity, safety envelope, current state and OEM interlocks before any allowed write.
- Independent witness service is operated outside the gateway's administrative domain.
- Independent readback verifies physical outcome; signed receipt alone is not proof of actuation.
- If destination cannot fence, write capability remains disabled.

## Production restrictions retained

The current AgentBridge production target restrictions remain in force. Generic MCP/A2A/ACP transports do not become qualified destinations merely by being wrapped by AEN or WaferTrust. SQLite/PostgreSQL destination reference implementations and synthetic evaluations are bounded examples, not proof of physical equipment enforcement or external bank settlement.

## Exit gates

- [ ] Exact pinned AgentBridge commit and dependency/SBOM review for each product.
- [ ] Contract tests for identity, delegation, approval, budgets, UNKNOWN and evidence.
- [ ] Cross-tenant and cross-site adversarial tests.
- [ ] Destination-owner accepted fencing implementation.
- [ ] Independently operated evidence witness and verifier.
- [ ] Forced process crash, partition, lost-ACK, replay and stale-leader trials.
- [ ] Backup/restore and measured RPO/RTO.
- [ ] Independent security review and signed external acceptance.
