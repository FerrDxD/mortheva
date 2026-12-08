# Direction Exploration and Choice Design

## Intent

Make Thalia's visual-route exploration genuinely comparative and make its final recommendation traceable to the brief and screen purpose, rather than personal taste.

## Goals

- For an open brief, compare three materially different visual routes.
- Define two to four decision criteria from the brief and screen purpose before comparing routes.
- For each route, state its thesis, material/value structure, focal hierarchy and accent roles, risk, criterion-by-criterion fit, and trade-off.
- Recommend one route with explicit reasons the alternatives lose and a condition that could change the recommendation.
- For a pinned aesthetic, explain its visual logic and trade-offs without inventing formal alternatives.

## Non-goals and constraints

- Do not change visual hierarchy rules, palette/search data, or accessibility/conformance requirements.
- Do not introduce numeric scoring or imply false precision; use concise evidence-linked qualitative comparisons.
- The brief remains authoritative. Criteria must not redirect an already-pinned aesthetic.

## Approaches

1. **Route cards only:** richer route descriptions and a rationale. Rejected because selection could still be justified post hoc by taste.
2. **Route cards plus predeclared decision criteria (chosen):** derive 2–4 criteria from the brief before route comparison, show each route's fit and trade-off, then recommend and record a reversal condition. This makes the choice auditable while avoiding arbitrary scores.

## Deliverables

- Update `skills/mortheva/SKILL.md` rules, workflow, direction-block contract, and completion checks.
- Update `agents/thalia.md` route comparison and output contract to match.
- Update `README.md` feature summary.
- Bump all package/plugin/skill manifests consistently to `1.3.0`.

## Acceptance

- Open-brief guidance requires exactly three materially distinct routes and 2–4 criteria written before comparison.
- Every route is compared against the same criteria, with evidence, trade-off, risk, recommendation, rejection rationale, and reversal condition.
- Pinned-direction guidance explicitly avoids ceremonial alternatives while still explaining the direction's logic and trade-offs.
- No numeric route score is required; accessibility remains an unchanged guardrail.
- Tests pass, manifests parse and agree on `1.3.0`, and `git diff --check` is clean before commit/push.
