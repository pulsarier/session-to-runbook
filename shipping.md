# Restore shipping

## Preconditions

Use Python 3.11+ and a disposable copy of examples/shipping. Start in the copied folder.
Run `python app.py` and confirm the output is `EU-basic`.
Save the original files outside this folder before editing.

## Recovery

1. Replace the contents of `region.txt` with `US` and a final newline.
2. Replace the contents of `tier.txt` with `express` and a final newline.

## Verify and roll back

Run `python app.py` again. Expect exit 0 and exactly `US-express`.
To undo, restore the saved files and repeat the starting check.

Escalate if the initial output differs from EU-basic, either configuration file is missing, python app.py does not produce US-express after both edits, or independently established minimality is required.

## Session evidence before replay

T1 established the failure. T2 changed region.txt and tier.txt simultaneously. T3 produced US-express. Both edits are retained as the smallest observed successful combination. Individual necessity and causality remain uncertain because neither edit was tested separately. No documented dead ends. Draft, untested offline.

See [replay results](README.md#replay-results) for subsequent checks.
