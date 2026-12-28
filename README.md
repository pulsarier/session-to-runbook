# session-to-runbook

Turn a troubleshooting transcript into a procedure a teammate can follow. The skill asks the agent to cite the evidence behind each change, identify dead ends and verify recovery on a clean copy.

Install with **npx skills add pulsarier/session-to-runbook --skill session-to-runbook** or extract the release folder into your agent's skills directory.

Ask your agent to use session-to-runbook on a redacted debugging transcript. Include the working directory, environment, original failure and acceptance check. Specify which disposable environment the agent may use for replay.

## Replay results

Three fictional Python projects ship in their broken state. Each app exits successfully even when its output is wrong. The tests check the printed result and restore the original files after each trial.

| Session | Initial output | Verified procedure | Independent check |
| --- | --- | --- | --- |
| [Greeting](examples/greeting/session.txt) | Hello | [Change the greeting](greeting.md) to get Welcome | Theme alone still printed Hello |
| [Invoice](examples/invoice/session.txt) | 20 | [Set units to three](invoice.md) to get 30 | Changing price as well produced 45 |
| [Shipping](examples/shipping/session.txt) | EU-basic | [Change both settings](shipping.md) to get US-express | Region alone gave US-basic. Tier alone gave EU-express. |

The shipping transcript left causality uncertain. Fresh copies showed that each individual edit fell short of the acceptance check. Both edits together worked. The evidence sections preserve the original uncertainty before replay.

## Reproduce locally

Use Python 3.11+ from this folder. The bundled tests use only the standard library and execute the three included sample apps in temporary directories.

    python scripts/render.py
    python -m unittest -v

The renderer prints the three Markdown procedures from [plans.json](plans.json). The tests verify that the published procedures match the renderer, replay the structured edits on fresh copies, compare results with independent expectations and verify rollback.

For a blind generation exercise give an agent SKILL.md and the three session.txt files. Request one JSON object keyed by project with symptom, expected, edits, evidence and stop fields. Use exact output strings and a map of filenames to replacement text. Compare with the included plans after generation. Review changes before running any code.

The agent interprets general transcripts. The renderer and tests are specific to these exercises. The replay covers local text configuration changes. Production recovery requires environment-specific review and authorization.

MIT license
