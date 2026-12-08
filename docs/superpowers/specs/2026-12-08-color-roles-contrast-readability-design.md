# Color Roles, Contrast, and Readability Design

## Intent

Make Thalia's palette decisions executable and reviewable on every game surface: each color has a semantic role and scope, and each required reading/color pairing has measured evidence against the applicable floor.

## Goals

- Preserve the chosen visual thesis and palette character while giving every color an explicit job, scope, and affected states/elements.
- Add a per-surface color/readability ledger recording role, foreground/background pair, measured contrast, applicable floor, status, and local remediation when it fails.
- Measure on the actual reading surface and distinguish primary text, metadata, large text, and non-text/interactive boundaries under existing Mortheva thresholds.
- Keep world atmosphere distinct from reading surfaces; a dark world does not justify dim required text.
- When a pairing fails, adjust the smallest affected role, plate, boundary, or state encoding first; do not neutralize the whole palette or conceal a failure.
- Reflect the color-role contract in Thalia's direction block, output requirements, rendered review, README, and a consistent version bump.

## Non-goals and constraints

- Do not change palette data, computed contrast tooling, typography floors, or accessibility mandates.
- Do not invent or hand-edit contrast ratios; use computed data or a computed pair measured on the relevant surface.
- Do not infer that a palette row's ratio applies to derived plates or all surface/state combinations.
- Do not use color as the sole signal for state when another channel is required by the brief/conformance constraints.

## Approach

Use a per-surface ledger integrated into the existing numbered DIRECTION block rather than a separate detached color report. The ledger keeps color semantics and measured readability together where Ophelia can execute them, while preserving the existing palette dataset and craft-floor thresholds.

## Proposed ledger fields

For each surface and required color pairing: surface/state; semantic role and scope; foreground and actual background/plate; affected text or UI element; content class (primary, metadata, large, non-text/boundary); computed contrast; applicable floor; pass/fail; and, on failure, the smallest local correction plus a remeasurement requirement.

## Acceptance

- Every surface has named color roles and their element/state scope, including accents and danger/warning roles where present.
- Required foreground/background pairs are listed per actual reading surface and relevant states; derived plates are measured independently.
- Ledger records computed ratios, the correct existing floor, and explicit pass/fail; failed entries cannot be treated as complete without local remediation and remeasurement.
- Visual review confirms rendered role use and reading legibility; world darkness is not used to excuse dim text.
- Existing palette/build/tests remain unchanged and pass; all manifests are consistent at `1.4.0`, with clean diff checks.
