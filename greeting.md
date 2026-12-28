# Restore greeting

## Preconditions

Use Python 3.11+ and a disposable copy of examples/greeting. Start in the copied folder.
Run `python app.py` and confirm the output is `Hello`.
Save the original files outside this folder before editing.

## Recovery

1. Replace the contents of `config.txt` with `Welcome` and a final newline.

## Verify and roll back

Run `python app.py` again. Expect exit 0 and exactly `Welcome`.
To undo, restore the saved files and repeat the starting check.

Escalate if the initial output differs from Hello, config.txt is missing, or python app.py does not produce Welcome after the edit.

## Session evidence before replay

T1 established the failure. T2 changed theme.txt to dark but still produced Hello, making the theme change a dead end. T3 set config.txt to Welcome. T4 produced Welcome. High confidence, although the config change was not independently replayed with the original theme. Draft, untested offline.

See [replay results](README.md#replay-results) for subsequent checks.
