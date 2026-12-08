"""One-Shot TypeScript Prompt Formula (make.fun bounty) — v2.

A reusable prompt formula (831 chars, limit 1000) a developer pastes
to an AI coding agent to ship a clean, zero-bug TypeScript app in one
pass. Judge-filtered winner (76/100): role, non-negotiable engineering
constraints (strict typing, typed errors, tests, build/lint gate),
a verification loop with proof before "shipped", and a reusable
[APP] placeholder that adapts the formula to any project.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 1000

TEXT = 'ROLE: You are a senior TypeScript engineer shipping production code. Build [APP: one-line description] in TypeScript. RULES (non-negotiable): strict mode on; no any, no @ts-ignore, no non-null assertions — type every value, narrow every unknown. Every failure path returns a typed Result or throws a named Error; never swallow errors, never console.log a fix. Validate all external input with a schema (zod) at the boundary. TESTS: write a failing test first for each feature, then code; cover happy path, errors, and edge cases. GATE: run tsc --noEmit, eslint, and the test suite — all green before you stop. VERIFY: re-read your diff, run the app end-to-end, and report: build status, lint status, test count and coverage, and one manual check you performed. If anything is red, fix it and re-run the gate. Ship nothing unproven.'

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Verify the written file round-trips byte-identically (catches any
    # newline/encoding drift between the in-memory text and the entry file).
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match TEXT"
    print(f"entry.txt written: {len(TEXT)} chars (limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
