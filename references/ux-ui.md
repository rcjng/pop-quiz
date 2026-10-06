# Teaching UX and UI design

Teach the learner to create attractive, functional, accessible interfaces: choose
elements, compose them into a useful layout, and refine their appearance and behavior.
Include construction and refinement exercises alongside critique. Finding flaws in
someone else's screen does not by itself teach how to design a new one.

## Choose one design decision

Start each slot with a concrete user, task, and desired outcome. Supply realistic
content, relevant states, and constraints such as screen width or selection rules.
Choose one primary concept and keep unrelated decisions settled so the learner can
explain the effect of their choice. A small form or screen region is usually enough.

Build from foundational choices toward combined design work as the learner's
reasoning supports it. Component selection, grouping, hierarchy, spacing, type,
color, responsive layout, and interaction behavior are possible branches, not a
fixed curriculum. Revisit a principle with a changed task when useful; do not equate
seeing a polished example with being able to apply its design decisions.

## Teach before unfamiliar practice

When the principle is new or the learner lacks a needed prerequisite, proactively
give a short explanation and a rendered, annotated worked example. Do not wait for
them to know which design vocabulary to ask about. Explain the relationship between
the user's goal, the chosen element or arrangement, and its visible effect.

Show how the example was constructed. For layout, move from content priorities to
groups and placement. For styling, show the effect of one controlled change. A
finished attractive screen without this explanation is inspiration, not instruction.

Then give a different brief that requires applying the same principle. Change a
meaningful input, such as option count, task priority, content length, or viewport.
Withhold that practice solution until the learner attempts it or requests an answer.
Keep worked-example annotations separate from practice material; do not label the
practice's preferred control or arrange its content into the intended solution.

For a familiar principle supported by prior reasoning, begin with retrieval or a
design decision and teach through feedback. Accept plain-English placement notes,
numbered blocks, a rough sketch, or component choices with reasons. Drawing skill,
design software, and CSS syntax are not prerequisites for showing design judgment.

## Match the visual to the decision

Render the material the learner needs to inspect. Spatial composition needs visible
blocks and realistic proportions; typography, color, and visual polish need a styled
example. A wireframe can teach grouping but cannot demonstrate a refined type scale
or color treatment. Use interaction states or a small prototype when behavior is
central. A flow diagram alone is insufficient for judging visual composition.

Use available tools that can produce the needed fidelity without imposing setup on
the learner. Inspect the actual rendered result before delivery: confirm readable
text, consistent annotations, relevant content, and the intended comparison. Label
synthetic screens and data as hypothetical. If rendering is unavailable, state the
gap and choose a task that does not depend on an unseen visual; do not claim that
source markup or a written description supplies visual evidence.

Keep comparisons fair. Hold content and unrelated styling constant when teaching
one variable, and use neutral option labels. Include long labels, narrow widths,
or error states when they affect the decision. Avoid accidental clues such as giving
only one candidate careful polish or calling an option the accessible choice.

## Practical lesson and practice pairs

These are adaptable formats. Each row has one primary learning objective; the agent
must supply the actual rendered examples and enough brief detail to answer it.

| Objective | Worked lesson | Changed-brief practice and reasoning to observe |
| --- | --- | --- |
| Choose a component | Render alternative controls for choosing one delivery speed. Explain selection semantics, visibility of choices, and the space tradeoff. | Give an export form with file-format choices and an independent compression setting. Ask for suitable controls and why their behavior matches the brief. |
| Group information | Build a booking summary from content blocks. Annotate proximity, alignment, and how groups support the user's next action. | Supply blocks for a contact editor with a different primary task. Ask the learner to arrange them and explain reading order and group boundaries. |
| Establish hierarchy | Show the same notification using two type treatments. Explain how size, weight, and contrast direct attention without changing its content. | Provide a service-status panel with stated priorities. Ask for a type hierarchy and what the user should notice first and next. |
| Refine spacing | Show a form before and after applying a consistent spacing system. Explain why label-to-control spacing differs from section spacing. | Give a different form and a small spacing palette. Ask for spacing assignments and the relationships they communicate, accepting multiple coherent scales. |
| Adapt a layout | Show wide and narrow versions of a detail screen. Explain how one layout change preserves task order and usable content. | Provide a different screen and narrow viewport. Ask what should stack, wrap, or change presentation, and what information must remain available. |
| Design accessible recovery | Show a short form's initial, error, and recovered states, with an explicit keyboard and announcement sequence. Explain how the user locates and fixes the problem. | Give another validation failure. Ask the learner to place feedback and describe focus, corrective guidance, and retained input through recovery. |

Rotate how the learner practices: select between defensible alternatives, compose
from supplied blocks, refine an existing region, or create a small design from a
brief. Critique remains useful, but do not make every exercise a hunt for mistakes.
Supply a component palette or partially completed layout when the blank page would
test invention more than the target principle.

## Teach visual polish through specific choices

Connect appearance to decisions the learner can repeat. Explain how a restrained
type scale establishes hierarchy, aligned edges improve scanning, related spacing
communicates grouping, and consistent control treatments make actions recognizable.
When appropriate, teach color roles, surface contrast, border weight, icon use, or
content density as their own small lesson. Choose one of these rather than asking
the learner to make an entire screen prettier without a usable criterion.

Explain when a pattern fits. Tables can support comparison across repeated fields;
cards can support distinct items with varied content. Neither is universally better.
Likewise, more whitespace, fewer controls, larger type, or stronger color is not
automatically an improvement. Judge each against the task, content, and constraints.

Give a visible before-and-after example when teaching refinement, then explain what
changed and what stayed constant. Do not conceal functional problems behind polish,
or treat decoration as a substitute for clear hierarchy and useful information.

## Integrate accessibility and distinguish evidence

Make accessibility part of component and layout choices throughout the track.
Include visible labels, meaningful reading order, perceivable states, keyboard
operation, focus behavior, and reflow where relevant. Keep supplied examples usable
outside the target learning objective; do not introduce unrelated barriers as traps.

Distinguish accessibility requirements from design heuristics and aesthetic taste.
When teaching an exact requirement or a particular control pattern, verify the
applicable standard or authoritative pattern guidance and name its version or scope.
Do not present a favorite spacing scale, visual style, or interaction convention as
a universal accessibility rule. Show why a requirement matters in the user's task.

A screenshot supports claims about visible layout, not keyboard operation or
screen-reader announcements. State expected interaction behavior explicitly; report
it as verified only when exercised with appropriate tools. An agent walkthrough is
not participant research, and a polished mock does not establish product usability.

## Respond to the learner's design

Tie feedback to the primary objective and the user's task. Describe which visible
choice supports their reasoning, identify the most consequential gap, and explain
one concrete improvement. Separate a broken requirement from a plausible usability
concern or an optional aesthetic preference. Accept a coherent alternative even
when it differs from the worked example's style.

When feedback depends on appearance, show the relevant visual revision or comparison
and explain the change. Use a small counterexample, such as a longer label or a
narrower viewport, when it exposes the limit of a proposed rule. Combine concepts
only after the learner demonstrates the individual decisions, and keep subsequent
practice focused on the next useful design choice.
