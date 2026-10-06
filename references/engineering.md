# Engineering question design

Use these guides to select evidence and reasoning tasks for engineering questions. Load only the domains needed for the current exercise. Choose one main task; the suggested formats are alternatives, not a checklist to give the learner.

## Data structures and algorithms

Give concrete inputs or an operation sequence, the required output, and constraints that affect the choice of algorithm. State assumptions such as whether input is sorted, duplicates are allowed, or memory is bounded. For graphs and trees, show the structure rather than relying on a long verbal description. Define the input size before asking about complexity.

Ask the learner to trace a changed input, choose a structure, identify a broken invariant, or sketch an algorithm. When teaching, start with a small example that exposes why an obvious approach fails. Feedback should distinguish a correct result from an algorithm that remains correct across inputs, then examine time and space under the stated assumptions.

**Useful formats:** an annotated graph, an array with indices, a sequence of operations, or a short trace table. Include an empty, repeated, or boundary input when it tests the same concept without adding another puzzle.

## Frontend systems

Provide the relevant component or pseudocode, initial UI state, user actions, and the execution facts needed to reason about the result. For performance questions, distinguish computation, network delay, rendering, and browser work with a small trace or timing table. For asynchronous questions, show when work starts and completes. Name the framework and version only when its semantics matter, and verify those semantics before using them as the answer.

Ask for a prediction of what the user sees, a diagnosis of an interaction failure, or a change at the owner of the problematic state or work. Teach through the relationship between events, state, and rendered output. Feedback should examine observable behavior, state ownership, lifecycle, and recovery, rather than rewarding a familiar hook or optimization by name.

**Useful formats:** a component snippet beside two rendered states, an event timeline, or a small performance trace. Keep unrelated component code out of the question.

## Backend systems

Show the participating services or workers, the request or message path, and the guarantees each boundary provides. State relevant assumptions about ordering, retries, persistence, concurrency, and failure. A topology diagram explains where work occurs; a sequence diagram or interleaving explains when it occurs. Supply concrete records or logs when diagnosis depends on them.

Ask the learner to trace one failure, evaluate a consistency or availability tradeoff, or choose where a guarantee belongs. Teach with a short successful path followed by one changed condition. Feedback should check whether the proposed guarantee survives the stated failure, what information its owner has, and what cost or limitation the design introduces.

**Useful formats:** two-worker interleavings, request/response sequences, queue delivery records, or a diagram with explicitly labeled trust and persistence boundaries.

## Full-stack integration

Pair the UI states with the API contract and the server-side lifecycle. Include relevant request and response shapes, identifiers, error meanings, and what survives navigation or refresh. Separate facts known by the client from facts owned by the server. If the question concerns recovery, show the interrupted interaction and what evidence remains afterward.

Ask the learner to map an API outcome to a UI transition, locate conflicting ownership, or design one recovery path. Teach by following a single user action across the boundary and back to visible feedback. Assess whether the proposed flow handles ambiguity, preserves user input, and keeps the UI truthful about server state.

**Useful formats:** a small state diagram beside an API table, a request timeline with screenshots, or an interrupted workflow with one missing transition. Avoid requiring a complete application architecture for a single interaction.

## DevOps, CI/CD, and production operations

Provide a compact pipeline or deployment diagram, the relevant configuration or commands, and evidence from the point where behavior diverges. Define the intended release policy and operational constraints. Distinguish source revisions, built artifacts, deployed revisions, and traffic routing when those identities matter; use synthetic hashes or identifiers. Logs should carry timestamps or stages, and metrics should include a time window, units, denominators, and the cohort being measured.

Choose a task that matches the evidence: identify the next discriminating check, correct a pipeline condition, explain a deployment failure, or decide whether to promote, hold, or roll back. If evidence cannot establish a cause, ask for the next check instead of demanding a diagnosis. Teach how each check separates competing explanations. Feedback should connect the decision to the release contract, consider reversibility, and distinguish healthy infrastructure from healthy user requests.

Use short evidence packets rather than a vague statement that a build or deployment failed. Include enough surrounding successful stages to locate the failure, without burying the relevant signal in a full log dump.

### Hypothetical exercise skeleton

All values and configuration below describe a toy deployment system.

```text
Pipeline: build -> test -> staging -> 10% candidate traffic -> gate -> 100%
Tested, staged, and candidate artifact: sha256:aaa...111
Gate configuration: promote if global_error_rate < 1%
Release policy: candidate errors < 1% and candidate p95 latency < 300 ms
Rollback: route traffic to the previous version; no schema changes involved

Five-minute observation window:
Cohort     Requests   Failed requests   p95 latency
Previous      9,000                18        140 ms
Candidate     1,000                40        420 ms

Gate log: global_error_rate=0.58%; promotion_allowed=true
```

**Main task:** Choose the next rollout action and justify it against the release policy. Point to the evidence that should control the decision, including whether the configured gate enforces that policy.

Keep this as one decision exercise. Do not append separate questions about container internals, networking, or incident management.

## Databases and data modeling

Provide the relevant schema, representative rows, and the actual query or transaction sequence. Include cardinality, selectivity, existing indexes, ordering requirements, or execution-plan excerpts when they affect the answer. State the database and version for implementation-specific behavior; otherwise define a toy model and avoid implying that every engine behaves identically.

Ask the learner to predict returned rows, identify an integrity gap, compare index choices for a particular workload, or trace a transaction anomaly. Teach the access pattern or consistency requirement before introducing the mechanism that supports it. Feedback should connect the proposal to the supplied query and data distribution, including write costs or contention where relevant.

**Useful formats:** a schema with a few rows, a query beside a simplified plan, or a two-transaction timeline. Distinguish a logical data model from assumptions about physical row order.

## Security and privacy

State the intended access policy, the trusted identity, the requested resource or operation, and the relevant trust boundary. Include enough request, session, or pseudocode detail to distinguish attacker-controlled input from trusted facts. For privacy questions, specify what data is collected, who receives it, and the product purpose or retention requirement. Keep examples synthetic and self-contained.

Ask the learner to assess one access decision, locate a missing control, minimize unnecessary data exposure, or explain how a failure crosses a trust boundary. Teach through a legitimate request and a minimally changed counterexample. Feedback should identify where the policy must be enforced and verify that legitimate use still works; naming a vulnerability without explaining the violated rule is incomplete.

**Useful formats:** a request paired with a policy table, a short handler, a data-flow diagram, or contrasting allow/deny cases. Avoid guessing an unstated sharing or ownership policy.

## Testing and debugging

Provide the behavior contract, the relevant implementation or test, and a failure trace or contrasting observations. Identify what is real and what is mocked, which observable behavior the test can see, and any timing or concurrency assumptions. A failing assertion alone rarely gives enough evidence to distinguish a product bug, an incorrect expectation, and an unfaithful test seam.

Ask for one diagnostic hypothesis with a discriminating check, the smallest useful regression test, an improved assertion, or a missing behavior case. Teach by connecting an input or event to a user-visible or contract-level outcome. Feedback should ask whether the proposed check fails for the reported defect, passes for a conforming implementation, and avoids depending on irrelevant implementation details.

For asynchronous behavior, define controllable events or a bounded observable condition. Do not require the learner to run a test framework. Plain-English setup, action, and expected outcome can express the important reasoning as clearly as code.

### Hypothetical exercise skeleton

This toy quotation function may call a provider at most twice. It retries once after a timeout. Any other error must be returned to the caller without another provider call.

```text
Implementation:
  try:
    return provider.quote()
  catch any error:
    return provider.quote()

Existing test:
  Fake provider outcomes: Timeout, then Quote(12)
  Assertion: quotation result equals Quote(12)
  Result: pass

Reported failure trace:
  Provider call 1 -> PermissionDenied
  Provider call 2 -> Quote(12)
  Caller receives Quote(12)
```

**Main task:** Describe the smallest regression test that captures the reported contract violation. Include its controlled provider behavior and the observable assertions that would establish the required outcome.

Assess the chosen case and assertions before discussing framework syntax. A second exercise can change the failure type or timing after the learner understands the first case.
