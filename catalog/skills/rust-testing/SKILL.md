---
name: rust-testing
description: Create, organise, refactor, review, or explain Rust tests for services and libraries, including test doubles and fixtures, feature-gated test support, in-process Axum router tests, paused Tokio time, telemetry contracts, and smoke tests.
license: MIT-0
metadata:
  routing-tier: balanced
  routing-effort: medium
---

# Rust Testing

Choose the smallest test boundary that proves the behaviour. Before refactoring,
treat the existing router and failure-path tests as the regression suite.

## Layers

- **Unit:** domain rules, bounds and defaults, parsing, and response/error mapping
  as ordinary functions (`#[cfg(test)] mod tests`).
- **Handler:** call an in-process Axum `Router` with `tower::ServiceExt::oneshot`
  and assert status, headers, and JSON without binding a port.
- **Async:** use `#[tokio::test]` only when the behaviour is genuinely async.
- **Integration:** `tests/` crates for public API behaviour across modules.
- **Smoke:** start the built binary or container separately to check health,
  readiness, shutdown, and exporter configuration.

## Test doubles and fixtures

- Run real domain logic and application services. For an existing port with
  shared ownership, inject a hand-written double through `Arc<dyn Port>`.
- Use a **fake** for meaningful behaviour or state, such as a repository that
  stores records. Use a **stub** for a fixed result or forced error.
- Use a **spy** to record an outbound action, or a **mock** to check an expected
  interaction, when that interaction is the contract. Consider a mocking crate
  when repeated contract expectations would be harder to maintain by hand.
- Give each test fresh state. Keep fixture builders and router setup local until
  multiple modules use them. Share setup while keeping inputs and assertions
  visible. Name production in-memory adapters for their role, such as
  `InMemoryCatalog`, and reserve `FakeCatalog` for a test double.

## Placement and ownership

- Put tests that need private access in a child `#[cfg(test)] mod tests`.
  Share helpers across unit modules through a crate-root `#[cfg(test)]`
  support module. Keep test-only dependencies and features in dev-dependencies.
- Put public library API or process tests in `tests/` and share their helpers
  via `tests/support/mod.rs`. Integration crates cannot import private items
  or binary internals. Keep binary-only router tests in the binary crate unless
  there is a reason to expose a library API.
- Publish a producer-owned fake when multiple consumers need the same stable
  contract. Use a default-off feature and run common contract cases against the
  fake and the real implementation. At an HTTP boundary, publish versioned
  fixtures or schemas that the producer checks against its API. Consumers can
  serve matching responses through a fake endpoint or in-process transport.
- See [Test support](references/test-support.md) for a worked example, feature
  gates, release verification, and the lint matrix.

## Determinism

- Use table-driven cases for bounds, defaults, and enumerated outcomes.
- Use paused Tokio time (`start_paused = true`, `tokio::time::advance`) for delays and timeouts.
- Avoid real sleeps, randomness without a fixed seed, and external network calls in ordinary tests.
- Give each test fresh state. Serialise only tests that truly share global
  telemetry or process state.
- Do not make statistical assertions about random behaviour. Inject the source of randomness instead.

## Observability

- Test `traceparent` parsing, including rejection of malformed and all-zero IDs.
- Test metric attribute construction as bounded data rather than relying on a live collector.
- Capture emitted telemetry with an in-memory OpenTelemetry exporter or a scoped
  tracing subscriber. Assert relevant attributes and events, and flush buffered
  exports before inspecting them.
- Keep exporter integration as a separate smoke boundary.

## Failure coverage

- Invalid and extreme inputs, plus missing or malformed propagation headers.
- Every enumerated error variant and its public mapping.
- Telemetry disabled, and exporter setup failure.
- Graceful shutdown and health/readiness contracts when they change.

Run focused tests while developing, then `cargo fmt --all -- --check`,
`cargo clippy --all-targets -- -D warnings`, and `cargo test --all-targets`.
