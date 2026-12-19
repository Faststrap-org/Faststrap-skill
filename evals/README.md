# Skill evaluation cases

`evals.json` is a prompt-and-rubric dataset. Each case has an integer `id`, a
`prompt`, and an `expected_behavior` list. This repository does not include a
case runner, model adapter, result store, or grader. The strings in
`expected_behavior` are therefore not executed or scored automatically by the
project's verification scripts.

## What local validation establishes

Parsing the file as JSON and checking its schema, unique IDs, and expected
behavior lists establishes data integrity only. It does not establish that an
agent read the skill, followed the guidance, or improved its output. External
Agent Skills evaluation tooling may load this common shape, but compatibility
and scoring must be confirmed with the specific runner before reporting an
evaluation result.

## Recommended comparative evaluation

To compare skill revisions, run the same prompts against the same coding agent
and model version, with the same tool access, project fixture, environment,
and generation settings. Record the skill revision, model/agent versions,
prompt, tool availability, output, and any checks actually run. Repeat cases
where generation variance could change the result. Compare the previous and
new skill using the same rubric and review outputs without exposing the skill
revision to reviewers where practical.

Score each applicable expected behavior with evidence from the response or
artifact. Mark a criterion as met, partially met, unmet, or not applicable;
record a short evidence note. Treat incorrect Faststrap APIs, broken route or
server behavior, fabricated data/proof, inaccessible critical interactions,
and motion that hides essential content as critical failures. Treat a missing
minor polish detail as a non-critical omission. Do not compensate for a
critical failure by averaging unrelated criteria. Report per-case outcomes,
critical failures, omissions, and evaluator disagreements rather than a single
unqualified aggregate score.

Some criteria require application-specific browser interaction, visual
judgement, or assistive-technology review. Those criteria cannot be established
by JSON validation or signature linting; label them not run unless the relevant
artifact and evidence were reviewed.

The expanded cases 21–35 add product-specific design reasoning, design-system
consistency, Faststrap implementation, responsive behavior, interaction
states, HTMX, accessibility, motion, and verification scenarios. They are
intended to reveal strengths and regressions, not to prove improvement merely
by being present.
