"""One-Shot TypeScript Prompt Formula entry.

Writes the reusable prompt formula to /output/entry.txt (falling back
to ./entry.txt when /output cannot be created). The formula is the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in one shot: it sets the role, names the non-negotiable
engineering constraints, orders the work, and forces the agent to prove
each gate before calling the app shipped. Placeholders in {BRACES} adapt
it to any project; two variants trade strictness for speed.

Pure Python standard library only. Deterministic: the same text is
written on every run.
"""

TEXT = (
    "You are a senior TypeScript engineer. Build {APP}: {FEATURES}, in "
    "{STACK}, structured as {MODULES}. Non-negotiable: strict TypeScript "
    "-- no any, no non-null assertions, no as casts, explicit return "
    "types on every function; handle every error at its boundary with a "
    "typed error, never swallow one; keep functions small and pure where "
    "possible; no TODOs, no dead code, no stub implementations. Work in "
    "order: types first, then logic, then tests "
    "for {TESTS}. Before you call it shipped, prove it: 1) tsc --noEmit "
    "is clean, 2) eslint and prettier --check are clean, 3) the tests "
    "pass, 4) {SMOKE} runs and you paste its output. If any gate fails, "
    "fix the cause and re-run all four -- never ship a failing gate, a "
    "workaround, or a silent skip. Report the files changed, the test "
    "results, and the exact commands and outputs that prove each gate. "
    "Variants: {STRICT} runs every gate; {FAST} skips tests for "
    "scaffolds only."
)

MIN_LEN = 1
MAX_LEN = 1000

# Markers the formula must contain to be a real one-shot formula: a
# placeholder for the project, the strict-typing rule, and the proof gate.
REQUIRED_MARKERS = ("{APP}", "strict", "tsc", "eslint", "tests", "{SMOKE}")


def validate(text: str) -> None:
    """Validate the formula against the bounty gate (1-1000 chars)."""
    if not text.strip():
        raise ValueError("formula must not be blank")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise ValueError(
            f"formula is {len(text)} chars, outside the {MIN_LEN}-{MAX_LEN} gate"
        )
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        raise ValueError("formula holds a control character")
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        raise ValueError(f"formula is missing markers: {missing}")
    if text.count("{") != text.count("}"):
        raise ValueError("formula has unbalanced placeholder braces")


def write_entry(text: str) -> str:
    """Write the formula to /output/entry.txt, else ./entry.txt."""
    validate(text)
    out_dir = "/output"
    try:
        import os

        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    return path


def main() -> None:
    path = write_entry(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
