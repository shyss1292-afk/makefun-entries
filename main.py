#!/usr/bin/env python3
"""A one-line, checkable 2027 forecast about Bitcoin and AI agents: a dated, priced prompt-injection loss and the unglamorous signer-enforced cap that follows it."""
import os

LINE = '65% bet: by Dec 2027 an AI agent publicly loses over $10,000 in Bitcoin to a prompt injection, and the fix is boring — spending caps enforced by the signer, not the prompt.'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
