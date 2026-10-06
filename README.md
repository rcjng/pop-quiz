# Pop Quiz

An agent skill for approachable software engineering practice and visual design
lessons. It works with skill-enabled coding assistants, including Codex, Claude Code,
and compatible Grok clients.

Questions use the material the subject needs: traces for asynchronous behavior,
pipeline evidence for deployment problems, and visible mockups for layout and styling.
When a topic is unfamiliar, the skill teaches the foundation and offers a smaller
practice task. You can answer in plain English, ask for a hint, or request the answer.

## What you can practice

A full round includes one question in each of nine domains:

| Domain | Examples of the work |
| --- | --- |
| Data structures and algorithms | Trace operations, choose structures, explain invariants and complexity. |
| Frontend systems | Predict rendering, trace state, diagnose responsiveness and asynchronous behavior. |
| Backend systems | Reason about concurrency, caching, messages, retries, and service guarantees. |
| Full-stack integration | Follow a user action across UI, API, service, and persistence boundaries. |
| DevOps and CI/CD | Interpret configuration, logs, artifacts, and rollout evidence. |
| UX/UI design and accessibility | Choose components, compose layouts, refine visual style, and design accessible behavior. |
| Databases and data modeling | Work with schemas, queries, indexes, constraints, and transactions. |
| Security and privacy | Trace trust boundaries and assess concrete access decisions. |
| Testing and debugging | Distinguish hypotheses, improve assertions, and choose useful test boundaries. |

You can answer any subset. Individual questions usually take 2–5 minutes; richer cases
may take 5–10. A full round takes longer and can be completed across several exchanges.

UX/UI lessons teach how to build a screen as well as how to critique one. New principles
use an annotated visual example, an explanation of the choices, and a fresh brief to
practice. Feedback connects component choice, layout, typography, spacing, and color
to the user's task and relevant accessibility constraints.

## Use it

After installation, ask your assistant:

- “Use Pop Quiz for a full practice round.”
- “Give me one backend question about retries.”
- “Use Pop Quiz to teach me how to choose form controls.”
- “Help me practice arranging a settings page. Start with a visual example.”
- “Explain the answer to question 5 directly.”

Codex also supports an explicit `$pop-quiz` mention. Invocation syntax and automatic
skill selection vary by client; normal-language requests remain the portable examples.
The skill does not require you to install dependencies or write code to answer questions.

## Install

Clone the repository to a location you want to keep:

```sh
git clone https://github.com/rcjng/pop-quiz.git
cd pop-quiz
```

Link this checkout into each client you use. For example, on macOS or Linux:

```sh
python3 - <<'PY'
import os
from pathlib import Path

skill_dir = Path.cwd().resolve()
assert (skill_dir / "SKILL.md").is_file(), "Run from the cloned repository."
client_roots = (
    Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser(),
    Path.home() / ".claude",
    Path.home() / ".grok",
)
links = [root / "skills" / "pop-quiz" for root in client_roots]

for link in links:
    for parent in link.parents:
        if (parent.exists() or parent.is_symlink()) and not parent.is_dir():
            raise SystemExit(f"Skill parent is not a directory: {parent}")
    if link.is_symlink() and link.resolve() == skill_dir:
        continue
    if link.exists() or link.is_symlink():
        raise SystemExit(f"Preserve or move the existing installation first: {link}")

for link in links:
    link.parent.mkdir(parents=True, exist_ok=True)
    if not link.is_symlink():
        link.symlink_to(skill_dir, target_is_directory=True)
PY
```

Keep only the clients you use in `client_roots`. Codex honors `CODEX_HOME` when set.
The installer accepts matching links and checks for conflicting entries and
non-directory parents before creating links. A copy of the skill directory
can be used where symlinks are unavailable. Restart the client or open a new session,
then verify that it discovers `pop-quiz` in its skill list. Grok support depends on a
client that loads `SKILL.md` directories from its skill root.

The skill contains instructions, not a model, scheduler, or rendering engine. It uses
the current assistant's tools. A visual lesson needs a host that can render and inspect
an appropriate artifact; capabilities differ across desktop and terminal clients.
Optional teaching or design skills can supply additional guidance, but no private
plugin, service, or repository is required.

## Scheduling and continuity

Use your assistant's automation feature to schedule a round. Keep the schedule, time
zone, target conversation, and duplicate-delivery rule in that automation. Its prompt
can call the installed skill rather than copy the teaching instructions:

> Use Pop Quiz to deliver one full round in this conversation on the configured
> schedule. Apply the local delivery window and avoid a second scheduled round on the
> same day. Use earlier questions and responses in this conversation for continuity.
> Do not send extra reminders about unanswered questions.

The skill itself does not create schedules or persistent learning records. Questions
and answers stay in the conversation. Installing the same skill in several clients
shares its instructions; it does not synchronize chat history or learning progress.

## Structure

- [`SKILL.md`](SKILL.md) defines scope, pacing, evidence, feedback, and continuity.
- [`references/engineering.md`](references/engineering.md) describes technical question formats.
- [`references/ux-ui.md`](references/ux-ui.md) explains visual design teaching and practice.
- [`agents/openai.yaml`](agents/openai.yaml) supplies optional Codex interface metadata.
- [`evals/evals.json`](evals/evals.json) contains focused behavioral smoke cases.

Keep shared behavior in the entrypoint and subject-specific guidance in the references.
Changes should improve an observable teaching or practice outcome rather than add
templates for every possible question.

The smoke cases cover diagnostic evidence, direct explanations, and question scope.
They do not establish automatic discovery, visual rendering quality, scheduled
delivery, multi-turn learning, or improved learning outcomes.

Run the installer checks with Python's standard library:

```sh
python3 -m unittest discover -s tests
```

These checks use temporary directories to verify installation, repeated runs, and
preservation of conflicting entries. The behavioral cases use the separate
`skill-evals` runner when available; they are not part of the installer checks.
