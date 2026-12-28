# Restore invoice

## Preconditions

Use Python 3.11+ and a disposable copy of examples/invoice. Start in the copied folder.
Run `python app.py` and confirm the output is `20`.
Save the original files outside this folder before editing.

## Recovery

1. Replace the contents of `units.txt` with `3` and a final newline.

## Verify and roll back

Run `python app.py` again. Expect exit 0 and exactly `30`.
To undo, restore the saved files and repeat the starting check.

Escalate if the initial output differs from 20, price.txt does not contain 10, units.txt is missing, or python app.py does not produce 30 after the edit.

## Session evidence before replay

T1 established the failure and intended calculation. T2 changed units.txt to 3 and price.txt to 15 together. T3 produced 45, confirming that combination failed. T4 restored price.txt to its original value of 10 while retaining 3 units. T5 produced 30. The price increase was a dead end. High confidence in the minimal units change, although no independent replay was performed. Draft, untested offline.

See [replay results](README.md#replay-results) for subsequent checks.
