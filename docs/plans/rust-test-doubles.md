# Rust test doubles and test support

Status: done

## Scope and decision

Extend `catalog/skills/rust-testing/SKILL.md` and add a linked reference under
the same skill for the worked example and Cargo checks. The `rust-axum` pack
already selects this skill, and choosing and placing doubles fits its existing
`balanced` tier. A standalone Rust skill would add a second activation point
for the same test work. A shared skill would require coordinating selection
across stacks for a short policy that Vitest and pytest already teach in context.
Designing a new public contract can still warrant `deep` routing under the
existing model-routing guidance.

The portable policy is to use real domain logic, choose fakes for meaningful
state or behaviour, use stubs for fixed outcomes, and record interactions only
when they form part of the contract. Give every test fresh state and promote
local helpers after reuse. Producer ownership and contract parity also apply
across stacks. Rust needs concrete guidance on trait-object ports, telemetry
capture, paused time, module visibility, conditional compilation, and Cargo
feature resolution.

The maintainability reviewer already checks misleading tests and fixtures that
hide intent. The teaching rule covers how to explain trade-offs. Neither needs
Rust-specific policy, and the pack can use its existing skill selection.

## Implementation and acceptance

1. **Balanced.** Add a short chooser with a small worked example using an
   `Arc<dyn Port>` seam. Include a hand-written fake, a fixed response or error
   stub, and where an outbound spy earns its cost. Cover in-memory OpenTelemetry
   exporters, scoped tracing capture, and paused Tokio time. Keep fixture and
   router setup local until shared use, and name production in-memory adapters
   for their actual role.
2. **Balanced.** Explain inline `#[cfg(test)]` modules, shared crate-internal
   support, and `tests/` integration crates, including private access and
   binary-only crates. Show test-only dependency features in dev-dependencies
   and checks against the production feature graph and release invocation.
3. **Balanced.** Show a default-off producer-owned test-support feature and how
   a consumer opts in through dev-dependencies. Run common contract cases
   against real and fake implementations. For HTTP consumers, show versioned
   request/response fixtures or schemas checked by the producer and served by
   the consumer's fake endpoint or in-process transport.
4. **Balanced.** Explain why conditional compilation changes dead-code results
   across targets, when lint expectations become unfulfilled, and why default
   and supported feature-enabled Clippy builds both matter. Verify the example,
   release feature exclusion, downstream opt-in, and lint cases in scratch
   Rust projects. Record toolchain and crate versions and flag any remaining
   claims that were not verified locally.
5. **Fast.** Run `python3 scripts/aibundle.py validate`,
   `python3 -m unittest discover -s tests`, and a scratch `rust-axum` install,
   render, and render check. Confirm the reference ships with the skill. Record
   the behaviour change and verification in the review log.

## Docs impact and rollout

Update the Rust testing skill, its reference, and the bundle review log. No
architecture documentation or ADR is needed for this reversible catalog change.
Generated outputs are checked in the scratch install. `imports/` is an archive.
Adoption in `movie-recommendation-service` belongs to issue #20 in that repository,
including shared router setup, adapter naming, and the release feature check.

## As-built

The existing Rust testing skill now links to a reference covering the stock-port
example, producer and consumer feature wiring, HTTP fixtures, and release and
lint checks. Catalog validation, the Python suite, and a scratch `rust-axum`
install and render passed. Rust and Cargo 1.96.1 checks used Tokio 1.48.0. See
the review log for verification details.

At the user's request, the recommendation service also received the guidance on
`ai/rust-test-support`. Its existing sync workflow regenerated all five assistant
copies. Service code and issue #20 implementation remain outside this update.
