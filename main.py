#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, deterministic, no I/O other
than writing that single output file.
"""

import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] with [STACK] "
    "implementing [FEATURES] in one pass: clean, typed, zero-bug.\n\n"
    "RULES\n"
    "1. Strict mode on. No any, no @ts-ignore, no @ts-expect-error, "
    "no non-null assertion. Type every value; validate unknown input "
    "at the boundary.\n"
    "2. Pure functions first; side effects in one module. No dead "
    "code, no TODO, no placeholder logic.\n"
    "3. Errors are values: handle every failure path with a typed "
    "result or a named error class. Never swallow errors.\n"
    "4. Tests: unit-test every public function, including edge cases "
    "and failure paths. Every test passes.\n\n"
    "VERIFY FIRST\n"
    "5. Run typecheck, lint, tests, and the production build. All "
    "four gates must pass; ship nothing red.\n"
    "6. Show proof: commands run, results, files changed. If a gate "
    "fails, fix it and re-run until green.\n\n"
    "DELIVER\n"
    "Complete, runnable app in [OUTPUT_DIR], started with one "
    "command: [RUN_CMD]. Replace [BRACKETED] placeholders with "
    "your values."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir.strip():
        print("error: MAKEFUN_OUTPUT_DIR is set but empty", file=sys.stderr)
        return 1
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output dir {out_dir!r}: {exc}", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(FORMULA)
    except OSError as exc:
        print(f"error: cannot write {out_path!r}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(FORMULA)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
