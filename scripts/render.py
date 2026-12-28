"""Render the bundled text-file repair plans without executing them."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(name, plan):
    edits = plan["edits"]
    if not edits:
        raise ValueError("Missing edits")
    steps = []
    for index, (filename, value) in enumerate(edits.items(), 1):
        steps.append(f"{index}. Replace the contents of `{filename}` with `{value}` and a final newline.")
    return "\n".join([
        f"# Restore {name}", "",
        "## Preconditions", "",
        f"Use Python 3.11+ and a disposable copy of examples/{name}. Start in the copied folder.",
        f"Run `python app.py` and confirm the output is `{plan['symptom']}`.",
        "Save the original files outside this folder before editing.", "",
        "## Recovery", "", *steps, "",
        "## Verify and roll back", "",
        f"Run `python app.py` again. Expect exit 0 and exactly `{plan['expected']}`.",
        "To undo, restore the saved files and repeat the starting check.", "",
        plan["stop"], "", "## Session evidence before replay", "",
        plan["evidence"], "", "See [replay results](README.md#replay-results) for subsequent checks.", ""
    ])


if __name__ == "__main__":
    for name, plan in json.loads((ROOT / "plans.json").read_text()).items():
        if name not in {"greeting", "invoice", "shipping"}:
            raise ValueError("Unknown fixture")
        print(render(name, plan))
