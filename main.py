#!/usr/bin/env python3
"""Write a reusable cold email formula to the make.fun output file."""
import os
from pathlib import Path

ENTRY = """Subject options (pick one):
1. {{first_name}}, quick idea for {{company}}
2. {{company}} + {{pain_point}}?
3. Saw {{trigger_event}} — one thought
4. A 2-minute idea to {{outcome}}

Opener:
Hi {{first_name}} — saw {{company}} {{trigger_event}}. Teams at that stage usually hit {{pain_point}} right when {{timing}}.

Email:
We help {{role}}s {{outcome}} with {{product}}, without {{common_hassle}}. {{proof_company}} used it to {{proof_result}} in {{timeframe}}, with no extra headcount.
If {{pain_point}} is on your list this quarter, I can show how it would work for {{company}}.

CTA:
Reply "send" and I'll share a 3-bullet breakdown tailored to {{company}} — or say Tue/Thu for a 15-minute call. No deck, no pitch unless you ask.

Follow-up (send 3 days later):
Hi {{first_name}}, floating this to the top — should I close the loop, or send the 3 bullets on how {{company}} could {{outcome}}?
Either way, thanks for your time.
— {{your_name}}, {{your_title}}"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
