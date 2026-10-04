---
name: hqa-research-task
description: Inspect Agent v0.2 research workflow facts; rebuild only the derived local projection when recovery is requested.
version: 0.2.0
platforms: [macos]
metadata:
  hermes:
    tags: [hqa, research, workflow, audit]
---

# HQA Research Task authority

This skill provides inspection and bounded projection recovery for the local Agent v0.2 research
workflow authority. It can inspect canonical facts and rederive the local
projection from those facts. It cannot append workflow facts or advance a Task
or Attempt.
This skill remains inspect/rebuild-only; it is not a formula SaaS client and
cannot enqueue research.

## Inspection commands

```bash
__HERMES_SCRIPTS_DIR__/hqa-research-task.sh show --task-ref <task-ref>
__HERMES_SCRIPTS_DIR__/hqa-research-task.sh events --task-ref <task-ref> --limit 100
__HERMES_SCRIPTS_DIR__/hqa-research-task.sh audit
```

`show` returns one exact Task snapshot. `events` returns its canonical event
history after an optional cursor. `audit` checks journal/projection consistency.

## Projection recovery

`__HERMES_SCRIPTS_DIR__/hqa-research-task.sh rebuild`

`rebuild` is a local write: it replaces the derived projection from the canonical
journal and does not append a workflow fact. Use it when the user requests or
has already authorized this exact recovery; inspection/audit alone does not
authorize rebuilding. Existing recovery authorization does not need repeating.

Use exact `task_ref`, `event_id`, refs, digests, and cursors returned by the
authority. Treat every non-zero exit as fail-closed.

This skill does not inherit the local-trust product writer's authority. Local
Web Chat and the supervised same-chat coordinator/worker may be enabled, but
these commands remain inspection/rebuild-only. Public/release/live writes stay
closed. The old product-wide claim “`chat_write_ready` stays OFF” is retired;
it is not a property of this skill. This skill cannot perform browser writes,
worker claim/dispatch, public composer submission, paper trading, live trading,
submit a turn, create a durable Run, or hang a candidate.
